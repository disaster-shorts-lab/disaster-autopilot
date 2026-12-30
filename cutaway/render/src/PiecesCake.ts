/** TARTA GRATIS (réplica del 30-12-2026, vídeo de referencia de Luis): el restaurante con su neón y el cartel FREE CAKE (cambia de color y de nombre en cada sitio), la tarta con velas de verdad, la de cien velas,
 *  la bombona de oxígeno, el fogonazo, la pila de platos y el jardín de la fiesta. Metros; de frente es +z. */
import * as THREE from "three";
import { BEAT, when } from "./Beat";
import { key } from "./Pieces24";
import { cut, face, pipe, rod, tint, turn } from "./Pieces7";
import { drawn, inked } from "./Props28";
import { puff } from "./FxShapes";

/* eslint-disable @typescript-eslint/no-explicit-any */
type O = Record<string, any>;
const PI = Math.PI, INK = 0x23252c, WHITE = 0xffffff, STEEL = 0xc2c8d2, RED = 0xd6303a, GOLD = 0xffc23a, PINK = 0xff8ab8, CREAM = 0xfff4e4;
const num = (c: any, d: number) => (c === undefined ? d : typeof c === "string" ? parseInt(c.replace("#", ""), 16) : c), cl = (v: number) => Math.min(1, Math.max(0, v)), rnd = (n: number) => { const x = Math.sin(n * 91.3458 + 47.17) * 47453.5453; return x - Math.floor(x); };
const glow = (c: number) => new THREE.MeshBasicMaterial({ color: c, toneMapped: false });
/** Llama de vela que tiembla; `v` 0–1 encendida. */
function flame(k: O, g: O, x: number, y: number, z: number, s: number, i: number, v: () => number) { const q = k.group(x, y, z, g), a = new THREE.Mesh(new THREE.SphereGeometry(0.03 * s, 10, 8), glow(0xff9a2a)), b = new THREE.Mesh(new THREE.SphereGeometry(0.017 * s, 8, 6), glow(0xfff0a0)); a.scale.set(0.8, 1.7, 0.8); a.position.y = 0.04 * s; b.scale.set(0.8, 1.5, 0.8); b.position.set(0, 0.028 * s, 0.016 * s); [a, b].forEach((m) => { m.userData.noInk = true; q.add(m); }); k.ups.push((t: number) => { const u = v(); q.visible = u > 0.02; q.scale.set(u, u * (1 + 0.22 * Math.sin(t * 13 + i * 2.1)), u); q.rotation.z = 0.14 * Math.sin(t * 7 + i * 1.7); }); }

