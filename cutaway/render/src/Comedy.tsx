import React from "react";
import { EASE, clamp } from "./util";

/* ============================================================================================
 * Humor (Luis, 10-12-2026): guías de supervivencia en broma al estilo de los Shorts de humor de un
 * personaje plano, pero con NUESTRO personaje: «Mayday Mike», socorrista torpe con casco amarillo,
 * chaleco salvavidas naranja y bigote. Se usa como gráfico del estilo infografía:
 *   graphic: {type: "mascot", pose, mood, x, y, scale, flip, prop}
 *   graphic: {type: "shark", motion: swim|bite|circle|flee, x, y, scale, flip}
 *   graphic: {type: "cross"}   aspa roja grande encima de lo que hay («¡NO!»)
 * ========================================================================================== */

type GP = { g: Record<string, unknown>; bt: number; t: number };
const SW = 1080;
const INK = "#1d1d22", SKIN = "#f3c9a2", VEST = "#ff7a1a", HAT = "#ffcf3a", SHIRT = "#2f6bd8", PANTS = "#2b2f3a";

export type MascotPose = "stand" | "panic" | "run" | "point" | "flex" | "dead" | "swim" | "punch" | "think" | "shrug" | "sit" | "wave";
export type MascotMood = "happy" | "scared" | "smug" | "dead" | "angry" | "shock";

const limb = (x1: number, y1: number, x2: number, y2: number, w: number, c: string) =>
  <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={c} strokeWidth={w} strokeLinecap="round" />;

/** Cara: ojos grandes (o aspas si dead), cejas según el humor, bigote y boca. */
const Face: React.FC<{ mood: MascotMood; t: number }> = ({ mood, t }) => {
  const blink = Math.sin(t * 2.3) > 0.985 ? 0.15 : 1;
  const eye = (cx: number) => mood === "dead"
    ? <g stroke={INK} strokeWidth={7} strokeLinecap="round">{limb(cx - 12, -12, cx + 12, 12, 7, INK)}{limb(cx - 12, 12, cx + 12, -12, 7, INK)}</g>
    : <g><ellipse cx={cx} cy={0} rx={mood === "shock" || mood === "scared" ? 22 : 18} ry={(mood === "shock" || mood === "scared" ? 26 : 21) * blink} fill="#fff" stroke={INK} strokeWidth={5} />
      <circle cx={cx + (mood === "smug" ? 5 : 0)} cy={mood === "smug" ? 4 : 2} r={mood === "scared" || mood === "shock" ? 6 : 9} fill={INK} /></g>;
  const brow = (cx: number, s: number) => {
    const a = mood === "angry" ? 14 * s : mood === "scared" ? -12 * s : mood === "smug" ? 6 * s : 0;
    const y = mood === "shock" || mood === "scared" ? -42 : -34;
    return <line x1={cx - 18} y1={y - a / 2} x2={cx + 18} y2={y + a / 2} stroke={INK} strokeWidth={8} strokeLinecap="round" />;
  };
  const mouth = mood === "happy" || mood === "smug" ? <path d="M -22 52 Q 0 74 24 50" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    : mood === "dead" ? <path d="M -18 58 L 18 58" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    : mood === "angry" ? <path d="M -22 64 Q 0 48 22 64" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    : <ellipse cx={0} cy={60} rx={16} ry={mood === "shock" ? 22 : 15} fill="#5a1a1a" stroke={INK} strokeWidth={6} />;
  return <g>
    {eye(-30)}{eye(30)}{brow(-30, 1)}{brow(30, -1)}
    <path d="M -36 34 Q -18 22 0 32 Q 18 22 36 34 Q 22 46 0 40 Q -22 46 -36 34 Z" fill="#6a3a1a" stroke={INK} strokeWidth={4} />
    {mouth}
  </g>;
};

