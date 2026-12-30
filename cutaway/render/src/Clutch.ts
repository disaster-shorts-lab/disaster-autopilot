/** LO QUE TIENE DELANTE, EN SUS MANOS (30-12-2026, visto en «Leaving a Mexican party»: la torre de platos con el bebé encima, las guitarras de los mariachis y el perro «en brazos» flotaban
 *  delante de quien los llevaba, que tenía los brazos caídos o cruzados). En un plano puesto a mano las cosas se colocan por coordenadas y nadie las cogía: había que escribir a mano dónde va
 *  cada mano (`paw`). Ahora, si algo suelto en el aire queda en brazos de alguien, sus manos van a ello, en cada fotograma y se mueva lo que se mueva:
 *   · lo que se lleva por debajo (platos, tartas), con las palmas debajo; lo demás, por los lados; una bolsa, por el asa; la guitarra, una mano en los trastes y otra en las cuerdas;
 *   · si lo tiene a un lado, la mano de ese lado va debajo y la otra lo sujeta por el canto.
 *  Todo sale de dónde están él y la cosa en ESE fotograma (nada de memoria: GitHub dibuja a trozos). Quien ya lleva `paw` u otra cosa en la mano se queda como está.
 *  En un sitio suelto: `"free": true` en la pieza la deja en el aire. Pruebas: test_manos_30dic.py. */
import * as THREE from "three";
import { armLengths, armShot, handTo } from "./Gestures";
import { HANDS as LIMBS, pinHand, type Grip } from "./Limbs";
import { hardBox } from "./Rise";

type O = any; // eslint-disable-line @typescript-eslint/no-explicit-any
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z), sm = (u: number) => { const v = Math.min(1, Math.max(0, u)); return v * v * (3 - 2 * v); }, clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
/** Lo que flota porque es así: rótulos, humo, salpicaduras, lo que va pegado a la ropa o a la cara, lo que vuela o nada. */
export const AIRY = /spray|name_tag|circle|web|rope|cloud|flip|idea|brain|sticker|nose|bandaid|news_bar|breath|count|confetti|splash|wave|float|panel|nest|slow_pop|xray|frame|suit_|drum|gull|watch|badge|light|lamp|balloon|smoke$|mist|fog|ghost|bubble|note|star|heart|zzz|spark|arrow|mark|text|words|sign|banner|row$|bird|butterfly|bee|snow|rain|fire|flame|glow|beam|ray|shine|sun|moon|wall|window|door|shelf|seat|chair|table|bed|sofa|car|truck|bus|bike|train|plane|boat|head|face|hand|arm|leg|foot|crowd|cast|run/;
/** Lo que solo tiene sentido en brazos o en la mano: se coge aunque el gesto sea estar de pie. */
export const CARRIED = /_held$|^plate_|_plate$|_cake$|^cake|^pie_|^pup_|pilot_dog|_bag$|^bag_one|bag_chain|blister|hoodie$|_box$|_case$|_jar$|bucket$|parcel|basket|_tower$|teddy|bouquet|trophy$/;
const UNDER = /plate|cake|pie|tray|tower|bowl|pancake/, BAG = /_bag$|^bag_/, ANY = new Set(["cradle", "hug", "hold", "give"]), CALM = new Set(["stand", "talk", "look", "stare", "sit", "nod", "shake_head", "plead", "walk", "laugh"]);
type Act = { pose?: string; from?: string; bt?: number; busy?: boolean; paw?: boolean };
type Loose = { kind: string; g: O; pts: THREE.Vector3[] };
type Spot = { p: THREE.Vector3; to: Grip; palm: THREE.Vector3; pole: THREE.Vector3 };
type Body = { x0: number; x1: number; y0: number; y1: number; z0: number; z1: number };

/** La caja de la pieza en sus propias medidas (sin el giro ni el sitio donde la han puesto). */
function own(g: O): THREE.Vector3[] {
  const p = g.position.clone(), r = g.rotation.clone(), s = g.scale.clone(); g.position.set(0, 0, 0); g.rotation.set(0, 0, 0); g.scale.set(1, 1, 1); g.updateMatrixWorld(true); const b = hardBox(g); g.position.copy(p); g.rotation.copy(r); g.scale.copy(s); g.updateMatrixWorld(true); if (b.isEmpty()) return [];
  const o: THREE.Vector3[] = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) o.push(V(x, y, z)); return o;
}
const boxIn = (pts: THREE.Vector3[], M: THREE.Matrix4): Body => { const b = new THREE.Box3(), q = V(0, 0, 0); for (const p of pts) b.expandByPoint(q.copy(p).applyMatrix4(M)); return { x0: b.min.x, x1: b.max.x, y0: b.min.y, y1: b.max.y, z0: b.min.z, z1: b.max.z }; };

