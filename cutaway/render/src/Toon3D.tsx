// Escenarios 3D de dibujos animados para el humor (Luis, 11-12-2026: «el personaje en 2D y los paisajes y objetos en 3D de dibujos»).
// Three.js con sombreado «toon» (3 tonos planos), contorno negro por casco invertido y sombras arrojadas. El cielo es el SVG de
// ComedySets (detrás) y Earl es SVG 2D (delante): este lienzo es transparente y va entre los dos.
// Todo depende de `t` (determinista). Earl pisa en pantalla y ≈ 1500 px: la cámara está ajustada para que ahí caiga el césped (z ≈ 2).
import React, { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";

const W = 1080, H = 1920, Q = 0.5;
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// ------------------------------------------------------------------ material toon + contorno
let GRAD: THREE.DataTexture | null = null;
const grad = () => {
  if (!GRAD) { GRAD = new THREE.DataTexture(new Uint8Array([110, 110, 110, 255, 190, 190, 190, 255, 255, 255, 255, 255]), 3, 1, THREE.RGBAFormat); GRAD.minFilter = GRAD.magFilter = THREE.NearestFilter; GRAD.needsUpdate = true; }
  return GRAD;
};
const mats = new Map<string, THREE.Material>();
const T = (c: number, emissive = 0) => { const k = `${c}-${emissive}`; if (!mats.has(k)) mats.set(k, new THREE.MeshToonMaterial({ color: c, gradientMap: grad(), emissive: emissive ? c : 0x000000, emissiveIntensity: emissive })); return mats.get(k)!; };
const OUTS = new Map<number, THREE.Material>();
const OUT = (w: number) => {
  if (!OUTS.has(w)) {
    const m = new THREE.MeshBasicMaterial({ color: 0x1d1d22, side: THREE.BackSide });
    m.onBeforeCompile = (sh) => { sh.vertexShader = sh.vertexShader.replace("#include <begin_vertex>", `vec3 transformed = position + normal * ${w.toFixed(4)};`); };
    OUTS.set(w, m);
  }
  return OUTS.get(w)!;
};

class Kit {
  s = new THREE.Scene();
  ups: ((t: number) => void)[] = [];
  mesh(g: THREE.BufferGeometry, c: number, x: number, y: number, z: number, line = 0.035, parent: THREE.Object3D = this.s, em = 0) {
    const m = new THREE.Mesh(g, T(c, em)); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true;
    if (line > 0) m.add(new THREE.Mesh(g, OUT(line)));
    parent.add(m); return m;
  }
  box(w: number, h: number, d: number, c: number, x: number, y: number, z: number, r = 0.08, p?: THREE.Object3D) { return this.mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), c, x, y, z, 0.035, p); }
  ball(r: number, c: number, x: number, y: number, z: number, p?: THREE.Object3D) { return this.mesh(new THREE.SphereGeometry(r, 24, 16), c, x, y, z, 0.035, p); }
  cyl(r1: number, r2: number, h: number, c: number, x: number, y: number, z: number, p?: THREE.Object3D, seg = 20) { return this.mesh(new THREE.CylinderGeometry(r1, r2, h, seg), c, x, y, z, 0.03, p); }
  group(x = 0, y = 0, z = 0, p: THREE.Object3D = this.s) { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; }
  ground(c: number, y = 0, w = 80, d = 60, z = -10) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), T(c)); m.rotation.x = -Math.PI / 2; m.position.set(0, y, z); m.receiveShadow = true; m.userData.plane = true; this.s.add(m); return m; }
  light(sun = 0xfff1d6, amb = 0xbcd6ff, gnd = 0x6a7a4a, x = 6, y = 10, z = 6, k = 2.2) {
    this.s.add(new THREE.HemisphereLight(amb, gnd, 1.3));
    const d = new THREE.DirectionalLight(sun, k); d.position.set(x, y, z); d.castShadow = true; d.shadow.mapSize.set(1024, 1024);
    const c = d.shadow.camera; c.left = -14; c.right = 14; c.top = 14; c.bottom = -14; c.near = 1; c.far = 50; d.shadow.bias = -0.0008; d.shadow.radius = 2;
    this.s.add(d);
  }
  // ---- piezas de dibujos
  tree(x: number, z: number, s = 1, c = 0x4caf50, i = 0) {
    const g = this.group(x, 0, z); g.scale.setScalar(s);
    this.cyl(0.14, 0.2, 1.2, 0x8a5a32, 0, 0.6, 0, g);
    const top = this.group(0, 1.2, 0, g);
    this.ball(0.75, c, 0, 0.55, 0, top); this.ball(0.55, c, -0.5, 0.25, 0.1, top); this.ball(0.55, c, 0.5, 0.3, -0.05, top); this.ball(0.45, c, 0.05, 1.05, 0, top);
    this.ups.push((t) => { top.rotation.z = 0.04 * Math.sin(t * 1.4 + i); top.rotation.x = 0.02 * Math.sin(t * 1.1 + i); });
    return g;
  }
  pine(x: number, z: number, s = 1, c = 0x2e8b4a, i = 0) {
    const g = this.group(x, 0, z); g.scale.setScalar(s);
    this.cyl(0.12, 0.16, 0.8, 0x7a4a2a, 0, 0.4, 0, g);
    const top = this.group(0, 0.6, 0, g);
    [0, 1, 2].forEach((k) => this.mesh(new THREE.ConeGeometry(0.9 - k * 0.22, 1.1, 10), c, 0, 0.5 + k * 0.62, 0, 0.035, top));
    this.ups.push((t) => { top.rotation.z = 0.03 * Math.sin(t * 1.3 + i); });
  }
  house(x: number, z: number, wall: number, roof: number, ry = 0, s = 1, chimney = false) {
    const g = this.group(x, 0, z); g.rotation.y = ry; g.scale.setScalar(s);
    this.box(2.6, 1.8, 2.2, wall, 0, 0.9, 0, 0.1, g);
    const shape = new THREE.Shape(); shape.moveTo(-1.55, 0); shape.lineTo(0, 1.25); shape.lineTo(1.55, 0); shape.lineTo(-1.55, 0);
    const rg = new THREE.ExtrudeGeometry(shape, { depth: 2.6, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 2 }); rg.translate(0, 0, -1.3);
    this.mesh(rg, roof, 0, 1.8, 0, 0.03, g);
    this.box(0.5, 0.9, 0.08, 0x8a4a2a, 0.0, 0.45, 1.12, 0.04, g);
    [-0.8, 0.8].forEach((wx) => { this.box(0.55, 0.5, 0.06, 0x9fd8ff, wx, 1.1, 1.12, 0.04, g); this.box(0.7, 0.08, 0.14, 0xffffff, wx, 0.82, 1.14, 0.03, g); });
    this.box(1.6, 0.12, 0.7, 0xd8d0c0, 0, 0.06, 1.45, 0.04, g);
    if (chimney) this.box(0.36, 0.9, 0.36, 0xa04a3a, 0.8, 2.6, -0.3, 0.05, g);
    return g;
  }
  car(c: number, x: number, z: number, ry = 0, truck = false) {
    const g = this.group(x, 0, z); g.rotation.y = ry;
    const body = this.group(0, 0, 0, g);
    if (truck) { this.box(1.0, 0.7, 0.9, c, 0.55, 0.62, 0, 0.12, body); this.box(1.1, 0.4, 0.9, c, -0.5, 0.45, 0, 0.1, body); this.box(0.5, 0.32, 0.92, 0x9fd8ff, 0.6, 0.82, 0, 0.06, body); }
    else { this.box(1.9, 0.45, 0.9, c, 0, 0.45, 0, 0.16, body); this.box(1.0, 0.42, 0.82, c, -0.1, 0.85, 0, 0.16, body); this.box(1.02, 0.3, 0.84, 0x9fd8ff, -0.1, 0.88, 0, 0.08, body); }
    const wheels: THREE.Object3D[] = [];
    [[-0.6, 0.47], [0.6, 0.47], [-0.6, -0.47], [0.6, -0.47]].forEach(([wx, wz]) => { const w = this.cyl(0.22, 0.22, 0.16, 0x2a2a2e, wx, 0.22, wz, g, 14); w.rotation.x = Math.PI / 2; wheels.push(w); });
    return { g, body, wheels };
  }
  fence(x0: number, x1: number, z: number) { for (let x = x0; x <= x1; x += 0.45) this.box(0.14, 0.7, 0.06, 0xffffff, x, 0.35, z, 0.03); this.box(x1 - x0 + 0.3, 0.08, 0.05, 0xffffff, (x0 + x1) / 2, 0.5, z + 0.04, 0.02); }
  flag(x: number, z: number, h = 3) {
    this.cyl(0.04, 0.05, h, 0xb8bcc4, x, h / 2, z); this.ball(0.08, 0xf2c84a, x, h + 0.05, z);
    const geo = new THREE.PlaneGeometry(1.2, 0.7, 16, 6); const base = geo.attributes.position.array.slice() as Float32Array;
    const cvs = document.createElement("canvas"); cvs.width = 128; cvs.height = 72; const c = cvs.getContext("2d")!;
    for (let i = 0; i < 7; i++) { c.fillStyle = i % 2 ? "#fff" : "#d6262e"; c.fillRect(0, i * 72 / 7, 128, 72 / 7 + 1); }
    c.fillStyle = "#2a3f8a"; c.fillRect(0, 0, 54, 40); c.fillStyle = "#fff"; for (let i = 0; i < 12; i++) c.fillRect(6 + (i % 4) * 12, 6 + Math.floor(i / 4) * 12, 4, 4);
    const tex = new THREE.CanvasTexture(cvs); tex.colorSpace = THREE.SRGBColorSpace;
    const m = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ map: tex, gradientMap: grad(), side: THREE.DoubleSide })); m.position.set(x + 0.6, h - 0.4, z); m.castShadow = true; this.s.add(m);
    this.ups.push((t) => { const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const bx = base[i * 3]; const k = (bx + 0.6) / 1.2; p.setZ(i, 0.16 * k * Math.sin(t * 5 - bx * 4)); p.setY(i, base[i * 3 + 1] - 0.05 * k * k); } p.needsUpdate = true; geo.computeVertexNormals(); });
  }
  fire(x: number, z: number, s = 1, i = 0) {
    const g = this.group(x, 0, z); g.scale.setScalar(s);
    const drop = (r: number, h: number) => new THREE.LatheGeometry([...Array(13)].map((_, j) => { const u = j / 12; return new THREE.Vector2(r * Math.pow(Math.sin(Math.PI * Math.min(1, u * 1.25)), 0.9) * (1 - u * 0.75) + 0.001, h * u); }), 14);
    const a = this.mesh(drop(0.5, 1.5), 0xff5a14, 0, 0, 0, 0.035, g, 0.75);
    const b = this.mesh(drop(0.3, 0.95), 0xffd23a, 0, 0, 0.18, 0.0, g, 0.9);
    const c2 = this.mesh(drop(0.28, 0.9), 0xff8a1a, 0.42, 0, -0.1, 0.03, g, 0.8);
    this.ups.push((t) => { const k = 1 + 0.22 * Math.sin(t * 13 + i * 2) + 0.1 * Math.sin(t * 29 + i); a.scale.set(1 + 0.08 * Math.sin(t * 17 + i), k, 1); b.scale.set(1, 2 - k, 1); c2.scale.set(1, 0.8 + 0.3 * Math.sin(t * 11 + i * 3), 1); a.rotation.z = 0.12 * Math.sin(t * 7 + i); c2.rotation.z = -0.2 + 0.1 * Math.sin(t * 9 + i); });
  }
  smoke(x: number, y: number, z: number, c = 0x8a8a8a, i = 0) {
    const puffs = [0, 1, 2, 3, 4].map(() => { const m = new THREE.Mesh(new THREE.SphereGeometry(0.5, 14, 10), new THREE.MeshToonMaterial({ color: c, gradientMap: grad(), transparent: true })); m.userData.air = true; this.s.add(m); return m; });
    this.ups.push((t) => puffs.forEach((m, k) => { const p = (t * 0.25 + k / 5 + i * 0.13) % 1; m.position.set(x + 1.2 * p, y + 3.2 * p, z); m.scale.setScalar(0.4 + 1.3 * p); (m.material as THREE.MeshToonMaterial).opacity = 0.85 * (1 - p); }));
  }
}