/** Mayday Mike (centro de los pies en 0,0; mide ~520 px a escala 1). */
export const Mike: React.FC<{ pose: MascotPose; mood: MascotMood; t: number; prop?: string }> = ({ pose, mood, t, prop }) => {
  const sw = Math.sin(t * 9), sl = Math.sin(t * 3);
  const jit = pose === "panic" ? 5 * Math.sin(t * 40) : 0;
  if (pose === "dead") {   // tumbado boca arriba, una pierna que tiembla
    return <g transform="translate(0,-40)">
      <g transform="rotate(-90)">
        {limb(-22, 10, -22, 150, 26, PANTS)}{limb(22, 10, 22 + 8 * Math.sin(t * 20), 150, 26, PANTS)}
        <rect x={-62} y={-180} width={124} height={190} rx={40} fill={SHIRT} stroke={INK} strokeWidth={6} />
        <rect x={-58} y={-176} width={116} height={150} rx={34} fill={VEST} stroke={INK} strokeWidth={6} />
        {limb(-60, -150, -110, -40, 22, SKIN)}{limb(60, -150, 110, -40, 22, SKIN)}
        <g transform="translate(0,-270)"><circle r={96} fill={SKIN} stroke={INK} strokeWidth={7} /><Face mood="dead" t={t} />
          <path d="M -104 -40 Q 0 -150 104 -40 Z" fill={HAT} stroke={INK} strokeWidth={7} transform="rotate(25) translate(30,-40)" /></g>
      </g>
    </g>;
  }
  const horiz = pose === "swim";
  // brazos: [hombro izq → mano izq], [hombro dcho → mano dcha] en coordenadas del torso
  const arms: Record<string, [number, number, number, number]> = {
    stand: [-80, -40, 80, -40], panic: [-140, -300 + 20 * sw, 140, -300 - 20 * sw], run: [-90 * sw, -120, 90 * sw, -120],
    point: [-70, -30, 70, -330], flex: [-150, -250, 150, -250], swim: [-160, -200 + 80 * sw, 160, -200 - 80 * sw],
    punch: [-60, -120, 190, -220], think: [-70, -30, 30, -300], shrug: [-150, -230, 150, -230], sit: [-80, -60, 80, -60], wave: [-80, -40, 120 + 30 * sw, -330],
  };
  const [lx, ly, rx, ry] = arms[pose] ?? arms.stand;
  const legs = pose === "run" ? [-50 * sw, 50 * sw] : pose === "sit" ? [70, 70] : [0, 0];
  const body = <g transform={`translate(${jit},0)`}>
    {/* piernas */}
    {pose === "sit" ? <g>{limb(-24, -110, 70, -110, 28, PANTS)}{limb(24, -110, 90, -110, 28, PANTS)}{limb(70, -110, 70, -10, 26, PANTS)}{limb(90, -110, 96, -10, 26, PANTS)}</g>
      : <g>{limb(-24, -110, -24 + legs[0], -14, 28, PANTS)}{limb(24, -110, 24 + legs[1], -14, 28, PANTS)}
        <ellipse cx={-30 + legs[0]} cy={-8} rx={30} ry={14} fill="#fff" stroke={INK} strokeWidth={5} /><ellipse cx={30 + legs[1]} cy={-8} rx={30} ry={14} fill="#fff" stroke={INK} strokeWidth={5} /></g>}
    {/* torso con chaleco */}
    <rect x={-66} y={-300} width={132} height={200} rx={44} fill={SHIRT} stroke={INK} strokeWidth={6} />
    <path d="M -62 -270 Q -62 -296 -30 -296 L -12 -296 L -12 -116 L -50 -116 Q -62 -116 -62 -130 Z" fill={VEST} stroke={INK} strokeWidth={6} />
    <path d="M 62 -270 Q 62 -296 30 -296 L 12 -296 L 12 -116 L 50 -116 Q 62 -116 62 -130 Z" fill={VEST} stroke={INK} strokeWidth={6} />
    {[-250, -200, -150].map((y) => <line key={y} x1={-56} y1={y} x2={-18} y2={y} stroke="#fff" strokeWidth={6} opacity={0.85} />)}
    {/* brazos */}
    {limb(-56, -270, lx, ly, 24, SKIN)}{limb(56, -270, rx, ry, 24, SKIN)}
    <circle cx={lx} cy={ly} r={17} fill={SKIN} stroke={INK} strokeWidth={4} /><circle cx={rx} cy={ry} r={17} fill={SKIN} stroke={INK} strokeWidth={4} />
    {pose === "flex" ? <g><circle cx={-110} cy={-262} r={26} fill={SKIN} stroke={INK} strokeWidth={4} /><circle cx={110} cy={-262} r={26} fill={SKIN} stroke={INK} strokeWidth={4} /></g> : null}
    {prop === "fish" ? <g transform={`translate(${rx},${ry})`}><ellipse cx={30} rx={44} ry={20} fill="#9ac0d8" stroke={INK} strokeWidth={5} /><path d="M 70 0 L 96 -20 L 96 20 Z" fill="#9ac0d8" stroke={INK} strokeWidth={5} /><circle cx={6} cy={-4} r={5} fill={INK} /></g> : null}
    {prop === "phone" ? <rect x={rx - 18} y={ry - 50} width={36} height={64} rx={8} fill={INK} /> : null}
    {prop === "hotdog" ? <g transform={`translate(${rx},${ry - 20}) rotate(-20)`}><rect x={-46} y={-14} width={92} height={28} rx={14} fill="#f3c27a" stroke={INK} strokeWidth={5} /><rect x={-40} y={-8} width={80} height={16} rx={8} fill="#c8503a" /><path d="M -34 -2 q 10 -8 20 0 q 10 8 20 0 q 10 -8 20 0" stroke="#ffcf3a" strokeWidth={4} fill="none" /></g> : null}
    {prop === "drink" ? <g transform={`translate(${rx},${ry})`}><path d="M -20 -60 L 20 -60 L 12 10 L -12 10 Z" fill="#ffd2e4" stroke={INK} strokeWidth={5} /><line x1={8} y1={-60} x2={24} y2={-92} stroke="#ff5a4a" strokeWidth={6} /></g> : null}
    {/* cabeza con casco */}
    <g transform={`translate(0,-400) rotate(${pose === "think" ? -8 : pose === "shrug" ? 6 : 2 * sl})`}>
      <circle r={96} fill={SKIN} stroke={INK} strokeWidth={7} />
      <circle cx={-96} cy={10} r={18} fill={SKIN} stroke={INK} strokeWidth={5} /><circle cx={96} cy={10} r={18} fill={SKIN} stroke={INK} strokeWidth={5} />
      <Face mood={mood} t={t} />
      <path d="M -108 -44 Q -104 -150 0 -152 Q 104 -150 108 -44 Z" fill={HAT} stroke={INK} strokeWidth={7} />
      <rect x={-124} y={-52} width={248} height={22} rx={11} fill={HAT} stroke={INK} strokeWidth={6} />
      <text y={-80} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={46} fill={INK}>M</text>
    </g>
    {pose === "panic" || mood === "scared" ? [0, 1, 2].map((i) => <path key={i} d={`M ${-150 + i * 18} ${-520 - i * 14} q 8 -20 0 -40`} stroke="#9ad6ff" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.5 + 0.5 * Math.sin(t * 8 + i)} />) : null}
  </g>;
  return horiz ? <g transform="translate(230,-170) rotate(-80)">{body}</g> : body;   // nadando: girado sobre los pies y recentrado
};

