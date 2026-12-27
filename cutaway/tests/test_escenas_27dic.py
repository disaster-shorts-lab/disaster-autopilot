"""LAS ACCIONES MONTADAS, A NIVEL DE ESTUDIO (27-12-2026; repaso de las 70 en una hoja). La boda eran cinco muñecos de cuatro dedos en medio de una iglesia vacía, el microondas del que iba el chiste
salía cortado por el borde, había dos «FINAL BOSS» uno detrás de otro y a quien enseñaba algo le salía un foco de la cabeza. Y dos cosas que se vieron de paso: 42 sitios con el suelo blanco por error y
lo que pone en pantallas y muebles, a medias detrás de las gorras."""
import json

from .test_grupos_25dic import SRC, _node, needs_node
from .test_limpio_26dic import CLEAN, EXTRA, src

STAGES = json.loads((SRC / "stages.json").read_text(encoding="utf-8"))["stages"]


def test_la_gente_de_una_accion_va_junta():
    """En un cuadro vertical, cada metro de más a lo ancho hace a todos más pequeños."""
    for k, d in STAGES.items():
        xs = [0] + [r["at"][0] for r in d["roles"].values()]
        assert max(xs) - min(xs) <= 3.0, (k, max(xs) - min(xs))
        for see in [d.get("see", [])] + [s.get("see", []) for s in d["steps"]]:
            for i, half, *tall in see:
                assert 0 <= i < len(d["pieces"]) and 0.2 < half < 1.3 and (not tall or 2 < tall[0] < 5), (k, i)
        for s in d["steps"]:
            assert set(s.get("with", [])) <= set(d["roles"]), (k, s["n"])
            assert "with" not in s or s["shot"] == "two", (k, s["n"])   # `with` manda en el plano de dos
    # de lo que va el chiste, entero en el cuadro
    for k in ("microwave", "email", "bbq", "sponsor", "tip_screen", "doorbell", "funeral"):
        assert STAGES[k]["see"], k
    # el plano de detalle de una pieza es para lo que se lee o se mira de cerca; donde él hace algo con ella, salen los dos
    piece = {(k, s["n"]) for k, d in STAGES.items() for s in d["steps"] if s["shot"] == "detail" and s["focus"].startswith("piece:")}
    assert piece == {("tip_screen", "choose"), ("doorbell", "caught"), ("microwave", "spin"), ("email", "screen")}


def test_cableado():
    t = src("Toon3D.tsx")
    for k in ("ONE_OF.test(q.def[0])",                       # dos carteles iguales, uno detrás de otro
              "Object.values(stSlots).filter((q) => w1!.Z - q.Z < 1.9)",   # nadie pegado detrás de la gente de la acción
              "stS.step.see ?? stS.def.see", "stTitled ? TITLE_BOX[3] + 58 : undefined, stLid",
              "raiseScreens(b.s, PRE_CAM, heads)", "insert ? [] : platesOf(b.s)", 'away ||= !!m.userData.mergedAway'):
        assert k in t, k
    p = src("Party.ts"); assert "yard.visible = out" in p and "ball.visible = cord.visible = sparks.visible = !out" in p   # en la calle no cuelga una bola del cielo
    assert 'case "touchdown"' in src("StageCast.ts") and STAGES["touchdown"]["steps"][1]["roles"]["ref"] == "touchdown"
    f = src("Fore.ts"); i = f.index('["balones", "maletas"]'); assert i < f.index("[/court|")   # una cancha no es un juzgado


