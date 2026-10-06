"""Synthetic inventory fixtures; no corpus code is imported or executed."""

import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1] / "tools"
with mock.patch.object(sys, "path", [str(TOOLS), *sys.path]):
    SPEC = importlib.util.spec_from_file_location("review_inventory", TOOLS / "review_inventory.py")
    review = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(review)


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        (self.root / "Category").mkdir()
        (self.root / "maintenance").mkdir()
        self.sample = self.root / "Category/[sample] #%.txt"
        self.sample.write_bytes(b"one\ntwo\n")
        self.evidence = {"version": 1, "reviewed_on": "2026-10-05", "scope": "Synthetic fixture",
                         "exact_blob_matches": {}, "reviewed_files": {}}
        self.save("review-evidence.json", self.evidence)
        self.save("wordlists.json", {"version": 1, "wordlists": []})
        self.save("upstreams.json", {"version": 1, "imports": []})
        self.save("documentation.json", {"version": 1, "files": []})

    def save(self, name, value):
        (self.root / "maintenance" / name).write_text(json.dumps(value), encoding="utf-8")

    def test_every_regular_category_file_is_covered_without_execution(self):
        (self.root / "Category/not-a-program.py").write_bytes(b"raise RuntimeError('do not execute')\n")
        (self.root / "Category/archive.zip").write_bytes(b"not an archive\x00")
        report = review.inventory(self.root)
        self.assertEqual(report["file_count"], 3)
        self.assertTrue(all(entry["status"] == "origin-unverified" for entry in report["files"]))
        self.assertEqual(sum(report["status_counts"].values()), 3)

    def test_pinned_blob_match_is_not_inferred_from_filename(self):
        data = self.sample.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        self.evidence["exact_blob_matches"][blob] = [{"repository": "example/data", "revision": "a"*40, "path": "other.txt"}]
        self.save("review-evidence.json", self.evidence)
        self.assertEqual(review.inventory(self.root)["files"][0]["status"], "upstream-blob-match")
        self.sample.write_bytes(b"different bytes\n")
        self.assertEqual(review.inventory(self.root)["files"][0]["status"], "origin-unverified")

    def test_modified_entry_comparison_is_marked_stale(self):
        relative = self.sample.relative_to(self.root).as_posix()
        self.evidence["reviewed_files"][relative] = {
            "status": "equivalent-upstream-entries", "reason": "Reviewed",
            "local_sha256": hashlib.sha256(self.sample.read_bytes()).hexdigest(),
            "upstream": {"repository": "example/data", "revision": "a"*40, "path": "list.txt"}}
        self.save("review-evidence.json", self.evidence)
        self.assertEqual(review.inventory(self.root)["files"][0]["status"], "equivalent-upstream-entries")
        self.sample.write_bytes(b"changed\n")
        self.assertEqual(review.inventory(self.root)["files"][0]["status"], "comparison-stale")

    def test_local_helper_review_has_no_invented_upstream_and_detects_change(self):
        relative = self.sample.relative_to(self.root).as_posix()
        self.evidence["local_reviews"] = {relative: {
            "status": "maintained-helper", "reason": "Synthetic reviewed helper",
            "local_sha256": hashlib.sha256(self.sample.read_bytes()).hexdigest()}}
        self.save("review-evidence.json", self.evidence)
        entry = review.inventory(self.root)["files"][0]
        self.assertEqual(entry["status"], "maintained-helper")
        self.assertEqual(entry["upstream_references"], [])
        self.sample.write_bytes(b"changed helper\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(review.main(["--write", "--root", str(self.root)]), 0)
            # Regenerating a report must not bless stale underlying evidence.
            self.assertEqual(review.main(["--check", "--root", str(self.root)]), 1)

    def test_refresh_summary_is_derived_from_evidence(self):
        self.evidence["changes"] = [{"path": "one", "added": 2},
                                    {"path": "one", "added": 3},
                                    {"path": "two", "added": 4}]
        self.save("review-evidence.json", self.evidence)
        report = review.inventory(self.root)
        self.assertEqual(report["refresh_summary"], {"files": 2, "entries_added": 9})
        self.assertIn("2 lists and 9 appended entries", review.markdown(report))

    def test_reports_are_deterministic_and_checks_do_not_rewrite_them(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(review.main(["--write", "--root", str(self.root)]), 0)
            report = (self.root / "docs/FILE_REVIEW.md").read_bytes()
            self.assertEqual(review.main(["--check", "--root", str(self.root)]), 0)
            self.sample.write_bytes(b"changed\n")
            self.assertEqual(review.main(["--check", "--root", str(self.root)]), 1)
        self.assertEqual((self.root / "docs/FILE_REVIEW.md").read_bytes(), report)
        self.assertIn(b"%5Bsample%5D%20%23%25.txt", report)

    def test_symlink_output_rejected_before_any_report_write(self):
        external = self.root / "external"
        external.mkdir()
        (self.root / "docs").symlink_to(external, target_is_directory=True)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
            review.main(["--write", "--root", str(self.root)])
        self.assertEqual(exc.exception.code, 2)
        self.assertFalse((self.root / "maintenance/file-review.json").exists())
        self.assertFalse((external / "FILE_REVIEW.md").exists())


if __name__ == "__main__":
    unittest.main()
