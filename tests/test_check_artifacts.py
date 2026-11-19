"""File-presence checks deliberately do not decode media or require Blender/Pillow."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from synth import check_artifacts


class CheckArtifactsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        (self.directory / "steps").mkdir()
        self.write_gt([0, 1])

    def write_gt(self, ids):
        steps = [dict(step=step, colour="red", part="brick 2x2") for step in ids]
        (self.directory / "gt.json").write_text(json.dumps(dict(steps=steps)), encoding="utf-8")

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = check_artifacts.main([str(self.directory), *args])
        return code, out.getvalue(), err.getvalue()

    def test_each_mode_requires_only_its_own_media(self):
        (self.directory / "assembly.mp4").write_bytes(b"video fixture")
        self.assertEqual(self.run_cli("--for", "video")[0], 0)
        self.assertEqual(self.run_cli("--for", "final_frame")[0], 1)
        (self.directory / "steps/step_01.jpg").write_bytes(b"last still fixture")
        self.assertEqual(self.run_cli("--for", "final_frame")[0], 0)
        self.assertEqual(self.run_cli("--for", "step_stills")[0], 1)
        (self.directory / "steps/step_00.jpg").write_bytes(b"first still fixture")
        self.assertEqual(self.run_cli("--for", "step_stills")[0], 0)
        self.assertEqual(self.run_cli()[0], 0)

    def test_file_states_and_unchanged_inputs(self):
        self.write_gt([0, 1, 2, 3])
        (self.directory / "steps/step_00.jpg").write_bytes(b"fixture")
        (self.directory / "steps/step_01.jpg").touch()
        (self.directory / "steps/step_02.jpg").mkdir()
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns)
                  for p in self.directory.rglob("*") if p.is_file()}
        code, output, err = self.run_cli("--json")
        self.assertEqual(code, 1)
        self.assertEqual(err, "")
        report = json.loads(output)
        self.assertEqual([f["status"] for f in report["files"]], ["ok", "empty", "not_file", "missing"])
        self.assertEqual({p: (p.read_bytes(), p.stat().st_mtime_ns)
                          for p in self.directory.rglob("*") if p.is_file()}, before)

    def test_sheet_accepts_sparse_ids_but_evaluation_rejects_them(self):
        self.write_gt([8, 2])
        for step in (8, 2):
            (self.directory / "steps" / f"step_{step:02d}.jpg").write_bytes(b"fixture")
        report = check_artifacts.check_artifacts(self.directory)
        self.assertTrue(report["files_ok"])
        self.assertEqual([f["file"] for f in report["files"]], ["steps/step_08.jpg", "steps/step_02.jpg"])
        for mode in ("video", "final_frame", "step_stills"):
            with self.subTest(mode=mode):
                self.assertEqual(self.run_cli("--for", mode)[0], 2)

    def test_evaluation_rejects_reordered_ids(self):
        self.write_gt([1, 0])
        code, output, _ = self.run_cli("--for", "final_frame", "--json")
        self.assertEqual(code, 2)
        self.assertIn("list order", json.loads(output)["error"])

    def test_missing_or_malformed_gt_has_distinct_exit_status(self):
        gt = self.directory / "gt.json"
        gt.unlink()
        self.assertEqual(self.run_cli("--json")[0], 2)
        for content in ("{", "[]", '{"steps":[]}', '{"steps":[null]}',
                        '{"steps":[{"step":true}]}'):
            with self.subTest(content=content):
                gt.write_text(content)
                code, output, _ = self.run_cli("--json")
                self.assertEqual(code, 2)
                self.assertIn("error", json.loads(output))
        self.write_gt([0, 0])
        self.assertEqual(self.run_cli()[0], 2)

    def test_invalid_sheet_labels_and_visibility(self):
        base = dict(step=0, colour="red", part="brick 2x2")
        cases = [dict(base, colour=""), dict(base, part=None)]
        cases += [dict(base, visible_at_end=value) for value in (True, "0.5", -1, 1.1, float("nan"))]
        for step in cases:
            with self.subTest(step=step):
                (self.directory / "gt.json").write_text(json.dumps(dict(steps=[step])))
                self.assertEqual(self.run_cli()[0], 2)

    def test_permission_error_is_not_missing(self):
        path = self.directory / "assembly.mp4"
        path.write_bytes(b"fixture")
        with patch.object(Path, "open", side_effect=PermissionError("denied")):
            self.assertEqual(check_artifacts.inspect_file(path), ("unreadable", None))

    def test_cli_from_another_directory(self):
        script = Path(check_artifacts.__file__).resolve()
        result = subprocess.run([sys.executable, "-I", str(script), str(self.directory), "--for", "video", "--json"],
                                cwd=self.directory, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["files"][0]["file"], "assembly.mp4")


if __name__ == "__main__":
    unittest.main()