const RAY = new THREE.Raycaster(), DOWN = V(0, -1, 0);
/** ¿Se apoya en algo? Cinco rayos hacia abajo desde su base: una caja ancha (los jardines de una calle, con sus setos) no es una mesa. */
function rests(b: THREE.Box3, rest: { g: O; b: THREE.Box3 }[]): boolean {
  const c = b.getCenter(V(0, 0, 0)), w = b.max.x - b.min.x, d = b.max.z - b.min.z, L: THREE.Mesh[] = []; for (const s of rest) if (s.b.max.y > b.min.y - 0.11 && s.b.min.y < b.min.y + 0.05 && s.b.min.x < b.max.x && s.b.max.x > b.min.x && s.b.min.z < b.max.z && s.b.max.z > b.min.z) s.g.traverse((o: O) => { if (o.isMesh && o.visible) L.push(o); });
  RAY.near = 0; RAY.far = 0.17; return L.length > 0 && [[0, 0], [-0.3, -0.3], [0.3, -0.3], [-0.3, 0.3], [0.3, 0.3]].some(([u, v]) => { RAY.set(V(c.x + u * w, b.min.y + 0.06, c.z + v * d), DOWN); return RAY.intersectObjects(L, false).length > 0; });
}
/** Lo que está suelto en el aire en un sitio recién montado: ni en el suelo, ni encima de nada, ni parte del decorado. */
export function looseIn(scene: O): Loose[] {
  scene.updateMatrixWorld(true); const all = (scene.children as O[]).filter((g) => g.visible && g.userData.pieza && g.userData.pieza !== "actor" && g.userData.pieza !== "plano").map((g) => ({ kind: String(g.userData.pieza), g, b: hardBox(g) })).filter((q) => !q.b.isEmpty()), out: Loose[] = [];
  for (const q of all) { if (AIRY.test(q.kind) && !CARRIED.test(q.kind) && q.kind !== "fly_thing" || q.g.userData.free || q.g.userData.fondo) continue; const { min, max } = q.b; if (max.x - min.x > (CARRIED.test(q.kind) ? 1.8 : 1.4) || max.z - min.z > 1.2 || max.y - min.y > 2 || min.y < 0.16 || min.y > 2.4) continue;
    if (rests(q.b, all.filter((s) => s !== q))) continue; const pts = own(q.g); if (pts.length) out.push({ kind: q.kind, g: q.g, pts }); }
  return out;
}

