/** EL JUICIO DE LA OCA (réplica del 29-12-2026, vídeo de referencia de Luis): la oca con corbata que es el cliente (grazna, se come al testigo, abraza, da la bolsa y conduce),
 *  la barra de pan en el estrado, el estrado y la tribuna del jurado, la tele con el vídeo del atraco, la bolsa del dinero, el mazo que se parte, el zapato que vuela y el
 *  descapotable de la huida. Mismas reglas que Pieces29.ts: metros, de frente es +z, todo es función del reloj del plano (`BEAT.bt`) y las marcas se leen con `when()` o `key()`. */
import * as THREE from "three";
import { BEAT, when } from "./Beat";
import { acts, still } from "./Beast";
import { key } from "./Pieces24";
import { cut, rod, tint } from "./Pieces7";
import { drawn, inked } from "./Props28";

/* eslint-disable @typescript-eslint/no-explicit-any */
type O = Record<string, any>;
const PI = Math.PI, INK = 0x1d1d22, WHITE = 0xffffff, OR = 0xf08a2a, WOOD = 0x8a5a30, WOOD2 = 0x6a3a1e, GOLD = 0xffc23a, GREEN = 0x3f9a55, RED = 0xd6262e;
const cl = (v: number) => Math.min(1, Math.max(0, v)), sm = (v: number) => { const u = cl(v); return u * u * (3 - 2 * u); };
const num = (c: any, d: number) => (c === undefined ? d : typeof c === "string" ? parseInt(c.replace("#", ""), 16) : c);
/** Golpe que sube y se apaga: 0 → 1 → 0 en `T` segundos desde la marca (o la mayor de una lista de marcas). */
const hit = (at: any, T: number) => { if (at === undefined) return 0; let v = 0; (Array.isArray(at) ? at : [at]).forEach((a) => { const u = (BEAT.bt - when(a)) / T; if (u > 0 && u < 1) v = Math.max(v, Math.sin(u * PI)); }); return v; };

/** LA OCA CLIENTE. `s` tamaño (1 = 1,05 m con el cuello estirado); `tie` color; `mask` antifaz de atracador; `honk` marca o marcas: grazna con el cuello tieso y el pico abierto;
 *  `eat` [marca, dx, dy, dz]: lanza el cuello a ese punto y cierra el pico; `hug` clave 0–1: abre las alas hacia delante; `look` clave: giro de la cabeza (rad); `flap` clave 0–1;
 *  `bag` clave 0–1: saca la bolsa del dinero de debajo del ala; `drive`: alas al volante; `chew` marca: mastica 1,2 s. Devuelve el grupo. */
