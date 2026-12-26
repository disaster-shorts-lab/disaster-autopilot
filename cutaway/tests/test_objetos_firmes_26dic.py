"""LOS OBJETOS SON SIEMPRE LOS MISMOS (26-12-2026, TrueThings.ts): lo que espera en el suelo no se mueve de su sitio hasta que lo agarra, y lo que lleva en la mano no se estira cuando
el brazo da el tirón de un gesto rápido."""
from pathlib import Path

from cutaway.tests.test_grupos_25dic import _node, needs_node

SRC = Path(__file__).resolve().parents[1] / "render" / "src"
EXTRA = 'export * as TT from "./Toon3D"; export * as CA from "./Cartoon"; export * as TH from "./TrueThings";'
HEAD = """
const T3 = MOD.TT, find = (root, n) => { let r = null; root.traverse((o) => { if (o.userData.propName === n && o.visible) r = o; }); return r; };
const seen = (o) => { o.updateWorldMatrix(true, false); const e = o.matrixWorld.elements, len = (i) => Math.hypot(e[i], e[i + 1], e[i + 2]), dot = (i, j) => (e[i] * e[j] + e[i + 1] * e[j + 1] + e[i + 2] * e[j + 2]) / (len(i) * len(j)); return { at: [e[12], e[13], e[14]].map((v) => +v.toFixed(3)), s: [len(0), len(4), len(8)].map((v) => +v.toFixed(3)), skew: +Math.max(Math.abs(dot(0, 4)), Math.abs(dot(4, 8)), Math.abs(dot(0, 8))).toFixed(3) }; };
const step = (e, p, bt, from) => { const q = { fx: 0.4, mood: "neutral", from, ...p, bt }, body = (dt) => e.pose({ ...q, bt: bt - dt }, 20 + bt - dt, 0, 0, 0); MOD.TH.floorSpot(e.root, ["grab"].includes(p.pose) ? "grab" : ["fall"].includes(p.pose) ? "drop" : null, bt, body); body(0); e.root.visible = true; T3.uprightProps(e.root, 20 + bt); MOD.CA.cartoonPass(e.root, q, 20 + bt, T3.rigFor, 0); MOD.TH.thingsTrue(e.root); e.root.updateMatrixWorld(true); let k = 0; e.root.traverse((o) => { if (o.userData.armSide) k = Math.max(k, o.scale.y); }); return { ...seen(find(e.root, p.prop)), arm: +k.toFixed(3) }; };
const k = new R.Kit(), e = R.buildEarl3D(k);
"""


@needs_node
def test_lo_que_va_a_coger_del_suelo_no_se_mueve():
    d = _node(HEAD + """console.log(JSON.stringify([0.03, 0.1, 0.17, 0.23, 0.3, 0.37].map((bt) => step(e, { pose: "grab", prop: "burger" }, bt, "plead"))));""", EXTRA)
    for ax in (0, 1, 2):
        v = [q["at"][ax] for q in d]
        assert max(v) - min(v) < 0.03, (ax, v)
    assert max(q["arm"] for q in d) > 1.05, "el brazo ya no da el tirón: la prueba no prueba nada"


@needs_node
def test_lo_que_se_le_cae_se_queda_donde_cayo():
    d = _node(HEAD + """console.log(JSON.stringify([0.4, 0.5, 0.7, 0.9, 1.3].map((bt) => step(e, { pose: "fall", prop: "burger" }, bt, "stand"))));""", EXTRA)
    for ax in (0, 2):
        v = [q["at"][ax] for q in d]
        assert max(v) - min(v) < 0.03, (ax, v)


@needs_node
def test_lo_que_lleva_no_se_estira_con_el_brazo():
    d = _node(HEAD + """const res = {}; for (const [pose, prop, from] of [["cheer", "burger", "stand"], ["point", "coffee", "hands_up"], ["scream", "phone_light", "sit"], ["recoil", "burger", "phone"], ["wave", "wallet", "plead"]]) res[pose] = [0.04, 0.08, 0.12, 0.17, 0.23].map((bt) => step(e, { pose, prop }, bt, from)); console.log(JSON.stringify(res));""", EXTRA)
    assert max(q["arm"] for row in d.values() for q in row) > 1.1, "ningún brazo da el tirón"
    for pose, row in d.items():
        for q in row:
            assert max(q["s"]) / min(q["s"]) < 1.02 and q["skew"] < 0.01, (pose, q)
            assert abs(q["s"][0] / row[-1]["s"][0] - 1) < 0.02, (pose, q, row[-1])


def test_los_dos_pasan_por_el_mismo_sitio():
    code = (SRC / "Toon3D.tsx").read_text(encoding="utf-8")
    assert "floorSpot(e3.root," in code and "floorSpot(e2.root," in code and "thingsTrue(e3.root)" in code and "armsBack(root, arms0); thingsTrue(root);" in code


@needs_node
def test_la_salpicadura_son_gotas_de_agua():
    """Al lavar el algodón de azúcar subían siete bolitas iguales en fila, como un collar de perlas."""
    d = _node("""
const k = new R.Kit(), g = k.group(0, 0, 0), up = MOD.SP.splashUp(k, g, { x: 0, y: 1, w: 1, h: 0.7 }), at = (u) => { up(u); return g.children.filter((m) => m.visible).map((m) => [+m.position.x.toFixed(3), +m.position.y.toFixed(3), +m.scale.x.toFixed(3), +m.scale.y.toFixed(3)]); };
console.log(JSON.stringify([-0.1, 0.12, 0.3, 0.3, 1.6].map(at)));""", 'export * as SP from "./Splash";')
    assert not d[0] and not d[4] and d[2] == d[3]                      # antes de tocar el agua, nada; al final, todo ha caído; el mismo instante, igual
    drops = [q for q in d[2] if q[2] == q[3]]
    assert len(drops) >= 9 and len(d[1]) > len(drops) - 6
    sizes, ys = [q[2] for q in drops], [q[1] for q in drops]
    assert max(sizes) > 1.6 * min(sizes) and max(ys) - min(ys) > 0.25, drops   # de distinto tamaño y cada una a su altura
    assert min(q[0] for q in drops) < -0.4 and max(q[0] for q in drops) > 0.4
