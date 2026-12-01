// Estilo «investigación» (1-12-2026): decorados 3D low-poly con Three.js (WebGL; en la nube se renderiza con SwiftShader).
// Cada decorado se construye una vez por escena y en cada fotograma solo se mueven cámara, luces y pantallas:
// todo depende de `t`, nada de relojes ni azar sin semilla, así el render es determinista y paralelizable.
import React, { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";

export type InvSet = "atc" | "desk" | "cockpit" | "ocean" | "hangar" | "freighter" | "bridge" | "seabed";
export type InvSky = "night" | "dusk" | "day" | "storm";
export type InvCam = "push" | "orbit" | "drift" | "still";
export const INV_SETS: InvSet[] = ["atc", "desk", "cockpit", "ocean", "hangar", "freighter", "bridge", "seabed"];

export interface Inv3DProps { set: InvSet; sky?: InvSky; cam?: InvCam; alert?: boolean; lost?: number; t: number; dur: number; uid: string; dim?: number }

const W = 1080, H = 1920;

function rng(seed: number) {   // mulberry32
  let a = seed >>> 0;
  return () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const hash = (s: string) => { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; };

const M = (c: number, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color: c, flatShading: true, roughness: 0.85, ...o });

interface Built { scene: THREE.Scene; camera: THREE.PerspectiveCamera; base: { pos: THREE.Vector3; look: THREE.Vector3 }; update: (t: number) => void; roll?: (t: number) => number; dispose: () => void }

class Kit {
  s: THREE.Scene; r: () => number; disposables: { dispose: () => void }[] = [];
  constructor(s: THREE.Scene, seed: number) { this.s = s; this.r = rng(seed); }
  add<T extends THREE.Object3D>(o: T, parent?: THREE.Object3D): T { (parent ?? this.s).add(o); return o; }
  box(w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, parent?: THREE.Object3D) {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; return this.add(b, parent);
  }
  canvasTex(w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) {
    const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d")!; draw(g);
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; this.disposables.push(tx);
    return { tx, g, c };
  }
  /** Cielo pintado para ventanas y parabrisas. */
  skyTex(sky: InvSky, lights = true) {
    const r = this.r;
    return this.canvasTex(1024, 512, (g) => {
      const top = { night: "#050915", dusk: "#2a1f45", day: "#5d9bd8", storm: "#1a1f29" }[sky];
      const bot = { night: "#16264a", dusk: "#e07a4a", day: "#cfe6f7", storm: "#3a4150" }[sky];
      const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
      if (sky === "night") for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(255,255,255,${r() * 0.9})`; const z = r() * 2.2; g.fillRect(r() * 1024, r() * 400, z, z); }
      if (sky === "day" || sky === "storm") for (let i = 0; i < 9; i++) { g.fillStyle = sky === "day" ? "rgba(255,255,255,.75)" : "rgba(20,24,32,.6)"; const x = r() * 1024, y = 60 + r() * 260; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + k * 26, y + Math.sin(k) * 10, 30 + r() * 20, 0, 7); g.fill(); } }
      if (lights) for (let i = 0; i < 40; i++) { g.fillStyle = i % 2 ? "#ffb347" : "#7fd0ff"; g.fillRect(80 + i * 22, 470 - i * 1.2, 4, 3); }
    }).tx;
  }
  /** Persona redondeada (dibujo animado low-poly). `seated` = sentada; `face` = dibuja ojos (si mira a cámara). */
  person(o: { x: number; y?: number; z: number; ry?: number; shirt: number; pants?: number; skin?: number; hair?: number; seated?: boolean; headset?: boolean; hardhat?: boolean; face?: boolean; cap?: number }) {
    const g = new THREE.Group(); const sk = M(o.skin ?? 0xe2b48c), sh = M(o.shirt), pa = M(o.pants ?? 0x2b3140), hr = M(o.hair ?? 0x2a1a12);
    const seated = !!o.seated; const hip = seated ? 0.62 : 0.95;
    const torso = new THREE.Mesh(new THREE.CapsuleGeometry(0.27, 0.45, 4, 10), sh); torso.position.set(0, hip + 0.55, 0); torso.castShadow = true; g.add(torso);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.22, 14, 12), sk); head.position.set(0, hip + 1.12, 0.02); head.castShadow = true; g.add(head);
    const hair = new THREE.Mesh(new THREE.SphereGeometry(0.235, 14, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), hr); hair.position.copy(head.position); hair.rotation.x = -0.3; g.add(hair);
    if (o.face) for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.03, 6, 6), M(0x111111)); e.position.set(sx * 0.08, hip + 1.14, 0.21); g.add(e); }
    if (o.hardhat) { const hh = new THREE.Mesh(new THREE.SphereGeometry(0.26, 12, 8, 0, Math.PI * 2, 0, Math.PI * 0.45), M(o.cap ?? 0xffc21a)); hh.position.set(0, hip + 1.17, 0.02); g.add(hh);
      const brim = new THREE.Mesh(new THREE.CylinderGeometry(0.31, 0.31, 0.03, 14), M(o.cap ?? 0xffc21a)); brim.position.set(0, hip + 1.2, 0.04); g.add(brim); }
    if (o.headset) {
      const band = new THREE.Mesh(new THREE.TorusGeometry(0.235, 0.025, 6, 16, Math.PI), M(0x15171d)); band.position.set(0, hip + 1.14, 0.02); band.rotation.y = Math.PI / 2; g.add(band);
      for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.06, 10), M(0x15171d)); e.rotation.z = Math.PI / 2; e.position.set(sx * 0.24, hip + 1.1, 0.02); g.add(e); }
    }
    for (const sx of [-1, 1]) {   // brazos hacia delante (manos sobre la mesa / mandos)
      const a = new THREE.Mesh(new THREE.CapsuleGeometry(0.085, 0.45, 4, 6), sh);
      if (seated) { a.position.set(sx * 0.3, hip + 0.6, 0.3); a.rotation.x = 1.35; a.rotation.z = sx * 0.25; } else { a.position.set(sx * 0.34, hip + 0.48, 0.02); a.rotation.z = sx * 0.12; }
      a.castShadow = true; g.add(a);
      const l = new THREE.Mesh(new THREE.CapsuleGeometry(0.11, 0.42, 4, 6), pa);
      if (seated) { l.position.set(sx * 0.15, hip + 0.06, 0.3); l.rotation.x = Math.PI / 2; } else { l.position.set(sx * 0.14, hip - 0.42, 0); }
      l.castShadow = true; g.add(l);
      if (!seated) { const sh2 = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.1, 0.28), M(0x1a1a1a)); sh2.position.set(sx * 0.14, 0.05, 0.05); g.add(sh2); }
    }
    g.position.set(o.x, o.y ?? 0, o.z); g.rotation.y = o.ry ?? 0; return this.add(g);
  }
  room(floor: number, wall: number, depth = -4.5) {
    const f = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), M(floor)); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; this.add(f);
    for (let i = -10; i < 10; i++) this.box(0.02, 0.002, 30, M(floor - 0x070707 > 0 ? floor - 0x070707 : floor), i * 0.6, 0.001, 0);
    this.box(30, 8, 0.2, M(wall), 0, 4, depth);
  }
  window(sky: InvSky, x: number, y: number, z: number, w: number, h: number, lights = true) {
    const win = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: this.skyTex(sky, lights), toneMapped: false })); win.position.set(x, y, z + 0.12); this.add(win);
    const fm = M(0x0c111d); const n = Math.max(2, Math.round(w / 3));
    for (let i = 0; i <= n; i++) this.box(0.12, h, 0.15, fm, x - w / 2 + (w * i) / n, y, z + 0.2);
    this.box(w + 0.4, 0.16, 0.3, fm, x, y - h / 2, z + 0.2); this.box(w + 0.4, 0.16, 0.3, fm, x, y + h / 2, z + 0.2);
    return win;
  }
  monitor(x: number, y: number, z: number, ry: number, mat: THREE.Material, w = 1.5, h = 1.15) {
    const g = new THREE.Group();
    const fr = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.1), M(0x11141c)); fr.castShadow = true; g.add(fr);
    const sc = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.12, h - 0.12), mat); sc.position.z = 0.052; g.add(sc);
    const st = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.4, 0.12), M(0x11141c)); st.position.y = -h / 2 - 0.15; g.add(st);
    g.position.set(x, y, z); g.rotation.y = ry; return this.add(g);
  }
}

/** Pantalla de radar animada (barrido, estela que se apaga cuando `lost`). */
function radarScreen(k: Kit, alertLabel: boolean) {
  const { tx, g } = k.canvasTex(512, 400, () => undefined);
  const draw = (a: number, fade: number) => {
    g.fillStyle = "#021a0c"; g.fillRect(0, 0, 512, 400);
    g.strokeStyle = "rgba(60,255,140,.35)"; g.lineWidth = 2;
    for (let rr = 40; rr < 200; rr += 40) { g.beginPath(); g.arc(256, 200, rr, 0, 7); g.stroke(); }
    g.beginPath(); g.moveTo(56, 200); g.lineTo(456, 200); g.moveTo(256, 0); g.lineTo(256, 400); g.stroke();
    const sw = g.createRadialGradient(256, 200, 0, 256, 200, 190); sw.addColorStop(0, "rgba(80,255,150,.55)"); sw.addColorStop(1, "rgba(80,255,150,0)");
    g.fillStyle = sw; g.beginPath(); g.moveTo(256, 200); g.arc(256, 200, 190, a - 0.65, a); g.fill();
    for (let i = 0; i < 7; i++) { g.fillStyle = `rgba(120,255,170,${Math.max(0, (1 - i * 0.13) * fade)})`; g.beginPath(); g.arc(150 + i * 22, 280 - i * 14, 6, 0, 7); g.fill(); }
    if (alertLabel) { g.strokeStyle = "#ff3b30"; g.lineWidth = 4; g.beginPath(); g.arc(300, 186, 26, 0, 7); g.stroke(); g.fillStyle = "#ff3b30"; g.font = "bold 30px monospace"; g.fillText("?", 334, 170); }
    g.fillStyle = "#7dffb0"; g.font = "bold 20px monospace"; g.fillText(fade < 0.5 ? "SQUAWK ----  ALT ----" : "TRACKING", 20, 385);
    tx.needsUpdate = true;
  };
  draw(0, 1);
  return { mat: new THREE.MeshBasicMaterial({ map: tx, toneMapped: false }), draw };
}

function fadeAt(t: number, lost?: number) { return lost === undefined ? 1 : 1 - Math.min(1, Math.max(0, (t - lost) / 1.0)); }

// ------------------------------------------------------------------ decorados
function buildAtc(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  k.room(0x1b2233, 0x1a2236);
  k.window(sky, -1, 3.6, -4.5, 9, 3.4);
  k.box(5.2, 0.12, 1.4, M(0x3a3f4f), -0.6, 1.0, -1.6); k.box(5.2, 0.95, 0.08, M(0x2a2e3a), -0.6, 0.5, -1.0);
  const radar = radarScreen(k, p.lost !== undefined);
  k.monitor(-0.6, 1.85, -2.0, 0, radar.mat);
  k.monitor(-2.4, 1.85, -2.0, 0.35, new THREE.MeshBasicMaterial({ color: 0x0a2a3a, toneMapped: false }));
  k.monitor(1.2, 1.85, -2.0, -0.35, new THREE.MeshBasicMaterial({ color: 0x0b2236, toneMapped: false }));
  k.box(0.9, 0.04, 0.3, M(0x22252f), -0.6, 1.08, -1.25);
  const mug = k.add(new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.08, 0.2, 8), M(0xd9d4c7))); mug.position.set(0.5, 1.16, -1.3);
  k.box(0.4, 0.01, 0.55, M(0xe9e4d6), -1.6, 1.07, -1.4).rotation.y = 0.2;
  k.box(0.7, 0.08, 0.7, M(0x1f222b), -0.6, 0.6, -0.3); k.box(0.6, 0.5, 0.08, M(0x1f222b), -0.6, 0.95, 0.08);
  k.person({ x: -0.6, z: -0.45, ry: Math.PI, shirt: 0x4b6fa8, seated: true, headset: true });
  s.add(new THREE.HemisphereLight(0x5a78b8, 0x0b0e16, 0.55));
  const moon = new THREE.DirectionalLight(0x8fb2ff, sky === "day" ? 1.6 : 0.8); moon.position.set(-3, 6, -6); s.add(moon);
  const glow = new THREE.PointLight(0x46ff9a, 6, 5, 1.6); glow.position.set(-0.6, 1.9, -1.6); glow.castShadow = true; s.add(glow);
  const lamp = new THREE.SpotLight(0xffc27a, 25, 8, 0.55, 0.6, 1.5); lamp.position.set(2.4, 4.2, -0.6); lamp.target.position.set(0.3, 1, -1.4); lamp.castShadow = true; s.add(lamp, lamp.target);
  const red = new THREE.PointLight(0xff3b30, 0, 4, 2); red.position.set(1.3, 2.2, -1.7); s.add(red);
  return { pos: new THREE.Vector3(1.9, 3.0, 4.3), look: new THREE.Vector3(-0.4, 1.6, -1.6),
    update: (t: number) => { radar.draw(-1.2 + t * 2.4, fadeAt(t, p.lost)); red.intensity = p.alert ? 2.5 + 2 * Math.max(0, Math.sin(t * 9)) : 0; } };
}

function buildDesk(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  k.room(0x2a2018, 0x25262e);
  k.window(sky, 2.6, 3.4, -4.5, 3.2, 2.6, false);
  // tablero de corcho con papeles y hilos rojos
  k.box(3.4, 2.2, 0.08, M(0x9a6b3f), -1.6, 3.0, -4.35);
  const papers: THREE.Vector3[] = [];
  for (let i = 0; i < 9; i++) {
    const x = -3.0 + (i % 3) * 1.1 + k.r() * 0.3, y = 3.7 - Math.floor(i / 3) * 0.7 + k.r() * 0.1;
    const pp = k.box(0.55, 0.42, 0.01, M(i % 4 === 0 ? 0xf6e7a6 : 0xeeeae0), x, y, -4.3); pp.rotation.z = (k.r() - 0.5) * 0.2; papers.push(new THREE.Vector3(x, y, -4.28));
    const pin = k.add(new THREE.Mesh(new THREE.SphereGeometry(0.035, 6, 6), M(0xd62828))); pin.position.set(x, y + 0.16, -4.27);
  }
  const strM = new THREE.LineBasicMaterial({ color: 0xd62828 }); k.disposables.push(strM);
  for (const [a, b] of [[0, 4], [4, 8], [1, 5], [5, 6], [2, 4]]) { const gm = new THREE.BufferGeometry().setFromPoints([papers[a], papers[b]]); k.disposables.push(gm); k.add(new THREE.Line(gm, strM)); }
  // mesa, portátil, lámpara
  k.box(3.4, 0.1, 1.5, M(0x5a3d26), 0, 1.0, -1.6);
  for (const x of [-1.6, 1.6]) for (const z of [-2.25, -0.95]) k.box(0.1, 1.0, 0.1, M(0x3c2a1b), x, 0.5, z);
  const lap = new THREE.Group(); k.add(lap); lap.position.set(0, 1.06, -1.7);
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.04, 0.75), M(0xb8bcc6)); lap.add(base);
  const { tx: scrTx, g: sg } = k.canvasTex(512, 320, () => undefined);
  const drawScreen = (t: number) => {
    sg.fillStyle = "#0f1726"; sg.fillRect(0, 0, 512, 320); sg.fillStyle = "#1e2b44"; sg.fillRect(0, 0, 512, 34);
    sg.fillStyle = "#ff3b30"; sg.font = "bold 20px monospace"; sg.fillText("CASE FILE", 16, 24);
    for (let i = 0; i < 6; i++) { sg.fillStyle = i === 3 ? "#ff6b5e" : "#5c6f8f"; sg.fillRect(20, 60 + i * 36, 200 + ((i * 97) % 220), 12); }
    sg.strokeStyle = "#ffd400"; sg.lineWidth = 4; sg.strokeRect(300, 70, 180, 140); sg.fillStyle = "#26344f"; sg.fillRect(304, 74, 172, 132);
    if (Math.floor(t * 2) % 2 === 0) { sg.fillStyle = "#dfe7f5"; sg.fillRect(20 + ((t * 40) % 300), 280, 12, 20); }
    scrTx.needsUpdate = true;
  };
  drawScreen(0);
  const lid = new THREE.Group(); lid.position.set(0, 0.02, -0.37); lid.rotation.x = -0.25; lap.add(lid);
  const lidB = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.72, 0.04), M(0xb8bcc6)); lidB.position.y = 0.36; lid.add(lidB);
  const scr = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.62), new THREE.MeshBasicMaterial({ map: scrTx, toneMapped: false })); scr.position.set(0, 0.36, 0.022); lid.add(scr);
  const lampP = k.add(new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.9, 6), M(0x222222))); lampP.position.set(1.3, 1.5, -2.0); lampP.rotation.z = 0.3;
  const shade = k.add(new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.3, 10, 1, true), M(0x2d6a4f, { side: THREE.DoubleSide }))); shade.position.set(1.12, 1.95, -1.9); shade.rotation.z = 0.9;
  for (let i = 0; i < 4; i++) k.box(0.42, 0.012, 0.56, M(0xeeeae0), -1.0 + k.r() * 0.3, 1.06 + i * 0.012, -1.4 + k.r() * 0.2).rotation.y = (k.r() - 0.5) * 0.5;
  const mug = k.add(new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.08, 0.2, 8), M(0x8a2b2b))); mug.position.set(0.85, 1.15, -1.3);
  k.box(0.7, 0.08, 0.7, M(0x1f222b), 0, 0.6, -0.4); k.box(0.6, 0.6, 0.08, M(0x1f222b), 0, 1.0, -0.02);
  k.person({ x: 0, z: -0.5, ry: Math.PI, shirt: 0x3d5a80, seated: true, hair: 0x3b2416 });
  s.add(new THREE.HemisphereLight(0x6b7fb0, 0x120c08, 0.45));
  const lamp = new THREE.SpotLight(0xffc98a, 30, 7, 0.7, 0.5, 1.4); lamp.position.set(1.1, 2.0, -1.9); lamp.target.position.set(0.2, 1, -1.6); lamp.castShadow = true; s.add(lamp, lamp.target);
  const glow = new THREE.PointLight(0x7fb0ff, 3.5, 3, 1.6); glow.position.set(0, 1.5, -1.5); s.add(glow);
  const board = new THREE.SpotLight(0xfff0d6, 18, 8, 0.5, 0.6, 1.4); board.position.set(-1.6, 5.5, -2.0); board.target.position.set(-1.6, 3, -4.3); s.add(board, board.target);
  const red = new THREE.PointLight(0xff3b30, 0, 5, 2); red.position.set(-1.5, 2.5, -1); s.add(red);
  return { pos: new THREE.Vector3(1.6, 2.6, 2.6), look: new THREE.Vector3(-0.5, 1.9, -2.6),
    update: (t: number) => { drawScreen(t); red.intensity = p.alert ? 2 + 2 * Math.max(0, Math.sin(t * 8)) : 0; } };
}

function buildCockpit(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  s.background = new THREE.Color(0x0a0d14);
  // parabrisas
  const win = new THREE.Mesh(new THREE.PlaneGeometry(7, 2.6), new THREE.MeshBasicMaterial({ map: k.skyTex(sky, sky === "night"), toneMapped: false })); win.position.set(0, 2.55, -3.2); k.add(win);
  const fm = M(0x2b2f38);
  k.box(7.4, 0.5, 0.3, fm, 0, 3.95, -3.1); k.box(0.22, 2.8, 0.3, fm, 0, 2.5, -3.05);
  for (const sx of [-1, 1]) { const pil = k.box(0.5, 2.9, 0.4, fm, sx * 3.4, 2.5, -2.9); pil.rotation.z = sx * 0.12; }
  // panel de instrumentos
  const { tx, g } = k.canvasTex(1024, 256, () => undefined);
  const drawPanel = (t: number) => {
    g.fillStyle = "#15181f"; g.fillRect(0, 0, 1024, 256);
    for (let i = 0; i < 6; i++) {
      const x = 90 + i * 170; g.fillStyle = "#05070a"; g.fillRect(x - 70, 40, 140, 140);
      g.fillStyle = i % 3 === 0 ? "#1d4f91" : "#0b0d12"; g.fillRect(x - 64, 46, 128, i % 3 === 0 ? 64 : 128);
      if (i % 3 === 0) { g.fillStyle = "#7a4b1f"; g.fillRect(x - 64, 110, 128, 64); g.strokeStyle = "#fff"; g.lineWidth = 3; g.beginPath(); g.moveTo(x - 40, 110 + Math.sin(t * 1.3 + i) * 10); g.lineTo(x + 40, 110 - Math.sin(t * 1.3 + i) * 10); g.stroke(); }
      else { g.strokeStyle = "#57ff9a"; g.lineWidth = 3; g.beginPath(); g.arc(x, 110, 44, 0.8, 5.4); g.stroke(); g.beginPath(); g.moveTo(x, 110); g.lineTo(x + Math.cos(t * 0.7 + i) * 40, 110 + Math.sin(t * 0.7 + i) * 40); g.stroke(); }
    }
    const on = p.alert && Math.floor(t * 3) % 2 === 0;
    g.fillStyle = on ? "#ff2a1a" : "#3a1512"; g.fillRect(460, 196, 104, 44); g.fillStyle = on ? "#fff" : "#7a3a35"; g.font = "bold 22px monospace"; g.fillText("WARN", 484, 226);
    tx.needsUpdate = true;
  };
  drawPanel(0);
  const panel = k.box(6.6, 1.2, 0.8, M(0x1c1f27), 0, 1.15, -2.4); panel.rotation.x = -0.25;
  const face = new THREE.Mesh(new THREE.PlaneGeometry(6.2, 1.0), new THREE.MeshBasicMaterial({ map: tx, toneMapped: false })); face.position.set(0, 1.2, -1.98); face.rotation.x = -0.25; k.add(face);
  k.box(0.45, 0.25, 1.2, M(0x1c1f27), 0, 0.85, -1.4);   // pedestal central
  for (const sx of [-1, 1]) { k.box(0.05, 0.45, 0.05, M(0x111111), sx * 0.1, 1.15, -1.3).rotation.x = -0.3; }
  for (const sx of [-1, 1]) {
    k.box(0.6, 1.0, 0.2, M(0x2e3440), sx * 0.5, 0.85, 0.35);   // respaldo bajo: no tapa al piloto
    k.person({ x: sx * 0.5, z: -0.2, ry: Math.PI, shirt: 0xf2f2f2, seated: true, headset: true, hair: sx < 0 ? 0x2a1a12 : 0x6b6b6b });
    const yoke = k.box(0.4, 0.08, 0.08, M(0x111111), sx * 0.5, 1.2, -1.15); yoke.rotation.x = -0.2;
    for (const st of [1, -1]) { const ep = k.add(new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.04, 8), M(0xd9d9d9))); ep.position.set(sx * 0.5 + st * 0.06, 1.95, -0.14); }   // charreteras
  }
  s.add(new THREE.HemisphereLight(0x8aa4d6, 0x0b0e16, sky === "day" ? 1.1 : 0.5));
  const key = new THREE.DirectionalLight(sky === "dusk" ? 0xffa060 : 0xb8ccff, sky === "day" ? 2.2 : 0.9); key.position.set(0, 4, -6); key.castShadow = true; s.add(key);
  const glow = new THREE.PointLight(0x7fd0ff, 6, 5, 1.6); glow.position.set(0, 1.6, -1.6); s.add(glow);
  const fill = new THREE.PointLight(0xb8c8ff, 5, 7, 1.5); fill.position.set(0, 3.2, 2.2); s.add(fill);   // relleno desde detrás: se leen las siluetas de los pilotos
  const red = new THREE.PointLight(0xff2a1a, 0, 6, 1.6); red.position.set(0, 2.6, -1.2); s.add(red);
  const bolt = new THREE.PointLight(0xdfe8ff, 0, 30, 1); bolt.position.set(0, 4, -6); s.add(bolt);
  return { pos: new THREE.Vector3(0.1, 2.85, 3.9), look: new THREE.Vector3(0, 1.85, -2.2),
    update: (t: number) => { drawPanel(t); red.intensity = p.alert ? 3 + 3 * Math.max(0, Math.sin(t * 8)) : 0;
      bolt.intensity = sky === "storm" && (t % 3.1 < 0.12 || (t % 3.1 > 0.2 && t % 3.1 < 0.26)) ? 40 : 0; } };
}

function buildOcean(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  const bg = { night: 0x060a14, dusk: 0x2a1f35, day: 0x7fa6c9, storm: 0x1b2029 }[sky];
  s.background = new THREE.Color(bg); s.fog = new THREE.Fog(bg, 10, 40);
  const geo = new THREE.PlaneGeometry(60, 60, 60, 60); geo.rotateX(-Math.PI / 2); k.disposables.push(geo);
  const sea = new THREE.Mesh(geo, M(sky === "day" ? 0x2d6c8f : 0x0f2a44, { roughness: 0.4, metalness: 0.1 })); sea.receiveShadow = true; k.add(sea);
  const base = (geo.attributes.position.array as Float32Array).slice();
  const amp = sky === "storm" ? 0.55 : 0.22;
  const debris: { m: THREE.Mesh; x: number; z: number; ph: number }[] = [];
  for (let i = 0; i < 9; i++) {
    const w = 0.3 + k.r() * 0.9; const m = k.box(w, 0.1, 0.25 + k.r() * 0.5, M(i % 3 === 0 ? 0xd8dde3 : 0x8b94a1), 0, 0, 0);
    debris.push({ m, x: -3 + k.r() * 7, z: -4 + k.r() * 6, ph: k.r() * 6 });
  }
  const ring = k.add(new THREE.Mesh(new THREE.TorusGeometry(0.35, 0.1, 6, 14), M(0xff6a1a))); debris.push({ m: ring, x: 1.2, z: -1.5, ph: 1 });
  // barco de búsqueda con foco
  const ship = new THREE.Group(); k.add(ship); ship.position.set(-6, 0, -12);
  const hull = new THREE.Mesh(new THREE.BoxGeometry(4, 0.9, 1.3), M(0xc94a2a)); hull.position.y = 0.4; ship.add(hull);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.9, 1.0), M(0xeeeeee)); cab.position.set(0.6, 1.3, 0); ship.add(cab);
  const spot = new THREE.SpotLight(0xfff3d0, 22, 30, 0.2, 0.6, 1.5); spot.position.set(-4.8, 2.2, -12); spot.castShadow = true; k.add(spot); k.add(spot.target);
  const beamGeo = new THREE.ConeGeometry(1.6, 12, 16, 1, true); beamGeo.translate(0, -6, 0); beamGeo.rotateX(-Math.PI / 2); k.disposables.push(beamGeo);
  const beam = new THREE.Mesh(beamGeo, new THREE.MeshBasicMaterial({ color: 0xfff3d0, transparent: true, opacity: 0.05, depthWrite: false })); k.add(beam);
  if (sky === "night") { const moon = new THREE.Mesh(new THREE.SphereGeometry(1.2, 16, 12), new THREE.MeshBasicMaterial({ color: 0xeef2ff })); moon.position.set(10, 12, -35); k.add(moon); }
  s.add(new THREE.HemisphereLight(0x7f9cd6, 0x050810, sky === "day" ? 1.2 : 0.45));
  const moonL = new THREE.DirectionalLight(0xbfd0ff, sky === "day" ? 2 : 0.7); moonL.position.set(10, 12, -20); s.add(moonL);
  const red = new THREE.PointLight(0xff3b30, 0, 8, 1.5); red.position.set(1.2, 1, -1.5); s.add(red);
  const pos = geo.attributes.position;
  return { pos: new THREE.Vector3(2.5, 2.6, 7.5), look: new THREE.Vector3(-0.5, 0.2, -4),
    update: (t: number) => {
      const a = pos.array as Float32Array;
      for (let i = 0; i < a.length; i += 3) { const x = base[i], z = base[i + 2]; a[i + 1] = amp * (Math.sin(x * 0.45 + t * 1.2) + 0.6 * Math.sin(z * 0.7 - t * 0.9) + 0.3 * Math.sin((x + z) * 1.3 + t * 2)); }
      pos.needsUpdate = true; geo.computeVertexNormals();
      for (const d of debris) { const y = amp * (Math.sin(d.x * 0.45 + t * 1.2) + 0.6 * Math.sin(d.z * 0.7 - t * 0.9)); d.m.position.set(d.x, y + 0.05, d.z); d.m.rotation.set(Math.sin(t + d.ph) * 0.15, d.ph, Math.cos(t * 0.8 + d.ph) * 0.15); }
      ship.position.y = amp * 0.6 * Math.sin(t * 1.1); ship.rotation.z = 0.04 * Math.sin(t * 0.9);
      const tx = -2 + 4 * Math.sin(t * 0.45), tz = -3 + 1.5 * Math.cos(t * 0.3);
      spot.target.position.set(tx, 0, tz); beam.position.copy(spot.position); beam.lookAt(tx, 0, tz);
      red.intensity = p.alert ? 3 + 3 * Math.max(0, Math.sin(t * 7)) : 0;
    } };
}

function buildHangar(k: Kit, _sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  s.background = new THREE.Color(0x0c0f15); s.fog = new THREE.Fog(0x0c0f15, 12, 30);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), M(0x4a4e57)); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; k.add(fl);
  // cuadrícula en el suelo donde se ordenan los restos
  const gm = new THREE.LineBasicMaterial({ color: 0xe8c547 }); k.disposables.push(gm);
  for (let i = -4; i <= 4; i++) { const g1 = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(i * 1.2, 0.01, -8), new THREE.Vector3(i * 1.2, 0.01, 2)]); k.disposables.push(g1); k.add(new THREE.Line(g1, gm)); }
  for (let j = -6; j <= 1; j++) { const g2 = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-4.8, 0.01, j * 1.2), new THREE.Vector3(4.8, 0.01, j * 1.2)]); k.disposables.push(g2); k.add(new THREE.Line(g2, gm)); }
  // fuselaje reconstruido sobre andamio: anillos con huecos
  const fus = new THREE.Group(); k.add(fus); fus.position.set(0, 2.2, -5.5); fus.rotation.y = 0.35;
  for (let i = 0; i < 9; i++) {
    const missing = [2, 5, 6].includes(i);
    const seg = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 0.75, 16, 1, true, missing ? 0.6 : 0, missing ? Math.PI * 1.1 : Math.PI * 2), M(i % 2 ? 0xc9ced6 : 0xb7bdc7, { side: THREE.DoubleSide }));
    seg.rotation.z = Math.PI / 2; seg.position.x = -3.2 + i * 0.8; seg.castShadow = true; fus.add(seg);
    const win = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.25, 0.05), M(0x1d2735)); win.position.set(-3.2 + i * 0.8, 0.5, 1.6); if (!missing) fus.add(win);
  }
  const stripe = new THREE.Mesh(new THREE.BoxGeometry(7.2, 0.14, 0.02), M(0xc0392b)); stripe.position.set(0, 0.15, 1.62); fus.add(stripe);
  for (let i = 0; i < 5; i++) { const sc = k.box(0.08, 2.2, 0.08, M(0x6f747d), -2.8 + i * 1.4, 0.0, 0, fus); sc.position.y = -1.1 - 0.5; sc.position.z = 1.0; const sc2 = sc.clone(); sc2.position.z = -1.0; fus.add(sc2); }
  // restos etiquetados en el suelo
  for (let i = 0; i < 10; i++) {
    const x = -4 + (i % 5) * 2 + k.r() * 0.5, z = -1.5 + Math.floor(i / 5) * 1.6 + k.r() * 0.4;
    const d = k.box(0.5 + k.r() * 0.8, 0.08 + k.r() * 0.15, 0.4 + k.r() * 0.6, M(i % 3 ? 0xa9afb9 : 0x7c838e), x, 0.08, z); d.rotation.y = k.r() * 3;
    const tag = k.box(0.12, 0.01, 0.08, M(0xffd400), x + 0.3, 0.2, z + 0.2); tag.rotation.y = 0.3;
  }
  k.person({ x: -1.1, z: -1.4, ry: 2.6, shirt: 0x1f3b73, hardhat: true, cap: 0xffffff });
  k.person({ x: 0.8, z: -0.4, ry: 3.6, shirt: 0x1f3b73, hardhat: true, cap: 0xffffff, face: true });
  s.add(new THREE.HemisphereLight(0x8a96ad, 0x141418, 0.5));
  const lights: THREE.SpotLight[] = [];
  for (const x of [-4, 0, 4]) { const l = new THREE.SpotLight(0xeef3ff, 60, 16, 0.6, 0.5, 1.3); l.position.set(x, 9, -3); l.target.position.set(x * 0.6, 0, -3); l.castShadow = x === 0; s.add(l, l.target); lights.push(l);
    const fx = k.add(new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.6, 0.3, 10), M(0x30343c))); fx.position.set(x, 9, -3); }
  const red = new THREE.PointLight(0xff3b30, 0, 8, 1.5); red.position.set(0, 3, -2); s.add(red);
  return { pos: new THREE.Vector3(2.6, 3.4, 8.5), look: new THREE.Vector3(0, 1.7, -3.2),
    update: (t: number) => { red.intensity = p.alert ? 3 + 3 * Math.max(0, Math.sin(t * 7)) : 0; lights[2].intensity = 60 * (0.92 + 0.08 * Math.sin(t * 13)); } };
}

/** Carguero de los Grandes Lagos (casco largo, puente a proa, castillo a popa, escotillas): se usa en `freighter` y `seabed`. */
function lakeFreighter(k: Kit, hullColor = 0x5a1d1a) {
  const g = new THREE.Group();
  const hull = new THREE.Mesh(new THREE.BoxGeometry(14, 1.6, 1.9), M(hullColor)); hull.position.y = 0.3; hull.castShadow = true; g.add(hull);
  const bowShape = new THREE.Shape(); bowShape.moveTo(0, -0.95); bowShape.lineTo(1.4, 0); bowShape.lineTo(0, 0.95); bowShape.closePath();
  const bowGeo = new THREE.ExtrudeGeometry(bowShape, { depth: 1.6, bevelEnabled: false }); bowGeo.rotateX(Math.PI / 2); bowGeo.translate(7, 1.1, 0);
  const bow = new THREE.Mesh(bowGeo, M(hullColor)); g.add(bow); k.disposables.push(bowGeo);
  const boot = new THREE.Mesh(new THREE.BoxGeometry(14.1, 0.5, 1.95), M(0x1b1b1f)); boot.position.y = -0.35; g.add(boot);   // franja oscura en la flotación
  const deck = new THREE.Mesh(new THREE.BoxGeometry(13.6, 0.05, 1.8), M(0x6b2a24)); deck.position.y = 1.12; g.add(deck);
  for (let i = 0; i < 14; i++) { const h = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.14, 1.3), M(0x8d9096)); h.position.set(-4.6 + i * 0.68, 1.2, 0); g.add(h); }
  const pilot = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.3, 1.7), M(0xf0efe9)); pilot.position.set(6.1, 1.8, 0); pilot.castShadow = true; g.add(pilot);
  const pw = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.3, 1.5), new THREE.MeshBasicMaterial({ color: 0xffe2a0 })); pw.position.set(6.66, 2.2, 0); g.add(pw);
  const stern = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1.2, 1.8), M(0xf0efe9)); stern.position.set(-6.0, 1.7, 0); stern.castShadow = true; g.add(stern);
  const stack = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.25, 0.9, 10), M(0x1b1b1f)); stack.position.set(-6.4, 2.7, 0); g.add(stack);
  const sw = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.25, 1.6), new THREE.MeshBasicMaterial({ color: 0xffd38a })); sw.position.set(-5.08, 1.9, 0); g.add(sw);
  const mast = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.4, 6), M(0xdedede)); mast.position.set(6.1, 3.1, 0); g.add(mast);
  return k.add(g);
}

/** Lluvia: segmentos que caen en un volumen delante de la cámara (determinista con t). */
function rain(k: Kit, n: number, center: THREE.Vector3, size: THREE.Vector3) {
  const pos = new Float32Array(n * 6); const seeds: number[][] = [];
  for (let i = 0; i < n; i++) seeds.push([k.r(), k.r(), k.r()]);
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); k.disposables.push(geo);
  const mat = new THREE.LineBasicMaterial({ color: 0xaab8cc, transparent: true, opacity: 0.45 }); k.disposables.push(mat);
  k.add(new THREE.LineSegments(geo, mat));
  return (t: number) => {
    for (let i = 0; i < n; i++) { const [a, b, c] = seeds[i]; const y = center.y + size.y / 2 - (((t * 9 + c * size.y) % size.y));
      const x = center.x - size.x / 2 + a * size.x + (y - center.y) * 0.25, z = center.z - size.z / 2 + b * size.z;
      pos.set([x, y, z, x - 0.12, y + 0.55, z], i * 6); }
    geo.attributes.position.needsUpdate = true;
  };
}

function buildFreighter(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s; const storm = sky === "storm";
  const bg = { night: 0x060a14, dusk: 0x2a1f35, day: 0x7fa6c9, storm: 0x161b24 }[sky];
  s.background = new THREE.Color(bg); s.fog = new THREE.Fog(bg, 14, 48);
  const geo = new THREE.PlaneGeometry(90, 90, 90, 90); geo.rotateX(-Math.PI / 2); k.disposables.push(geo);
  const sea = new THREE.Mesh(geo, M(storm ? 0x1d3a4f : 0x123049, { roughness: 0.35, metalness: 0.15 })); sea.receiveShadow = true; k.add(sea);
  const base = (geo.attributes.position.array as Float32Array).slice(); const amp = storm ? 0.9 : 0.3;
  const wave = (x: number, z: number, t: number) => amp * (Math.sin(x * 0.32 + t * 1.3) + 0.7 * Math.sin(z * 0.55 - t * 1.0) + 0.35 * Math.sin((x - z) * 0.9 + t * 2.2));
  const ship = lakeFreighter(k); ship.position.set(0, 0, -6); ship.rotation.y = -0.95;   // proa hacia la cámara en diagonal: se ve el barco entero
  // espuma y rociones que rompen sobre la cubierta
  const spray: { m: THREE.Mesh; ph: number; x: number }[] = [];
  const sprayM = M(0xe8eef5, { transparent: true, opacity: 0.85 });
  for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(0.18 + k.r() * 0.22, 0), sprayM); ship.add(m); spray.push({ m, ph: k.r(), x: -6 + k.r() * 13 }); }
  const rainUp = storm ? rain(k, 500, new THREE.Vector3(0, 5, 0), new THREE.Vector3(22, 14, 14)) : null;
  s.add(new THREE.HemisphereLight(0x7f9cd6, 0x050810, storm ? 0.7 : 0.5));
  const key = new THREE.DirectionalLight(0xbfd0ff, storm ? 1.1 : 0.8); key.position.set(8, 14, 6); key.castShadow = true; s.add(key);
  const bolt = new THREE.PointLight(0xdfe8ff, 0, 80, 0.8); bolt.position.set(-10, 18, -20); s.add(bolt);
  const red = new THREE.PointLight(0xff3b30, 0, 10, 1.5); red.position.set(6, 3, -5); s.add(red);
  const pos = geo.attributes.position;
  return { pos: new THREE.Vector3(7.5, 5.5, 13), look: new THREE.Vector3(0.5, 1.2, -5.5),
    update: (t: number) => {
      const a = pos.array as Float32Array;
      for (let i = 0; i < a.length; i += 3) a[i + 1] = wave(base[i], base[i + 2], t);
      pos.needsUpdate = true; geo.computeVertexNormals();
      // cabeceo y balance siguiendo el oleaje bajo proa y popa
      const bowY = wave(3, -1, t), sternY = wave(-3, -11, t);
      ship.position.y = (bowY + sternY) / 2 - 0.15; ship.rotation.z = Math.atan2(bowY - sternY, 12) * 1.4; ship.rotation.x = (storm ? 0.09 : 0.03) * Math.sin(t * 1.1);
      for (const sp of spray) { const c = ((t * 0.7 + sp.ph) % 1); const burst = storm ? Math.max(0, Math.sin((t * 0.9 + sp.ph * 0.3) * Math.PI)) : 0.2;
        sp.m.position.set(sp.x + c * 0.8, 1.2 + c * 2.2 * burst, (sp.ph - 0.5) * 2.4 * (1 + c)); sp.m.scale.setScalar(Math.max(0.01, (1 - c) * burst)); }
      rainUp?.(t);
      bolt.intensity = storm && (t % 3.7 < 0.1 || (t % 3.7 > 0.18 && t % 3.7 < 0.24)) ? 120 : 0;
      red.intensity = p.alert ? 4 + 4 * Math.max(0, Math.sin(t * 7)) : 0;
    } };
}

function buildBridge(k: Kit, sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  s.background = new THREE.Color(0x0b0e14); s.fog = null;
  k.room(0x3b3a36, 0x2b2f36, -3.6);
  // ventanas de proa con mar embravecido
  const { tx: seaTx } = k.canvasTex(1024, 512, (g) => {
    const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, sky === "storm" ? "#1a1f29" : "#0a1020"); gr.addColorStop(0.55, sky === "storm" ? "#3a4150" : "#16264a"); gr.addColorStop(0.56, "#13283a"); gr.addColorStop(1, "#0b1622");
    g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
    for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(220,235,245,${0.15 + k.r() * 0.35})`; const x = k.r() * 1024, y = 290 + k.r() * 200; g.fillRect(x, y, 30 + k.r() * 90, 3 + k.r() * 4); }
  });
  for (const x of [-2.4, 0, 2.4]) {
    const w = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.6), new THREE.MeshBasicMaterial({ map: seaTx, toneMapped: false })); w.position.set(x, 2.7, -3.48); k.add(w);
  }
  for (const x of [-3.5, -1.2, 1.2, 3.5]) k.box(0.2, 1.8, 0.15, M(0x1a1d24), x, 2.7, -3.42);
  k.box(7.4, 0.2, 0.2, M(0x1a1d24), 0, 1.8, -3.42); k.box(7.4, 0.2, 0.2, M(0x1a1d24), 0, 3.6, -3.42);
  const rainUp = sky === "storm" ? rain(k, 220, new THREE.Vector3(0, 2.7, -3.3), new THREE.Vector3(7, 1.8, 0.1)) : null;
  // consola con radar, timón y radio
  k.box(5.6, 1.0, 0.8, M(0x4a5260), 0, 0.5, -2.7);
  const radar = radarScreen(k, false);
  const rs = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.7), radar.mat); rs.position.set(1.6, 1.25, -2.45); rs.rotation.x = -0.6; k.add(rs);
  k.box(1.0, 0.1, 0.8, M(0x2b2f36), 1.6, 1.02, -2.6);
  const wheel = new THREE.Group(); wheel.position.set(0.55, 1.45, -2.15); k.add(wheel);
  wheel.add(new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.04, 6, 20), M(0x6b4423)));
  for (let i = 0; i < 8; i++) { const sp = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.05, 5), M(0x6b4423)); sp.rotation.z = (i * Math.PI) / 8; wheel.add(sp); }
  k.box(0.12, 0.9, 0.12, M(0x2b2f36), 0.55, 0.95, -2.25);
  // capitán de pie con el micrófono de la radio
  const cap = k.person({ x: -0.55, z: -1.3, ry: 0.55, shirt: 0x1f2a44, hair: 0xd8d8d8, face: true });
  const mic = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.16, 0.06), M(0x111111)); mic.position.set(0.18, 2.02, 0.18); cap.add(mic);
  const arm = new THREE.Mesh(new THREE.CapsuleGeometry(0.085, 0.4, 4, 6), M(0x1f2a44)); arm.position.set(0.26, 1.75, 0.12); arm.rotation.x = -0.4; arm.rotation.z = 0.5; cap.add(arm);
  const capHat = new THREE.Mesh(new THREE.CylinderGeometry(0.23, 0.25, 0.12, 12), M(0x1f2a44)); capHat.position.set(0, 2.2, 0.02); cap.add(capHat);
  const cord = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.012, 4, 12, Math.PI), M(0x111111)); cord.position.set(0.5, 1.6, 0.0); cord.rotation.y = 1.2; cap.add(cord);
  s.add(new THREE.HemisphereLight(0x8090b0, 0x141210, 0.6));
  const glow = new THREE.PointLight(0x46ff9a, 5, 3.5, 1.6); glow.position.set(1.6, 1.6, -2.2); s.add(glow);
  const lamp = new THREE.SpotLight(0xffc98a, 26, 8, 0.6, 0.6, 1.4); lamp.position.set(0.2, 4.2, 0.8); lamp.target.position.set(-0.5, 1.5, -1.3); lamp.castShadow = true; s.add(lamp, lamp.target);
  const bolt = new THREE.PointLight(0xdfe8ff, 0, 20, 1); bolt.position.set(0, 4, -6); s.add(bolt);
  const red = new THREE.PointLight(0xff2a1a, 0, 7, 1.5); red.position.set(0, 3.4, -1); s.add(red);
  return { pos: new THREE.Vector3(1.2, 2.4, 3.2), look: new THREE.Vector3(-0.2, 1.8, -2.0), roll: (t: number) => (sky === "storm" ? 0.045 : 0.015) * Math.sin(t * 0.9),
    update: (t: number) => { radar.draw(-1 + t * 2.2, fadeAt(t, p.lost)); wheel.rotation.z = 0.35 * Math.sin(t * 0.8); rainUp?.(t);
      bolt.intensity = sky === "storm" && (t % 3.3 < 0.1 || (t % 3.3 > 0.17 && t % 3.3 < 0.22)) ? 30 : 0;
      red.intensity = p.alert ? 2.5 + 2.5 * Math.max(0, Math.sin(t * 7)) : 0; } };
}