/** A quien ya lo tiene cogido con su propio gesto (abraza la sudadera contra el pecho) no se le mueven las manos: se mira al montar el sitio, con las dos a menos de 5 cm en dos momentos. */
export function already(scene: O, cast: O[], loose: Loose[], at: (u: number) => void): Set<string> {
  const n = new Map<string, number>(), T = [0.9, 2.4]; for (const u of T) { at(u); scene.updateMatrixWorld(true); cast.forEach((root, i) => loose.forEach((q, j) => { if (UNDER.test(q.kind) || q.kind === "guitar_held" || !q.g.visible || root.userData.act?.pose === "cradle" /* sin nada en la mano se las lleva al pecho: eso no es cogerlo */) return; const b = hardBox(q.g), A = (root.userData.arms ?? []) as O[]; if (A.length === 2 && A.every((a) => a?.sh && b.distanceToPoint(handOf(a)) < 0.05)) n.set(`${i}|${j}`, (n.get(`${i}|${j}`) ?? 0) + 1); })); }
  return new Set([...n].filter(([, c]) => c === T.length).map(([k]) => k));
}
const handOf = (A: O): THREE.Vector3 => A.sh.parent.localToWorld(armShot(A).hand.clone());
/** Cuánto lo tiene en brazos (0–1): delante o a un lado, a su alcance y a la altura de las manos. `y`: la de sus hombros. Todo en las medidas de él, con su frente hacia +z. */
export function within(b: Body, y: number, any: boolean): number {
  const cx = (b.x0 + b.x1) / 2, hw = (b.x1 - b.x0) / 2, gap = Math.max(0, Math.abs(cx) - hw), far = any ? 0.52 : 0.48; if (b.z1 < 0.12) return 0;
  return (1 - sm((gap - far) / 0.12)) * (1 - sm((b.z0 - 0.58) / 0.14)) * sm((b.y0 - (y - 1.14)) / 0.16) * (1 - sm((b.y0 - y - 0.2) / 0.16)) * sm((b.y1 - (y - 0.66)) / 0.16);
}
const IN = (sd: number) => V(-sd, 0.15, 0), UP = V(0, 1, 0), LOW = V(0.9, -0.8, -0.15), WIDE = V(1, -0.5, -0.1);
/** Dónde va cada mano (medidas de él): [izquierda, derecha]; `null`, la que se queda con su gesto. `S`: sus dos hombros. */
export function grips(kind: string, b: Body, S: [THREE.Vector3, THREE.Vector3], reach: number, hug: boolean): [Spot | null, Spot | null] {
  const cx = (b.x0 + b.x1) / 2, hw = (b.x1 - b.x0) / 2, zc = (b.z0 + b.z1) / 2, hd = (b.z1 - b.z0) / 2, h = b.y1 - b.y0, out: [Spot | null, Spot | null] = [null, null], y0 = (S[0].y + S[1].y) / 2, can = (p: THREE.Vector3, sd: number) => p.distanceTo(S[sd < 0 ? 0 : 1]) <= reach;
  const set = (sd: number, p: THREE.Vector3, to: Grip, palm: THREE.Vector3, pole: THREE.Vector3) => { p.z = Math.max(0.2, p.z); out[sd < 0 ? 0 : 1] = { p, to, palm, pole }; };
  if (BAG.test(kind) && !hug) { const sd = cx < -0.05 ? -1 : 1, p = V(cx, b.y1 - 0.03, zc); if (can(p, sd)) { set(sd, p, "fist", IN(sd), LOW); return out; } }   // por el asa
  const front = Math.abs(cx) < 0.14 + 0.45 * hw, under = UNDER.test(kind);
  if (front) for (const sd of [-1, 1]) {
    if (under) { set(sd, V(cx + sd * clamp(0.62 * hw, 0.09, 0.3), b.y0 - 0.035, zc + 0.1 * hd), "flat", UP, LOW); continue; }
    const y = clamp(b.y0 + (h > 0.5 ? 0.3 : 0.45) * h, Math.max(b.y0 + 0.04, y0 - 0.6), Math.max(b.y0 + 0.05, Math.min(b.y1 - 0.04, y0 - 0.1))), p = V(cx + sd * (hw + 0.03), y, zc);
    if (can(p, sd)) set(sd, p, "claw", IN(sd), WIDE); else set(sd, V(cx + sd * clamp(0.6 * hw, 0.1, 0.42), b.y0 - 0.035, zc), "flat", UP, LOW);   // lo muy ancho, por debajo
  } else {
    const sd = Math.sign(cx), edge = cx - sd * hw; let p = V(cx - sd * 0.02, b.y0 - 0.035, zc); for (let i = 0; i < 8 && !can(p, sd); i++) p = V(p.x + (edge + sd * 0.07 - p.x) * 0.3, p.y, p.z * 0.94);   // debajo, tan dentro como llegue
    set(sd, p, "flat", UP, LOW); const q = V(edge + sd * Math.min(0.05, hw * 0.3), clamp(b.y0 + 0.42 * h, y0 - 0.5, y0 - 0.02), b.z1 + 0.025); if ((under || hug) && h > 0.2 && can(q, -sd)) set(-sd, q, "flat", V(sd * 0.3, 0, -1), LOW);   // y la otra, por el canto que le queda cerca
  }
  return out;
}
/** La guitarra (Pieces35.guitarHeld: el mástil, hacia −x): los trastes y las cuerdas, en las medidas de la pieza. */
const guitar = (g: O, T: O, t: number, x: number): [Spot, Spot] => { const q = g.children[0] ?? g; q.updateWorldMatrix(true, false); const at = (a: number, b: number, c: number) => T.worldToLocal(q.localToWorld(V(a, b, c))) as THREE.Vector3, s = Math.sin(t * 9 + x), slide = 0.05 * Math.sin(t * 1.7 + x);
  const neck = at(-0.44 + slide, -0.035, 0.03), rasp = at(0.03, 0.075 * s, 0.12), left = neck.x < rasp.x; const a: Spot = { p: neck, to: "grip", palm: V(0.2, 0.9, 0.3), pole: V(1, -0.8, -0.1) }, b: Spot = { p: rasp, to: "soft", palm: V(left ? -0.3 : 0.3, 0, -1), pole: V(1, -0.3, 0) }; return left ? [a, b] : [b, a]; };

const MINE = new THREE.Matrix4(), TO = new THREE.Matrix4();
/** Un fotograma: a cada uno, lo que tenga más en brazos. Va después de los gestos y antes de que los brazos se aparten del cuerpo (Clear.ts). Primero quien lo abraza, lo mece o lo da; a quien solo está de pie al lado
 *  (el que recibe la tarta) no le toca si ya la lleva otro. */
