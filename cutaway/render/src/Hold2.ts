/** COGIDO CON LAS DOS MANOS DE VERDAD (25-12-2026, hoja de los objetos con el acabado de serie). El regalo, el pavo, la tarta o el volante iban pegados a
 *  UNA mano, a un lado del cuerpo, y la otra quedaba abierta en el aire, sin tocarlos. Ahora van centrados delante de la barriga, por debajo de la barbilla
 *  y sin meterse en el cuerpo, y cada mano llega a su lado: por debajo del plato, a los costados de la caja o al aro del volante. Función pura del tiempo. */
import * as THREE from "three";
import { armLengths, handTo } from "./Gestures";
import { HANDS, pinHand } from "./Limbs";
import { noise } from "./Natural";

type Arm = { sh?: THREE.Object3D; el: THREE.Object3D };
type Way = "side" | "under" | "rim";
/** Por dónde se coge y a qué altura van las manos (en mitades de su alto: 0 el centro, −1 la base). */
const WAY: Record<string, [Way, number]> = { gift: ["side", -0.5], toaster: ["side", -0.35], bomb: ["side", -0.45], trophy: ["side", -0.1], pie: ["under", -1], turkey: ["under", -1], ham: ["side", -0.35], cookies: ["under", -1],
  sample_tray: ["under", -1], steering_wheel: ["rim", 0.1] };
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0);
type Box = { c: THREE.Vector3; h: THREE.Vector3 };
const BOXES = new WeakMap<THREE.Object3D, Box>(), BELLY = new WeakMap<THREE.Object3D, number>(), RIGS = new WeakMap<THREE.Object3D, THREE.Object3D | null>();
/** Centro y mitades del objeto en sus propias medidas (sin vapor, migas, sombra ni gotas). */
function boxOf(o: THREE.Object3D): Box {
  const hit = BOXES.get(o); if (hit) return hit; o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(), M = new THREE.Matrix4(), all = new THREE.Box3(), one = new THREE.Box3();
  o.traverse((m) => { const q = m as THREE.Mesh; if (!q.isMesh || q.userData.blob || ["steam", "crumb", "splash"].some((n) => { for (let a: THREE.Object3D | null = q; a && a !== o; a = a.parent) if (a.userData[n] !== undefined) return true; return false; })) return;
    if (!q.geometry.boundingBox) q.geometry.computeBoundingBox(); all.union(one.copy(q.geometry.boundingBox!).applyMatrix4(M.multiplyMatrices(inv, q.matrixWorld))); });
  const b = all.isEmpty() ? { c: V(), h: V(0.1, 0.1, 0.1) } : { c: all.getCenter(V()), h: all.getSize(V()).multiplyScalar(0.5) }; BOXES.set(o, b); return b;
}
/** Hasta dónde sale la barriga por delante (medidas del tronco), a la altura de las manos. */
function bellyOf(torso: THREE.Object3D, arms: Arm[], y: number): number {
  const hit = BELLY.get(torso); if (hit !== undefined) return hit; torso.updateWorldMatrix(true, true); const inv = torso.matrixWorld.clone().invert(), M = new THREE.Matrix4(), v = V(), skip = new Set<THREE.Object3D>(arms.map((A) => A.sh!)); let z = 0.12;
  const walk = (o: THREE.Object3D) => { if (!o.visible || skip.has(o) || o.userData.head || o.userData.addon) return; const m = o as THREE.Mesh; if (m.isMesh && m.geometry.attributes.position) { M.multiplyMatrices(inv, m.matrixWorld); const p = m.geometry.attributes.position, n = Math.max(1, Math.floor(p.count / 900));
    for (let i = 0; i < p.count; i += n) { v.fromBufferAttribute(p, i).applyMatrix4(M); if (Math.abs(v.x) < 0.16 && v.y > y - 0.22 && v.y < y + 0.22) z = Math.max(z, v.z); } } o.children.forEach(walk); };
  torso.children.forEach(walk); BELLY.set(torso, z); return z;
}
const rigOf = (A: Arm) => { let h = RIGS.get(A.el); if (h === undefined) { h = A.el.children.find((c) => c.userData.handRig && HANDS.has(c)) ?? null; RIGS.set(A.el, h); } return h; };