function buildSeabed(k: Kit, _sky: InvSky, p: Inv3DProps) {
  const s = k.s;
  s.background = new THREE.Color(0x05203a); s.fog = new THREE.FogExp2(0x05203a, 0.05);
  const geo = new THREE.PlaneGeometry(60, 60, 40, 40); geo.rotateX(-Math.PI / 2); k.disposables.push(geo);
  const a = geo.attributes.position.array as Float32Array; for (let i = 0; i < a.length; i += 3) a[i + 1] = 0.25 * Math.sin(a[i] * 0.4) * Math.cos(a[i + 2] * 0.3) + 0.1 * k.r();
  geo.computeVertexNormals();
  k.add(new THREE.Mesh(geo, M(0x4a4a3a)));
  // dos mitades: proa derecha y popa volcada a cierta distancia
  const bow = lakeFreighter(k); bow.scale.setScalar(0.8); bow.position.set(2.5, 0.9, -5); bow.rotation.set(0.08, -0.5, 0.1);
  bow.children.forEach((c) => { if (c.position.x < -1) c.visible = false; });
  const sternG = lakeFreighter(k); sternG.scale.setScalar(0.8); sternG.position.set(-4, 1.1, -9); sternG.rotation.set(Math.PI, 0.6, 0.15);
  sternG.children.forEach((c) => { if (c.position.x > -1) c.visible = false; });
  for (let i = 0; i < 14; i++) { const d = k.box(0.3 + k.r() * 0.6, 0.1, 0.3 + k.r() * 0.5, M(0x3a2a24), -3 + k.r() * 7, 0.1, -9 + k.r() * 7); d.rotation.y = k.r() * 3; }
  // haces de luz desde la superficie y partículas en suspensión
  const shafts: THREE.Mesh[] = [];
  for (let i = 0; i < 4; i++) { const sg = new THREE.ConeGeometry(1.2, 18, 12, 1, true); sg.translate(0, -9, 0); k.disposables.push(sg);
    const m = new THREE.Mesh(sg, new THREE.MeshBasicMaterial({ color: 0x7fb4d6, transparent: true, opacity: 0.05, depthWrite: false, side: THREE.DoubleSide })); m.position.set(-4 + i * 3, 14, -6 + (i % 2) * 2); m.rotation.z = 0.15; k.add(m); shafts.push(m); }
  const n = 300, pp = new Float32Array(n * 3); for (let i = 0; i < n; i++) pp.set([-8 + k.r() * 16, k.r() * 7, -12 + k.r() * 16], i * 3);
  const pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(pp, 3)); k.disposables.push(pg);
  const pts = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xbfd8e8, size: 0.05, transparent: true, opacity: 0.6 })); k.add(pts);
  s.add(new THREE.HemisphereLight(0x6f9fc8, 0x0a1018, 1.2));
  const top = new THREE.DirectionalLight(0x9cc8e8, 1.6); top.position.set(0, 20, 0); s.add(top);
  const rov = new THREE.SpotLight(0xfff3d6, 140, 22, 0.4, 0.5, 1.2); rov.position.set(4, 3, 3); rov.target.position.set(1.5, 0.8, -5); s.add(rov, rov.target);
  const red = new THREE.PointLight(0xff3b30, 0, 8, 1.5); red.position.set(1, 2, -4); s.add(red);
  return { pos: new THREE.Vector3(4.5, 3.2, 6.5), look: new THREE.Vector3(-0.5, 0.8, -6.5),
    update: (t: number) => { pts.position.y = 0.15 * Math.sin(t * 0.4); pts.rotation.y = t * 0.01; shafts.forEach((m, i) => { (m.material as THREE.MeshBasicMaterial).opacity = 0.04 + 0.025 * Math.sin(t * 0.7 + i); });
      rov.target.position.set(1.5 + 1.5 * Math.sin(t * 0.35), 0.8, -5 - 1.5 * Math.cos(t * 0.3)); red.intensity = p.alert ? 2 + 2 * Math.max(0, Math.sin(t * 7)) : 0; } };
}