/** RESTAURANTE por dentro: pared (`wall` brick | tile | plain, color `c`), banco corrido, neón con el nombre, cartel FREE CAKE ON YOUR BIRTHDAY y mesa delante (borde a 0,78 m, z +0,25). Quien se sienta va en z −0,45. */
export function cakeDiner(k: O, g: O, o: O) {
  const c = num(o.c, 0xa8523a), b = num(o.booth, RED), w = 6; k.box(w, 3.8, 0.12, c, 0, 1.9, -1.9, 0.01, g);
  if (o.wall === "tile") for (let r = 0; r < 9; r++) for (let j = 0; j < 14; j++) { if ((r + j) % 2) k.box(0.4, 0.4, 0.012, tint(c, 0.94), -w / 2 + 0.22 + j * 0.43, 0.24 + r * 0.43, -1.835, 0.02, g); } else if (o.wall !== "plain") for (let r = 0; r < 15; r++) for (let j = 0; j < 11; j++) if (rnd(r * 17 + j) > 0.45) k.box(0.5, 0.2, 0.014, tint(c, 0.86 + 0.3 * rnd(r * 5 + j * 3)), -w / 2 + 0.2 + j * 0.56 + (r % 2) * 0.28, 0.14 + r * 0.25, -1.835, 0.02, g);
  k.box(w - 0.4, 1.12, 0.26, b, 0, 0.72, -1.05, 0.1, g); for (let i = 0; i < 9; i++) { k.box(0.03, 0.9, 0.02, tint(b, 0.8), -2.4 + i * 0.6, 0.78, -0.915, 0.006, g); k.ball(0.022, GOLD, -2.1 + i * 0.6, 1.0, -0.915, g); } k.box(w - 0.4, 0.42, 0.62, tint(b, 0.92), 0, 0.25, -0.72, 0.1, g); k.box(w - 0.38, 0.05, 0.3, GOLD, 0, 1.3, -1.05, 0.02, g);
  const N = String(o.name ?? "RICO'S"), nx = o.nx ?? 0.42, ny = o.ny ?? 2.95; k.box(0.42 * N.length + 0.3, 0.74, 0.08, 0x2a2030, nx, ny, -1.8, 0.08, g); const m = drawn(g, 0.42 * N.length + 0.1, 0.62, nx, ny, -1.752, (x, W, H) => { x.clearRect(0, 0, W, H); x.font = `900 ${H * 0.62}px Montserrat, Arial`; x.textAlign = "center"; x.textBaseline = "middle";  x.fillStyle = String(o.neon ?? "#ffd23a"); x.fillText(N, W / 2, H / 2, W * 0.94); }); void m;
  const px = o.px ?? -0.98, P = k.group(px, 2.18, -1.8, g); k.box(0.86, 1.12, 0.05, 0x8a5a34, 0, 0, 0, 0.02, P); const pp = drawn(P, 0.76, 1.02, 0, 0, 0.032, (x, W, H) => { x.fillStyle = "#fff6e0"; x.fillRect(0, 0, W, H); x.fillStyle = "#d6303a"; x.font = `900 ${H * 0.2}px Montserrat, Arial`; x.textAlign = "center"; x.fillText("FREE", W / 2, H * 0.23, W * 0.9); x.fillText("CAKE", W / 2, H * 0.43, W * 0.9); x.fillStyle = "#ff8ab8"; x.fillRect(W * 0.24, H * 0.62, W * 0.52, H * 0.15); x.fillStyle = "#fff"; x.fillRect(W * 0.24, H * 0.58, W * 0.52, H * 0.06); x.fillStyle = "#ffc23a"; x.fillRect(W * 0.48, H * 0.49, W * 0.04, H * 0.09); x.fillStyle = "#23252c"; x.font = `800 ${H * 0.075}px Montserrat, Arial`; x.fillText("ON YOUR BIRTHDAY", W / 2, H * 0.9, W * 0.9); }); (pp.material as O).transparent = false;
  if (o.table !== false) { k.box(2.3, 0.07, 0.86, num(o.top, 0x9a5a34), 0, 0.76, 0.22, 0.03, g); k.box(2.32, 0.03, 0.88, GOLD, 0, 0.725, 0.22, 0.01, g); k.cyl(0.06, 0.06, 0.7, INK, 0, 0.37, 0.22, g, 12); k.cyl(0.34, 0.38, 0.05, INK, 0, 0.03, 0.22, g, 20); k.cyl(0.036, 0.042, 0.19, RED, 0.92, 0.89, 0.05, g, 12); k.cyl(0.036, 0.042, 0.19, GOLD, 1.02, 0.89, 0.1, g, 12); }
  const L = k.group(0, 3.3, 0.1, g); rod(k, L, [0, 0.5, 0], [0, 0.1, 0], 0.012, INK); turn(k, L, [[0.05, 0.12], [0.34, -0.1], [0.32, -0.12], [0, 0.06]], num(o.lamp, GOLD), 0, 0, 0, 22);
}

