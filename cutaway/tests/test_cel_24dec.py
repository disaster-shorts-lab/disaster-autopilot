"""Acabado de serie de dibujos (24-12-2026, Luis: «mejorar los gráficos hasta que parezca un dibujo animado, que parezca que es una serie… las acciones,
los escenarios, los personajes, hasta el más mínimo detalle»): color plano con una sombra limpia, una sola línea, brazos de una pieza y manos con dedos."""
import json
import re
import subprocess
from pathlib import Path

import pytest

from cutaway.engine import validate as V

RENDER = Path(__file__).resolve().parents[1] / "render"
SRC = RENDER / "src"
src = lambda n: (SRC / n).read_text(encoding="utf-8")
# palabras reservadas de GLSL ES 3: usarlas de nombre rompe el sombreador SIN avisar (con `cast` desaparecieron todas las líneas y no salió ni un error)
RESERVED = ("cast", "input", "output", "half", "filter", "common", "partition", "active", "sampler", "fixed", "long", "short", "double", "union", "enum", "typedef",
            "template", "this", "resource", "goto", "inline", "public", "static", "external", "interface", "superp", "using", "namespace", "sizeof", "noise", "extern", "class")
JS = r"""
import { build } from "esbuild"; import path from "node:path"; import { mkdtempSync } from "node:fs"; import os from "node:os"; import { pathToFileURL } from "node:url";
const ctx = new Proxy({}, { get: (_, k) => (k === "measureText" ? () => ({ width: 10 }) : () => {}), set: () => true });
globalThis.document = { createElement: () => ({ width: 0, height: 0, getContext: () => ctx, style: {} }) };
const out = path.join(mkdtempSync(path.join(os.tmpdir(), "cel-")), "s.mjs");
await build({ stdin: { contents: 'export {__rigTest as R} from "./Toon3D"; export {cartoonHand, HANDS, JOINTS} from "./Limbs"; export {fingersFor, takePass} from "./Cartoon"; export {tintActor, spirit, skeleton} from "./CelFx"; export {setUpgrades} from "./upgrades"; export * as THREE from "three";', resolveDir: path.resolve("src"), loader: "ts" }, bundle: true, platform: "node", format: "esm", outfile: out, logLevel: "error", jsx: "automatic",
  loader: { ".wasm": "binary", ".woff2": "dataurl", ".ttf": "dataurl", ".png": "dataurl", ".jpg": "dataurl" }, banner: { js: 'import {createRequire as __cr} from "node:module"; const require=__cr(import.meta.url);' } });
const M = await import(pathToFileURL(out).href), { R, THREE } = M; M.setUpgrades(["clay_depth", "tight_frame", "cast_v2", "body_v2", "hero_body", "hd_3d", "cel_look"]);
const res = { wind: {}, grips: {}, actors: {} }, V3 = () => new THREE.Vector3();
// 1. la mano: cada triángulo mira hacia fuera (al revés, los dedos se veían por dentro y siempre en sombra)
{ const k = new R.Kit(), el = new THREE.Group(); k.s.add(el); const h = M.cartoonHand(k, el, 0.3, 0xf2b88f, 1), P = h.geometry.attributes.position, N = h.geometry.attributes.normal, I = h.geometry.index;
  for (const s of ["soft", "open", "flat", "fist", "point", "thumb", "grip", "claw", "one", "two", "three"]) { M.HANDS.get(h).pose({ to: s }); let good = 0, all = 0; const a = V3(), b = V3(), c = V3(), n = V3();
    for (let i = 0; i < I.count; i += 3) { const [x, y, z] = [I.getX(i), I.getX(i + 1), I.getX(i + 2)]; a.fromBufferAttribute(P, x); b.fromBufferAttribute(P, y); c.fromBufferAttribute(P, z); n.fromBufferAttribute(N, x).add(b.clone().fromBufferAttribute(N, y)).add(c.clone().fromBufferAttribute(N, z)); const f = b.fromBufferAttribute(P, y).sub(a).cross(c.sub(a)); if (f.length() < 1e-7) continue; all++; if (f.dot(n) > 0) good++; }
    h.geometry.computeBoundingBox(); const q = h.geometry.boundingBox; res.wind[s] = [good / all, q.max.x - q.min.x, q.max.y - q.min.y, q.max.z - q.min.z]; } }
// 2. todos los gestos saben qué hacer con los dedos
for (const p of R.POSES) res.grips[p] = [M.fingersFor({ pose: p, bt: 1 }, true, 0.2), M.fingersFor({ pose: p, bt: 1 }, false, -0.3)];
// 3. cada personaje: brazos y piernas de una pieza que acaban donde la mano y el pie, dos manos con dedos y se puede clonar (alma, clones)
const who = { earl: () => R.buildEarl3D, rocco: () => R.buildRocco3D, gary: () => R.buildGary3D }; const cast = ["dad", "mom", "brother", "cop", "boss", "doctor", "cashier", "grandma"];
for (const w of [...Object.keys(who), ...cast]) { const k = new R.Kit(); k.s = new THREE.Scene(); const e = who[w] ? who[w]()(k) : R.buildFamily3D(k, w); e.root.visible = true; e.pose({ fx: 0.5, mood: "neutral", pose: "wave", bt: 1 }, 1, 0, 0, 0); k.s.updateMatrixWorld(true);
  let limbs = 0, hands = 0; const near = new Map(); e.root.traverse((o) => { if (M.HANDS.has(o)) hands++; const j = M.JOINTS.get(o); if (!j) return; limbs++; if (!j.end) return; const P = o.geometry.attributes.position, end = j.end.getWorldPosition(V3()), last = V3(); let n = 0; for (let i = P.count - 15; i < P.count; i++) { last.add(V3().fromBufferAttribute(P, i)); n++; } last.divideScalar(n).applyMatrix4(o.matrixWorld); near.set(j.end, Math.min(near.get(j.end) ?? 9, last.distanceTo(end))); });
  let clone = false; try { e.root.clone(true); clone = true; } catch {} res.actors[w] = { limbs, hands, clone, gap: Math.max(...near.values()) }; }
// 4. cambiar de color y volver: nada se queda pintado
{ const k = new R.Kit(); k.s = new THREE.Scene(); const e = R.buildEarl3D(k); k.s.add(e.root); const list = () => { const l = []; e.root.traverse((o) => { if (o.isMesh && !Array.isArray(o.material)) l.push(o.material.uuid); }); return l.join(); }, a = list(); M.takePass(e.root, "burnt", 1, 1); const b = list(); M.takePass(e.root, "frozen", 1, 1); M.takePass(e.root, undefined, 1, 1); res.tint = [a !== b, a === list()]; res.soul = !!M.spirit(k.s, e.root); }
console.log("JSON" + JSON.stringify(res));
"""


