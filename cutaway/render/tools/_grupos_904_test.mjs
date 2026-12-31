
import { build } from "esbuild"; import path from "node:path"; import { mkdtempSync } from "node:fs"; import os from "node:os"; import { pathToFileURL } from "node:url";
const ctx = new Proxy({}, { get: (_, k) => (k === "measureText" ? () => ({ width: 10 }) : k === "getImageData" ? (x, y, w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }) : /Gradient$/.test(String(k)) ? () => ({ addColorStop() {} }) : () => {}), set: () => true });
globalThis.document = { createElement: () => ({ width: 0, height: 0, getContext: () => ctx, style: {} }) };
const out = path.join(mkdtempSync(path.join(os.tmpdir(), "grupos-")), "s.mjs");
await build({ stdin: { contents: 'export {__rigTest as R} from "./Toon3D"; export {setUpgrades} from "./upgrades"; export {cloneRig} from "./CelFx"; export * as F from "./Framing"; export * as WL from "./WallLife"; export * as NM from "./Named"; export * as CT from "./Cartoon"; export * as SH from "./Shops"; export {PROPS as PIECES} from "./KitSets";  export * as THREE from "three";', resolveDir: "src" }, bundle: true, platform: "node", format: "esm", outfile: out, logLevel: "error",
  loader: { ".wasm": "binary", ".woff2": "dataurl", ".ttf": "dataurl", ".png": "dataurl", ".jpg": "dataurl" }, banner: { js: 'import {createRequire as __cr} from "node:module"; const require=__cr(import.meta.url);' } });
const MOD = await import(pathToFileURL(out).href), { R, F, WL, NM, CT, SH, PIECES, setUpgrades, cloneRig, THREE } = MOD; setUpgrades(["clay_depth", "tight_frame", "cast_v2", "body_v2", "hero_body", "hd_3d", "cel_look"]);
const res = {}; CT.setHatKit(() => { const q = new R.Kit(); q.s = new THREE.Scene(); return q; });
const who = { earl: (k) => R.buildEarl3D(k), rocco: (k) => R.buildRocco3D(k), mom: (k) => R.buildFamily3D(k, "mom"), brother: (k) => R.buildFamily3D(k, "brother") };
const mats = (e) => { const l = []; e.root.traverse((o) => { if (o.isMesh && !Array.isArray(o.material) && o.material.color) l.push([o, o.material]); }); return l; };
for (const [n, mk] of Object.entries(who)) { const k = new R.Kit(); k.s = new THREE.Scene(); const e = mk(k); k.s.add(e.root); e.pose({ pose: "stand", mood: "neutral", bt: 2, fx: 0.5, from: "stand" }, 1, 0, 0, 0); e.root.visible = true; e.root.updateMatrixWorld(true); const was = mats(e); res[n] = {};
  for (const [h, c] of [["chef", 0xfbfcff], ["captain", 0x24386b], ["army", 0x6f7d46]]) { CT.hatPass(e.root, h, 9); res[n][h] = was.filter(([m, b]) => m.material !== b && m.material.color.getHex() === c).length; }
  CT.hatPass(e.root, undefined, 9); res[n].back = was.every(([m, b]) => m.material === b); }
console.log(JSON.stringify(res));