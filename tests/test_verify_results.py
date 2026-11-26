"""Manifest checks use local fixtures and preserve original result files."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from synth import report_results, verify_results


class VerifyResultsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "results"
        self.source.mkdir()
        self.result = self.source / "trial.json"
        self.result.write_text(json.dumps(dict(model="model-a", condition="video", run=0,
                                               answers={"p1": "red"}, scores={"p1": 1})), encoding="utf-8")
        report_results.export_report(report_results.build_report(self.source), self.root / "report")
        self.manifest = self.root / "report/manifest.json"

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = verify_results.main([str(self.source), "--manifest", str(self.manifest), *args])
        return code, out.getvalue(), err.getvalue()

    def rewrite_manifest(self, change):
        manifest = json.loads(self.manifest.read_text())
        change(manifest)
        self.manifest.write_text(json.dumps(manifest))

    def test_exported_manifest_round_trip_preserves_all_inputs(self):
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.root.rglob("*") if p.is_file()}
        code, output, err = self.run_cli("--json")
        self.assertEqual(code, 0, err)
        report = json.loads(output)
        self.assertTrue(report["matches"])
        self.assertEqual(report["counts"]["ok"], 1)
        self.assertEqual(report["files"][0]["actual_sha256"], hashlib.sha256(self.result.read_bytes()).hexdigest())
        self.assertEqual({p: (p.read_bytes(), p.stat().st_mtime_ns)
                          for p in self.root.rglob("*") if p.is_file()}, before)

    def test_same_size_edit_is_detected_by_hash(self):
        self.result.write_bytes(self.result.read_bytes().replace(b"red", b"tan"))
        code, output, _ = self.run_cli("--json")
        self.assertEqual(code, 1)
        item = json.loads(output)["files"][0]
        self.assertEqual(item["status"], "hash_mismatch")
        self.assertEqual(item["actual_bytes"], item["expected_bytes"])

    def test_truncated_and_empty_files_are_size_mismatches(self):
        for raw in (b"{", b""):
            with self.subTest(raw=raw):
                self.result.write_bytes(raw)
                code, output, _ = self.run_cli("--json")
                self.assertEqual(code, 1)
                self.assertEqual(json.loads(output)["files"][0]["status"], "size_mismatch")

    def test_missing_and_non_file_entries_are_distinguished(self):
        self.result.unlink()
        code, output, _ = self.run_cli("--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(output)["files"][0]["status"], "missing")
        self.result.mkdir()
        code, output, _ = self.run_cli("--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(output)["files"][0]["status"], "not_file")

    def test_additional_json_is_reported_but_other_files_are_ignored(self):
        (self.source / "summary.md").write_text("not a result")
        self.assertEqual(self.run_cli()[0], 0)
        (self.source / "extra.json").write_text("{}")
        (self.source / "nested").mkdir()
        (self.source / "nested/hidden.json").write_text("{}")
        code, output, _ = self.run_cli("--json")
        self.assertEqual(code, 1)
        report = json.loads(output)
        self.assertEqual(report["unexpected_files"], ["extra.json"])
        self.assertEqual(report["counts"]["ok"], 1)
        self.assertIn("unexpected: extra.json", self.run_cli()[1])

    def test_bad_manifest_schema_and_fields_fail_before_file_reads(self):
        original = self.manifest.read_text()
        cases = [lambda m: m.update(schema_version=True), lambda m: m.update(schema_version=2),
                 lambda m: m.update(files=[]), lambda m: m.update(files=[None]),
                 lambda m: m["files"].append(m["files"][0])]
        cases += [lambda m, value=value: m["files"][0].update(bytes=value) for value in (True, -1, "10")]
        cases += [lambda m, value=value: m["files"][0].update(sha256=value) for value in (None, "a" * 63, "z" * 64)]
        for change in cases:
            with self.subTest(change=change):
                self.manifest.write_text(original)
                self.rewrite_manifest(change)
                with patch.object(verify_results, "inspect_file") as inspect:
                    code, output, _ = self.run_cli("--json")
                    self.assertEqual(code, 2)
                    self.assertIn("error", json.loads(output))
                    inspect.assert_not_called()

    def test_path_components_cannot_escape_result_directory(self):
        for name in ("../outside.json", "/tmp/outside.json", "sub/file.json", "sub\\file.json",
                     "C:outside.json", "C:\\outside.json", "\\\\server\\file.json", "bad\0.json", "file.txt"):
            with self.subTest(name=name):
                self.rewrite_manifest(lambda m: m["files"][0].update(file=name))
                self.assertEqual(self.run_cli("--json")[0], 2)

    def test_missing_malformed_and_duplicate_key_manifest(self):
        original = self.manifest.read_text()
        for raw in ("{", "[]", original.replace('"schema_version": 1', '"schema_version": 1, "schema_version": 1')):
            with self.subTest(raw=raw):
                self.manifest.write_text(raw)
                self.assertEqual(self.run_cli("--json")[0], 2)
        self.manifest.unlink()
        self.assertEqual(self.run_cli()[0], 2)

    def test_unreadable_file_and_directory_are_distinct_errors(self):
        expected = verify_results.read_manifest(self.manifest)[self.result.name]
        with patch.object(Path, "open", side_effect=PermissionError("denied")):
            self.assertEqual(verify_results.inspect_file(self.result, expected), ("unreadable", None, None))
        with patch.object(Path, "iterdir", side_effect=PermissionError("denied")):
            code, output, _ = self.run_cli("--json")
            self.assertEqual(code, 2)
            self.assertIn("denied", json.loads(output)["error"])

    def test_missing_result_directory_is_an_input_error(self):
        self.result.unlink()
        self.source.rmdir()
        self.assertEqual(self.run_cli("--json")[0], 2)

    def test_uppercase_hex_is_accepted(self):
        self.rewrite_manifest(lambda m: m["files"][0].update(sha256=m["files"][0]["sha256"].upper()))
        self.assertEqual(self.run_cli()[0], 0)

    def test_cli_works_outside_repo_without_site_packages(self):
        script = Path(verify_results.__file__).resolve()
        result = subprocess.run([sys.executable, "-I", "-S", str(script), str(self.source),
                                 "--manifest", str(self.manifest), "--json"],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["matches"])


if __name__ == "__main__":
    unittest.main()