export function courtGoose(k: O, g: O, o: O) {
  const s = o.s ?? 1, q = k.group(0, 0, 0, g), tc = num(o.tie, RED), i = o.i ?? 0; q.scale.setScalar(s);
  [-0.1, 0.1].forEach((d) => { rod(k, q, [d, 0.03, 0.02], [d, 0.26, 0], 0.026, OR); cut(k, q, [[-0.09, -0.06], [0.09, -0.06], [0.035, 0.1], [-0.035, 0.1]], 0.035, OR, d, 0.035, 0.05).rotation.x = PI / 2; });
  const b = k.group(0, 0.52, -0.04, q), bd = k.ball(0.36, WHITE, 0, 0, 0, b); bd.scale.set(0.95, 0.88, 1.18); const tl = k.ball(0.16, 0xeef1f6, 0, 0.12, -0.4, b); tl.scale.set(0.8, 0.6, 1.2);
  const W = [-1, 1].map((d) => { const p = k.group(d * 0.3, 0.14, 0.02, b), w = k.ball(0.27, 0xe6eaf0, 0, -0.16, -0.05, p); w.scale.set(0.3, 0.8, 1.12); [0, 1, 2].forEach((j) => { const f = k.ball(0.07, 0xd8dde6, 0, -0.34 - 0.03 * j, -0.2 + 0.11 * j, p); f.scale.set(0.3, 1, 0.7); }); return p; });
  const n0 = k.group(0, 0.2, 0.2, b), s0 = k.cyl(0.085, 0.1, 0.27, WHITE, 0, 0.135, 0, n0, 14), n1 = k.group(0, 0.25, 0, n0), s1 = k.cyl(0.078, 0.085, 0.25, WHITE, 0, 0.125, 0, n1, 14); k.ball(0.09, WHITE, 0, 0, 0, n1); void s0; void s1;
  const h = k.group(0, 0.27, 0.02, n1); k.ball(0.155, WHITE, 0, 0, 0, h).scale.set(0.95, 0.95, 1.08);
  const up = cut(k, h, [[-0.08, 0], [0.08, 0], [0.048, 0.26], [-0.048, 0.26]], 0.05, OR, 0, -0.01, 0.1); up.rotation.x = PI / 2; const lo = cut(k, h, [[-0.064, 0], [0.064, 0], [0.038, 0.22], [-0.038, 0.22]], 0.035, tint(OR, 0.8), 0, -0.06, 0.1); lo.rotation.x = PI / 2;
  const E = [-1, 1].map((d) => { const e = k.group(d * 0.072, 0.05, 0.125, h); k.ball(0.05, WHITE, 0, 0, 0, e).scale.z = 0.5; k.ball(0.028, INK, 0, 0, 0.02, e); k.ball(0.009, WHITE, 0.01, 0.012, 0.045, e); return e; });
  if (o.mask) { k.box(0.34, 0.085, 0.05, INK, 0, 0.05, 0.11, 0.03, h); E.forEach((e) => { e.position.z = 0.15; }); }
  if (o.tie !== false) { const t = cut(k, b, [[-0.04, 0.09], [0.04, 0.09], [0.07, -0.16], [0, -0.24], [-0.07, -0.16]], 0.03, tc, 0, 0.1, 0.4); t.rotation.x = 0.14; k.box(0.1, 0.07, 0.05, tint(tc, 0.8), 0, 0.2, 0.39, 0.02, b); k.box(0.3, 0.05, 0.3, WHITE, 0, 0.24, 0.2, 0.02, b).rotation.x = 0.3; }
  const bagG = k.group(0.36, 0.0, 0.22, b); if (o.bag !== undefined) moneyBag(k, bagG, { s: 0.55 }); bagG.visible = o.bag !== undefined;
  const R = [0, 1, 2].map((j) => { const m = new THREE.Mesh(new THREE.TorusGeometry(0.1 + 0.07 * j, 0.016, 8, 26, PI * 0.6), new THREE.MeshBasicMaterial({ color: 0xffd23a })); m.rotation.z = PI * 0.2; m.userData.noInk = true; h.add(m); m.visible = false; return m; });
  acts(k, h, { nose: "z", temper: "bird", seed: 23 + i * 7 });
  const eat = o.eat as [any, number, number, number] | undefined;
  k.ups.push((t: number) => {
    const hk = hit(o.honk, 0.55), hg = key(o.hug, 0), fl = key(o.flap, 0), bg = key(o.bag, 0), st = still(), ch = o.chew === undefined ? 0 : cl(1 - Math.abs((BEAT.bt - when(o.chew)) / 1.2 - 0.5) * 2) > 0 ? 1 : 0;
    let lun = 0, ex = 0, ey = 0; if (eat) { const u = (BEAT.bt - when(eat[0])) / 0.42; lun = u > 0 && u < 1 ? Math.sin(u * PI) : 0; ex = Math.atan2(eat[1], Math.max(0.2, eat[3])); ey = eat[2]; }
    n0.rotation.x = st * 0.05 * Math.sin(t * 2.4 + i) + lun * (0.95 - 0.5 * ey) - hk * 0.18 + (o.drive ? 0.12 : 0); n0.rotation.z = st * 0.06 * Math.sin(t * 1.8 + i * 2) - lun * ex * 0.7; n1.rotation.x = lun * 0.5 + hk * 0.1; n0.scale.y = 1 + 0.55 * lun + 0.22 * hk; n1.scale.y = 1 + 0.45 * lun + 0.18 * hk;
    h.rotation.y = key(o.look, 0) + (ch ? 0.1 * Math.sin(t * 14) : 0); const open = Math.max(hk, lun > 0.2 && lun < 0.85 ? 1 : 0, ch * Math.max(0, Math.sin(t * 15))); lo.rotation.x = PI / 2 + 0.75 * open; up.rotation.x = PI / 2 - 0.18 * open; h.rotation.x = -0.3 * hk;
    b.position.x = hk * 0.02 * Math.sin(t * 70); b.rotation.x = -0.12 * hk + (o.drive ? 0.1 : 0); b.position.y = 0.52 + 0.03 * fl * Math.abs(Math.sin(t * 11));
    W.forEach((p, j) => { const d = j ? 1 : -1; p.rotation.z = d * (0.08 + 1.25 * hg + 0.9 * fl * Math.abs(Math.sin(t * 11)) + 0.5 * hk + (o.drive ? 0.55 : 0) + (j && bg ? 0.5 * bg : 0)); p.rotation.x = -(1.0 * hg + (o.drive ? 1.15 : 0) + (j && bg ? 0.9 * bg : 0)); });
    bagG.position.set(0.36 - 0.02 * bg, 0.0 + 0.1 * bg, 0.22 + 0.34 * sm(bg)); bagG.scale.setScalar(0.2 + 0.8 * sm(bg));
    R.forEach((m, j) => { const u = hk > 0 ? (((BEAT.bt * 3.2 + j / 3) % 1) + 1) % 1 : 0; m.visible = hk > 0.05; m.position.set(0.12 + 0.3 * u, 0.02 + 0.22 * u, 0.26 + 0.2 * u); m.scale.setScalar(0.7 + 0.9 * u); });
    E.forEach((e) => e.scale.setScalar((o.eye ?? 1) * (1 + 0.5 * hk + 0.35 * lun)));
  });
  return q;
}

