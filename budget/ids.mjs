// A view of a model with every colour drawn exactly as given: no light, no shading, no smoothing of edges.
//   node ids.mjs VIEWER_DIR model.mpd out.png az el width height colors.json ldraw
// ground.py gives every piece a colour of its own, so the colour of a pixel says which piece is in front there.
// Same camera as BrickAgent's view.mjs, which this follows line by line; VIEWER_DIR is BrickAgent's viewer folder,
// whose own copies of three, webgl-node and pngjs are used.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

const [viewerDir, input, output, az, el, width, height, palette, ldraw = ''] = process.argv.slice(2);
const at = file => pathToFileURL(path.resolve(viewerDir, file)).href;
const { LoadingManager, WebGLRenderTarget, SRGBColorSpace, NoToneMapping } = await import(at('node_modules/three/build/three.module.js'));
const { createWebGL2Context } = await import(at('node_modules/webgl-node/index.mjs'));
const { PNG } = createRequire(path.resolve(viewerDir, 'view.mjs'))('pngjs');
const { createViewer } = await import(at('viewer.js'));
const { LDrawLoader } = await import(at('LDrawLoader.js'));

const [w, h] = [width, height].map(Number);
globalThis.ProgressEvent ??= class extends Event {
  constructor(type, init) {
    super(type);
    Object.assign(this, init);
  }
};
const manager = new LoadingManager().setURLModifier(file =>
  `data:text/plain;base64,${fs.readFileSync(file).toString('base64')}`,
);
const loader = new LDrawLoader(manager).setPartsLibraryPath(ldraw ? `${ldraw}/` : '');
const { canvas, gl, destroy } = createWebGL2Context(w, h);
const container = { clientWidth: w, clientHeight: h, appendChild() {} };
const viewer = createViewer(container, { canvas, context: gl, interactive: false });
await viewer.load(fs.readFileSync(input, 'utf8'), JSON.parse(fs.readFileSync(palette, 'utf8')).colors, loader);
viewer.frame(Number(az), Number(el));

// every surface gives off its own colour and nothing else reaches the camera
viewer.scene.environment = null;
for (const child of [...viewer.scene.children]) if (child.isLight) viewer.scene.remove(child);
const done = new Set();
viewer.scene.traverse(object => {
  const m = object.material;
  if (!m || done.has(m)) return;
  done.add(m);
  m.emissive.copy(m.color);
  m.color.setRGB(0, 0, 0);
  m.transparent = false;
  m.opacity = 1;
  m.depthWrite = true;
  m.needsUpdate = true;
});
viewer.renderer.toneMapping = NoToneMapping;

const target = new WebGLRenderTarget(w, h, { samples: 0 });
target.texture.colorSpace = SRGBColorSpace;
viewer.renderer.setRenderTarget(target);
viewer.render();
const stride = w * 4, pixels = Buffer.alloc(stride * h);
viewer.renderer.readRenderTargetPixels(target, 0, 0, w, h, pixels);
const png = new PNG({ width: w, height: h });
for (let y = 0; y < h; y++) {
  pixels.copy(png.data, (h - 1 - y) * stride, y * stride, (y + 1) * stride);
}
fs.writeFileSync(output, PNG.sync.write(png));
destroy();