type Built = { s: THREE.Scene; cam: THREE.PerspectiveCamera; ups: ((t: number) => void)[]; base: THREE.Vector3; look: THREE.Vector3; name: string };

// ------------------------------------------------------------------ cámara y normas comunes de tamaño (cutaway/engine/world_rules.py)
// Una sola definición de cámara por escenario: la usan el render 3D y la colocación del personaje 2D, así Earl está DENTRO del mundo:
// pisa el suelo a la profundidad `stand` y mide lo que mide una persona (1,8 m) junto a casas y coches de tamaño real.
type CamDef = { pos: [number, number, number]; look: [number, number, number]; fov: number; stand: number };
const CAMS: Record<string, CamDef> = {
  toon_suburb: { pos: [0, 3.0, 11], look: [0, 2.1, 0], fov: 42, stand: 1.1 },
  toon_river: { pos: [0, 4.2, 11.5], look: [0, 1.6, -3], fov: 42, stand: 0.2 },
};
export const PERSON_M = 1.8, MAX_PERSON_FRAC = 0.25;   // = world_rules.py: persona de 1,8 m y nunca más de 1/4 del alto de pantalla
const camDef = (name: string) => CAMS[name] ?? CAMS.toon_suburb;
function poseCamera(c: THREE.PerspectiveCamera, d: CamDef, t: number) {
  c.fov = d.fov; c.aspect = W / H; c.near = 0.1; c.far = 200;
  c.position.set(d.pos[0] + 2.2 * Math.sin(t * 0.35), d.pos[1] + 0.15 * Math.sin(t * 0.5), d.pos[2] - 1.2 * Math.min(1, t / 5));
  c.lookAt(new THREE.Vector3(...d.look)); c.updateProjectionMatrix(); c.updateMatrixWorld();
}
const PCAM = new THREE.PerspectiveCamera();
const toScreen = (v: THREE.Vector3) => { const p = v.clone().project(PCAM); return { x: (p.x + 1) / 2 * W, y: (1 - p.y) / 2 * H }; };
/** Dónde y de qué tamaño se dibuja una persona 2D en el escenario 3D: `fx` = posición horizontal pedida (0–1 del ancho, en el plano de partida).
 *  Devuelve pies en pantalla (x, y) y alto en píxeles de 1,8 m, limitado a 1/4 de la pantalla. */