const BUILDERS: Record<InvSet, (k: Kit, sky: InvSky, p: Inv3DProps) => { pos: THREE.Vector3; look: THREE.Vector3; update: (t: number) => void; roll?: (t: number) => number }> = {
  atc: buildAtc, desk: buildDesk, cockpit: buildCockpit, ocean: buildOcean, hangar: buildHangar, freighter: buildFreighter, bridge: buildBridge, seabed: buildSeabed,
};

function build(p: Inv3DProps): Built {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x070b16); scene.fog = new THREE.Fog(0x070b16, 9, 22);
  const k = new Kit(scene, hash(p.uid + p.set));
  const sky = p.sky ?? "night";
  const b = BUILDERS[p.set](k, sky, p);
  const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 120);
  return { scene, camera, base: { pos: b.pos, look: b.look }, update: b.update, roll: b.roll,
    dispose: () => { scene.traverse((o) => { const m = o as THREE.Mesh; if (m.geometry) m.geometry.dispose(); const mat = m.material as THREE.Material | THREE.Material[] | undefined; if (Array.isArray(mat)) mat.forEach((x) => x.dispose()); else mat?.dispose(); }); k.disposables.forEach((d) => d.dispose()); } };
}

function placeCamera(b: Built, cam: InvCam, t: number, dur: number) {
  const k = Math.min(1, t / Math.max(0.5, dur)); const e = 1 - Math.pow(1 - k, 2);
  const { pos, look } = b.base; const c = b.camera;
  if (cam === "orbit") {
    const off = pos.clone().sub(look); const a = (-0.2 + 0.4 * e); off.applyAxisAngle(new THREE.Vector3(0, 1, 0), a); c.position.copy(look).add(off.multiplyScalar(1 - 0.12 * e));
  } else if (cam === "drift") {
    c.position.set(pos.x - 1.2 + 2.4 * e, pos.y, pos.z - 0.4 * e);
  } else if (cam === "still") {
    c.position.copy(pos);
  } else {   // push: acercamiento lento hacia el foco
    c.position.copy(pos.clone().lerp(look, 0.32 * e));
  }
  c.position.y += 0.03 * Math.sin(t * 1.7); c.position.x += 0.02 * Math.sin(t * 1.1);   // cámara en mano, muy suave
  c.lookAt(look);
  if (b.roll) c.rotateZ(b.roll(t));   // el barco se balancea: la cámara va a bordo
}

