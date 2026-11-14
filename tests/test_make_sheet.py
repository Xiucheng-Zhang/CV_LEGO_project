"""Presentation-tool regressions; synthetic fixtures only, no Blender or model API."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch

try:
    from PIL import Image, ImageFont
except ImportError:
    Image = None


SCRIPT = Path(__file__).resolve().parents[1] / "synth" / "make_sheet.py"


@unittest.skipIf(Image is None, "Pillow required: uv run --with pillow python -m unittest discover -s tests -v")
class MakeSheetTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "steps").mkdir()
        self.steps = [dict(step=0, colour="red", part="brick 2x2", role="wall",
                           visible_at_place=1.0, visible_at_end=0.5)]
        self.write_gt()
        self.write_frame(0, "red")

    def write_gt(self):
        (self.root / "gt.json").write_text(json.dumps({"steps": self.steps}), encoding="utf-8")

    def write_frame(self, step, colour):
        with Image.new("RGB", (80, 60), colour) as image:
            image.save(self.root / "steps" / f"step_{step:02d}.jpg")

    def run_cli(self, *args):
        stderr = io.StringIO()
        code = 0
        with patch.object(sys, "argv", [str(SCRIPT), *map(str, args)]):
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
                try:
                    runpy.run_path(str(SCRIPT), run_name="__main__")
                except SystemExit as exc:
                    code = exc.code
        return code, stderr.getvalue()

    def test_default_output_keeps_existing_layout(self):
        code, error = self.run_cli(self.root)
        self.assertEqual(code, 0, error)
        with Image.open(self.root / "steps_sheet.jpg") as image:
            self.assertEqual(image.size, (1920, 270))
            self.assertGreater(image.getpixel((240, 150))[0], 240)
            self.assertEqual(image.getpixel((1700, 150)), (255, 255, 255))

    def test_no_system_fonts_uses_pillow_fallback(self):
        truetype = ImageFont.truetype

        def no_font_files(font, *args, **kwargs):
            if isinstance(font, (str, Path)):
                raise OSError("no installed fonts")
            return truetype(font, *args, **kwargs)  # Pillow's embedded fallback font

        with patch.object(ImageFont, "truetype", side_effect=no_font_files):
            code, error = self.run_cli(self.root)
        self.assertEqual(code, 0, error)
        self.assertTrue((self.root / "steps_sheet.jpg").is_file())

    def test_missing_arguments_show_usage(self):
        code, error = self.run_cli()
        self.assertEqual(code, 2)
        self.assertIn("usage:", error)

    def test_missing_frame_reports_render_hint_and_preserves_output(self):
        (self.root / "steps" / "step_00.jpg").unlink()
        output = self.root / "steps_sheet.jpg"
        output.write_bytes(b"previous sheet")
        code, error = self.run_cli(self.root)
        self.assertEqual(code, 2)
        self.assertIn("step_00.jpg", error)
        self.assertIn("render", error.lower())
        self.assertEqual(output.read_bytes(), b"previous sheet")

    def test_invalid_or_empty_gt_reports_error(self):
        for content in ("{", '{"steps": []}'):
            with self.subTest(content=content):
                (self.root / "gt.json").write_text(content)
                code, error = self.run_cli(self.root)
                self.assertEqual(code, 2)
                self.assertIn("error:", error)
                self.assertFalse((self.root / "steps_sheet.jpg").exists())

    def test_sparse_step_ids_and_unknown_visibility(self):
        self.steps = [dict(self.steps[0], step=4, visible_at_place=None),
                      dict(self.steps[0], step=9, visible_at_end=None)]
        self.write_gt()
        self.write_frame(4, "red")
        self.write_frame(9, "blue")
        code, error = self.run_cli(self.root)
        self.assertEqual(code, 0, error)
        with Image.open(self.root / "steps_sheet.jpg") as image:
            self.assertGreater(image.getpixel((240, 150))[0], 240)
            self.assertGreater(image.getpixel((720, 150))[2], 240)

    def test_duplicate_step_ids_are_rejected(self):
        self.steps.append(dict(self.steps[0]))
        self.write_gt()
        code, error = self.run_cli(self.root)
        self.assertEqual(code, 2)
        self.assertIn("duplicate", error.lower())


if __name__ == "__main__":
    unittest.main()
