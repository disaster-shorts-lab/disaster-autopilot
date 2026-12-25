/** TRAJE ENTERO, NO SOLO EL GORRO (25-12-2026, vídeo de la vela: «it's been to the moon» y el astronauta era un mapache en camiseta con una pecera en la cabeza).
 *  Quien se pone el casco (`hat: "helmet"`, diez veces en diciembre) lleva el traje: todo blanco, guantes y botas, mochila, panel con botones y tubos.
 *  Vale para cualquiera del reparto: se pinta lo que lleva puesto y se le cuelga lo demás. Al quitarse el casco, vuelve su ropa. */
import * as THREE from "three";
import { castMaterials } from "./Cel";
import type { Tailor } from "./Roles";
import { has } from "./upgrades";

type Arm = { sh?: THREE.Object3D; el: THREE.Object3D };
type Leg = { hip: THREE.Object3D; knee: THREE.Object3D };
type Worn = { list: { m: THREE.Mesh; base: THREE.Material; suit: THREE.Material }[]; pack: THREE.Object3D[]; on: boolean };
const WORN = new WeakMap<THREE.Object3D, Worn>();
const SUIT = 0xf4f6fb, GLOVE = 0xdfe6f1, BOOT = 0xb9c3d3, GREY = 0xd3d9e5, RED = 0xe0352f;

function dress(root: THREE.Object3D, k: Tailor): Worn | null {
  const arms = (root.userData.arms as (Arm | undefined)[] | undefined)?.filter((A): A is Arm & { sh: THREE.Object3D } => !!A?.sh), legs = root.userData.legs as Leg[] | undefined, torso = arms?.[0]?.sh.parent, body = torso?.parent; if (!arms || arms.length < 2 || !torso || !body) return null;
  const list: Worn["list"] = [], under = (o: THREE.Object3D, test: (q: THREE.Object3D) => boolean) => { for (let q: THREE.Object3D | null = o; q && q !== body; q = q.parent) if (test(q)) return true; return false; };
  body.traverse((o) => { const m = o as THREE.Mesh, b = m.material as THREE.MeshToonMaterial; if (!m.isMesh || Array.isArray(b) || !b?.color || (b as unknown as { isMeshBasicMaterial?: boolean }).isMeshBasicMaterial || b.transparent || b.side === THREE.BackSide) return;
    if (under(m, (q) => !!(q.userData.head || q.userData.addon || q.userData.propName || q.userData.upright || q.userData.tail || q.userData.blob))) return;
    const hand = under(m, (q) => !!q.userData.handRig), shoe = !!legs?.some((l) => under(m, (q) => q === l.knee)) && !m.userData.limb, v = b.clone(); v.onBeforeCompile = b.onBeforeCompile; v.defines = { ...(b.defines ?? {}) }; v.map = null; v.color.set(hand ? GLOVE : shoe ? BOOT : SUIT); list.push({ m, base: b, suit: v }); });
  // mochila, panel del pecho, tubos y franjas: medidas del tronco (delante, z ≈ 0,22)
  const g = k.group(0, 0, 0, torso); g.userData.addon = true; k.box(0.5, 0.56, 0.2, GREY, 0, 0.34, -0.33, 0.06, g); k.box(0.26, 0.17, 0.09, GREY, 0, 0.31, 0.24, 0.03, g);
  [RED, 0xffc83a, 0x2f8ae0].forEach((c, i) => k.box(0.05, 0.05, 0.03, c, (i - 1) * 0.075, 0.335, 0.285, 0.014, g)); k.box(0.19, 0.03, 0.02, 0x2b3346, 0, 0.27, 0.285, 0.008, g);
  for (const s of [-1, 1]) k.mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0.11, 0.3, 0.26], [0.24, 0.24, 0.27], [0.35, 0.22, 0.1], [0.34, 0.26, -0.12], [0.2, 0.3, -0.3]].map(([x, y, z]) => new THREE.Vector3(s * x, y, z))), 36, 0.024, 10), 0x9aa5b8, 0, 0, 0, 0.012, g);
  const bands = arms.map((A) => { const b = k.group(0, -0.17, 0, A.sh); b.userData.addon = true; const r = k.mesh(new THREE.TorusGeometry(0.1, 0.024, 10, 28), RED, 0, 0, 0, 0.01, b); r.rotation.x = Math.PI / 2; return b; }), pack = [g, ...bands]; pack.forEach((p) => castMaterials(p, new Set()));
  return { list, pack, on: false };
}
export function suitPass(root: THREE.Object3D, hat: string | undefined, kit: (() => Tailor) | null) {
  const want = hat === "helmet" && has("cel_look"); let w = WORN.get(root); if (!w) { if (!want || !kit) return; const d = dress(root, kit()); if (!d) return; WORN.set(root, (w = d)); w.pack.forEach((p) => { p.visible = false; }); }
  if (w.on === want) return; w.on = want; w.pack.forEach((p) => { p.visible = want; }); w.list.forEach((q) => { q.m.material = want ? q.suit : q.base; });
}