export function personOnSet(name: string, t: number, fx: number): { x: number; y: number; h: number } {
  const d = camDef(name), Z = d.stand;
  poseCamera(PCAM, d, 0);
  const a = toScreen(new THREE.Vector3(0, 0, Z)).x, b = toScreen(new THREE.Vector3(1, 0, Z)).x;
  const X = (fx * W - a) / (b - a);   // x del mundo que en el plano de partida cae en fx
  poseCamera(PCAM, d, t);
  const feet = toScreen(new THREE.Vector3(X, 0, Z)), head = toScreen(new THREE.Vector3(X, PERSON_M, Z));
  return { x: feet.x, y: feet.y, h: Math.min(feet.y - head.y, MAX_PERSON_FRAC * H) };
}

function camera(k: Kit, name: string): Built {
  const cam = new THREE.PerspectiveCamera(42, W / H, 0.1, 200);
  const d = camDef(name);
  // Norma común: todo lo que se apoya toca el suelo. Cada pieza suelta del escenario debe tener su punto más bajo en y ≈ 0
  // (las que van sobre otra cosa o vuelan se marcan con userData.air). Si no, el render se para aquí con el nombre del escenario.
  k.s.updateMatrixWorld(true);
  // Apoyo: toca el suelo (y ≈ 0), o toca algo que ya está apoyado (tejado sobre la casa, tablero sobre los pilares, camión sobre el puente).
  const items = k.s.children.filter((o) => (o instanceof THREE.Mesh || o instanceof THREE.Group) && !o.userData.air && !o.userData.plane)
    .map((o) => ({ o, b: new THREE.Box3().setFromObject(o), ok: false })).filter((x) => !x.b.isEmpty());
  items.forEach((x) => { x.ok = x.b.min.y <= 0.03; });
  for (let changed = true; changed;) {
    changed = false;
    for (const x of items) if (!x.ok && items.some((y) => y.ok && y.b.clone().expandByScalar(0.03).intersectsBox(x.b))) { x.ok = true; changed = true; }
  }
  const loose = items.filter((x) => !x.ok);
  if (loose.length) throw new Error(`${name}: ${loose.length} objeto(s) flotando, p. ej. a ${loose[0].b.min.y.toFixed(2)} m del suelo en x=${loose[0].b.min.x.toFixed(1)}`);
  // El personaje 2D se dibuja encima del 3D: nada puede quedar delante de él (si no, una valla le «atravesaría»).
  const front = items.find((x) => x.b.max.z > d.stand - 0.25 && x.b.min.x < 3.5 && x.b.max.x > -3.5 && x.b.max.y > 0.05);
  if (front) throw new Error(`${name}: hay un objeto delante del personaje (z ${front.b.max.z.toFixed(2)} ≥ ${d.stand} − 0,25 en x ${front.b.min.x.toFixed(1)}…${front.b.max.x.toFixed(1)})`);
  return { s: k.s, cam, ups: k.ups, base: new THREE.Vector3(...d.pos), look: new THREE.Vector3(...d.look), name } as Built;
}

