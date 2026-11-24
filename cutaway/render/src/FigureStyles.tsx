import React from "react";
import { Pt } from "./types";
import { FigureStyle, Gear, L, Pose, add, anchorOffset, dir, gearEl, mix, skeleton } from "./Figure";

/** Estilos alternativos de personaje sobre el mismo esqueleto (mannequin, bean, cartoon, stick). */

const capsule = (a: Pt, b: Pt, ra: number, rb: number) => {
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  const nx = Math.cos(ang + Math.PI / 2), ny = Math.sin(ang + Math.PI / 2);
  const p1 = [a[0] + nx * ra, a[1] + ny * ra], p2 = [b[0] + nx * rb, b[1] + ny * rb];
  const p3 = [b[0] - nx * rb, b[1] - ny * rb], p4 = [a[0] - nx * ra, a[1] - ny * ra];
  return `M ${p1[0]} ${p1[1]} L ${p2[0]} ${p2[1]} A ${rb} ${rb} 0 0 0 ${p3[0]} ${p3[1]} L ${p4[0]} ${p4[1]} A ${ra} ${ra} 0 0 0 ${p1[0]} ${p1[1]} Z`;
};

const toe = (knee: Pt, ft: Pt, len: number): Pt => {
  const a = Math.atan2(ft[1] - knee[1], ft[0] - knee[0]);
  return [ft[0] + Math.cos(a - Math.PI / 2) * len, ft[1] + Math.sin(a - Math.PI / 2) * len];
};