/** TARTA DE CUMPLEAÑOS con `n` velas: `s` tamaño (1 = 34 cm), `c` color, `lit` clave 0–1, `t` letra. `bite`: le falta un trozo. */
export function candleCake(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g), c = num(o.c, PINK), n = o.n ?? 1; q.scale.setScalar(o.s ?? 1); k.cyl(0.25, 0.2, 0.025, WHITE, 0, 0.012, 0, q, 30); k.cyl(0.18, 0.18, 0.16, CREAM, 0, 0.105, 0, q, 30); k.cyl(0.186, 0.186, 0.05, c, 0, 0.175, 0, q, 30); for (let i = 0; i < 12; i++) { const a = (i * PI) / 6; k.ball(0.028, c, 0.182 * Math.cos(a), 0.145 - 0.014 * (i % 2), 0.182 * Math.sin(a), q).scale.y = 1.5; k.ball(0.024, i % 2 ? RED : WHITE, 0.14 * Math.cos(a + 0.2), 0.212, 0.14 * Math.sin(a + 0.2), q); }
  for (let i = 0; i < n; i++) { const a = i * 2.4, r = n === 1 ? 0 : 0.09, x = r * Math.cos(a), z = r * Math.sin(a); k.cyl(0.012, 0.012, 0.12, [0x4ab0f0, 0x6ad07a, GOLD][i % 3], x, 0.26, z, q, 10); flame(k, q, x, 0.325, z, 1.1, i, () => key(o.lit, 1)); }
}
/** LA TARTA DE CIEN VELAS: tres pisos sobre una carretilla, dos metros de ancho, con el 100 delante. `lit` clave 0–1. */
export function hundredCake(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g); q.scale.setScalar(o.s ?? 1); k.box(2.1, 0.1, 1.5, 0xa8703e, 0, 0.32, 0, 0.03, q); [-0.8, 0.8].forEach((x) => { const w = k.cyl(0.2, 0.2, 0.1, INK, x, 0.2, 0.7, q, 18); w.rotation.x = PI / 2; const w2 = k.cyl(0.08, 0.08, 0.12, STEEL, x, 0.2, 0.7, q, 12); w2.rotation.x = PI / 2; });
  ([[0.86, 0.38, 0.4], [0.62, 0.32, 0.78], [0.38, 0.28, 1.1]] as [number, number, number][]).forEach(([r, h, y], j) => { k.cyl(r, r, h, j % 2 ? CREAM : PINK, 0, y + h / 2, 0, q, 40); const n = Math.round(r * 26); for (let i = 0; i < n; i++) { const a = (i / n) * PI * 2; const d = k.ball(0.06, j % 2 ? PINK : WHITE, r * Math.cos(a), y + h - 0.04 - 0.03 * (i % 2), r * Math.sin(a), q); d.scale.y = 1.5; } });
  inked(q, ["100"], 0.7, 0.32, 0, 0.6, 0.865, "#ffffff"); const C: [number, number, number][] = []; for (let i = 0; i < 26; i++) { const a = (i / 26) * PI * 2; C.push([0.75 * Math.cos(a), 0.78, 0.75 * Math.sin(a)]); } for (let i = 0; i < 18; i++) { const a = (i / 18) * PI * 2 + 0.1; C.push([0.51 * Math.cos(a), 1.1, 0.51 * Math.sin(a)]); } for (let i = 0; i < 16; i++) { const a = i * 2.4, r = 0.31 * Math.sqrt((i + 0.5) / 16); C.push([r * Math.cos(a), 1.38, r * Math.sin(a)]); }
  C.forEach(([x, y, z], i) => { k.cyl(0.014, 0.014, 0.17, [0x4ab0f0, 0x6ad07a, GOLD, 0xb07ae0][i % 4], x, y + 0.085, z, q, 8); flame(k, q, x, y + 0.175, z, 1.6, i, () => key(o.lit, 1)); });
}
/** BOMBONA DE OXÍGENO verde con ruedas, manómetro y mascarilla; `blow` marca: suelta el chorro hacia +x. */
export function oxyTank(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g); q.scale.setScalar(o.s ?? 1); k.cyl(0.13, 0.13, 0.7, 0x2f9a55, 0, 0.45, 0, q, 22); k.ball(0.13, 0x2f9a55, 0, 0.8, 0, q); k.cyl(0.05, 0.05, 0.1, STEEL, 0, 0.96, 0, q, 12); face(k, q, 0.055, 0.03, WHITE, 0.08, 0.98, 0.04); k.box(0.012, 0.04, 0.01, RED, 0.08, 0.99, 0.06, 0.002, q); inked(q, ["O2"], 0.2, 0.17, 0, 0.55, 0.135, "#ffffff"); [-0.12, 0.12].forEach((x) => { const w = k.cyl(0.075, 0.075, 0.04, INK, x, 0.075, -0.08, q, 16); w.rotation.z = PI / 2; }); pipe(k, q, [[0, 1.0, 0], [0.12, 1.12, 0.05], [0.24, 1.0, 0.08]], 0.014, 0xdfe6ee, 14);
  const J = [...Array(9)].map((_, i) => puff(q, i, 0.07, 0xe8f8ff, 0.5)); k.ups.push((t: number) => { const u = o.blow === undefined ? -1 : BEAT.bt - when(o.blow); J.forEach((m, i) => { const v = (((t * 2.6 + i / 9) % 1) + 1) % 1; m.visible = u > 0; m.position.set(0.28 + 1.3 * v, 1.0 + 0.12 * Math.sin(i * 3) * v, 0.08); m.scale.setScalar(0.5 + 1.8 * v); }); });
}
/** EL FOGONAZO: bola de fuego que lo llena todo desde `at` y se queda en humo. `s` tamaño. */
export function cakeBoom(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g), C = [0xfff0a0, 0xffc23a, 0xff8a2a, 0xe0482a, 0x6a6470], P = [...Array(26)].map((_, i) => puff(q, i, 0.5, C[i % 5], i % 5 === 4 ? 0.1 : 0.7)), S = o.s ?? 1, B = [...Array(14)].map((_, i) => k.box(0.09, 0.09, 0.09, [PINK, CREAM, RED][i % 3], 0, 0, 0, 0.02, q));
  k.ups.push(() => { const u = BEAT.bt - when(o.at ?? 0); q.visible = u > 0; P.forEach((m, i) => { const a = i * 2.4, r = (0.3 + 1.5 * rnd(i)) * (1 - Math.exp(-u * 6)) * S, smoke = i % 5 === 4; m.position.set(r * Math.cos(a), 0.3 * S + r * 0.9 * Math.abs(Math.sin(a * 1.3)) + (smoke ? 0.5 * u : 0.1 * u), 0.4 * r * Math.sin(a) + 0.3); m.scale.setScalar(Math.max(0.01, S * (0.6 + 0.9 * rnd(i * 3)) * Math.min(1, u * 9) * (smoke ? 0.55 * cl(u * 2) : Math.max(0, 1 - u / 1.6)))); }); B.forEach((m, i) => { const a = i * 1.7, v = 2.4 + 2 * rnd(i); m.position.set(Math.cos(a) * v * u * S, 0.6 + (3 + rnd(i * 5) * 2) * u - 5 * u * u, 0.5 + 0.8 * Math.sin(a) * u); m.rotation.set(u * 9 + i, u * 7, i); m.visible = m.position.y > 0; }); });
}
/** PILA DE PLATOS: `n` platos, se tambalea. */
export function plateStack(k: O, g: O, o: O) { const n = o.n ?? 14, q = k.group(0, 0, 0, g); for (let i = 0; i < n; i++) { const p = k.cyl(0.15, 0.11, 0.022, i % 2 ? WHITE : 0xeef0f4, 0.012 * Math.sin(i * 2.3), 0.015 + i * 0.03, 0.01 * Math.cos(i * 1.9), q, 24); void p; } k.ups.push((t: number) => { q.rotation.z = 0.025 * Math.sin(t * 2.1 + n); }); }
/** EL PORCHE DE LA FIESTA: casa verde con porche, pancarta HAPPY 100TH / WHAT'S-HIS-NAME, globos y bombillas. `burnt`: chamuscada, con humo. */
export function partyHouse(k: O, g: O, o: O) {
  const B = !!o.burnt, c = B ? 0x5a5a56 : 0xb8c88a, W = B ? 0x8a8680 : WHITE; k.box(8, 4.6, 0.3, c, 0, 2.3, -2.6, 0.02, g); for (let i = 1; i < 16; i++) k.box(8, 0.025, 0.02, tint(c, 0.85), 0, i * 0.29, -2.44, 0, g); k.box(1.1, 2.3, 0.1, B ? 0x4a2a2a : RED, 1.5, 1.3, -2.4, 0.03, g); k.ball(0.05, GOLD, 1.1, 1.25, -2.32, g); k.box(1.5, 1.4, 0.08, W, -1.5, 1.75, -2.42, 0.03, g); k.box(1.3, 1.2, 0.03, B ? 0x2a2a30 : 0xbfe8f8, -1.5, 1.75, -2.37, 0.02, g); k.box(0.05, 1.2, 0.03, W, -1.5, 1.75, -2.35, 0, g); k.box(1.3, 0.05, 0.03, W, -1.5, 1.75, -2.35, 0, g);
  k.box(8, 0.18, 1.6, B ? 0x4a4038 : 0xb08a5a, 0, 0.09, -1.75, 0.02, g); [-3.4, -0.2, 3.2].forEach((x) => k.box(0.14, 3.1, 0.14, W, x, 1.7, -1.05, 0.02, g)); k.box(8.4, 0.2, 1.9, B ? 0x3a3a40 : 0x8a4a3a, 0, 3.32, -1.7, 0.04, g);
  if (o.plain) return; const T = k.group(0, 2.82, -0.92, g); T.rotation.z = B ? -0.14 : 0; k.box(3.5, 0.78, 0.03, B ? 0xc8bca0 : 0xfffaf0, 0, 0, 0, 0.02, T); inked(T, ["HAPPY 100TH", "WHAT'S-HIS-NAME"], 3.2, 0.66, 0, 0, 0.022, B ? "#4a3a34" : "#d6303a"); for (let i = 0; i < 12; i++) k.ball(0.035, [RED, GOLD, 0x4ab0f0][i % 3], -1.68 + i * 0.305, 0.43, 0.01, T);
  if (!B) [[-2.2, 0], [2.25, 1]].forEach(([x, j]) => [0, 1, 2].forEach((i) => { const b = k.group(x + 0.24 * (i - 1), 1.9 + 0.22 * (i % 2), -0.8, g); k.ball(0.19, [RED, GOLD, 0x4ab0f0, 0x6ad07a][(i + (j as number)) % 4], 0, 0, 0, b).scale.y = 1.2; rod(k, b, [0, -0.22, 0], [-0.24 * (i - 1), -1.3, 0], 0.006, INK, 0); k.ups.push((t: number) => { b.rotation.z = 0.08 * Math.sin(t * 1.4 + i); }); }));
}
