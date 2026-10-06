"""Exercise the maintained helper using stub commands and synthetic input only."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "Forensics/for3ntic.sh"
BASH = shutil.which("bash")


@unittest.skipUnless(BASH, "bash is required for helper tests")
class ForensicsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.input = self.root / "sample [1] with spaces.txt"
        self.input.write_text("synthetic input\n", encoding="utf-8")
        self.report = self.root / "Result.txt"
        self.env = dict(os.environ, PATH=str(self.bin))
        # Do not inherit shell startup hooks from a developer's machine or CI.
        for name in ("BASH_ENV", "ENV", "SHELLOPTS", "BASHOPTS"):
            self.env.pop(name, None)
        self.stub("exiftool")
        for name in ("apt", "pacman", "xbps-install", "sudo"):
            self.stub(name, 'printf "called" > "$PWD/installer-called"; exit 99\n')

    def stub(self, name, body=None):
        path = self.bin / name
        path.write_text("#!/bin/bash\n" + (body or
            '[[ $# -eq 1 && "$1" == /* && -f "$1" ]] || exit 91\n'
            'printf "Input argument: <%s>\\n" "$1"\n'), encoding="utf-8")
        path.chmod(0o700)

    def run_script(self, *args, input_text=None):
        result = subprocess.run([BASH, str(SCRIPT), *map(str, args)], cwd=self.root,
                                env=self.env, input=input_text, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
        self.assertFalse((self.root / "installer-called").exists())
        return result

    def test_spaces_globs_and_all_optional_tools(self):
        self.stub("stegsnow")
        self.stub("stegno")
        before = self.input.read_bytes()
        result = self.run_script(self.input.name)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = self.report.read_text()
        self.assertEqual(text.count("Input argument: <" + str(self.input) + ">"), 3)
        self.assertIn(str(self.report), result.stdout)
        self.assertEqual(self.input.read_bytes(), before)
        self.assertEqual(self.report.stat().st_mode & 0o077, 0)

    def test_leading_dash_filename_is_passed_as_absolute_path(self):
        unusual = self.root / "-config"
        unusual.write_text("test")
        result = self.run_script("--", unusual.name)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Input argument: <" + str(unusual) + ">", self.report.read_text())

    def test_interactive_prompt_preserves_backslashes(self):
        unusual = self.root / "back\\slash file"
        unusual.write_text("test")
        result = self.run_script(input_text=unusual.name + "\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(str(unusual), self.report.read_text())

    def test_report_is_appended_and_missing_optional_tools_recorded(self):
        self.report.write_bytes(b"existing report\n")
        result = self.run_script("-o", self.report.name, self.input.name)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.report.read_bytes().startswith(b"existing report\n"))
        self.assertEqual(self.report.read_text().count("Skipped: optional"), 2)

    def test_missing_required_tool_or_input_creates_no_report(self):
        (self.bin / "exiftool").unlink()
        result = self.run_script(self.input.name)
        self.assertEqual(result.returncode, 2)
        self.assertIn("exiftool is required", result.stderr)
        self.assertFalse(self.report.exists())
        result = self.run_script("missing-file")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.report.exists())

    def test_input_report_aliases_are_rejected(self):
        original = self.input.read_bytes()
        alias = self.root / "alias"
        alias.hardlink_to(self.input) if hasattr(alias, "hardlink_to") else os.link(self.input, alias)
        symlink = self.root / "symlink"
        symlink.symlink_to(self.input)
        for output in (self.input, alias, symlink):
            with self.subTest(output=output):
                self.assertEqual(self.run_script("-o", output, self.input).returncode, 2)
                self.assertEqual(self.input.read_bytes(), original)

    def test_failed_tool_is_reported_and_remaining_tools_still_run(self):
        self.stub("exiftool", 'printf "synthetic failure\\n" >&2; exit 7\n')
        self.stub("stegsnow")
        result = self.run_script(self.input)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Exit status: 7", self.report.read_text())
        self.assertIn("synthetic failure", self.report.read_text())
        self.assertIn("Input argument:", self.report.read_text())

    def test_help_and_dependency_checks_do_not_create_report(self):
        self.assertEqual(self.run_script("--help").returncode, 0)
        self.assertEqual(self.run_script("--check-deps").returncode, 0)
        (self.bin / "exiftool").unlink()
        self.assertEqual(self.run_script("--check-deps").returncode, 1)
        self.assertFalse(self.report.exists())

    def test_bad_options_and_report_paths_fail_without_inspection(self):
        cases = [("--output",), ("--unknown",), (self.input, self.input),
                 ("-o", self.bin, self.input), ("-o", "missing/report", self.input)]
        for args in cases:
            with self.subTest(args=args):
                self.assertEqual(self.run_script(*args).returncode, 2)
        self.assertFalse(self.report.exists())


if __name__ == "__main__":
    unittest.main()
