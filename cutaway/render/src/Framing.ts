import * as THREE from "three";
import { has } from "./upgrades";

type Mark = { X: number; Z: number };

/** Corrección óptica tras el movimiento de cámara. No desplaza pies ni decorado.
 * Cada plano parte de poseCamera, que restaura la proyección en cada fotograma. */
export function frameCast(c: THREE.PerspectiveCamera, actors: Mark[], heightM: number) {
  if (!actors.length) return;
  const points = actors.flatMap(({X, Z}) => [0, heightM].map(y => new THREE.Vector3(X, y, Z).project(c)));
  let height = 0;
  for (let i = 0; i < points.length; i += 2) {
    height = Math.max(height, Math.abs(points[i + 1].y - points[i].y) / 2);
  }
  const left = Math.min(...points.map(p => p.x)), right = Math.max(...points.map(p => p.x));
  // Cuando abre los brazos, la mano llega más lejos que la cabeza.
  // Los bordes quedan como mínimo a 324 px del eje de una figura aislada.
  const pad0 = has("clay_depth") ? (actors.length > 1 ? .47 : .40) : (actors.length > 1 ? .6 : .53);
  // con el zoom del plano lleno el margen lateral se reserva antes: tras el zoom queda donde estaba (324 px del eje de una figura sola)
  const pad = BIG > 1 && has("tight_frame") ? pad0 / BIG * (actors.length > 1 ? 1.06 : 1) : pad0;   // el margen de los brazos se reserva antes del zoom
  const widen = Math.max(1, height * 3, (right - left) / (2 * pad));
  if (widen > 1) {
    c.fov = Math.atan(Math.tan(c.fov * Math.PI / 360) * widen) * 360 / Math.PI;
    c.updateProjectionMatrix();
  }
  // Corrección de centro de proyección en coordenadas normalizadas (−1…1).
  c.projectionMatrix.elements[8] += Math.max(right / widen - pad, Math.min(0, left / widen + pad));
  // Plano más lleno (NORMA desde el 22-12-2026, aprobado por Luis 19:35 con el antes y después): zoom óptico ×BIG alrededor de los pies.
  // El personaje pasa de ~1/3 a ~0,40 del alto; los pies no se mueven (siguen sobre los subtítulos), la cabeza sube hacia el
  // titular y sobra menos suelo. No mueve a nadie en el mundo ni cambia el escenario: solo recorta los lados un 17 %.
  if (BIG > 1 && has("tight_frame")) {
    const e = c.projectionMatrix.elements;
    let fy = 1; for (let i = 0; i < points.length; i += 2) fy = Math.min(fy, points[i].y / widen);
    e[0] *= BIG; e[5] *= BIG; e[8] *= BIG; e[9] = BIG * e[9] - (1 - BIG) * fy;
  }
  c.projectionMatrixInverse.copy(c.projectionMatrix).invert();
}
export const BIG = 1.2;
