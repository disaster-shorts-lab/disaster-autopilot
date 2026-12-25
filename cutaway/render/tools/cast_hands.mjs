// Comprueba en Node (sin navegador) que las manos tocan lo que llevan y que la gente de las acciones narradas está bien hecha.
// Uso: node tools/cast_hands.mjs → JSON { both: {quién: {objeto: [hueco izq, hueco der, delante]}}, ride: {vehículo: [hueco izq, hueco der]}, stage: {...}, look: {...} }
import { build } from "esbuild";
import path from "node:path";
import { mkdtempSync } from "node:fs";
import os from "node:os";
import { pathToFileURL, fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const ctx = new Proxy({}, { get: (_, k) => (k === "measureText" ? () => ({ width: 10 }) : k === "getImageData" ? (x, y, w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }) : () => {}), set: () => true });
globalThis.document = { createElement: () => ({ width: 0, height: 0, getContext: () => ctx, style: {} }) };
const out = path.join(mkdtempSync(path.join(os.tmpdir(), "hands-")), "s.mjs");
await build({ stdin: { contents: 'export {__rigTest, uprightProps} from "./Toon3D"; export {buildStage, placeStage, animateStage, STAGES} from "./Stage3D"; export {HANDS} from "./Limbs"; export {castMaterials} from "./Cel"; export {setUpgrades} from "./upgrades"; export * as THREE from "three";', resolveDir: path.join(here, "../src") }, bundle: true, platform: "node", format: "esm", outfile: out, logLevel: "error", loader: { ".json": "json" } });
const { __rigTest: R, uprightProps, buildStage, placeStage, animateStage, STAGES, HANDS, castMaterials, setUpgrades, THREE } = await import(pathToFileURL(out).href);
setUpgrades(["clay_depth", "tight_frame", "hero_body", "body_v2", "cast_v2", "cel_look"]);
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), res = { both: {}, stage: {}, look: {} };
const hand = (A) => A.el.children.find((c) => HANDS.has(c)), palm = (A) => hand(A).localToWorld(V(0, -0.07, 0));
/** Hueco entre un punto y la caja ajustada del objeto (en sus propios ejes). */
const gap = (o, p) => { o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(), b = new THREE.Box3(), one = new THREE.Box3(); o.traverse((m) => { if (!m.isMesh || !m.visible || m.userData.blob) return; for (let a = m; a && a !== o; a = a.parent) if (["steam", "crumb", "splash", "jet"].some((q) => a.userData[q] !== undefined)) return; m.geometry.computeBoundingBox(); b.union(one.copy(m.geometry.boundingBox).applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld))); }); const s = o.getWorldScale(V()).x; return b.distanceToPoint(o.worldToLocal(p.clone())) * s; };
/** Los dos antebrazos de un cuerpo, el de la izquierda primero. */
const armsOf = (root) => { const L = []; root.traverse((o) => { if (HANDS.has(o)) L.push({ el: o.parent }); }); root.updateMatrixWorld(true); return L.sort((a, b) => a.el.getWorldPosition(V()).x - b.el.getWorldPosition(V()).x); };
const find = (root, name) => { let q = null; root.traverse((o) => { if (o.userData.propName === name) q = o; }); return q; };
// 1. lo grande, con las dos manos
for (const [who, mk] of [["earl", (k) => R.buildEarl3D(k)], ["rocco", (k) => R.buildRocco3D(k)], ["mom", (k) => R.buildFamily3D(k, "mom")], ["dad", (k) => R.buildFamily3D(k, "dad")]]) {
  const k = new R.Kit(), e = mk(k), row = {}, [LA, RA] = armsOf(e.root);
  for (const prop of ["gift", "turkey", "pie", "cookies", "trophy", "steering_wheel"]) { e.pose({ pose: "stand", prop, bt: 1.2, fx: 0.5, mood: "happy", from: "stand" }, 1.2, 0, 0, 0); e.root.updateMatrixWorld(true); uprightProps(e.root, 1.2); e.root.updateMatrixWorld(true);
    const o = find(e.root, prop); if (!o) continue; const c = new THREE.Box3().setFromObject(o).getCenter(V()); row[prop] = [gap(o, palm(LA)), gap(o, palm(RA)), c.z, Math.abs(c.x)].map((v) => +v.toFixed(3)); }
  res.both[who] = row;
}
// 2. las acciones narradas: gente del reparto, distinta, con todo en su sitio
const skins = new Set(), hairs = new Set(); let people = 0, bad = [];
for (const kind of Object.keys(STAGES)) {
  const st = buildStage(kind, { newKit: () => new R.Kit(), piece: () => {}, T: (c) => new THREE.MeshToonMaterial({ color: c }), actor: (k, ...a) => R.stageActor(k, ...a) }, { outdoor: true, partnerExt: false });
  placeStage(st, 0, 0, 1, 1); const cast = st.roles.filter((r) => r.act); people += cast.length; if (cast.length !== Object.keys(STAGES[kind].roles).length) bad.push(`${kind}: figuras sencillas`);
  cast.forEach((r) => { skins.add(r.look.skin); hairs.add(`${r.look.hair}${r.look.hairC}`); }); const twins = cast.map((r) => JSON.stringify([r.look.skin, r.look.hair, r.look.hairC, r.look.top])); if (new Set(twins).size < Math.min(cast.length, 4)) bad.push(`${kind}: gemelos`);
  for (const step of STAGES[kind].steps) { placeStage(st, 0, 0, 1, 1); animateStage(st, step, 3.1, 0.9, { X: 0, Z: 0 }); st.root.updateMatrixWorld(true);
    for (const r of cast) { const head = V(); r.g.traverse((o) => { if (o.userData.head) o.getWorldPosition(head); if (!Number.isFinite(o.matrixWorld.elements[12]) || !Number.isFinite(o.matrixWorld.elements[0])) bad.push(`${kind}:${step.n} ${r.id}: NaN`); }); if (!(head.y > (r.def.sit ? 0.5 : 0.7) + (r.def.y ?? 0) && head.y < 2.4 + (r.def.y ?? 0))) bad.push(`${kind}:${step.n} ${r.id}: cabeza a ${head.y.toFixed(2)}`);
      if (Math.abs(r.g.userData.yaw ?? 0) > 1.21) bad.push(`${kind}:${step.n} ${r.id}: de espaldas`);
      const a = step.roles?.[r.id] ?? "hold"; if (r.def.hold && r.item?.visible && r.hands && r.def.hold !== "whistle" && !["mic", "drink", "eat"].includes(a)) { const g = Math.min(...r.hands.map((A) => gap(r.item, palm(A)))); if (g > 0.06) bad.push(`${kind}:${step.n} ${r.id}: ${r.def.hold} a ${(g * 100).toFixed(0)} cm de la mano`); } } }
}
res.stage = { people, skins: skins.size, hairs: hairs.size, bad };
// 3. la copia de personaje de un material sigue a su original (camiseta del equipo, capa del héroe) y sus copias llevan el acabado
{ const src = new THREE.MeshToonMaterial({ color: 0x22aa33 }), m = new THREE.Mesh(new THREE.BoxGeometry(), src), g = new THREE.Group(); g.add(m); castMaterials(g, new Set()); const c = m.material; src.color.set(0xff0000); src.emissiveIntensity = 0.4; const again = c.clone(); res.look = { copy: c !== src, color: c.color.getHex() === 0xff0000, glow: c.emissiveIntensity === 0.4, keeps: "CEL_CAST" in (again.defines ?? {}) && again.onBeforeCompile === c.onBeforeCompile }; }
console.log(JSON.stringify(res, null, 1));
