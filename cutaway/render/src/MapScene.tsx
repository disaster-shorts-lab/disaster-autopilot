import React, { useMemo } from "react";
import { geoGraticule10, geoMercator, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import { evolvePath, getLength, getPointAtLength, getTangentAtLength } from "@remotion/paths";
import countries50 from "world-atlas/countries-50m.json";
import { MapVisual } from "./types";
import { EASE, clamp } from "./util";
import { Vehicle } from "./Vehicles";

const SW = 1080, SH = 1920;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const COUNTRIES = (feature(countries50 as any, (countries50 as any).objects.countries) as any).features as any[];

export const MapScene: React.FC<{ v: MapVisual; t: number; dur: number }> = ({ v, t, dur }) => {
  const u = clamp(t / Math.max(0.01, dur));
  const proj = useMemo(() => {
    let bbox = v.bbox;
    if (!bbox && v.center) { const s = 40 / (v.zoom ?? 1); bbox = [v.center[0] - s, v.center[1] - s * 0.8, v.center[0] + s, v.center[1] + s * 0.8]; }
    if (!bbox) bbox = [-170, -58, 190, 80];
    return geoMercator().fitExtent([[70, 420], [SW - 70, SH - 520]], { type: "MultiPoint", coordinates: [[bbox[0], bbox[1]], [bbox[2], bbox[3]]] } as never);
  }, [v.bbox, v.center, v.zoom]);
  const path = geoPath(proj);
  const hl = new Set((v.highlight ?? []).map((s) => s.toLowerCase()));
  const routeD = v.route ? path({ type: "LineString", coordinates: v.route.coords } as never) ?? "" : "";
  const prog = EASE.inOut(clamp((t - 0.3) / Math.max(0.5, dur * 0.75)));
  const push = 1 + 0.06 * EASE.inOut(u);
  let tip: { x: number; y: number; a: number } | null = null;
  if (routeD && v.route?.vehicle) {
    const L = getLength(routeD); const at = Math.max(0.01, L * prog);
    const p = getPointAtLength(routeD, at); const tg = getTangentAtLength(routeD, at);
    if (p && tg) tip = { x: p.x, y: p.y, a: Math.atan2(tg.y, tg.x) * 180 / Math.PI };
  }
  return (
    <svg width={SW} height={SH} style={{ position: "absolute", inset: 0 }}>
      <defs><radialGradient id="ocean" cx="0.5" cy="0.45" r="0.8"><stop offset="0" stopColor="#14304a" /><stop offset="1" stopColor="#060d16" /></radialGradient></defs>
      <rect width={SW} height={SH} fill="url(#ocean)" />
      <g transform={`translate(${SW / 2},${SH / 2}) scale(${push}) translate(${-SW / 2},${-SH / 2})`}>
        <path d={path(geoGraticule10()) ?? ""} fill="none" stroke="#2a4a66" strokeWidth={1.2} opacity={0.5} />
        {COUNTRIES.map((f, i) => {
          const on = hl.has(String(f.properties?.name ?? "").toLowerCase());
          return <path key={i} d={path(f) ?? ""} fill={on ? "#c8402e" : "#2e3a46"} stroke={on ? "#ffb4a0" : "#5d6f80"} strokeWidth={on ? 2.5 : 1} />;
        })}
        {routeD ? <path d={routeD} fill="none" stroke={v.route?.color ?? "#ffd23a"} strokeWidth={7} strokeLinecap="round"
          strokeDasharray={v.route?.dashed ? "18 14" : undefined} {...(v.route?.dashed ? {} : evolvePath(prog, routeD))} /> : null}
        {tip ? <g transform={`translate(${tip.x},${tip.y}) rotate(${tip.a}) scale(0.11)`}><Vehicle v={{ type: v.route!.vehicle!, x: 0, y: 0 }} t={t} lit={false} /></g> : null}
        {(v.points ?? []).map((p, i) => {
          const xy = proj([p.lon, p.lat]); if (!xy) return null;
          const appear = clamp((t - 0.2 - i * 0.35) / 0.3);
          const ring = (t * 0.8 + i * 0.3) % 1;
          const c = p.color ?? "#ff3b30";
          return <g key={i} opacity={appear}>
            {p.pulse !== false ? <circle cx={xy[0]} cy={xy[1]} r={14 + ring * 60} fill="none" stroke={c} strokeWidth={4} opacity={1 - ring} /> : null}
            <circle cx={xy[0]} cy={xy[1]} r={14} fill={c} stroke="#fff" strokeWidth={4} />
            {p.label ? <text x={xy[0]} y={xy[1] - 34} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={42} fill="#fff" stroke="#000" strokeWidth={10} paintOrder="stroke">{p.label.toUpperCase()}</text> : null}
          </g>;
        })}
      </g>
      {v.title ? <text x={SW / 2} y={330} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={60} fill="#fff" stroke="#000" strokeWidth={12} paintOrder="stroke">{v.title.toUpperCase()}</text> : null}
    </svg>
  );
};