const MascotG: React.FC<GP> = ({ g, bt, t }) => {
  const x = (g.x as number ?? 0.5) * SW, y = (g.y as number) ?? 1330, s = ((g.scale as number) ?? 1) * 1.25;   // un 25 % más grande: el personaje es el protagonista del plano
  const k = EASE.out(clamp(bt / 0.28));
  const bob = g.pose === "run" ? 10 * Math.abs(Math.sin(t * 9)) : 4 * Math.sin(t * 2.4);
  return <g transform={`translate(${x},${y - bob}) scale(${(g.flip ? -1 : 1) * s * (0.85 + 0.15 * k)},${s * (0.85 + 0.15 * k)})`} opacity={clamp(bt / 0.12)}>
    <ellipse cx={0} cy={6} rx={110} ry={18} fill="#000" opacity={0.18} />
    <Mike pose={(g.pose as MascotPose) ?? "stand"} mood={(g.mood as MascotMood) ?? "happy"} t={t} prop={g.prop as string | undefined} />
  </g>;
};

/** Tiburón de dibujo (de perfil, boca que se abre). swim = cruza; bite = se lanza y muerde; circle = solo la aleta dando vueltas; flee = huye. */
export const Shark: React.FC<{ open: number; t: number }> = ({ open, t }) => {
  const tail = 10 * Math.sin(t * 6);
  return <g>
    <path d={`M -330 0 Q -250 -110 0 -110 Q 230 -110 330 -20 Q 250 ${30 + 60 * open} 120 ${70} Q -60 110 -250 40 Q -300 20 -330 0 Z`} fill="#7d8fa3" stroke={INK} strokeWidth={8} />
    <path d="M -230 20 Q -60 100 140 66 Q 250 40 320 -10 Q 240 50 120 70 Q -60 108 -230 20 Z" fill="#e8eef3" />
    <path d="M -40 -104 L 30 -250 L 90 -104 Z" fill="#7d8fa3" stroke={INK} strokeWidth={8} />
    <path d={`M -320 0 L -440 ${-120 + tail} L -400 0 L -440 ${110 + tail} Z`} fill="#7d8fa3" stroke={INK} strokeWidth={8} />
    <path d="M 0 40 L 60 150 L 100 50 Z" fill="#7d8fa3" stroke={INK} strokeWidth={7} />
    <circle cx={190} cy={-46} r={20} fill="#fff" stroke={INK} strokeWidth={5} /><circle cx={196} cy={-44} r={10} fill={INK} />
    <line x1={150} y1={-74} x2={226} y2={-60} stroke={INK} strokeWidth={9} strokeLinecap="round" />
    {[0, 1, 2].map((i) => <path key={i} d={`M ${80 + i * 22} -30 q 6 30 0 60`} stroke={INK} strokeWidth={5} fill="none" opacity={0.6} />)}
    {/* boca con dientes */}
    <path d={`M 150 ${30} L 320 ${-10} L 300 ${20 + 70 * open} L 160 ${50 + 40 * open} Z`} fill="#5a1a22" stroke={INK} strokeWidth={6} opacity={open > 0.05 ? 1 : 0} />
    {open > 0.05 ? [0, 1, 2, 3, 4].map((i) => <path key={i} d={`M ${170 + i * 30} ${24 - i * 7} l 12 ${22 * open} l 12 ${-22 * open} Z`} fill="#fff" stroke={INK} strokeWidth={3} />) : null}
  </g>;
};