@pytest.fixture(scope="module")
def cel():
    if not (RENDER / "node_modules/esbuild").exists():
        pytest.skip("sin dependencias del render")
    p = subprocess.run(["node", "--input-type=module", "-e", JS], cwd=RENDER, capture_output=True, text=True, timeout=240)
    assert "JSON" in p.stdout, p.stderr[-900:]
    return json.loads(p.stdout.split("JSON", 1)[1])


def test_it_is_the_norm_for_humor():
    ep = {"format": "humor", "scenes": [{"id": "s1", "visual": {"bg": "toon_living"}}]}
    assert "cel_look" in V.hook_upgrades(ep) and "cel_look" not in V.hook_upgrades({"format": "case", "scenes": []})
    assert "cel_look" in V.SPEC["upgrades"] and '"cel_look"]' in src("upgrades.ts")
    for tool in ("check_sets", "named_view", "set_order", "sign_view", "foot_skate"):
        assert '"cel_look"' in (RENDER / "tools" / f"{tool}.mjs").read_text(encoding="utf-8"), tool   # se comprueba con el acabado con el que sale


def test_shader_names_are_not_reserved_words():
    glsl = "\n".join(re.findall(r"`([^`]*)`", src("Cel.ts")))
    decl = set()
    for line in re.findall(r"\b(?:float|int|bool|vec[234]|ivec[234]|bvec[234]|mat[234])\s+([^;(){}]+)[;=)]", glsl):
        decl |= {re.match(r"\s*(\w*)", x).group(1) for x in re.sub(r"=[^,]*", "", line).split(",")}
    assert decl and not decl & set(RESERVED), decl & set(RESERVED)


def test_one_line_and_no_transparent_canvas():
    c, t = src("Cel.ts"), src("Toon3D.tsx")
    assert "celShadow(" in c and "CEL_PAINT" in c and "CEL_SOFT" in c and "blendEquationSeparate" in c
    assert 'm.visible = !has("cel_look")' in t                       # la cáscara negra alrededor de cada pieza sobra: hacía la línea doble
    assert "min(c.a * 2.5, 1.)" in t                                 # el número de la hierba (0,4) no puede dejar ver el fondo de la página: salía blanca
    assert "paintMask" in t and "extrasLook(s)" in t


def test_hands_look_outwards_and_have_their_size(cel):
    for shape, (good, w, h, d) in cel["wind"].items():
        assert good > 0.95, (shape, good)   # en el puño, por dentro del doblez, alguno se pliega
        assert 0.13 < w < 0.27 and 0.12 < h < 0.26 and 0.07 < d < 0.2, (shape, w, h, d)
    assert cel["wind"]["fist"][2] < cel["wind"]["flat"][2] - 0.03     # el puño, más corto que la mano abierta


def test_every_pose_knows_its_fingers(cel):
    shapes = set(cel["wind"])
    assert len(cel["grips"]) > 40 and all(set(v) <= shapes for v in cel["grips"].values())
    g = {k: v[0] for k, v in cel["grips"].items()}
    assert g["point"] == "point" and g["thumbs_up"] == "thumb" and g["punch"] == "fist" and g["wave"] == "open" and g["salute"] == "flat" and g["eat"] == "grip"


def test_the_whole_cast_has_the_new_arms_and_legs(cel):
    for who, a in cel["actors"].items():
        assert a["hands"] == 2 and a["limbs"] >= 4 and a["clone"], (who, a)
        assert a["gap"] < 0.12, (who, a)


def test_reactions_change_the_character_and_give_it_back(cel):
    assert cel["tint"] == [True, True] and cel["soul"]


def test_the_shock_flashes_slowly():
    """Luces que parpadean: más de tres destellos por segundo a pantalla grande pueden provocar crisis; los huesos se ven 2,5 veces por segundo."""
    rate = float(re.search(r"\(t \* ([\d.]+)\) % 1 < [\d.]+; B\.update", src("Cartoon.ts")).group(1))
    assert rate <= 3


def test_clothes_sit_right():
    t = src("Toon3D.tsx")
    assert t.count("hipPiece(k.mesh(pelvisGeo(") == 4                 # pantalón unido: la camisa no asoma por debajo del cinturón
    assert "sp.hoodie || sp.steth" in t and "over !== undefined" in t  # sudadera sin cinturón encima; chaqueta y bata, con sus mangas