/** BARRA DE PAN (el testigo). `gone` marca: desaparece de un bocado y saltan las migas. `plate`: plaquita WITNESS delante. */
export function breadLoaf(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g), C = 0xd49a50, l = k.group(0, 0.13, 0, q); const m = k.box(0.56, 0.24, 0.24, C, 0, 0, 0, 0.11, l); void m; k.box(0.5, 0.07, 0.2, 0xecc27a, 0, 0.1, 0, 0.035, l); [-0.16, 0, 0.16].forEach((x) => { const c = k.box(0.03, 0.03, 0.2, 0xf4d49a, x, 0.135, 0, 0.012, l); c.rotation.y = 0.5; });
  [-0.1, 0.1].forEach((x) => { k.ball(0.022, INK, x, 0.0, 0.125, l); }); k.box(0.07, 0.014, 0.01, INK, 0, -0.055, 0.125, 0.004, l);
  if (o.plate !== false) { k.box(0.5, 0.13, 0.03, 0x2a2d36, 0, -0.13, 0.2, 0.01, q); inked(q, [String(o.text ?? "WITNESS")], 0.44, 0.09, 0, -0.13, 0.222, "#ffd23a"); }
  const B = [...Array(10)].map((_, j) => { const c = k.ball(0.025 + 0.012 * (j % 3), j % 2 ? C : 0xf4d49a, 0, 0.13, 0, q); c.visible = false; return c; });
  k.ups.push((t: number) => { const u = o.gone === undefined ? -1 : (BEAT.bt - when(o.gone)) / 0.7; l.visible = u < 0.02; l.rotation.z = u < 0 ? 0.02 * Math.sin(t * 1.3) : 0; B.forEach((c, j) => { c.visible = u > 0 && u < 1; const a = j * 0.63; c.position.set(Math.cos(a) * 0.55 * u, 0.13 + 0.9 * u - 1.7 * u * u + 0.1 * (j % 3), Math.sin(a) * 0.3 * u + 0.1); }); });
}