export function clutch(cast: O[], loose: Loose[], t: number, has: Set<string>): void {
  const taken = new Set<Loose>(); for (const [i, root] of cast.entries()) { root.userData.clutch = undefined; const act = root.userData.act as Act | undefined; if (act?.paw) loose.forEach((q) => { if (near(root, q)) taken.add(q); }); loose.forEach((q, j) => { if (has.has(`${i}|${j}`)) taken.add(q); }); }
  for (const any of [true, false]) for (const [i, root] of cast.entries()) {
    const arms = root.userData.arms as [O, O] | undefined, act = root.userData.act as Act | undefined, T = arms?.[0]?.sh?.parent as O; if (!T || !arms![1]?.sh || !act || act.busy || !root.visible || ANY.has(String(act.pose)) !== any) continue;
    T.updateWorldMatrix(true, false); MINE.copy(root.matrixWorld).invert(); TO.copy(T.matrixWorld).invert().multiply(root.matrixWorld);   // de sus medidas a las del tronco, que puede ir girado o inclinado
    const S = arms!.map((A) => (A.sh.position as THREE.Vector3).clone().applyMatrix4(T.matrixWorld).applyMatrix4(MINE)) as [THREE.Vector3, THREE.Vector3], on = (p: string | undefined, kind: string) => (ANY.has(String(p)) || CARRIED.test(kind) && CALM.has(String(p)) ? 1 : 0); let best = 0, it: Loose | null = null, box: Body | null = null;
    for (const [j, q] of loose.entries()) { if (!q.g.visible || has.has(`${i}|${j}`) || !any && taken.has(q)) continue; const now = on(act.pose, q.kind), was = act.from === undefined ? now : on(act.from, q.kind), k0 = was + (now - was) * sm((act.bt ?? 9) / 0.25); if (k0 <= 0) continue;
      q.g.updateWorldMatrix(true, false); const b = boxIn(q.pts, new THREE.Matrix4().multiplyMatrices(MINE, q.g.matrixWorld)), k = k0 * within(b, (S[0].y + S[1].y) / 2, any); if (k > best + 1e-6) { best = k; it = q; box = b; } }
    if (!it || best < 0.02) continue; root.userData.clutch = { kind: it.kind, k: best }; if (best > 0.5) taken.add(it); const [a, c] = armLengths(arms![0] as never), sc = T.getWorldScale(V(0, 0, 0)).x / (root.getWorldScale(V(0, 0, 0)).x || 1), G = it.kind === "guitar_held" ? guitar(it.g, root, t, it.g.position.x) : grips(it.kind, box!, S, (a + c) * 1.34 * sc, act.pose === "hug" || act.pose === "cradle");
    ([-1, 1] as const).forEach((sd, n) => { const s = G[n], A = arms![n]; if (!s || A.sh.visible === false) return; handTo(A, s.p.clone().applyMatrix4(TO), sd, best, s.pole, 1, 1.42);
      if (best > 0.4) { const pw = s.palm.clone().transformDirection(root.matrixWorld); A.el.traverse((h: O) => { if (h.userData.handRig && LIMBS.has(h)) pinHand(h, { to: s.to, palm: [pw.x, pw.y, pw.z], big: 0.98 }); }); A.el.userData.held = true; } });
  }
}
/** Con las manos puestas por el guion (`paw`), ¿están en ello? */
const near = (root: O, q: Loose): boolean => { const A = (root.userData.arms ?? []) as O[]; if (!q.g.visible || A.length !== 2) return false; q.g.updateWorldMatrix(true, true); const b = hardBox(q.g); return A.some((a) => { if (!a?.sh) return false; a.sh.parent.updateWorldMatrix(true, false); return b.distanceToPoint(handOf(a)) < 0.08; }); };
/** Lo que debería llevar alguien y nadie toca, en un sitio ya montado y en su postura: [cosa, quién lo tiene al lado, metros]. Para el control de los sitios nuevos (check_sets). */
export function unheldIn(scene: O, cast: O[], loose: Loose[]): [string, string, number][] {
  scene.updateMatrixWorld(true); const out: [string, string, number][] = [];
  for (const q of loose) { if (!CARRIED.test(q.kind) || !q.g.visible) continue; const b = hardBox(q.g); if (b.min.y > 1.7) continue; let near = 9, who = "", least = 9; for (const root of cast) { const arms = root.userData.arms as [O, O] | undefined; if (!arms?.[0]?.sh || !root.visible) continue; const p = V(0, 0, 0).setFromMatrixPosition(arms[0].sh.parent.matrixWorld), d = Math.hypot(Math.max(0, b.min.x - p.x, p.x - b.max.x), Math.max(0, b.min.z - p.z, p.z - b.max.z)); if (d < near) { near = d; who = String(root.userData.who ?? ""); } for (const A of arms) if (A?.sh) least = Math.min(least, b.distanceToPoint(handOf(A))); }
    if (near < 0.75 && least > 0.12) out.push([q.kind, who, least]); }
  return out;
}
