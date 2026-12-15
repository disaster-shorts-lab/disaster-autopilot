/** Acabados del kit. Las coordenadas de los motivos están en metros, con origen en el
 * centro de la pared a ras de suelo. Se pintan una vez al construir la habitación. */
import * as THREE from "three";

export type RoomFinish = "acoustic" | "deco" | "oak";
type Brush = CanvasRenderingContext2D;
type Surface = THREE.Mesh<THREE.BufferGeometry, THREE.MeshStandardMaterial | THREE.MeshToonMaterial>;

function stroke(c: Brush, tint: string, width: number) {
  c.strokeStyle = tint;
  c.lineWidth = width;
  c.stroke();
}

function strip(c: Brush, tint: string) {
  // Resplandor y difusor de la tira en el mismo mapa, sin añadir luces a la escena.
  for (const [width, alpha] of [[0.38, 0.07], [0.19, 0.14], [0.09, 0.32], [0.045, 1]]) {
    c.globalAlpha = alpha;
    stroke(c, tint, width);
  }
  stroke(c, "#fff6ee", 0.017);
}

function acoustic(c: Brush, halfWidth: number, height: number) {
  const r = 0.38, pitch = Math.sqrt(3) * r;
  for (let row = 0; row * 1.5 * r < height + r; row++) {
    const y = row * 1.5 * r, n = Math.ceil(halfWidth / pitch);
    for (let i = -n; i <= n; i++) {
      const x = (i + (row % 2) * 0.5) * pitch;
      c.beginPath();
      for (let j = 0; j < 6; j++) {
        const a = j * Math.PI / 3;
        c.lineTo(x + (r - 0.015) * Math.sin(a), y + (r - 0.015) * Math.cos(a));
      }
      c.closePath();
      c.fillStyle = (i + row) % 3 ? "rgba(10,6,40,.16)" : "rgba(200,190,255,.09)";
      c.fill();
      stroke(c, "rgba(20,14,55,.38)", 0.028);
      c.beginPath();
      c.moveTo(x - pitch * 0.47, y + r * 0.45);
      c.lineTo(x, y + r * 0.90);
      c.lineTo(x + pitch * 0.47, y + r * 0.45);
      stroke(c, "rgba(230,235,255,.25)", 0.016);
      if (row === 3 && Math.abs(i + 0.5) === 2.5) strip(c, x < 0 ? "#52fff0" : "#fc69c8");
    }
  }
}

function deco(c: Brush, halfWidth: number) {
  // Abanicos de latón y molduras escalonadas a los lados, sin cruzar el letrero central.
  for (let i = -Math.ceil(halfWidth); i <= halfWidth; i++) {
    for (let j = 0; j < 3; j++) {
      c.beginPath();
      c.arc(i, 0.1, 0.45 - j * 0.12, 0, Math.PI);
      stroke(c, "rgba(255,201,138,.44)", 0.018);
    }
  }
  c.fillStyle = "rgba(19,5,45,.22)";
  c.fillRect(-halfWidth, 0, halfWidth * 2, 0.65);
  c.fillStyle = "#ccb179";
  c.fillRect(-halfWidth, 0.64, halfWidth * 2, 0.025);
  for (const side of [-1, 1]) {
    for (let j = 0; j < 4; j++) {
      const x = side * (1.29 + j * 0.15);
      c.beginPath();
      c.moveTo(x, 0.7);
      c.lineTo(x, 2.15 + j * 0.14);
      c.lineTo(x + side * 0.52, 2.67 + j * 0.14);
      c.lineTo(side * halfWidth, 2.67 + j * 0.14);
      if (j === 1) strip(c, side < 0 ? "#ff70cf" : "#58edff");
      else stroke(c, "rgba(255,202,162,.55)", 0.024);
    }
  }
}

function oak(c: Brush, halfWidth: number, height: number) {
  c.fillStyle = "#e7c39e";
  c.fillRect(-halfWidth, 0.84, halfWidth * 2, height);
  for (let i = -Math.ceil(halfWidth / 0.2); i * 0.2 < halfWidth; i++) {
    const x = i * 0.2;
    c.fillStyle = i % 3 ? "#ebcba8" : "#dfbc94";
    c.fillRect(x, 0.86, 0.18, height);
    c.fillStyle = "#b48465";
    c.fillRect(x + 0.18, 0.86, 0.02, height);
    c.fillStyle = "#f7debd";
    c.fillRect(x, 0.86, 0.02, height);
  }
  c.fillStyle = "#fffcde";
  c.fillRect(-halfWidth, 0.8, halfWidth * 2, 0.06);
}

function flooring(c: Brush, kind: RoomFinish) {
  // Módulo de 2,4 × 2,4 m. El centro permanece tranquilo para leer las piernas y los pies.
  const planks = kind === "acoustic", step = planks ? 0.4 : 1.2;
  for (let j = 0; j < (planks ? 6 : 2); j++) {
    const y = j * step;
    c.fillStyle = j % 2 ? "rgba(22,17,54,.05)" : "rgba(255,243,235,.04)";
    c.fillRect(0, y, 2.4, step);
    c.fillStyle = "rgba(24,16,40,.23)";
    c.fillRect(0, y, 2.4, 0.012);
    c.fillRect(planks ? 0.36 * j : 0, y, 0.012, step);
    if (!planks) c.fillRect(1.2, y, 0.012, step);
    c.fillStyle = "rgba(255,249,230,.2)";
    c.fillRect(0, y + 0.012, 2.4, 0.012);
    if (kind === "deco") {
      for (const x of [0.6, 1.8]) {
        c.beginPath();
        c.moveTo(x, y + 0.08); c.lineTo(x + 0.52, y + 0.6);
        c.lineTo(x, y + 1.12); c.lineTo(x - 0.52, y + 0.6); c.closePath();
        stroke(c, "rgba(252,199,147,.18)", 0.018);
      }
    }
  }
}

function paint(mesh: Surface, wall: boolean, metersX: number, metersY: number, repeatX: number, repeatY: number) {
  const cv = document.createElement("canvas");
  cv.width = wall ? 1536 : 512;
  cv.height = 512;
  const c = cv.getContext("2d")!;
  // T() reutiliza materiales entre escenarios. El acabado pertenece solo a esta superficie.
  const material = mesh.material.clone();
  c.fillStyle = "#" + material.color.getHexString();
  c.fillRect(0, 0, cv.width, cv.height);
  c.setTransform(cv.width / metersX, 0, 0, -cv.height / metersY, wall ? cv.width / 2 : 0, cv.height);
  c.lineJoin = "round";
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace;
  if (!wall) tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeatX, repeatY);
  material.color.set(0xffffff);
  material.map = tex;
  mesh.material = material;
  return c;
}

export function finishRoom(kind: RoomFinish, wall: Surface, floor: Surface, wallWidth: number, wallHeight: number, ceil: number, floorSize: readonly [number, number]) {
  const brush = paint(wall, true, wallWidth, ceil, 1, wallHeight / ceil);
  ({ acoustic, deco, oak })[kind](brush, wallWidth / 2, ceil);
  flooring(paint(floor, false, 2.4, 2.4, floorSize[0] / 2.4, floorSize[1] / 2.4), kind);
}