const SharkG: React.FC<GP> = ({ g, bt, t }) => {
  const m = (g.motion as string) ?? "swim"; const s = (g.scale as number) ?? 1; const flip = g.flip ? -1 : 1;
  let x = ((g.x as number) ?? 0.5) * SW, y = (g.y as number) ?? 1060, open = 0.15 + 0.15 * Math.sin(t * 3), rot = 3 * Math.sin(t * 2);
  if (m === "swim") x += flip * (-260 + 520 * clamp(bt / 3.5));
  if (m === "bite") { const p = EASE.out(clamp(bt / 0.45)); x += flip * (-320 + 320 * p); open = bt < 0.45 ? 0.2 + 0.8 * p : Math.max(0, 1 - (bt - 0.45) * 5); rot = -8 * flip * (1 - p); }
  if (m === "flee") { x += flip * (-900 * EASE.in(clamp(bt / 1.2))); open = 0.05; rot = 10 * flip; }
  if (m === "circle") {   // solo la aleta asoma y da vueltas
    const a = t * 1.6; const fx = ((g.x as number) ?? 0.5) * SW + 300 * Math.cos(a), fy = y + 40 * Math.sin(a);
    return <g transform={`translate(${fx},${fy}) scale(${Math.cos(a) > 0 ? 1 : -1},1)`}><path d="M -60 0 L 0 -150 L 70 0 Z" fill="#7d8fa3" stroke={INK} strokeWidth={8} />
      <path d="M -110 4 Q 0 -14 120 4" stroke="#fff" strokeWidth={8} fill="none" opacity={0.8} /></g>;
  }
  return <g transform={`translate(${x},${y}) rotate(${rot}) scale(${flip * s},${s})`}><Shark open={open} t={t} /></g>;
};

/** Aspa roja enorme encima («¡NO lo hagas!»), se dibuja en dos trazos. */
const CrossG: React.FC<GP> = ({ g, bt }) => {
  const c = ((g.y as number) ?? 1050), r = 300, a = clamp(bt / 0.18), b = clamp((bt - 0.14) / 0.18);
  return <g stroke="#ff2f2f" strokeWidth={46} strokeLinecap="round" opacity={0.95}>
    <line x1={SW / 2 - r} y1={c - r} x2={SW / 2 - r + 2 * r * a} y2={c - r + 2 * r * a} />
    {b > 0 ? <line x1={SW / 2 + r} y1={c - r} x2={SW / 2 + r - 2 * r * b} y2={c - r + 2 * r * b} /> : null}
  </g>;
};