/** ESTRADO DEL TESTIGO: cajón de madera con repisa y micrófono; quien declara va dentro o encima (la repisa queda a 1,08 m). */
export function witnessStand(k: O, g: O, o: O) {
  const w = o.w ?? 1.15; k.box(w, 1.0, 0.1, WOOD2, 0, 0.5, 0.4, 0.03, g); [-1, 1].forEach((d) => k.box(0.1, 1.0, 0.8, WOOD2, d * (w / 2 - 0.05), 0.5, 0, 0.03, g)); k.box(w + 0.12, 0.08, 0.36, WOOD, 0, 1.04, 0.36, 0.03, g); k.box(w - 0.2, 0.5, 0.03, tint(WOOD2, 1.2), 0, 0.5, 0.455, 0.02, g);
  k.box(w, 0.12, 0.8, tint(WOOD2, 0.8), 0, 0.06, 0, 0.02, g); rod(k, g, [0.34, 1.08, 0.36], [0.3, 1.3, 0.3], 0.012, INK); k.ball(0.04, 0x3a3f4a, 0.3, 1.32, 0.29, g); if (o.seat) k.box(0.5, 0.06, 0.4, WOOD, 0, 1.0, -0.05, 0.02, g);
}

/** TRIBUNA DEL JURADO: barandilla de madera de `w` metros con su escalón detrás (los jurados, actores de pie detrás: se les ve de cintura para arriba). */
export function juryBox(k: O, g: O, o: O) {
  const w = o.w ?? 3.4; k.box(w, 0.95, 0.1, WOOD2, 0, 0.475, 0, 0.03, g); k.box(w + 0.1, 0.07, 0.2, WOOD, 0, 0.98, 0, 0.03, g); for (let j = 0; j < 5; j++) k.box(w / 5 - 0.14, 0.55, 0.03, tint(WOOD2, 1.2), -w / 2 + (j + 0.5) * w / 5, 0.5, 0.055, 0.02, g);
  [-1, 1].forEach((d) => k.box(0.1, 0.95, 1.5, WOOD2, d * (w / 2), 0.475, -0.7, 0.03, g)); if (o.text !== false) { k.box(0.9, 0.2, 0.03, GOLD, 0, 0.74, 0.075, 0.02, g); inked(g, ["JURY"], 0.8, 0.16, 0, 0.74, 0.095, "#4a2a12"); }
}