// ------------------------------------------------------------------ escenarios
function suburb(): Built {
  const k = new Kit(); k.light();
  k.ground(0x7cc95a);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(80, 2.6), T(0x55585f)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.01, -2.2); road.receiveShadow = true; road.userData.plane = true; k.s.add(road);
  for (let x = -20; x < 20; x += 2) { const l = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.12), T(0xffffff)); l.rotation.x = -Math.PI / 2; l.position.set(x, 0.02, -2.2); l.userData.plane = true; k.s.add(l); }
  const walk = new THREE.Mesh(new THREE.PlaneGeometry(80, 0.8), T(0xd8d4cc)); walk.rotation.x = -Math.PI / 2; walk.position.set(0, 0.015, -0.6); walk.receiveShadow = true; walk.userData.plane = true; k.s.add(walk);
  k.house(-3.8, -6.5, 0xf3e3c3, 0xc0392b, 0.25, 1, true); k.house(0.2, -7.2, 0xcfe3f5, 0x3f5a85, 0, 1.15); k.house(4.3, -6.5, 0xf6d0d6, 0x7a4a3a, -0.25);
  k.house(-9, -9, 0xe8f0c8, 0x8a3a2a, 0.3, 0.9); k.house(9, -9, 0xf0e0b0, 0x2a5a4a, -0.3, 0.9);
  [[-6.2, -5.2, 1.1], [2.3, -5.6, 0.9], [6.6, -5.0, 1.2], [-1.7, -9.5, 1.3], [7.5, -11, 1.4], [-7.5, -11, 1.4]].forEach(([x, z, s], i) => k.tree(x, z, s, [0x4caf50, 0x43a047, 0x5cbf5a][i % 3], i));
  k.fence(-6, 6, 0.2);
  k.flag(-4.2, -0.2, 2.6);
  const mb = k.group(4.6, 0, 0.6); k.cyl(0.05, 0.05, 1.0, 0x8a5a32, 0, 0.5, 0, mb); k.box(0.5, 0.36, 0.3, 0x3a4a9a, 0, 1.1, 0, 0.14, mb);
  const cars = [k.car(0xe74c3c, 0, -2.7, 0), k.car(0x2e86de, 0, -1.7, Math.PI, true), k.car(0xf1c40f, 0, -2.7, 0)];
  k.ups.push((t) => cars.forEach((c, i) => { const span = 34, dir = i === 1 ? -1 : 1; const p = ((t * 3.2 + i * 11) % span) - span / 2; c.g.position.x = dir * p; c.body.position.y = 0.02 * Math.sin(t * 18 + i); c.wheels.forEach((w) => (w.rotation.y = t * 9 * dir)); }));
  return camera(k, "toon_suburb");
}

