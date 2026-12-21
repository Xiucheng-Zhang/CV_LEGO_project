"""Page spreads of main.pdf for looking the layout over (two pages per picture)."""
import glob, subprocess, sys
from PIL import Image
out = sys.argv[1]
subprocess.run(["pdftoppm", "-r", "100", "-png", "main.pdf", out + "/pg"], check=True)
ps = sorted(glob.glob(out + "/pg-*.png"))
for i in range(0, len(ps), 2):
    ims = [Image.open(p).convert("RGB") for p in ps[i:i + 2]]
    sheet = Image.new("RGB", (sum(im.width for im in ims), max(im.height for im in ims)), "white")
    x = 0
    for im in ims:
        sheet.paste(im, (x, 0)); x += im.width
    sheet.save(f"{out}/spread_{i // 2 + 1}.jpg", quality=85)