/** TELE CON EL VÍDEO DEL ATRACO: carrito con ruedas y pantalla de 1,5 m. Se ve la cámara de seguridad del banco: una oca con antifaz y la bolsa, mirando a la cámara. `zoom` marca: se acerca a la cara. */
export function heistScreen(k: O, g: O, o: O) {
  const y = o.h ?? 1.55; if (o.stand !== false) { [-0.55, 0.55].forEach((x) => rod(k, g, [x, 0.08, 0], [x, y - 0.5, 0], 0.03, 0x3a3f4a)); k.box(1.4, 0.06, 0.5, 0x3a3f4a, 0, 0.1, 0, 0.02, g); [-0.6, 0.6].forEach((x) => k.ball(0.06, INK, x, 0.05, 0.18, g)); }
  k.box(1.66, 1.08, 0.1, 0x23252c, 0, y, 0, 0.04, g); const sc = k.group(0, y, 0.056, g);
  const scene = (zoom: boolean) => (c: CanvasRenderingContext2D, Wd: number, H: number) => {
    c.fillStyle = "#3f5a4c"; c.fillRect(0, 0, Wd, H); c.fillStyle = "#56705f"; c.fillRect(0, H * 0.62, Wd, H * 0.38); c.fillStyle = "#2c3f35"; c.fillRect(0, H * 0.3, Wd, H * 0.07); c.fillStyle = "#d8c88a"; c.font = `900 ${H * 0.11}px Montserrat, Arial`; c.textAlign = "center"; c.fillText("BANK", Wd * 0.5, H * 0.2);
    c.fillStyle = "#6a4a2a"; c.fillRect(Wd * 0.05, H * 0.5, Wd * 0.9, H * 0.14); const z = zoom ? 2.1 : 1, cx = Wd * (zoom ? 0.5 : 0.52), cy = H * (zoom ? 1.42 : 0.66); c.save(); c.translate(cx, cy); c.scale(z, z);
    c.fillStyle = "#f4f6fa"; c.beginPath(); c.ellipse(0, -H * 0.02, H * 0.2, H * 0.15, 0, 0, 7); c.fill(); c.fillRect(-H * 0.045, -H * 0.42, H * 0.09, H * 0.34); c.beginPath(); c.arc(0, -H * 0.44, H * 0.085, 0, 7); c.fill(); c.fillStyle = "#f08a2a"; c.beginPath(); c.moveTo(-H * 0.05, -H * 0.42); c.lineTo(H * 0.05, -H * 0.42); c.lineTo(0, -H * 0.3); c.fill();
    c.fillStyle = "#16161a"; c.fillRect(-H * 0.1, -H * 0.5, H * 0.2, H * 0.06); c.fillStyle = "#fff"; [-1, 1].forEach((d) => { c.beginPath(); c.arc(d * H * 0.045, -H * 0.47, H * 0.022, 0, 7); c.fill(); }); c.fillStyle = "#16161a"; [-1, 1].forEach((d) => { c.beginPath(); c.arc(d * H * 0.045, -H * 0.47, H * 0.011, 0, 7); c.fill(); });
    c.fillStyle = "#c8a45a"; c.beginPath(); c.ellipse(H * 0.26, H * 0.02, H * 0.1, H * 0.12, 0, 0, 7); c.fill(); c.fillStyle = "#2f7a44"; c.font = `900 ${H * 0.13}px Montserrat, Arial`; c.fillText("$", H * 0.26, H * 0.07); c.restore();
    c.fillStyle = "rgba(0,0,0,.18)"; for (let yy = 0; yy < H; yy += 6) c.fillRect(0, yy, Wd, 2); c.fillStyle = "#fff"; c.font = `700 ${H * 0.07}px monospace`; c.textAlign = "left"; c.fillText("CAM 02", Wd * 0.04, H * 0.95); c.textAlign = "right"; c.fillText("REC", Wd * 0.93, H * 0.1);
  };
  const a = drawn(sc, 1.5, 0.94, 0, 0, 0, scene(false)), b2 = drawn(sc, 1.5, 0.94, 0, 0, 0.004, scene(true)); (a.material as O).transparent = false; (b2.material as O).transparent = false; const dot = new THREE.Mesh(new THREE.CircleGeometry(0.028, 16), new THREE.MeshBasicMaterial({ color: 0xff3030 })); dot.position.set(0.53, 0.4, 0.01); dot.userData.noInk = true; sc.add(dot);
  k.ups.push((t: number) => { const zm = o.zoom !== undefined && BEAT.bt > when(o.zoom); b2.visible = zm; a.visible = !zm; dot.visible = Math.floor(t * 2.4) % 2 === 0; sc.position.x = 0.004 * Math.sin(t * 37); });
}

/** BOLSA DEL DINERO: saco de arpillera con el $ y los billetes asomando. `s` tamaño (1 = 0,62 m de alto). */
export function moneyBag(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g), C = 0xc8a45a; q.scale.setScalar(o.s ?? 1); const b = k.ball(0.26, C, 0, 0.24, 0, q); b.scale.set(1, 0.92, 0.9); k.cyl(0.13, 0.09, 0.14, C, 0, 0.5, 0, q, 12); k.cyl(0.095, 0.095, 0.035, 0x6a4a2a, 0, 0.44, 0, q, 12);
  [-0.07, 0, 0.07].forEach((x, j) => { const n = k.box(0.1, 0.16, 0.012, GREEN, x, 0.6 + 0.02 * (j % 2), 0.02 * j - 0.02, 0.004, q); n.rotation.z = (j - 1) * 0.3; }); inked(q, ["$"], 0.26, 0.26, 0, 0.25, 0.24, "#2f7a44");
  if (o.wobble !== false) k.ups.push((t: number) => { q.rotation.z = 0.03 * Math.sin(t * 2.2); });
}

