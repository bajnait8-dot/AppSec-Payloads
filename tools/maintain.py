#!/usr/bin/env python3
"""Maintain the collection as data; never import or execute corpus files."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile
from urllib.parse import quote, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_DIRS = {"docs", "maintenance", "tests", "tools", "node_modules", "__pycache__"}


def records(data):
    """Split only at LF, not at control characters used as fuzzing inputs."""
    start = 0
    while start < len(data):
        end = data.find(b"\n", start)
        if end == -1:
            yield data[start:]
            break
        yield data[start:end + 1]
        start = end + 1


def body(record):
    if record.endswith(b"\r\n"):
        return record[:-2]
    return record[:-1] if record.endswith(b"\n") else record


def deduplicate(data, comment_prefixes=()):
    """Keep the first byte-exact entry; preserve blank/comment records verbatim."""
    seen = set()
    kept = []
    removed = 0
    for record in records(data):
        value = body(record)
        # Keep whitespace-only records: blank input is a useful test case.
        if not value.strip(b" \t") or (comment_prefixes and value.startswith(comment_prefixes)):
            kept.append(record)
        elif value in seen:
            removed += 1
        else:
            seen.add(value)
            kept.append(record)
    return b"".join(kept), removed


def safe_path(root, relative):
    if not isinstance(relative, str) or not relative:
        raise ValueError("Expected a nonempty relative path")
    path = PurePosixPath(relative)
    if (path.is_absolute() or path.as_posix() != relative
            or any(p in ("..", ".git") for p in path.parts) or "\\" in relative):
        raise ValueError("Unsafe path: " + relative)
    candidate = root
    for part in path.parts:
        candidate /= part
        if candidate.is_symlink():
            raise ValueError("Symlinks are not eligible: " + relative)
    return candidate


def safe_file(root, relative):
    candidate = safe_path(root, relative)
    if not candidate.is_file():
        raise ValueError("Missing regular file: " + relative)
    return candidate


def manifest(root, name, key):
    config = json.loads(safe_file(root, "maintenance/" + name).read_text(encoding="utf-8"))
    if not isinstance(config, dict) or config.get("version") != 1:
        raise ValueError("Unsupported manifest: " + name)
    if not isinstance(config.get(key), list):
        raise ValueError("Expected a list for " + key + " in " + name)
    return config


def planned_changes(root):
    config = manifest(root, "wordlists.json", "wordlists")
    planned = []
    registered = set()
    protected = set()
    preserved = config.get("preserved_structured_files", [])
    if not isinstance(preserved, list):
        raise ValueError("Expected preserved_structured_files to be a list")
    for entry in preserved:
        path = safe_file(root, entry["path"])
        if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
            raise ValueError("Missing preservation reason: " + entry["path"])
        if path in protected:
            raise ValueError("Repeated protected path: " + entry["path"])
        protected.add(path)
    for entry in config["wordlists"]:
        relative = entry["path"]
        path = safe_file(root, relative)
        if relative in registered:
            raise ValueError("Repeated manifest path: " + relative)
        if path in protected:
            raise ValueError("Structured file cannot be deduplicated: " + relative)
        registered.add(relative)
        prefixes = entry.get("comment_prefixes", [])
        if not isinstance(prefixes, list) or any(not isinstance(p, str) or not p for p in prefixes):
            raise ValueError("Invalid comment prefixes: " + relative)
        original = path.read_bytes()
        cleaned, count = deduplicate(original, tuple(p.encode("utf-8") for p in prefixes))
        if count:
            planned.append((path, original, cleaned, count))
    return planned


def atomic_write(path, data):
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix=".maintenance-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
        os.chmod(name, mode)
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def fix(root):
    # Validate every manifest entry before writing the first file.
    changes = planned_changes(root)
    for path, original, cleaned, count in changes:
        if path.read_bytes() != original:
            raise ValueError("File changed during cleanup: " + str(path))
        atomic_write(path, cleaned)
        print(f"{count:>7} removed  {path.relative_to(root).as_posix()}")
    print(f"Removed {sum(c[3] for c in changes)} repeated entries from {len(changes)} files.")


def payload_paths(root):
    """List existing category contents without following symlinks or opening archives."""
    result = []
    for directory, dirs, names in os.walk(root, followlinks=False):
        parent = Path(directory)
        dirs[:] = sorted(d for d in dirs if not d.startswith(".")
                         and d not in EXCLUDED_DIRS and not (parent / d).is_symlink())
        for name in sorted(names):
            path = parent / name
            if parent != root and not name.startswith(".") and not path.is_symlink() and path.is_file():
                result.append(path)
    return sorted(result, key=lambda p: p.relative_to(root).as_posix())


def file_duplicates(root):
    groups = {}
    for path in payload_paths(root):
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        groups.setdefault(digest.hexdigest(), []).append(path.relative_to(root).as_posix())
    return [{"sha256": digest, "paths": paths}
            for digest, paths in sorted(groups.items()) if len(paths) > 1]


def duplicate_issues(root):
    """Require a documented decision for new or changed identical-file groups."""
    config = manifest(root, "file-duplicates.json", "groups")
    expected = {}
    for group in config["groups"]:
        digest = group["sha256"]
        paths = group["paths"]
        if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or digest in expected or not isinstance(paths, list) or len(paths) < 2
                or not isinstance(group.get("reason"), str) or not group["reason"].strip()):
            raise ValueError("Invalid identical-file retention record")
        for path in paths:
            safe_file(root, path)
        if len(set(paths)) != len(paths):
            raise ValueError("Repeated path in identical-file retention record")
        expected[digest] = sorted(paths)
    actual = {group["sha256"]: group["paths"] for group in file_duplicates(root)}
    issues = []
    for digest in sorted(expected.keys() | actual.keys()):
        if expected.get(digest) != actual.get(digest):
            paths = sorted(set(expected.get(digest, []) + actual.get(digest, [])))
            issues.append("Review identical-file group: " + ", ".join(paths))
    return issues


def source_issues(root):
    """Verify imported data and licence snapshots offline, without fetching upstream."""
    config = manifest(root, "upstreams.json", "imports")
    seen = set()
    issues = []
    for entry in config["imports"]:
        path = safe_file(root, entry["path"])
        if path in seen:
            raise ValueError("Repeated import path: " + entry["path"])
        seen.add(path)
        if (not isinstance(entry.get("revision"), str)
                or not re.fullmatch(r"[0-9a-f]{40}", entry["revision"])):
            raise ValueError("An import must pin a full commit: " + entry["path"])
        if not re.fullmatch(r"https://github\.com/[^/]+/[^/]+", entry["repository"]):
            raise ValueError("Expected an upstream GitHub repository URL")
        source_path = entry["source_path"]
        if (not isinstance(source_path, str) or not source_path
                or PurePosixPath(source_path).is_absolute()
                or PurePosixPath(source_path).as_posix() != source_path
                or ".." in PurePosixPath(source_path).parts or "\\" in source_path):
            raise ValueError("Invalid upstream file path")
        for field in ("source_sha256", "local_sha256", "license_sha256"):
            if not isinstance(entry.get(field), str) or not re.fullmatch(r"[0-9a-f]{64}", entry[field]):
                raise ValueError("Missing or invalid " + field + ": " + entry["path"])
        for field in ("license", "transformation"):
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                raise ValueError("Missing " + field + ": " + entry["path"])
        license_path = safe_file(root, entry["license_path"])
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry["local_sha256"]:
            issues.append("Imported file changed; review provenance: " + entry["path"])
        if hashlib.sha256(license_path.read_bytes()).hexdigest() != entry["license_sha256"]:
            issues.append("Upstream licence changed: " + entry["license_path"])
        if entry["format"] == "json-string-array":
            values = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
                issues.append("Expected a JSON array of strings: " + entry["path"])
            elif len(values) != len(set(values)):
                issues.append("Repeated JSON string values: " + entry["path"])
        elif entry["format"] != "line-list":
            raise ValueError("Unsupported import format: " + entry["format"])
    return issues


def documentation_issues(root):
    """Check local file links in explicitly maintained Markdown, not corpus samples.

    Supports inline links with URL-encoded paths or angle-bracket destinations.
    Fenced code, remote URLs, reference links, and fragment existence are not checked.
    """
    root = root.resolve()
    config = manifest(root, "documentation.json", "files")
    issues = []
    seen = set()
    pattern = re.compile(r'!?\[(?:\\.|[^\]\\])*\]\((?:<([^>\n]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')
    for relative in config["files"]:
        path = safe_file(root, relative)
        if path in seen:
            raise ValueError("Repeated documentation path: " + relative)
        seen.add(path)
        fence = None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if marker:
                delimiter = marker.group(1)
                if fence is None:
                    fence = delimiter
                elif delimiter[0] == fence[0] and len(delimiter) >= len(fence):
                    fence = None
                continue
            if fence:
                continue
            for match in pattern.finditer(line):
                url = match.group(1) or match.group(2)
                parts = urlsplit(url)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                target = (path.parent / unquote(parts.path)).resolve()
                try:
                    target.relative_to(root)
                except ValueError:
                    issues.append(f"{relative}:{number}: link escapes repository: {url}")
                    continue
                if not target.exists():
                    issues.append(f"{relative}:{number}: missing link target: {url}")
    return issues


def label(text):
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def catalog(root):
    groups = {}
    for path in payload_paths(root):
        relative = path.relative_to(root)
        groups.setdefault(relative.parts[0], []).append(relative)
    lines = ["# Collection catalogue", "", "Generated with `python3 tools/maintain.py catalog`.", "",
             "Paths are retained for compatibility. Files are indexed as data; archives are not expanded.", "",
             "For category guidance, see the [repository overview](../README.md).", ""]
    for category, paths in groups.items():
        lines += ["## " + category, "", f"{len(paths)} files.", ""]
        for path in paths:
            text = label(PurePosixPath(*path.parts[1:]).as_posix())
            lines.append(f"- [{text}](../{quote(path.as_posix(), safe='/')})")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "fix", "audit", "catalog"))
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.command == "fix":
            fix(root)
        elif args.command == "check":
            changes = planned_changes(root)
            for path, _, _, count in changes:
                print(f"{count:>7} repeated entries  {path.relative_to(root).as_posix()}")
            catalog_path = root / "docs/CATALOG.md"
            stale = not catalog_path.is_file() or catalog_path.read_text(encoding="utf-8") != catalog(root)
            if stale:
                print("Catalogue is stale: run python3 tools/maintain.py catalog")
            issues = duplicate_issues(root) + source_issues(root) + documentation_issues(root)
            for issue in issues:
                print(issue)
            if changes or stale or issues:
                return 1
            print("Wordlists, catalogue, duplicate decisions, import integrity, and local documentation links pass.")
        elif args.command == "audit":
            print(json.dumps(file_duplicates(root), indent=2, ensure_ascii=False))
        else:
            atomic_write(safe_path(root, "docs/CATALOG.md"), catalog(root).encode("utf-8"))
            print("Updated docs/CATALOG.md")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"Maintenance error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