function river(): Built {
  const k = new Kit(); k.light(0xffe2b0, 0xd8c8a8, 0x5a4a2a, -6, 9, 5, 2.0);
  k.ground(0xa08c5c);
  // río ancho entre la orilla de Earl (z > -0.5) y la de las fábricas (z < -9)
  const water = new THREE.Mesh(new THREE.PlaneGeometry(80, 8.5, 60, 10), T(0x4a6a5e)); water.rotation.x = -Math.PI / 2; water.position.set(0, 0.14, -4.8); water.receiveShadow = true; water.userData.plane = true; k.s.add(water);
  const wb = water.geometry.attributes.position.array.slice() as Float32Array;
  k.ups.push((t) => { const p = water.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.06 * Math.sin(t * 2 + wb[i * 3] * 0.8 + wb[i * 3 + 1])); p.needsUpdate = true; });
  // manchas de aceite y llamas sobre el agua
  [...Array(9)].forEach((_, i) => { const x = -7 + i * 1.75 + 0.6 * rnd(i), z = -1.8 - rnd(i + 4) * 5.5; const o = new THREE.Mesh(new THREE.CircleGeometry(0.9, 18), T(0x2a2a3a)); o.rotation.x = -Math.PI / 2; o.position.set(x, 0.22, z); o.userData.plane = true; k.s.add(o); k.fire(x, z, 0.9 + 0.8 * rnd(i + 8), i); });
  k.box(40, 0.4, 0.6, 0x8a7a4a, 0, 0.1, -0.4, 0.1);   // borde de la orilla
  // fábricas al otro lado, más lejos
  [[-6, -13, 0x9a6a5a], [-0.5, -14.5, 0x8a6a62], [5.5, -13, 0xa07a62]].forEach(([x, z, c], i) => {
    const X = x as number, Z = z as number;
    k.box(4, 2.8, 2.4, c as number, X, 1.4, Z, 0.1);
    k.box(4.2, 0.4, 2.6, 0x6a4a3a, X, 2.95, Z, 0.08);
    [0, 1, 2].forEach((w) => k.box(0.6, 0.5, 0.06, Math.sin(i + w) > 0 ? 0xffd86b : 0xc9b28a, X - 1.2 + w * 1.2, 1.6, Z + 1.22, 0.04));
    k.cyl(0.4, 0.5, 6, 0x6a5048, X + 1.4, 3, Z - 0.4);
    [4.6, 5.3].forEach((y) => k.cyl(0.52, 0.52, 0.22, 0xd6262e, X + 1.4, y, Z - 0.4));
    k.smoke(X + 1.4, 6.1, Z - 0.4, 0x55555a, i);
  });
  // puente de celosía al fondo
  const B = -16, BY = 2.6;
  k.box(60, 0.3, 1.2, 0x5a5e66, 0, BY, B, 0.05);
  for (let x = -24; x < 24; x += 1.4) { const b = k.box(0.12, 1.6, 0.12, 0x5a5e66, x, BY + 0.85, B, 0.03); b.rotation.z = (Math.round(x / 1.4) % 2 ? 1 : -1) * 0.6; }
  k.box(60, 0.14, 1.0, 0x5a5e66, 0, BY + 1.6, B, 0.03);
  [-7, 0, 7].forEach((x) => k.box(0.7, BY, 0.7, 0x6a6e76, x, BY / 2, B, 0.06));
  const truck = k.car(0xf1c40f, 0, B, 0, true); truck.g.position.y = BY + 0.15;
  k.ups.push((t) => { truck.g.position.x = ((t * 3) % 36) - 18; truck.wheels.forEach((w) => (w.rotation.y = t * 8)); });
  [0, 1].forEach((i) => { const b = k.box(0.8, 0.28, 0.55, 0x9a7a4a, 0, 0.12, -3 - i * 2, 0.08); k.ups.push((t) => { b.position.x = ((t * 0.7 + i * 7) % 18) - 9; b.rotation.y = 0.3 * Math.sin(t + i); b.rotation.z = 0.1 * Math.sin(t * 2 + i); }); });
  [[-5.4, 1.0, 1.0], [5.2, 0.6, 1.2]].forEach(([x, z, s], i) => k.tree(x, z, s, 0x6a8a3a, i));
  return camera(k, "toon_river");
}