/** MAZO DEL JUEZ. `bang` marcas: golpea; `snap` marca: se parte y la cabeza sale volando hacia +x. Va sobre la mesa (y con `y`). */
export function gavelSnap(k: O, g: O, o: O) {
  const s = o.s ?? 1, q = k.group(0, 0, 0, g); q.scale.setScalar(s); k.cyl(0.11, 0.12, 0.04, WOOD2, 0, 0.02, 0, q, 16); const a = k.group(0.34, 0.06, 0, q), hd = k.group(-0.34, 0.0, 0, a); rod(k, a, [0, 0, 0], [-0.3, 0, 0], 0.02, WOOD); const hm = k.cyl(0.065, 0.065, 0.2, WOOD2, 0, 0, 0, hd, 14); hm.rotation.x = PI / 2; [-0.09, 0.09].forEach((z) => { const r = k.cyl(0.069, 0.069, 0.02, GOLD, 0, 0, z, hd, 14); r.rotation.x = PI / 2; });
  const S = [...Array(6)].map(() => { const c = k.box(0.03, 0.012, 0.012, 0xe8c890, 0, 0.06, 0, 0.003, q); c.visible = false; return c; });
  k.ups.push((t: number) => { const sn = o.snap === undefined ? -1 : (BEAT.bt - when(o.snap)); let up = 0; ((o.bang ?? []) as any[]).forEach((m) => { const u = (BEAT.bt - when(m)) / 0.26; if (u > -1 && u < 1) up = Math.max(up, u < 0 ? sm(1 + u) : 1 - sm(u * 3)); }); if (o.bang === undefined && sn < 0) up = 0.5 + 0.5 * Math.sin(t * 9);
    a.rotation.z = -0.95 * (sn > 0 ? 0.25 : up); if (sn > 0) { const u = Math.min(1.4, sn); hd.position.set(-0.34 + 1.5 * u, 2.1 * u - 2.6 * u * u, 0.5 * u); hd.rotation.z = u * 11; hd.visible = u < 1.35; } S.forEach((c, j) => { const u = sn / 0.5; c.visible = u > 0 && u < 1; c.position.set(0.02 + (j - 2.5) * 0.16 * u, 0.08 + 0.5 * u - 0.9 * u * u, 0.1 * Math.sin(j * 2) * u); c.rotation.z = j + u * 9; }); });
}

/** ZAPATO QUE VUELA: de `from` a `to` ([x, y, z] dentro de la pieza) desde la marca `at`, en `T` segundos, dando vueltas. Antes no se ve; al llegar se queda. */
export function flyShoe(k: O, g: O, o: O) {
  const q = k.group(0, 0, 0, g), C = num(o.c, 0xb06ac8); k.box(0.3, 0.09, 0.11, C, 0, 0.045, 0, 0.04, q); k.box(0.12, 0.12, 0.1, C, -0.08, 0.1, 0, 0.04, q); k.box(0.31, 0.025, 0.115, 0xf4efe2, 0, 0.012, 0, 0.01, q); k.ball(0.022, GOLD, 0.06, 0.09, 0, q); q.scale.setScalar(o.s ?? 1);
  const A = (o.from ?? [0, 1, 0]) as number[], B = (o.to ?? [2, 1.6, 0]) as number[], T = o.T ?? 0.6, H = o.arc ?? 0.9;
  k.ups.push(() => { const u = (BEAT.bt - when(o.at ?? 0)) / T, v = cl(u); q.visible = u > 0 && (o.stay !== false || u < 1); q.position.set(A[0] + (B[0] - A[0]) * v, A[1] + (B[1] - A[1]) * v + H * 4 * v * (1 - v), A[2] + (B[2] - A[2]) * v); q.rotation.z = -v * 13; q.rotation.x = v * 4; });
}

