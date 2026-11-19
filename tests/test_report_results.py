"""Audit existing scores and exports without importing the API evaluator."""
import contextlib
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from synth import report_results


class ReportResultsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "results"
        self.source.mkdir()

    def record(self, **changes):
        record = dict(model="model-a", condition="video", run=0, seconds=1.5,
                      answers={"p1": ["red", "blue"], "p2": "none"}, scores={"p1": 1, "p2": 0.5})
        record.update(changes)
        return record

    def save(self, name="result.json", **changes):
        path = self.source / name
        path.write_text(json.dumps(self.record(**changes)), encoding="utf-8")
        return path

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = report_results.main([str(self.source), *args])
        return code, out.getvalue(), err.getvalue()

    def test_multiple_runs_and_fractional_scores(self):
        self.save("first.json")
        self.save("second.json", run=2, scores={"p2": 0, "p1": 0.5})
        self.save("third.json", condition="final_frame", scores={"p1": 0, "p2": 0})
        report = report_results.build_report(self.source)
        video = next(g for g in report["groups"] if g["condition"] == "video")
        self.assertEqual(video["runs"], [0, 2])
        self.assertEqual((video["score_sum"], video["denominator"], video["mean_score"]), (2, 4, 0.5))
        self.assertEqual(len(report["groups"]), 2)

    def test_exports_preserve_answers_hashes_and_source_files(self):
        path = self.save(model='model,"quoted"', answers={"p1": ["红色", "blue"], "p2": "a,\nb"})
        before = (path.read_bytes(), path.stat().st_mtime_ns)
        destination = self.root / "report"
        code, _, err = self.run_cli("--out", str(destination))
        self.assertEqual(code, 0, err)
        with (destination / "runs.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(rows[0]["model"], 'model,"quoted"')
        self.assertEqual(float(rows[0]["mean_score"]), 0.75)
        with (destination / "questions.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual({r["question"]: json.loads(r["answer_json"]) for r in rows},
                         {"p1": ["红色", "blue"], "p2": "a,\nb"})
        manifest = json.loads((destination / "manifest.json").read_text())
        self.assertEqual(manifest["files"], [dict(file=path.name, bytes=len(before[0]),
                                                sha256=hashlib.sha256(before[0]).hexdigest())])
        self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns), before)
        self.assertEqual(set(p.name for p in self.source.iterdir()), {"result.json"})

    def test_existing_destination_cannot_be_overwritten(self):
        self.save()
        destination = self.root / "report"
        destination.mkdir()
        existing = destination / "summary.md"
        existing.write_text("keep me")
        self.assertEqual(self.run_cli("--out", str(destination))[0], 2)
        self.assertEqual(existing.read_text(), "keep me")
        self.assertEqual([p.name for p in destination.iterdir()], ["summary.md"])
        self.assertEqual(self.run_cli("--out", str(self.source))[0], 2)

    def test_invalid_input_does_not_create_export(self):
        self.save()
        (self.source / "broken.json").write_text("{")
        destination = self.root / "report"
        code, _, err = self.run_cli("--out", str(destination))
        self.assertEqual(code, 2)
        self.assertIn("broken.json", err)
        self.assertFalse(destination.exists())

    def test_duplicate_identity_is_rejected_even_with_different_filenames(self):
        self.save("a.json")
        self.save("b.json")
        with self.assertRaisesRegex(ValueError, "Duplicate.*model, condition, run"):
            report_results.build_report(self.source)

    def test_mixed_question_sets_are_not_averaged(self):
        self.save("a.json")
        self.save("b.json", run=1, answers={"q1": "yes"}, scores={"q1": 1})
        with self.assertRaisesRegex(ValueError, "Mixed question ID sets"):
            report_results.build_report(self.source)

    def test_invalid_record_fields_and_scores(self):
        cases = [dict(model=""), dict(condition=None), dict(run=True), dict(run=-1),
                 dict(scores={}), dict(answers={"p1": "red"}), dict(seconds=-1), dict(seconds=True)]
        cases += [dict(scores={"p1": value, "p2": 1})
                  for value in (True, "1", -0.1, 1.1, float("nan"), float("inf"), 10 ** 400)]
        for changes in cases:
            with self.subTest(changes=changes):
                self.save(**changes)
                self.assertEqual(self.run_cli()[0], 2)

    def test_duplicate_json_keys_and_nonfinite_answers_are_rejected(self):
        path = self.save()
        raw = path.read_text()
        for content in (raw.replace('"run": 0', '"run": 0, "run": 1'),
                        raw.replace('"p2": 0.5', '"p2": 0.5, "p2": 1'),
                        raw.replace('"none"', 'NaN')):
            with self.subTest(content=content):
                path.write_text(content)
                self.assertEqual(self.run_cli()[0], 2)

    def test_optional_seconds_and_non_json_summary(self):
        path = self.save()
        record = json.loads(path.read_text())
        del record["seconds"]
        path.write_text(json.dumps(record))
        (self.source / "summary.md").write_text("old summary")
        code, output, err = self.run_cli()
        self.assertEqual(code, 0, err)
        self.assertIn("1 records; 2 questions", output)
        self.assertIn("1.5 / 2", output)
        self.assertFalse((self.source / "runs.csv").exists())

    def test_markdown_cells_do_not_break_table(self):
        self.save(model="a|b\n<script>", condition="x\\|y")
        code, output, err = self.run_cli()
        self.assertEqual(code, 0, err)
        self.assertIn("a&#124;b &lt;script&gt;", output)
        self.assertIn("x&#92;&#124;y", output)

    def test_missing_or_empty_result_directory(self):
        self.assertEqual(self.run_cli()[0], 2)
        self.source.rmdir()
        self.assertEqual(self.run_cli()[0], 2)

    def test_cli_from_another_directory_without_site_packages(self):
        self.save()
        script = Path(report_results.__file__).resolve()
        result = subprocess.run([sys.executable, "-I", "-S", str(script), str(self.source)],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0.7500", result.stdout)


if __name__ == "__main__":
    unittest.main()
