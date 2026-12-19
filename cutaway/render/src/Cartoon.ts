import * as THREE from "three";

/** Capa de dibujos animados sobre cualquier personaje 3D (Luis, 19-12-2026: «haz las 10»). Sin estado entre fotogramas:
 *  todo sale de la pose, de su tiempo (bt) y del reloj, así que cualquier fotograma se puede renderizar suelto.
 *  - Manos con forma: puño, señalar, pulgar arriba o abierta según el gesto (y puño si lleva algo).
 *  - Estirones: en los gestos rápidos el brazo se alarga y adelgaza (smear de los dibujos clásicos).
 *  - Inercia: gorra y barriga siguen al cuerpo con retraso y rebote al cambiar de gesto, al andar y al saltar. */

type Rig6 = [number, number, number, number, number, number];
type P = { pose: string; bt: number; from?: string; prop?: string; mood?: string };
type HandRig = { index: THREE.Object3D; thumb: THREE.Object3D; sx: number; sy: number; sz: number; side: number };
type Cache = { hands: THREE.Mesh[]; arms: THREE.Object3D[]; jig: THREE.Object3D[] };

const FIST = new Set(["punch", "flex", "scream", "shiver", "grab", "pull", "hang", "panic", "salute_fist", "run", "cheer"]);
const STRIDE = new Set(["walk", "run", "sit", "lie", "fall", "dance", "spin"]);

export type HandShape = "fist" | "point" | "thumb" | "open";
export function handShapeFor(pose: string, prop: string | undefined, raised: boolean): HandShape {
  if (prop && raised) return "fist";   // agarra lo que lleva
  if (pose === "point") return raised ? "point" : "open";
  if (pose === "thumbs_up") return raised ? "thumb" : "fist";
  if (FIST.has(pose)) return "fist";
  return "open";
}

/** Señal de inercia: rebote amortiguado al cambiar de gesto + vaivén al andar/correr + estirón en el aire. */
export function jiggle(p: P, t: number, airY = 0): number {
  const change = p.from && p.from !== p.pose ? Math.exp(-p.bt * 6) * Math.sin(p.bt * 22) : 0;
  const stride = p.pose === "run" ? 0.5 * Math.sin(t * 22 - 0.8) : p.pose === "walk" ? 0.25 * Math.sin(t * 17 - 0.8) : 0;
  return Math.max(-1.2, Math.min(1.2, change + stride - 2.5 * airY));
}

export function smearAmount(prev: Rig6, now: Rig6, side: number, dt: number): number {
  const [a, b] = side < 0 ? [0, 1] : [2, 3];
  const w = (Math.abs(now[a] - prev[a]) + 0.5 * Math.abs(now[b] - prev[b])) / dt;   // grados por segundo
  return Math.max(0, Math.min(0.5, (w - 250) / 900));
}

export function cartoonPass(root: THREE.Object3D, p: P, t: number, rig: (q: P, t: number) => Rig6, airY = 0) {
  const c: Cache = root.userData.cartoon ??= ((): Cache => {
    const hands: THREE.Mesh[] = [], arms: THREE.Object3D[] = [], jig: THREE.Object3D[] = [];
    root.traverse((o) => { if (o.userData.handRig) hands.push(o as THREE.Mesh); if (o.userData.armSide) arms.push(o); if (o.userData.jig) jig.push(o); });
    return { hands, arms, jig };
  })();
  // manos: la más alta es la del gesto
  if (c.hands.length) {
    root.updateMatrixWorld(true);
    const ys = c.hands.map((h) => h.getWorldPosition(new THREE.Vector3()).y), top = Math.max(...ys);
    c.hands.forEach((h, i) => {
      const r = h.userData.handRig as HandRig, raised = ys[i] >= top - 1e-3 && c.hands.length > 1 ? true : c.hands.length === 1;
      const s = handShapeFor(p.pose, p.prop, raised);
      const f = s === "open" ? [1, 1, 1] : [0.96, 0.8, 1.08];
      h.scale.set(r.sx * f[0], r.sy * f[1], r.sz * f[2]);
      r.index.visible = s === "point"; r.thumb.visible = s === "thumb" || s === "open";
      r.thumb.rotation.z = (s === "thumb" ? 2.6 : 0.6) * -r.side;
    });
  }
  // estirones en los gestos rápidos
  const dt = 1 / 15;
  if (c.arms.length) {
    const fast = !STRIDE.has(p.pose) && p.bt > 0 && p.bt < 0.6;
    const now = fast ? rig(p, t) : null, prev = fast ? rig({ ...p, bt: p.bt - dt }, t - dt) : null;
    c.arms.forEach((a) => {
      const k = now && prev ? smearAmount(prev, now, a.userData.armSide as number, dt) : 0, th = 1 / Math.sqrt(1 + k);
      a.scale.set(th, 1 + k, th);
    });
  }
  // inercia de gorra y barriga
  if (c.jig.length) {
    const s = jiggle(p, t, airY);
    c.jig.forEach((o) => {
      const base = (o.userData.jigBase ??= { rx: o.rotation.x, sx: o.scale.x, sy: o.scale.y, sz: o.scale.z }) as { rx: number; sx: number; sy: number; sz: number };
      if (o.userData.jig === "hat") o.rotation.x = base.rx - 0.16 * s;
      else { o.scale.set(base.sx * (1 - 0.03 * s), base.sy * (1 + 0.06 * s), base.sz * (1 - 0.03 * s)); }
    });
  }
}

/** Rebote al aparecer (19-12-2026): 0 → pasa del 100 % → se asienta en ~0,5 s. */
export function popScale(bt: number): number {
  if (bt >= 0.6) return 1;
  return Math.max(0, 1 - Math.exp(-bt * 9) * Math.cos(bt * 16));
}

/** Motas de polvo que flotan en la luz (19-12-2026): 160 puntos delante de la cámara, deterministas por tiempo. */
export function buildMotes(scene: THREE.Scene) {
  const n = 160, pos = new Float32Array(n * 3), seed = Array.from({ length: n }, (_, i) => [Math.sin(i * 12.9898) * 43758.5453 % 1, Math.sin(i * 78.233) * 12345.678 % 1, Math.sin(i * 39.425) * 24634.6345 % 1].map((v) => Math.abs(v)));
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({ color: 0xffe2b0, size: 0.035, transparent: true, opacity: 0.7, depthWrite: false, blending: THREE.AdditiveBlending });
  const pts = new THREE.Points(geo, mat); pts.frustumCulled = false; pts.visible = false; pts.userData.air = true; scene.add(pts);
  return {
    mat,
    update(c: THREE.Camera, t: number, on: boolean) {
      pts.visible = on; if (!on) return;
      const f = new THREE.Vector3(0, 0, -1).applyQuaternion(c.quaternion), r = new THREE.Vector3(1, 0, 0).applyQuaternion(c.quaternion);
      for (let i = 0; i < n; i++) {
        const [a, b, d] = seed[i], depth = 1.2 + 5 * d, x = (a - 0.5) * depth * 1.1 + 0.08 * Math.sin(t * 0.7 + i), y = (b - 0.5) * depth * 1.9 + ((t * 0.05 + b) % 1) * 0.3;
        const p = c.position.clone().addScaledVector(f, depth).addScaledVector(r, x); p.y += y;
        pos[i * 3] = p.x; pos[i * 3 + 1] = Math.max(0.05, p.y); pos[i * 3 + 2] = p.z;
      }
      geo.attributes.position.needsUpdate = true;
    },
  };
}