export const canHoldBoth = (name: string) => name in WAY;
/** Coloca `o` delante del cuerpo y lleva las dos manos a él. `jolt`: bote del susto (m); `wob`: ladeo; `give`: cuánto lo ofrece hacia delante (0–1). Devuelve el sitio y el giro que le tocan (mundo). */
export function holdBoth(o: THREE.Object3D, arms: [Arm, Arm], head: THREE.Object3D, base: [number, number, number], t: number, jolt = 0, wob = 0, give = 0): void {
  const [LA, RA] = arms, torso = LA.sh?.parent; if (!torso || !RA.sh) return; const [way, at] = (o.userData.way as [Way, number] | undefined) ?? WAY[String(o.userData.propName)], L = armLengths(RA), S = RA.sh.position, B = boxOf(o);
  torso.updateWorldMatrix(true, true); const ts = torso.getWorldScale(V()).x || 1, os = o.getWorldScale(V()).x / ts, hw = B.h.x * os, hd = B.h.z * os, hh = B.h.y * os * Math.cos(base[0]) + (way === "under" ? 0.8 * hd * Math.sin(Math.abs(base[0])) : 0);   // todo en medidas del tronco; un plato vencido hacia el público baja por delante
  // el giro del cuerpo, sin la inclinación: el objeto se mantiene derecho y mira a donde mira él
  const f = V(0, 0, 1).transformDirection(torso.matrixWorld); const yaw = Math.atan2(f.x, f.z), turn = new THREE.Quaternion().setFromAxisAngle(UP, yaw);
  // sitio: a la altura del codo, por delante de la barriga y con lo de arriba por debajo de la barbilla
  const low = S.y - 0.86 * L[0] - 0.03 + 0.05 * give + 0.008 * noise(t * 0.9, 5), chin = torso.worldToLocal(head.localToWorld(V(0, 0.06, 0.2))).y, hold = way === "under" ? 1 : -at;   // `low`: dónde van las manos
  let y = low + hold * hh + (way === "under" ? 0.045 : 0); y = Math.max(y - 0.24, Math.min(y, chin - hh)); const hy = y - hold * hh - (way === "under" ? 0.045 : 0);
  const z = Math.max(bellyOf(torso, arms, low) + hd + 0.02, 0.36) + 0.13 * give, C = V(0.012 * noise(t * 0.7, 9), y, z);
  // manos: el lado de cada una, en el eje del objeto
  const inv = torso.getWorldQuaternion(new THREE.Quaternion()).invert(), ax = V(1, 0, 0).applyQuaternion(turn).applyQuaternion(inv), fw = V(0, 0, 1).applyQuaternion(turn).applyQuaternion(inv);
  ([[LA, -1], [RA, 1]] as const).forEach(([A, sd]) => {
    const p = C.clone().setY(hy); if (way === "under") p.addScaledVector(ax, sd * Math.max(0.1, 0.62 * hw)).addScaledVector(fw, 0.1 * hd); else if (way === "rim") p.addScaledVector(ax, sd * hw * 0.93); else p.addScaledVector(ax, sd * (hw + 0.026)).addScaledVector(fw, 0.35 * hd);
    handTo(A, p, sd, 1, V(0.9, -0.75, -0.25)); const h = rigOf(A); if (!h) return; const inw = V(-sd, 0, 0).applyQuaternion(turn);
    pinHand(h, way === "under" ? { to: "flat", palm: [0, 1, 0] } : way === "rim" ? { to: "fist", palm: [inw.x, 0, inw.z] } : { to: "claw", palm: [inw.x, 0.15, inw.z] }); });
  // el objeto, en su sitio, derecho (y vencido lo que le toque al plato)
  const q = turn.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(base[0], base[1], base[2] + wob, "YXZ"))), W = torso.localToWorld(C.clone().add(V(0, jolt, 0))); W.sub(B.c.clone().multiplyScalar(os * ts).applyQuaternion(q));
  o.parent!.updateWorldMatrix(true, false); o.position.copy(o.parent!.worldToLocal(W)); o.quaternion.copy(o.parent!.getWorldQuaternion(new THREE.Quaternion()).invert()).multiply(q);
}