/** Decorado 3D a pantalla completa. Se dibuja de forma síncrona en cada fotograma (preserveDrawingBuffer para la captura). */
export const Inv3D: React.FC<Inv3DProps> = (p) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const rRef = useRef<THREE.WebGLRenderer | null>(null);
  const built = useMemo(() => build(p), [p.set, p.sky, p.uid, p.alert, p.lost]);   // eslint-disable-line react-hooks/exhaustive-deps
  useLayoutEffect(() => () => built.dispose(), [built]);
  useLayoutEffect(() => () => { rRef.current?.dispose(); rRef.current = null; }, []);
  useLayoutEffect(() => {
    if (!ref.current) return;
    if (!rRef.current) {
      const r = new THREE.WebGLRenderer({ canvas: ref.current, antialias: true, preserveDrawingBuffer: true });
      r.setSize(W, H, false); r.setPixelRatio(1); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
      r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.15; rRef.current = r;
    }
    built.update(p.t); placeCamera(built, p.cam ?? "push", p.t, p.dur); rRef.current.render(built.scene, built.camera);
  });
  return <canvas ref={ref} width={W} height={H} style={{ position: "absolute", inset: 0, width: W, height: H, filter: p.dim ? `blur(${8 * p.dim}px) brightness(${1 - 0.65 * p.dim})` : undefined }} />;
};