const SETS: Record<string, () => Built> = { toon_suburb: suburb, toon_river: river };
export const TOON_SETS = Object.keys(SETS);

export const Toon3D: React.FC<{ name: string; t: number; opacity?: number }> = ({ name, t, opacity = 1 }) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const rRef = useRef<THREE.WebGLRenderer | null>(null);
  const b = useMemo(() => (SETS[name] ?? suburb)(), [name]);
  useLayoutEffect(() => () => { rRef.current?.dispose(); rRef.current = null; }, []);
  useLayoutEffect(() => {
    if (!ref.current) return;
    if (!rRef.current) {
      const r = new THREE.WebGLRenderer({ canvas: ref.current, antialias: true, alpha: true, preserveDrawingBuffer: true });
      r.setSize(W * Q, H * Q, false); r.setPixelRatio(1); r.setClearColor(0x000000, 0); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; rRef.current = r;
    }
    b.ups.forEach((u) => u(t));
    // cámara: deriva lateral lenta y acercamiento; el punto de mira no se mueve (el suelo bajo Earl casi no se desliza)
    const c = b.cam; poseCamera(c, camDef(b.name), t);
    rRef.current.render(b.s, c);
  });
  return <canvas ref={ref} width={W * Q} height={H * Q} style={{ position: "absolute", inset: 0, width: W, height: H, opacity }} />;
};
