"""Tile rendered step stills with GT labels; no Blender or model API is needed.

Run: uv run --with pillow python synth/make_sheet.py synth/out_gatehouse
"""
import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def load_font(font_path=None):
    if font_path is not None:
        try:
            return ImageFont.truetype(str(font_path), 18)
        except OSError as exc:
            raise ValueError(f"Cannot load requested font: {font_path}") from exc
    for name in ("/System/Library/Fonts/Supplemental/Arial.ttf", "DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, 18)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size=18)
    except TypeError:  # Older Pillow releases have a fixed-size built-in font.
        return ImageFont.load_default()


def visibility_label(value):
    if value is None:
        return "n/a"
    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("Visibility must be a number between 0 and 1, or null")
    return f"{value:.2f}"


def load_tiles(out):
    with (out / "gt.json").open(encoding="utf-8") as f:
        gt = json.load(f)
    steps = gt.get("steps") if isinstance(gt, dict) else None
    if not isinstance(steps, list) or not steps:
        raise ValueError("gt.json must contain a nonempty 'steps' list")
    tiles, seen = [], set()
    for s in steps:
        if not isinstance(s, dict) or type(s.get("step")) is not int or s["step"] < 0:
            raise ValueError("Every step must have a nonnegative integer 'step' ID")
        step = s["step"]
        if step in seen:
            raise ValueError(f"Duplicate step ID: {step}")
        seen.add(step)
        for key in ("colour", "part"):
            if not isinstance(s.get(key), str) or not s[key]:
                raise ValueError(f"Step {step} needs a nonempty '{key}' string")
        role = f" ({s['role']})" if s.get("role") else ""
        label = (f"{step}: {s['colour']} {s['part']}{role}  "
                 f"vis {visibility_label(s.get('visible_at_place'))}->"
                 f"{visibility_label(s.get('visible_at_end'))}")
        frame = out / "steps" / f"step_{step:02d}.jpg"
        if not frame.is_file():
            raise FileNotFoundError(f"Missing step image: {frame}. Render the step stills first.")
        tiles.append((frame, label))
    return tiles


def make_sheet(out, font_path=None):
    out = Path(out)
    tiles = load_tiles(out)
    font = load_font(font_path)
    tw, th, cols = 480, 270, 4
    destination = out / "steps_sheet.jpg"
    with Image.new("RGB", (tw * cols, th * ((len(tiles) + cols - 1) // cols)), "white") as sheet:
        draw = ImageDraw.Draw(sheet)
        for index, (frame, label) in enumerate(tiles):
            # IDs select filenames; list order determines layout, including subsets with gaps.
            x, y = (index % cols) * tw, (index // cols) * th
            with Image.open(frame) as image:
                sheet.paste(image.convert("RGB").resize((tw, th)), (x, y))
            draw.rectangle([x, y, x + tw, y + 26], fill="white")
            draw.text((x + 6, y + 4), label, fill="black", font=font)
        sheet.save(destination, quality=88)
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create steps_sheet.jpg from gt.json and rendered step images.")
    parser.add_argument("out", type=Path, help="render output directory containing gt.json and steps/")
    parser.add_argument("--font", type=Path, help="optional TrueType/OpenType font file")
    args = parser.parse_args(argv)
    try:
        destination = make_sheet(args.out, args.font)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Saved {destination}")


if __name__ == "__main__":
    main()