/** Gaviota que cruza volando (con un perrito en el pico si hotdog). */
const GullG: React.FC<GP> = ({ g, bt, t }) => {
  const p = clamp(bt / 1.6); const x = -150 + (SW + 300) * p, y = ((g.y as number) ?? 820) - 120 * Math.sin(p * Math.PI); const f = 30 * Math.sin(t * 16);
  return <g transform={`translate(${x},${y}) scale(1.3)`}>
    <path d={`M -70 ${-f} Q -35 -30 0 0 Q 35 -30 70 ${-f}`} fill="none" stroke={INK} strokeWidth={10} strokeLinecap="round" />
    <ellipse cx={0} cy={8} rx={42} ry={20} fill="#fff" stroke={INK} strokeWidth={6} /><circle cx={38} cy={-6} r={16} fill="#fff" stroke={INK} strokeWidth={6} />
    <circle cx={42} cy={-9} r={4} fill={INK} /><path d="M 52 -4 L 76 2 L 52 8 Z" fill="#ffb020" stroke={INK} strokeWidth={3} />
    {g.hotdog ? <g transform="translate(86,8) rotate(15)"><rect x={-30} y={-9} width={60} height={18} rx={9} fill="#f3c27a" stroke={INK} strokeWidth={4} /><rect x={-26} y={-5} width={52} height={10} rx={5} fill="#c8503a" /></g> : null}
  </g>;
};

export const COMEDY_GRAPHICS: Record<string, React.FC<GP>> = { mascot: MascotG, shark: SharkG, cross: CrossG, gull: GullG };

/** Fondos de humor: colores planos vivos con rayos de sol giratorios (*_burst), mar con olas y playa. */
export const COMEDY_BG: Record<string, [string, string]> = {
  pink_burst: ["#ff7eb3", "#ff5c9e"], yellow_burst: ["#ffd84a", "#ffc21a"], red: ["#c8323c", "#8e1f28"], green: ["#2f8f4e", "#1d6a37"],
  sea: ["#3fa9e6", "#0f5e9c"], beach: ["#8fd3ff", "#bfe7ff"], purple: ["#6a4bc4", "#3e2a80"],
};
export const ComedyLayer: React.FC<{ bg: string; t: number }> = ({ bg, t }) => {
  if (bg.endsWith("_burst")) {
    const c = bg === "pink_burst" ? "#ffa8cf" : "#ffe98a";
    return <g transform={`translate(${SW / 2},1050) rotate(${t * 8})`}>{[...Array(16)].map((_, i) =>
      <path key={i} d={`M 0 0 L ${2200 * Math.cos((i * 2 * Math.PI) / 16)} ${2200 * Math.sin((i * 2 * Math.PI) / 16)} L ${2200 * Math.cos(((i + 0.5) * 2 * Math.PI) / 16)} ${2200 * Math.sin(((i + 0.5) * 2 * Math.PI) / 16)} Z`} fill={c} opacity={0.6} />)}</g>;
  }
  if (bg === "sea") return <g>{[0, 1, 2, 3].map((i) => <path key={i} d={`M 0 ${900 + i * 260} ${[...Array(12)].map((_, j) => `Q ${j * 90 + 45} ${900 + i * 260 + 26 * Math.sin(t * 2 + j + i)} ${(j + 1) * 90} ${900 + i * 260}`).join(" ")}`} stroke="#fff" strokeWidth={8} fill="none" opacity={0.35} />)}
    <rect x={0} y={0} width={SW} height={760} fill="#8fd3ff" /><circle cx={860} cy={300} r={90} fill="#ffe46b" />
    <path d={`M 0 760 ${[...Array(12)].map((_, j) => `Q ${j * 90 + 45} ${760 + 22 * Math.sin(t * 2.2 + j)} ${(j + 1) * 90} 760`).join(" ")} L ${SW} 790 L 0 790 Z`} fill="#3fa9e6" /></g>;
  if (bg === "beach") return <g><circle cx={850} cy={330} r={95} fill="#ffe46b" /><rect x={0} y={1000} width={SW} height={180} fill="#3fa9e6" />
    <path d={`M 0 1000 ${[...Array(12)].map((_, j) => `Q ${j * 90 + 45} ${1000 + 18 * Math.sin(t * 2.4 + j)} ${(j + 1) * 90} 1000`).join(" ")}`} stroke="#fff" strokeWidth={10} fill="none" />
    <rect x={0} y={1170} width={SW} height={760} fill="#f3d58b" /><g transform="translate(180,1180)"><line x1={0} y1={0} x2={30} y2={-360} stroke="#7a5a3a" strokeWidth={10} />
      <path d="M -150 -330 Q 30 -470 210 -330 Z" fill="#ff5a4a" stroke={INK} strokeWidth={6} /></g></g>;
  return null;
};