/** EL DESCAPOTABLE DE LA HUIDA, visto de frente: la oca al volante (a la derecha de la pantalla) y el sitio del copiloto libre en x = −0,45 (el protagonista: actor sentado con
 *  `legs: false`, y 0,42, z −0,35). Bota con la carretera, salen billetes por detrás. `honk` marcas: la oca grazna. `c` color. */
export function gooseCar(k: O, g: O, o: O) {
  const C = num(o.c, 0xd6303a), q = k.group(0, 0, 0, g), body = k.group(0, 0, 0, q); k.box(2.0, 0.5, 3.6, C, 0, 0.58, -0.6, 0.16, body); k.box(1.9, 0.14, 1.3, tint(C, 1.12), 0, 0.86, 0.5, 0.06, body); k.box(1.7, 0.2, 0.08, 0x23252c, 0, 0.5, 1.2, 0.03, body); k.box(2.06, 0.12, 0.16, 0xc9ced6, 0, 0.36, 1.22, 0.04, body);
  [-0.72, 0.72].forEach((x) => { k.ball(0.15, 0xfff3b0, x, 0.66, 1.2, body).scale.z = 0.4; const w = k.cyl(0.34, 0.34, 0.24, INK, x * 1.36, 0.34, 0.75, q, 16); w.rotation.z = PI / 2; k.cyl(0.15, 0.15, 0.25, 0xc9ced6, x * 1.36, 0.34, 0.75, q, 12).rotation.z = PI / 2; });
  [-0.94, 0.94].forEach((x) => rod(k, body, [x, 0.9, -0.1], [x * 0.96, 1.5, -0.32], 0.03, 0xc9ced6)); rod(k, body, [-0.9, 1.5, -0.32], [0.9, 1.5, -0.32], 0.03, 0xc9ced6); k.box(1.86, 0.5, 0.2, 0x3a2a22, 0, 1.0, -1.0, 0.08, body); [-0.45, 0.45].forEach((x) => k.box(0.72, 0.62, 0.16, 0x5a3a2a, x, 1.12, -0.86, 0.08, body));
  const sw = k.group(0.45, 1.06, -0.28, body); sw.rotation.x = -0.5; const rim = new THREE.Mesh(new THREE.TorusGeometry(0.19, 0.026, 8, 22), new THREE.MeshStandardMaterial({ color: INK })); sw.add(rim); rod(k, sw, [-0.18, 0, 0], [0.18, 0, 0], 0.016, INK);
  const gs = k.group(0.45, 0.72, -0.62, body); courtGoose(k, gs, { s: 0.92, drive: true, honk: o.honk, look: o.look, tie: o.tie, i: 3 });
  inked(body, [String(o.plate ?? "HONK 1")], 0.5, 0.14, 0, 0.5, 1.245, "#1d3a6a", { bg: "#f4f4f2" });
  const N = [...Array(9)].map((_, j) => { const n = k.box(0.2, 0.11, 0.01, GREEN, 0, 0, 0, 0.004, q); n.userData.p = j; return n; });
  k.ups.push((t: number) => { body.position.y = 0.035 * Math.abs(Math.sin(t * 9)); body.rotation.z = 0.014 * Math.sin(t * 6.3); body.rotation.x = 0.008 * Math.sin(t * 9); sw.rotation.z = 0.35 * Math.sin(t * 3.1);
    N.forEach((n) => { const j = n.userData.p as number, u = (((t * 0.7 + j / 9) % 1) + 1) % 1; n.position.set(Math.sin(j * 2.1) * (0.5 + 1.6 * u), 1.2 + 1.5 * u - 0.8 * u * u + 0.2 * Math.sin(j), -1.3 - 5.5 * u); n.rotation.set(t * 5 + j, t * 3 + j * 2, j); }); });
}