@needs_node
def test_cada_sitio_con_el_color_de_su_suelo():
    """El casino, el plató, el karaoke… y otros 39 tenían el suelo blanco: el color se cocía dentro de una textura que luego se cambiaba por otra. Y el techo, blanco también en los sitios oscuros."""
    d = _node(CLEAN + """const { readFileSync } = await import("node:fs"); const P = JSON.parse(readFileSync("src/kit_places.json", "utf8")).places, W = {};
for (const n of ["casino", "tvstudio", "karaoke", "newsroom", "gameshow", "pizzaparlor", "warehouse", "techstore"]) { const p = P.find((q) => q.name === n), b = R.SETS["toon_" + n](), box = new THREE.Box3(); let floor = null, top = null; b.s.updateMatrixWorld(true);
b.s.traverse((o) => { if (!o.isMesh || Array.isArray(o.material) || !o.material.color) return; box.setFromObject(o); const w = box.max.x - box.min.x, y = box.min.y, hsl = { h: 0, s: 0, l: 0 }; if (w > 25 && Math.abs(y) < 0.005 && box.max.y < 0.01 && o.material.map && o.userData.ground === undefined && !floor && box.max.z < 20) floor = o.material.color.getHSL(hsl) && [hsl.h, hsl.s, hsl.l]; if (w > 9 && w < 25 && y > 3 && box.max.y - y < 0.4 && !top) top = o.material.color.getHSL(hsl).l; });
const want = new THREE.Color(p.floor), H = { h: 0, s: 0, l: 0 }; want.getHSL(H); W[n] = { floor, want: [H.h, H.s, H.l], top }; } console.log(JSON.stringify(W));""")
    for n, q in d.items():
        assert q["floor"] and abs(q["floor"][2] - q["want"][2]) < 0.12 + 0.12 * q["want"][2], (n, q)   # tan claro u oscuro como dice el sitio
        if q["want"][1] > 0.15:
            assert min(abs(q["floor"][0] - q["want"][0]), 1 - abs(q["floor"][0] - q["want"][0])) < 0.05, (n, q)
    assert "indoorFloors(k, name)" in src("Toon3D.tsx") and 'if (!has("cel_look")) flooring(' in src("KitSurfaces.ts")


@needs_node
def test_lo_que_pone_la_pantalla_por_encima_de_las_cabezas():
    d = _node(CLEAN + """const { TI } = MOD, c = new THREE.PerspectiveCamera(30, 9 / 16, 0.1, 900); c.position.set(0, 1.6, 9); c.lookAt(0, 1.6, 0); c.updateMatrixWorld();
const go = (w, x, heads) => { const s = new THREE.Scene(), g = new THREE.Group(), q = new THREE.Group(), l = new THREE.Group(), mat = new THREE.MeshBasicMaterial(); g.userData.kind = "screen"; g.userData.parts = true; g.position.set(x, 0, -3); q.name = "pantalla"; l.name = "patas";
const scr = new THREE.Mesh(new THREE.BoxGeometry(w, 1.4, 0.05), mat), tag = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.8, 0.5), mat), leg = new THREE.Mesh(new THREE.BoxGeometry(0.1, 1.3, 0.1), mat); scr.position.y = 2; tag.position.set(0, 1.7, 0.05); tag.userData.plate = 0.25; tag.userData.sign = w * 0.8; leg.position.y = 0.65; q.add(scr, tag); l.add(leg); g.add(q, l); s.add(g); s.updateMatrixWorld(true);
const see = () => { const b = new THREE.Box3().setFromObject(q), t = new THREE.Box3().setFromObject(tag), at = (x, y, z) => new THREE.Vector3(x, y, z).project(c); return { low: at(0, b.min.y, b.max.z).y, t: [at(t.min.x, 2, t.max.z).x, at(t.max.x, 2, t.max.z).x], leg: new THREE.Box3().setFromObject(l).max.y, y: b.min.y }; }; const a = see(); TI.raiseScreens(s, c, heads); const b = see(); TI.homeSigns(s); s.updateMatrixWorld(true); return { a, b, home: see() }; };
const v = new THREE.Vector3(0, 1.95, 0).project(c).y; console.log(JSON.stringify({ v, tapa: go(2.4, 0, [{ u: 0, r: 0.2, v }]), libre: go(2.4, 0, [{ u: 0, r: 0.2, v: -0.4 }]), ancha: go(3.6, 0.3, [{ u: 0, r: 0.2, v }]) }));""", EXTRA)
    q = d["tapa"]; assert q["a"]["low"] < d["v"] <= q["b"]["low"] and q["b"]["leg"] > q["a"]["leg"] + 0.05   # sube, y sus patas crecen: no se queda en el aire
    assert q["home"] == q["a"] and d["libre"]["b"] == d["libre"]["a"]   # cada plano empieza con todo en su sitio; si nadie la tapa, quieta
    w = d["ancha"]; assert w["a"]["t"][1] > 0.96 and -0.96 < w["b"]["t"][0] and w["b"]["t"][1] < 0.96, w   # y lo que pone, de lado a lado dentro del cuadro


