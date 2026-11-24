// Generates banner2.html: YouTube banner 2560x1440 (safe area 1546x423 centred).
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const here = path.dirname(new URL(import.meta.url).pathname);
const req = createRequire(path.join(here, "../cutaway/render/package.json"));
const d3 = await import(req.resolve("d3-geo"));
const topo = req("topojson-client");
const world = req("world-atlas/countries-110m.json");

const W = 2560, H = 1440;
const land = topo.feature(world, world.objects.countries);
const proj = d3.geoNaturalEarth1().scale(560).translate([W / 2, H / 2 + 40]);
const gp = d3.geoPath(proj);
const grat = d3.geoGraticule().step([20, 20])();

// Incident pins (real places of famous cases) and arcs.
const pins = [
  [-49.9, 41.7],   // Titanic
  [99.9, 20.4],    // Tham Luang
  [-74.0, 40.8],   // Hudson
  [30.1, 51.4],    // Chernobyl
  [-70.2, -34.8],  // Andes
  [-140, 60],      // Alaska
  [140.6, 36.1],   // Japan
  [18, 70],        // Arctic
];
const P = pins.map((p) => proj(p));
const arcs = [[2, 0], [0, 3], [3, 1], [4, 2], [1, 6], [5, 2]];
const arcPath = ([a, b]) => {
  const [x1, y1] = P[a], [x2, y2] = P[b];
  const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - Math.hypot(x2 - x1, y2 - y1) * 0.22;
  return `M${x1.toFixed(1)} ${y1.toFixed(1)} Q${mx.toFixed(1)} ${my.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)}`;
};

const svg = `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
<defs>
<radialGradient id="bg" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#13263d"/><stop offset="1" stop-color="#050a12"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#050a12" stop-opacity=".92"/><stop offset=".55" stop-color="#050a12" stop-opacity=".55"/><stop offset="1" stop-color="#050a12" stop-opacity="0"/></radialGradient>
<filter id="glow"><feGaussianBlur stdDeviation="6"/></filter>
<clipPath id="lc"><circle cx="0" cy="0" r="128"/></clipPath>
</defs>
<rect width="${W}" height="${H}" fill="url(#bg)"/>
<path d="${gp(grat)}" fill="none" stroke="#2b4a6b" stroke-width="1.5" opacity=".45"/>
<path d="${gp(land)}" fill="#1c3550" stroke="#2f5578" stroke-width="2"/>
<g fill="none" stroke="#ff3b30" stroke-width="3.5" stroke-dasharray="14 12" opacity=".8">${arcs.map((a) => `<path d="${arcPath(a)}"/>`).join("")}</g>
${P.map(([x, y]) => `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><circle r="46" fill="none" stroke="#ff3b30" stroke-width="3" opacity=".25"/><circle r="28" fill="none" stroke="#ff3b30" stroke-width="3" opacity=".5"/><circle r="16" fill="#ff3b30" filter="url(#glow)"/><circle r="11" fill="#ff5a4f" stroke="#fff" stroke-width="3"/></g>`).join("\n")}
<ellipse cx="${W / 2}" cy="${H / 2}" rx="1050" ry="300" fill="url(#vig)"/>
<g transform="translate(705,${H / 2 + 10})">
  <circle r="140" fill="#ffd23f"/><image href="mayday-atlas-perfil.png" x="-128" y="-128" width="256" height="256" clip-path="url(#lc)"/>
</g>
<text x="895" y="${H / 2 - 4}" font-family="M" font-weight="900" font-size="128" fill="#fff" letter-spacing="2">MAYDAY ATLAS</text>
<rect x="899" y="${H / 2 + 24}" width="880" height="8" fill="#ff3b30"/>
<text x="899" y="${H / 2 + 96}" font-family="M" font-weight="800" font-style="italic" font-size="50" fill="#FFE14D">REAL DISASTERS. REAL SURVIVORS.</text>
<text x="901" y="${H / 2 + 150}" font-family="M" font-weight="700" font-size="34" fill="#b9c7d6" letter-spacing="8">NEW STORY EVERY DAY</text>
</svg>`;

const html = `<!doctype html><html><head><style>
@font-face{font-family:M;font-weight:900;src:url(../cutaway/render/public/fonts/montserrat-latin-900-normal.woff2)}
@font-face{font-family:M;font-weight:800;font-style:italic;src:url(../cutaway/render/public/fonts/montserrat-latin-800-italic.woff2)}
@font-face{font-family:M;font-weight:700;src:url(../cutaway/render/public/fonts/montserrat-latin-700-normal.woff2)}
html,body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:#050a12}
</style></head><body>${svg}</body></html>`;
fs.writeFileSync(path.join(here, "banner2.html"), html);
console.log("ok");