/** TODAS LAS CADENAS: pared de teles (3 × 2), cada una con su canal y la misma noticia: la oca y el abogado a la fuga. `text` titular. */
export function newsWall(k: O, g: O, o: O) {
  const T = String(o.text ?? "GOOSE ON THE RUN"), CH = ["CH 2", "NEWS 4", "ACTION 7", "LIVE 9", "24/7", "EL 11"], BG = ["#1f4fa8", "#8a1f2a", "#1f7a5a", "#5a2a8a", "#a8621f", "#23405a"];
  for (let j = 0; j < 6; j++) { const x = -0.92 + (j % 3) * 0.92, y = 1.62 - Math.floor(j / 3) * 0.78, q = k.group(x, y, 0, g); k.box(0.88, 0.7, 0.08, 0x23252c, 0, 0, 0, 0.03, q); const m = drawn(q, 0.8, 0.62, 0, 0, 0.045, (c, W, H) => {
    c.fillStyle = BG[j]; c.fillRect(0, 0, W, H); c.fillStyle = "rgba(255,255,255,.12)"; c.fillRect(0, 0, W, H * 0.5); c.save(); c.translate(W * 0.62, H * 0.62); c.fillStyle = "#f4f6fa"; c.fillRect(-H * 0.05, -H * 0.36, H * 0.1, H * 0.34); c.beginPath(); c.arc(0, -H * 0.38, H * 0.1, 0, 7); c.fill(); c.fillStyle = "#f08a2a"; c.beginPath(); c.moveTo(H * 0.06, -H * 0.42); c.lineTo(H * 0.24, -H * 0.36); c.lineTo(H * 0.06, -H * 0.31); c.fill(); c.fillStyle = "#16161a"; c.beginPath(); c.arc(H * 0.02, -H * 0.4, H * 0.018, 0, 7); c.fill(); c.fillStyle = "#d6262e"; c.fillRect(-H * 0.035, -H * 0.06, H * 0.07, H * 0.16); c.restore();
    c.save(); c.translate(W * 0.3, H * 0.5); c.fillStyle = "#e8b48c"; c.beginPath(); c.arc(0, 0, H * 0.13, 0, 7); c.fill(); c.fillStyle = "#d6262e"; c.beginPath(); c.arc(0, -H * 0.04, H * 0.135, PI, 0); c.fill(); c.fillRect(-H * 0.14, -H * 0.06, H * 0.3, H * 0.04); c.fillStyle = "#7a4a2a"; c.beginPath(); c.arc(0, H * 0.04, H * 0.13, 0.1, PI - 0.1); c.fill(); c.restore();
    c.fillStyle = "#d6262e"; c.fillRect(0, H * 0.72, W, H * 0.2); c.fillStyle = "#fff"; c.font = `900 ${H * 0.13}px Montserrat, Arial`; c.textAlign = "center"; c.fillText(T, W * 0.5, H * 0.87, W * 0.94); c.fillStyle = "#fff"; c.fillRect(W * 0.04, H * 0.06, W * 0.3, H * 0.15); c.fillStyle = BG[j]; c.font = `900 ${H * 0.1}px Montserrat, Arial`; c.fillText(CH[j], W * 0.19, H * 0.17, W * 0.28); c.fillStyle = "#ff3030"; c.fillRect(W * 0.74, H * 0.06, W * 0.2, H * 0.13); c.fillStyle = "#fff"; c.fillText("LIVE", W * 0.84, H * 0.16, W * 0.18); }); (m.material as O).transparent = false; k.ups.push((t: number) => { q.position.z = 0.006 * Math.sin(t * 5 + j * 1.3); m.position.x = 0.004 * Math.sin(t * 31 + j); }); }
  k.box(2.9, 0.08, 0.3, 0x3a3f4a, 0, 0.42, 0, 0.02, g); [-1.3, 1.3].forEach((x) => k.box(0.08, 0.42, 0.26, 0x3a3f4a, x, 0.21, 0, 0.02, g));
}
