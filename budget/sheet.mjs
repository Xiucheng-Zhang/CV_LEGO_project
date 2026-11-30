// Tile equally sized PNGs into one picture, two per row:  node sheet.mjs VIEWER_DIR out.png a.png b.png c.png d.png
// VIEWER_DIR is BrickAgent's viewer folder; its copy of pngjs is used, so nothing extra is installed.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';

const [viewer, out, ...tiles] = process.argv.slice(2);
const { PNG } = createRequire(path.resolve(viewer, 'view.mjs'))('pngjs');
const images = tiles.map(file => PNG.sync.read(fs.readFileSync(file)));
const [w, h] = [images[0].width, images[0].height];
const cols = 2, rows = Math.ceil(images.length / cols), gap = 4;
const sheet = new PNG({ width: w * cols + gap, height: h * rows + gap * (rows - 1) });
for (let i = 0; i < sheet.data.length; i += 4) sheet.data.set([128, 128, 128, 255], i);  // grey line between the views
images.forEach((image, k) => {
  PNG.bitblt(image, sheet, 0, 0, w, h, (k % cols) * (w + gap), Math.floor(k / cols) * (h + gap));
});
fs.writeFileSync(out, PNG.sync.write(sheet));