export const AltFigure: React.FC<{ pose: Pose; color: string; style: FigureStyle; scale: number; facing: 1 | -1; lamp?: boolean; tank?: boolean; uid: string; gear?: Gear; shadow?: boolean }> =
  ({ pose, color, style, scale, facing, lamp, tank, uid, gear, shadow }) => {
    const k = skeleton(pose);
    const [ox, oy] = anchorOffset(pose);
    const gid = `afg-${uid}`;
    const faceφ = k.tφ + pose.head;
    const face = (r: number, big = false) => {          // ojos en el lado delantero de la cabeza
      const c = add(k.head, dir(faceφ + 90), r * 0.45);
      const e = add(c, dir(faceφ), r * 0.12);
      return big ? <g><ellipse cx={e[0]} cy={e[1]} rx={r * 0.2} ry={r * 0.27} fill="#fff" /><circle cx={e[0] + r * 0.07} cy={e[1]} r={r * 0.11} fill="#111" />
        <ellipse cx={e[0] - r * 0.38} cy={e[1]} rx={r * 0.16} ry={r * 0.24} fill="#fff" /><circle cx={e[0] - r * 0.33} cy={e[1]} r={r * 0.09} fill="#111" /></g>
        : <g><circle cx={e[0]} cy={e[1]} r={r * 0.11} fill="#1a1410" /><path d={`M ${add(e, dir(faceφ + 180), r * 0.55)[0]} ${add(e, dir(faceφ + 180), r * 0.55)[1]} q ${r * 0.18} ${r * 0.12} ${r * 0.34} 0`} stroke="#1a1410" strokeWidth={2.5} fill="none" strokeLinecap="round" /></g>;
    };
    const lampEl = lamp ? (() => {
      const o = k.head; const d1 = dir(82), d2 = dir(110);
      return <g><defs><radialGradient id={`al-${uid}`} cx={o[0]} cy={o[1]} r={420} gradientUnits="userSpaceOnUse"><stop offset="0" stopColor="#ffe9a0" stopOpacity="0.42" /><stop offset="1" stopColor="#fff6c8" stopOpacity="0" /></radialGradient></defs>
        <path d={`M ${o[0]} ${o[1]} L ${o[0] + d1[0] * 420} ${o[1] + d1[1] * 420} L ${o[0] + d2[0] * 420} ${o[1] + d2[1] * 420} Z`} fill={`url(#al-${uid})`} style={{ mixBlendMode: "screen" }} /></g>;
    })() : null;
    const tankEl = tank ? (() => { const d = dir(k.tφ - 90); const a = add(add(k.hip, dir(k.tφ), 14), d, 22); const b = add(add(k.hip, dir(k.tφ), 58), d, 22);
      return <path d={capsule(a, b, 11, 11)} fill="#d4d7dc" stroke="#111" strokeWidth={3} />; })() : null;
    let body: React.ReactNode = null;

    if (style === "mannequin") {
      // maniquí liso: cápsulas con grosor anatómico, cabeza ovalada, luz suave, sin contorno
      const back = mix(color, 0.32);
      const near = `url(#${gid})`;
      const limb = (a: Pt, b: Pt, ra: number, rb: number, c: string, key: string) => <path key={key} d={capsule(a, b, ra, rb)} fill={c} />;
      const part = (c: string, b: string) => [
        limb(k.hip, k.legB.knee, 10.5, 8, b, "tb"), limb(k.legB.knee, k.legB.foot, 8, 6, b, "sb"), limb(k.legB.foot, toe(k.legB.knee, k.legB.foot, 16), 6, 5, b, "pb"),
        limb(k.shoulder, k.armB.elbow, 8, 6.5, b, "ub"), limb(k.armB.elbow, k.armB.hand, 6.5, 6, b, "fb"),
        limb(k.hip, k.chest, 14, 17, c, "to"), limb(k.chest, add(k.chest, dir(faceφ), 10), 6, 6, c, "nk"),
        <ellipse key="hd" cx={k.head[0]} cy={k.head[1]} rx={15} ry={18} transform={`rotate(${faceφ},${k.head[0]},${k.head[1]})`} fill={c} />,
        limb(k.hip, k.legF.knee, 10.5, 8, c, "tf"), limb(k.legF.knee, k.legF.foot, 8, 6, c, "sf"), limb(k.legF.foot, toe(k.legF.knee, k.legF.foot, 16), 6, 5, c, "pf"),
        limb(k.shoulder, k.armF.elbow, 8, 6.5, c, "uf"), limb(k.armF.elbow, k.armF.hand, 6.5, 6, c, "ff"),
      ];
      body = <g><defs><linearGradient id={gid} gradientUnits="userSpaceOnUse" x1={-30} y1={-200} x2={40} y2={30}>
        <stop offset="0" stopColor={mix(color, 0.35, 255)} /><stop offset="0.5" stopColor={color} /><stop offset="1" stopColor={mix(color, 0.25)} /></linearGradient></defs>
        <g style={{ filter: "drop-shadow(0 0 2px rgba(0,0,0,.8))" }}>{part(near, back)}</g>{gearEl(gear, k.head, faceφ, color, 0, "g")}</g>;
    } else if (style === "bean") {
      // muñeco redondeado: cuerpo-alubia grande, cabeza grande unida, extremidades cortas y gruesas, ojos
      const back = mix(color, 0.3);
      const top = add(k.hip, dir(k.tφ), 64);
      const limb = (a: Pt, b: Pt, w: number, c: string, key: string) => <line key={key} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={c} strokeWidth={w} strokeLinecap="round" />;
      const mid = (a: Pt, b: Pt, f: number): Pt => [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f];
      const legEnd = (lg: { knee: Pt; foot: Pt }) => mid(k.hip, lg.foot, 0.78);
      const armEnd = (am: { elbow: Pt; hand: Pt }) => mid(k.shoulder, am.hand, 0.8);
      const part = (c: string, b: string, g: number) => [
        limb(add(k.hip, dir(k.tφ), 10), legEnd(k.legB), 22 + g, b, "lb"), limb(k.shoulder, armEnd(k.armB), 18 + g, b, "ab"),
        <path key="bd" d={capsule(add(k.hip, dir(k.tφ), 6), top, 30 + g / 2, 34 + g / 2)} fill={c} />,
        limb(add(k.hip, dir(k.tφ), 10), legEnd(k.legF), 22 + g, c, "lf"), limb(k.shoulder, armEnd(k.armF), 18 + g, c, "af"),
      ];
      body = <g>{part("#0d0e12", "#0d0e12", 7)}{part(color, back, 0)}
        <path d={capsule(add(k.hip, dir(k.tφ), 6), top, 30, 34)} fill="#fff" opacity={0.12} transform="translate(-6,-4) scale(0.92)" />
        {(() => { const c = add(top, dir(faceφ + 90), 12); const e1 = add(c, dir(faceφ), 6); const e2 = add(c, dir(faceφ + 90), -14);
          return <g><ellipse cx={e1[0]} cy={e1[1]} rx={6.5} ry={9} fill="#fff" /><circle cx={e1[0] + 2} cy={e1[1]} r={3.6} fill="#111" />
            <ellipse cx={e2[0]} cy={e2[1] + 1} rx={5} ry={8} fill="#fff" /><circle cx={e2[0] + 2} cy={e2[1] + 1} r={3} fill="#111" /></g>; })()}
        {gearEl(gear, add(top, dir(k.tφ), -4), faceφ, color, 0, "g")}</g>;
    } else if (style === "cartoon") {
      // dibujo animado con ropa: cabeza de piel con ojo y boca, camiseta de color, pantalón oscuro, zapatos, contorno
      const skin = "#f0c39a", skinB = "#d9a57c", pants = "#2d3442", pantsB = "#1f2530", shoe = "#151515";
      const limb = (a: Pt, b: Pt, ra: number, rb: number, c: string, key: string) => <path key={key} d={capsule(a, b, ra, rb)} fill={c} stroke="#111" strokeWidth={3.2} />;
      const shirt = color, shirtB = mix(color, 0.3);
      body = <g>
        {limb(k.hip, k.legB.knee, 10, 8.5, pantsB, "tb")}{limb(k.legB.knee, k.legB.foot, 8.5, 7.5, pantsB, "sb")}{limb(k.legB.foot, toe(k.legB.knee, k.legB.foot, 18), 7, 6, shoe, "pb")}
        {limb(k.shoulder, k.armB.elbow, 8, 7, shirtB, "ub")}{limb(k.armB.elbow, k.armB.hand, 6.5, 6, skinB, "fb")}
        {limb(k.hip, k.legF.knee, 10, 8.5, pants, "tf")}
        {limb(k.hip, k.chest, 14, 17, shirt, "to")}
        {limb(k.chest, add(k.chest, dir(faceφ), 10), 6, 6, skin, "nk")}
        <circle cx={k.head[0]} cy={k.head[1]} r={L.head + 1} fill={skin} stroke="#111" strokeWidth={3.2} />
        {(() => { const ear = add(k.head, dir(faceφ - 90), 3); return <ellipse cx={ear[0]} cy={ear[1] + 2} rx={4} ry={5.5} fill={skinB} stroke="#111" strokeWidth={2} />; })()}
        {face(L.head)}
        {gearEl(gear ?? "hair", k.head, faceφ, color, 0, "g")}
        {limb(k.legF.knee, k.legF.foot, 8.5, 7.5, pants, "sf")}{limb(k.legF.foot, toe(k.legF.knee, k.legF.foot, 18), 7, 6, shoe, "pf")}
        {limb(k.shoulder, k.armF.elbow, 8, 7, shirt, "uf")}{limb(k.armF.elbow, k.armF.hand, 6.5, 6, skin, "ff")}
      </g>;
    } else {
      // stick: monigote clásico de trazo grueso con contorno y cabeza en anillo
      const ln = (a: Pt, b: Pt, w: number, c: string, key: string) => <line key={key} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={c} strokeWidth={w} strokeLinecap="round" />;
      const all = (c: string, w: number, ring: number) => [
        ln(k.hip, k.legB.knee, w, c, "a"), ln(k.legB.knee, k.legB.foot, w, c, "b"), ln(k.shoulder, k.armB.elbow, w, c, "c"), ln(k.armB.elbow, k.armB.hand, w, c, "d"),
        ln(k.hip, add(k.chest, dir(k.tφ), 4), w, c, "e"),
        ln(k.hip, k.legF.knee, w, c, "f"), ln(k.legF.knee, k.legF.foot, w, c, "g"), ln(k.shoulder, k.armF.elbow, w, c, "h"), ln(k.armF.elbow, k.armF.hand, w, c, "i"),
        <circle key="hd" cx={k.head[0]} cy={k.head[1]} r={L.head + 2} fill="none" stroke={c} strokeWidth={ring} />,
      ];
      body = <g>{all("#0b0c0f", 17, 15)}{all(color, 10, 8)}<circle cx={k.head[0]} cy={k.head[1]} r={L.head - 3} fill={mix(color, 0.55, 255)} opacity={0.35} /></g>;
    }
    return (
      <g transform={`scale(${facing * scale},${scale})`}>
        {shadow && pose.anchor === "ground" ? <ellipse cx={0} cy={-1} rx={pose.body > 45 ? 70 : 40} ry={7} fill="#000" opacity={0.32} /> : null}
        <g transform={`translate(${ox},${oy})`}>{lampEl}{tankEl}{body}</g>
      </g>
    );
  };
