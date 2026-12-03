"""Small drawing helpers shared by the scripts that make pictures."""

import numpy as np
from PIL import Image, ImageFont

BACKGROUND = np.array([205.0, 208, 214])
FONTS = ("/System/Library/Fonts/PingFang.ttc", "/System/Library/Fonts/STHeiti Medium.ttc",
         "/System/Library/Fonts/Hiragino Sans GB.ttc", "/Library/Fonts/Arial Unicode.ttf")


def font(size: int = 14):
    """A font that has Chinese characters, if this machine has one."""
    for path in FONTS:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def tile(covered, colour, width: int) -> Image.Image:
    """A view (covered[h, w] in 0..1, colour[h, w, 3] in 0..255) on the background, scaled to `width` pixels."""
    image = covered[..., None] * colour + (1 - covered[..., None]) * BACKGROUND
    picture = Image.fromarray(np.clip(image, 0, 255).astype(np.uint8))
    return picture.resize((width, max(1, round(picture.height * width / picture.width))), Image.NEAREST)
