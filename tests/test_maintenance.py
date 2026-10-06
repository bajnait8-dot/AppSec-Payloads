"""Synthetic fixtures only: collection payloads are never executed."""

import importlib.util
import contextlib
import hashlib
import io
import json
from pathlib import Path
import stat
import tempfile
import unittest


SPEC = importlib.util.spec_from_file_location("maintain", Path(__file__).resolve().parents[1] / "tools/maintain.py")
maintain = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(maintain)


class DedupeTests(unittest.TestCase):
    def test_order_whitespace_case_and_encoding_are_preserved(self):
        data = b"z\nA\na\n a\na \n%61\n%61\na\nz\n"
        cleaned, count = maintain.deduplicate(data)
        self.assertEqual(cleaned, b"z\nA\na\n a\na \n%61\n")
        self.assertEqual(count, 3)
        self.assertEqual(maintain.deduplicate(cleaned), (cleaned, 0))

    def test_comments_and_blank_inputs_survive(self):
        data = b"# source\r\n# source\r\n\r\n\t\r\na\r\na\r\n\r\n"
        self.assertEqual(maintain.deduplicate(data, (b"#",)),
                         (b"# source\r\n# source\r\n\r\n\t\r\na\r\n\r\n", 1))

    def test_hash_can_be_data_not_a_comment(self):
        self.assertEqual(maintain.deduplicate(b"#value\n#value\n"), (b"#value\n", 1))

    def test_control_characters_and_invalid_utf8_are_payload_bytes(self):
        data = b"a\vb\fc\rd\x00\xff\na\vb\fc\rd\x00\xff\nend"
        self.assertEqual(maintain.deduplicate(data), (b"a\vb\fc\rd\x00\xff\nend", 1))

    def test_first_ending_and_missing_final_newline(self):
        self.assertEqual(maintain.deduplicate(b"a\r\na\nb"), (b"a\r\nb", 1))
        self.assertEqual(maintain.deduplicate(b"a\na"), (b"a\n", 1))
        self.assertEqual(maintain.deduplicate(b""), (b"", 0))


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "maintenance").mkdir()
        (self.root / "Category").mkdir()
        self.sample = self.root / "Category/list.txt"
        self.sample.write_bytes(b"one\none\ntwo\n")

    def manifest(self, entries):
        (self.root / "maintenance/wordlists.json").write_text(json.dumps({"version": 1, "wordlists": entries}))

    def test_bad_manifest_causes_no_partial_writes(self):
        self.manifest([{"path": "Category/list.txt"}, {"path": "missing.txt"}])
        with self.assertRaises(ValueError):
            maintain.fix(self.root)
        self.assertEqual(self.sample.read_bytes(), b"one\none\ntwo\n")

    def test_path_escape_and_symlinks_rejected(self):
        for path in ("../outside", "/etc/passwd", ".git/config", "Category\\list.txt",
                     "Category/./list.txt", "Category//list.txt", "./Category/list.txt"):
            with self.assertRaises(ValueError):
                maintain.safe_file(self.root, path)
        (self.root / "Category/link.txt").symlink_to(self.sample)
        with self.assertRaises(ValueError):
            maintain.safe_file(self.root, "Category/link.txt")

    def test_duplicate_manifest_entry_rejected(self):
        self.manifest([{"path": "Category/list.txt"}] * 2)
        with self.assertRaises(ValueError):
            maintain.planned_changes(self.root)

    def test_fix_changes_only_allowlisted_files_and_keeps_permissions(self):
        other = self.root / "Category/multiline.txt"
        other.write_bytes(b"header\nbody\nheader\nother\n")
        self.sample.chmod(0o640)
        self.manifest([{"path": "Category/list.txt"}])
        maintain.fix(self.root)
        self.assertEqual(self.sample.read_bytes(), b"one\ntwo\n")
        self.assertEqual(stat.S_IMODE(self.sample.stat().st_mode), 0o640)
        self.assertEqual(other.read_bytes(), b"header\nbody\nheader\nother\n")
        self.assertEqual(maintain.planned_changes(self.root), [])

    def test_catalog_escapes_links_and_ignores_generated_and_hidden_files(self):
        special = self.root / "Category/[name] (one)#%.txt"
        special.write_bytes(b"data")
        for directory in ("docs", ".git"):
            (self.root / directory).mkdir()
            (self.root / directory / "ignore.txt").write_text("ignored")
        output = maintain.catalog(self.root)
        self.assertIn(r"[\[name\] (one)#%.txt]", output)
        self.assertIn("../Category/%5Bname%5D%20%28one%29%23%25.txt", output)
        self.assertNotIn("ignore.txt", output)
        self.assertEqual(output, maintain.catalog(self.root))

    def test_file_audit_groups_identical_data_without_executing_it(self):
        (self.root / "Category/copy.txt").write_bytes(self.sample.read_bytes())
        (self.root / "Category/different.txt").write_bytes(b"different")
        groups = maintain.file_duplicates(self.root)
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]["paths"], ["Category/copy.txt", "Category/list.txt"])

    def config(self, name, **values):
        (self.root / "maintenance" / name).write_text(
            json.dumps({"version": 1, **values}), encoding="utf-8")

    def test_structured_protection_prevents_partial_cleanup(self):
        self.config("wordlists.json", wordlists=[{"path": "Category/list.txt"}],
                    preserved_structured_files=[{"path": "Category/list.txt", "reason": "Paired rows"}])
        with self.assertRaisesRegex(ValueError, "Structured file"):
            maintain.fix(self.root)
        self.assertEqual(self.sample.read_bytes(), b"one\none\ntwo\n")

    def test_malformed_manifest_fails_without_mutation(self):
        for data in ([], {"version": 1, "wordlists": "Category/list.txt"}):
            (self.root / "maintenance/wordlists.json").write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                maintain.fix(self.root)
        self.assertEqual(self.sample.read_bytes(), b"one\none\ntwo\n")

    def test_documented_identical_files_pass_but_new_copy_fails(self):
        (self.root / "Category/copy.txt").write_bytes(self.sample.read_bytes())
        groups = maintain.file_duplicates(self.root)
        groups[0]["reason"] = "Different filenames are test cases"
        self.config("file-duplicates.json", groups=groups)
        self.assertEqual(maintain.duplicate_issues(self.root), [])
        (self.root / "Category/new.txt").write_bytes(self.sample.read_bytes())
        self.assertEqual(len(maintain.duplicate_issues(self.root)), 1)
        self.assertIn("Category/new.txt", maintain.duplicate_issues(self.root)[0])

    def test_new_duplicate_and_stale_retention_record_are_detected(self):
        self.config("file-duplicates.json", groups=[])
        (self.root / "Category/copy.txt").write_bytes(self.sample.read_bytes())
        self.assertEqual(len(maintain.duplicate_issues(self.root)), 1)
        groups = maintain.file_duplicates(self.root)
        groups[0]["reason"] = "Contextual copy"
        self.config("file-duplicates.json", groups=groups)
        (self.root / "Category/copy.txt").write_bytes(b"changed")
        self.assertEqual(len(maintain.duplicate_issues(self.root)), 1)

    def import_record(self, data=b'["a", "b"]'):
        self.sample.write_bytes(data)
        notice = self.root / "notice.txt"
        notice.write_bytes(b"Synthetic licence notice")
        return {"path": "Category/list.txt", "revision": "a" * 40,
                "repository": "https://github.com/example/fixtures", "source_path": "list.json",
                "source_sha256": hashlib.sha256(data).hexdigest(),
                "local_sha256": hashlib.sha256(data).hexdigest(),
                "license_sha256": hashlib.sha256(notice.read_bytes()).hexdigest(),
                "license_path": "notice.txt", "license": "test-fixture",
                "format": "json-string-array", "transformation": "Verbatim synthetic fixture"}

    def test_import_and_licence_tampering_are_detected(self):
        entry = self.import_record()
        self.config("upstreams.json", imports=[entry])
        self.assertEqual(maintain.source_issues(self.root), [])
        self.sample.write_bytes(b'["different"]')
        (self.root / "notice.txt").write_bytes(b"changed licence")
        issues = maintain.source_issues(self.root)
        self.assertEqual(len(issues), 2)
        self.assertIn("Imported file changed", issues[0])
        self.assertIn("licence changed", issues[1])

    def test_json_duplicate_strings_are_compared_after_decoding(self):
        entry = self.import_record(b'["a", "\\u0061"]')
        self.config("upstreams.json", imports=[entry])
        self.assertIn("Repeated JSON string", maintain.source_issues(self.root)[0])
        entry = self.import_record(b'["a", 1]')
        self.config("upstreams.json", imports=[entry])
        self.assertIn("Expected a JSON array", maintain.source_issues(self.root)[0])

    def test_branch_reference_and_unsafe_source_path_are_rejected(self):
        entry = self.import_record()
        entry["revision"] = "main"
        self.config("upstreams.json", imports=[entry])
        with self.assertRaisesRegex(ValueError, "full commit"):
            maintain.source_issues(self.root)
        entry["revision"] = "a" * 40
        entry["source_path"] = "../list.json"
        self.config("upstreams.json", imports=[entry])
        with self.assertRaisesRegex(ValueError, "upstream file path"):
            maintain.source_issues(self.root)

    def test_duplicate_import_records_are_rejected(self):
        entry = self.import_record()
        self.config("upstreams.json", imports=[entry, entry])
        with self.assertRaisesRegex(ValueError, "Repeated import"):
            maintain.source_issues(self.root)

    def test_doc_links_handle_encoding_fragments_and_fenced_examples(self):
        (self.root / "Category/a b#%.txt").write_text("data")
        readme = self.root / "README.md"
        readme.write_text(
            '[encoded](Category/a%20b%23%25.txt#example)\n'
            '[angles](<Category/a b%23%25.txt>)\n'
            '[online](https://example.invalid/missing)\n[anchor](#intro)\n'
            '```md\n[example](missing.txt)\n```\n'
            '~~~md\n[example](also-missing.txt)\n~~~\n')
        self.config("documentation.json", files=["README.md"])
        self.assertEqual(maintain.documentation_issues(self.root), [])
        readme.write_text('[broken](missing.txt)\n[outside](../outside.txt)\n')
        issues = maintain.documentation_issues(self.root)
        self.assertEqual(len(issues), 2)
        self.assertIn("missing link target", issues[0])
        self.assertIn("escapes repository", issues[1])

    def test_catalog_will_not_write_through_symlink_directory(self):
        outside = self.root / "external"
        outside.mkdir()
        (self.root / "docs").symlink_to(outside, target_is_directory=True)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
            maintain.main(["catalog", "--root", str(self.root)])
        self.assertEqual(exc.exception.code, 2)
        self.assertFalse((outside / "CATALOG.md").exists())

    def test_full_check_passes_then_rejects_drift_without_writing(self):
        self.sample.write_bytes(b"one\ntwo\n")
        self.manifest([{"path": "Category/list.txt"}])
        self.config("file-duplicates.json", groups=[])
        self.config("upstreams.json", imports=[])
        self.config("documentation.json", files=[])
        (self.root / "docs").mkdir()
        (self.root / "docs/CATALOG.md").write_text(maintain.catalog(self.root))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(maintain.main(["check", "--root", str(self.root)]), 0)
            self.sample.write_bytes(b"one\none\ntwo\n")
            self.assertEqual(maintain.main(["check", "--root", str(self.root)]), 1)
        self.assertEqual(self.sample.read_bytes(), b"one\none\ntwo\n")


if __name__ == "__main__":
    unittest.main()
