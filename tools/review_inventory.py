#!/usr/bin/env python3
"""Create a complete, reproducible file review without executing corpus contents."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from urllib.parse import quote

from maintain import ROOT, atomic_write, label, manifest, payload_paths, safe_file, safe_path


def file_format(path, data):
    if path.suffix.lower() in {".zip", ".gz", ".tar", ".7z", ".rar", ".jar", ".war", ".aar"}:
        return "archive (not expanded)"
    if b"\x00" in data:
        return "binary/control-byte data"
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return "non-UTF-8 data"
    return "UTF-8 text (not necessarily a flat list)"


def inventory(root):
    evidence = json.loads(safe_file(root, "maintenance/review-evidence.json").read_text(encoding="utf-8"))
    if (not isinstance(evidence, dict) or evidence.get("version") != 1
            or not isinstance(evidence.get("exact_blob_matches"), dict)
            or not isinstance(evidence.get("reviewed_files"), dict)
            or not isinstance(evidence.get("local_reviews", {}), dict)):
        raise ValueError("Invalid review evidence")
    wordlists = manifest(root, "wordlists.json", "wordlists")
    flat = {entry["path"] for entry in wordlists["wordlists"]}
    protected = {entry["path"]: entry["reason"] for entry in wordlists.get("preserved_structured_files", [])}
    imports = {entry["path"]: entry for entry in manifest(root, "upstreams.json", "imports")["imports"]}
    documentation = set(manifest(root, "documentation.json", "files")["files"])
    files = []
    for path in payload_paths(root):
        relative = path.relative_to(root).as_posix()
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        matches = evidence["exact_blob_matches"].get(blob, [])
        reviewed = evidence["reviewed_files"].get(relative)
        local_review = evidence.get("local_reviews", {}).get(relative)
        upstreams = matches
        if local_review:
            upstreams = []
            if local_review["local_sha256"] == digest:
                status, reason = local_review["status"], local_review["reason"]
            else:
                status, reason = "comparison-stale", "Local helper changed since its recorded review; re-review required."
        elif reviewed:
            upstreams = [reviewed["upstream"]]
            if reviewed["local_sha256"] == digest:
                status, reason = reviewed["status"], reviewed["reason"]
            else:
                status, reason = "comparison-stale", "Local bytes changed since the recorded entry comparison; re-review required."
        elif matches:
            status, reason = "upstream-blob-match", "Git blob identity matches a file in a pinned reviewed source snapshot; no refresh indicated."
        elif relative in imports:
            imported = imports[relative]
            status = "registered-import" if imported["local_sha256"] == digest else "import-changed"
            reason = imported["transformation"] if status == "registered-import" else "Local bytes differ from the pinned import record."
            upstreams = [{"repository": imported["repository"].removeprefix("https://github.com/"),
                          "revision": imported["revision"], "path": imported["source_path"]}]
        elif relative in documentation:
            status, reason = "maintained-documentation", "Local category guide; validated by the documentation-link check."
        elif relative in protected:
            status, reason = "structured-preserved", protected[relative]
        elif relative in flat:
            status, reason = "reviewed-flat-list", "Explicitly approved for byte-preserving deduplication; no pinned current upstream match established."
        else:
            status, reason = "origin-unverified", "No current pinned match or documented refresh established. Retained unchanged; semantic/source review is still needed."
        files.append({"path": relative, "bytes": len(data), "sha256": digest,
                      "git_blob_sha1": blob, "format_hint": file_format(path, data),
                      "line_cleanup": relative in flat, "status": status,
                      "reason": reason, "upstream_references": upstreams})
    return {"version": 1, "reviewed_on": evidence["reviewed_on"], "scope": evidence["scope"],
            "refresh_summary": {"files": len({c["path"] for c in evidence.get("changes", [])}),
                                "entries_added": sum(c["added"] for c in evidence.get("changes", []))},
            "file_count": len(files), "status_counts": dict(sorted(Counter(f["status"] for f in files).items())),
            "files": files}


def markdown(report):
    lines = ["# Complete file review", "", f"Source review date: {report['reviewed_on']}.", "",
             report["scope"], "",
             f"Every one of the **{report['file_count']} existing category files** has an entry below and in "
             "[the machine-readable inventory](../maintenance/file-review.json).", "",
             "A content update is not justified merely because a file exists. Already matching files, "
             "structured examples, archives, and samples with unverified origin are retained. A hash match "
             "does not establish authorship, licence compatibility, correctness, or safety to execute.", "",
             "## Review summary", "", "| Status | Files |", "| --- | ---: |"]
    for status, count in report["status_counts"].items():
        lines.append(f"| {status} | {count} |")
    summary = report["refresh_summary"]
    lines += ["", f"The recorded incremental refreshes cover {summary['files']} lists and "
              f"{summary['entries_added']:,} appended entries. See [the latest content update](CONTENT_UPDATE.md) "
              "for applied changes and exclusions. Preserved snapshots and path conventions are separate statuses; "
              "they are not claims of current, interchangeable content.", "",
              "`origin-unverified` and `reviewed-flat-list` do **not** mean fully up to date. They identify "
              "where source tracing or semantic review remains necessary. The record does not claim that "
              "every program was read line by line or tested. The maintained forensics helper is tested with stub commands "
              "and synthetic input only. Attack samples and archives were not executed.", "",
              "Existing Git deletions are outside this live-file inventory and remain untouched. Root documentation "
              "and maintenance tools are covered by their separate validation checks, not counted as payload files.", "",
              "Regenerate with `python3 tools/review_inventory.py --write`; verify with "
              "`python3 tools/review_inventory.py --check`. Both are offline. Refreshing this inventory does not "
              "refresh upstream evidence or fetch newer files.", "", "## Files", "",
              "| File | Bytes | Status | Upstream evidence |", "| --- | ---: | --- | --- |"]
    for entry in report["files"]:
        path = entry["path"]
        name = label(path).replace("|", "\\|")
        refs = []
        for n, ref in enumerate(entry["upstream_references"], 1):
            url = "https://github.com/" + ref["repository"] + "/blob/" + ref["revision"] + "/" + quote(ref["path"], safe="/")
            refs.append(f"[source {n}]({url})")
        lines.append(f"| [{name}](../{quote(path, safe='/')}) | {entry['bytes']} | {entry['status']} | "
                     + (", ".join(refs) or "See inventory reason") + " |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        report = inventory(root)
        outputs = {"maintenance/file-review.json": (json.dumps(report, indent=2, ensure_ascii=True) + "\n").encode(),
                   "docs/FILE_REVIEW.md": markdown(report).encode("utf-8")}
        destinations = {relative: safe_path(root, relative) for relative in outputs}
        stale = []
        for relative, data in outputs.items():
            path = destinations[relative]
            if args.write:
                atomic_write(path, data)
            elif not path.is_file() or path.read_bytes() != data:
                stale.append(relative)
        if stale:
            print("File review is stale: " + ", ".join(stale))
            return 1
        unresolved = [entry["path"] for entry in report["files"]
                      if entry["status"] in {"comparison-stale", "import-changed"}]
        if args.check and unresolved:
            print("Source/helper review requires renewal: " + ", ".join(unresolved))
            return 1
        print(f"{'Updated' if args.write else 'Verified'} review of {report['file_count']} category files.")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"Review error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