@needs_node
def test_lo_escrito_en_los_muebles_entero_o_fuera():
    d = _node(CLEAN + """const { TI } = MOD, c = new THREE.PerspectiveCamera(30, 9 / 16, 0.1, 900); c.position.set(0, 1.2, 9); c.lookAt(0, 1.2, 0); c.updateMatrixWorld(); const mat = new THREE.MeshBasicMaterial();
const go = (x, o = {}) => { const s = new THREE.Scene(), g = new THREE.Group(), desk = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1, 0.6), mat), m = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.24), mat); g.userData.kind = "desk"; g.position.set(0, 0, -1); desk.position.y = 0.5; g.add(desk); m.userData = { plate: 0.12, sign: 0.9, texto: o.text ?? "NEWS 9" }; let host = g;
if (o.tag) { host = new THREE.Group(); host.userData.tag = true; host.position.set(x, 0.6, 0.31); g.add(host); m.position.set(0, 0, 0.02); } else m.position.set(x, 0.6, 0.32); if (o.frame) { const f = new THREE.Mesh(new THREE.BoxGeometry(1.05, 0.34, 0.04), mat); f.position.set(x, 0.6, 0.3); g.add(f); } host.add(m); s.add(g);
if (o.cap) { const h = new THREE.Group(); h.userData.head = true; g.userData.kind = undefined; g.add(h); } s.updateMatrixWorld(true); const gone = TI.wholeSigns(s, c, null, o.said ?? "", o.heads ?? [], true, [], [m]); return { m: m.visible, host: host.visible, n: gone.length }; };
const u = (x) => new THREE.Vector3(x, 0.6, -0.68).project(c).x, he = (x, d) => [{ u: u(x), r: 0.17, v: new THREE.Vector3(0, 1.7, 0).project(c).y, d }];
console.log(JSON.stringify({ bien: go(0), borde: go(1.2), detras: go(0, { heads: he(0.3, 8) }), lejos: go(0, { heads: he(0.3, 12) }), marco: go(1.2, { frame: true }), tarjeta: go(1.2, { tag: true }), dicha: go(0, { heads: he(0.3, 8), said: "THE NEWS" }), dichaBorde: go(1.2, { said: "THE NEWS" }), gorra: go(1.2, { cap: true }) }));""", EXTRA)
    assert d["bien"]["m"] and not d["borde"]["m"] and not d["detras"]["m"] and d["lejos"]["m"], d   # cortada o detrás de alguien, fuera; si él está detrás del mueble, no la tapa
    assert d["marco"]["m"]                                                                     # sin las letras se quedaría un marco vacío
    assert not d["tarjeta"]["host"] and d["tarjeta"]["n"] == 1                                  # la tarjeta entera, no un papel en blanco
    assert d["dicha"]["m"] and not d["dichaBorde"]["m"] and d["gorra"]["m"], d                  # la que nombra la frase se queda; lo que alguien lleva puesto es suyo


@needs_node
def test_encuadre_de_las_acciones():
    """Con titular, la gente crece hasta debajo de las letras; y la canasta, entera aunque haya que abrir."""
    d = _node(CLEAN + """const { FR } = MOD, cam = () => { const c = new THREE.PerspectiveCamera(30, 9 / 16, 0.1, 900); c.position.set(0, 1.6, 11); c.lookAt(0, 1.2, 0); c.updateMatrixWorld(); return c; }, who = (x) => { const g = new THREE.Group(), h = new THREE.Group(), m = new THREE.Mesh(new THREE.SphereGeometry(0.3, 12, 8), new THREE.MeshBasicMaterial()); h.userData.head = true; h.position.y = 1.35; m.position.y = 0.26; h.add(m); g.add(h); g.position.x = x; g.updateMatrixWorld(true); return g; };
const px = (c, y) => (1 - new THREE.Vector3(0, y, 0).project(c).y) / 2 * 1920, two = [who(-0.4), who(0.4)], cast = [{ X: -0.4, Z: 0 }, { X: 0.4, Z: 0 }], own = []; const a = cam(), z0 = FR.openFrame(a, two, cast, own, 1.7, false, 1920, 1392, 0, 658), b = cam(), z1 = FR.openFrame(b, two, cast, own, 1.7, false, 1920, 1392), e = cam(), z2 = FR.openFrame(e, two, cast, own, 1.7, false, 1920, 1392, 0, undefined, { X: 0, Z: 0, y: 3.5 });
console.log(JSON.stringify({ z: [z0, z1, z2], top: px(a, 1.91), feet: [px(a, 0), px(b, 0), px(e, 0)], clean: px(b, 1.91), hoop: px(e, 3.5) }));""", EXTRA)
    assert d["z"][0] > 1.05 and d["top"] >= 650 and d["clean"] >= 412 and d["z"][1] > d["z"][0] and all(abs(f - 1392) < 2 for f in d["feet"]), d
    assert d["hoop"] >= 135 and d["z"][2] < d["z"][1], d
