"""Offline checks use tiny local files, without writing to the real dataset."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from lego_omr import check_downloads


class CheckDownloadsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.data = Path(self.tmp.name)
        (self.data / "mpd").mkdir()

    def write_index(self, models):
        (self.data / "sets.json").write_text(json.dumps([dict(number="1-1", models=models)]), encoding="utf-8")

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = check_downloads.main(["--data-dir", str(self.data), *args])
        return code, out.getvalue(), err.getvalue()

    def test_mixed_file_states_and_read_only_behavior(self):
        self.write_index([dict(file=f"mpd/{name}.mpd", bytes=3)
                          for name in ("good", "absent", "empty", "short", "directory")])
        (self.data / "mpd/good.mpd").write_bytes(b"abc")
        (self.data / "mpd/empty.mpd").touch()
        (self.data / "mpd/short.mpd").write_bytes(b"a")
        (self.data / "mpd/directory.mpd").mkdir()
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.data.rglob("*") if p.is_file()}
        report = check_downloads.check_downloads(self.data)
        self.assertEqual(report["counts"], dict(ok=1, missing=1, empty=1, size_mismatch=1, not_file=1, unreadable=0))
        self.assertFalse(report["ready"])
        self.assertEqual({p: (p.read_bytes(), p.stat().st_mtime_ns)
                          for p in self.data.rglob("*") if p.is_file()}, before)

    def test_duplicate_references_count_one_file_and_retain_size(self):
        self.write_index([dict(file="mpd/a.mpd"), dict(file="mpd/a.mpd", bytes=3)])
        (self.data / "mpd/a.mpd").write_bytes(b"abc")
        report = check_downloads.check_downloads(self.data)
        self.assertEqual((report["model_entries"], report["unique_files"], report["duplicate_entries"]), (2, 1, 1))
        self.assertEqual(report["sizes_not_recorded"], 0)
        self.assertTrue(report["ready"])

    def test_windows_separators_and_unknown_size(self):
        self.write_index([dict(file="mpd\\a.mpd")])
        (self.data / "mpd/a.mpd").write_bytes(b"abc")
        report = check_downloads.check_downloads(self.data)
        self.assertTrue(report["ready"])
        self.assertEqual(report["sizes_not_recorded"], 1)

    def test_text_detail_limit_does_not_limit_scan_or_json(self):
        self.write_index([dict(file=f"mpd/{i}.mpd") for i in range(3)])
        code, text, err = self.run_cli("--max-details", "1")
        self.assertEqual(code, 1)
        self.assertEqual(err, "")
        self.assertIn("missing=3", text)
        self.assertIn("2 more issues", text)
        code, text, _ = self.run_cli("--json", "--max-details", "0")
        self.assertEqual(code, 1)
        self.assertEqual(len(json.loads(text)["issues"]), 3)

    def test_complete_index_returns_zero(self):
        self.write_index([dict(file="mpd/a.mpd", bytes=3)])
        (self.data / "mpd/a.mpd").write_bytes(b"abc")
        code, text, err = self.run_cli("--json")
        self.assertEqual(code, 0)
        self.assertEqual(err, "")
        self.assertTrue(json.loads(text)["ready"])

    def test_unindexed_set_does_not_report_ready(self):
        (self.data / "sets.json").write_text('[{"number": "1-1"}]')
        code, text, _ = self.run_cli("--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["sets_without_models"], ["1-1"])

    def test_missing_or_invalid_index_is_a_distinct_error(self):
        code, text, _ = self.run_cli("--json")
        self.assertEqual(code, 2)
        self.assertIn("error", json.loads(text))
        for content in ("{", "[]", "{}", '[{"number": "1-1", "models": null}]'):
            with self.subTest(content=content):
                (self.data / "sets.json").write_text(content)
                code, text, _ = self.run_cli("--json")
                self.assertEqual(code, 2)
                self.assertIn("error", json.loads(text))

    def test_invalid_paths_sizes_and_conflicting_duplicates(self):
        models = [[dict(file=p)] for p in ("", "../a.mpd", "/a.mpd", "C:\\a.mpd")]
        models += [[dict(file="mpd/a.mpd", bytes=True)],
                   [dict(file="mpd/a.mpd", bytes=1), dict(file="mpd/a.mpd", bytes=2)]]
        for entries in models:
            with self.subTest(entries=entries):
                self.write_index(entries)
                self.assertEqual(self.run_cli("--json")[0], 2)

    def test_unreadable_file_is_not_reported_missing(self):
        with patch.object(Path, "stat", side_effect=PermissionError("denied")):
            self.assertEqual(check_downloads.inspect_file(self.data / "mpd/a.mpd", 3), ("unreadable", None))

    def test_script_works_from_another_working_directory(self):
        self.write_index([dict(file="mpd/missing.mpd", bytes=3)])
        script = Path(check_downloads.__file__).resolve()
        result = subprocess.run([sys.executable, "-I", str(script), "--data-dir", str(self.data), "--json"],
                                cwd=self.tmp.name, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["counts"]["missing"], 1)


if __name__ == "__main__":
    unittest.main()
