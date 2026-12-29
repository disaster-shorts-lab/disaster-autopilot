"""NADA ATRAVIESA A NADIE (29-12-2026; Luis: «¿Está arreglado ya lo de los personajes al sentarse y lo de las físicas que atraviesan cosas no?»).

Medido en los doce vídeos más nuevos: la abuela y Gary iban hundidos en el sofá que vuela, los antebrazos cruzaban el tablero de la mesa, los billetes y las palomitas pasaban a través de la gente, la caña le cruzaba la cara al de al lado
y el bastón se clavaba medio metro en el suelo."""
import json

from .test_asientos_28dic import BASE as SIT, EXTRA as MORE
from .test_grupos_25dic import _node, needs_node
from .test_limpio_26dic import src

EXTRA = MORE + ' export * as CLR from "./Clear"; export * as TH from "./Things"; export * as TO from "./Tops"; export {initPhysics} from "./Toon3D"; export {physicsDrop} from "./rapier3d";'
# `pinta(b, u)`: el fotograma del segundo `u` como se va a dibujar · `mano(r, i)`: dónde tiene la mano izquierda (0) o derecha (1)
BASE = SIT + """const { CLR, TH, TO } = MOD, pinta = (b, u) => { at(b)(u); CLR.lastArms(b.s); TH.lastThings(b.s); b.s.updateMatrixWorld(true); }, sienta = (b) => SF.seatThem(b.s, T, at(b)), V3 = (o) => o.getWorldPosition(new THREE.Vector3());
const quien = (b, w) => gente(b).find((r) => r.userData.who === w), brazo = (r, i) => { const q = r.userData.rig; return i ? q.RA : q.LA; }, mano = (r, i) => V3(brazo(r, i).el.children.find((o) => o.userData.handRig)), R3 = (v) => +v.toFixed(3);
"""


@needs_node
def test_en_el_sofa_que_vuela_tambien_va_encima_del_cojin():
    """Las rayas de velocidad y el polvo, apagados, contaban como sofá: medía cinco metros y medio, no parecía un asiento y no se ajustaba."""
    d = _node(BASE + """const vuela = ["fly_thing", 0, 0, 0, { what: "couch", from: [0, 0, 0], to: [0, 0, 0], at: -2, T: 0.1, up: 0, spin: 0, s: 1, dust: true, lines: true, squash: false }];
      const b = sitio([vuela, actor("grandma", 0, 0.12, { y: 0 })]); console.log(JSON.stringify(mide(b, 1)));""", EXTRA)
    assert d["baja"] and d["baja"][0] > 0.2, d
    assert len(d["gente"]) == 1 and 4 <= d["gente"][0][0] <= 17, d


@needs_node
def test_quien_saluda_o_come_dentro_de_un_asiento_lo_hace_sentado():
    """La abuela saludaba de pie dentro del sofá, con el cojín cortándole las piernas; y al sentarla, las piernas se quedaban como estaban porque se habían fundido con el decorado."""
    d = _node(BASE + """const b = sitio([["sofa", 0, -0.42, 0, { w: 2.7 }], actor("grandma", 0, -0.2, { fixed: true, seq: [{ t: 0, pose: "wave", mood: "happy" }] }), actor("dad", 2.2, 0.4, { seq: [{ t: 0, pose: "wave", mood: "happy" }] })]); sienta(b); pinta(b, 1);
      const de = (w) => { const r = quien(b, w), L = r.userData.legs[0], hip = V3(L.hip), knee = V3(L.knee); let fund = 0; r.traverse((o) => { if (o.userData.mergedAway) fund++; }); return { sentado: r.userData.seatedNow, rodilla: R3(hip.y - knee.y), dobla: R3(L.knee.rotation.x), fund }; };
      console.log(JSON.stringify([de("grandma"), de("dad")]));""", EXTRA)
    abuela, papa = d
    assert abuela["sentado"] == 1 and abs(abuela["rodilla"]) < 0.1 and abuela["dobla"] > 0.9 and abuela["fund"] == 0, d    # el muslo, tumbado en el cojín
    assert papa["sentado"] == 0 and papa["rodilla"] > 0.15, d                                                                # el que está de pie al lado, de pie


@needs_node
def test_del_bocado_a_quedarse_sentado_no_se_levanta():
    """«Your dad takes one bite»: comía de pie detrás de la mesa y se sentaba de golpe para llorar."""
    d = _node(BASE + """const b = sitio([["sofa", 0, -0.42, 0, { w: 2.7 }], actor("dad", 0, -0.16, { seq: [{ t: 0, pose: "sit", mood: "happy" }, { t: 0.6, pose: "eat", mood: "happy", prop: "turkey_leg" }, { t: 1.4, pose: "sit", mood: "sad" }, { t: 2.2, pose: "stand", mood: "sad" }] })]); sienta(b); const r = quien(b, "dad"), y = [], s = [];
      for (let f = 0; f < 84; f++) { pinta(b, f / 30 + 0.001); y.push(R3(V3(r.userData.legs[0].hip).y)); s.push(R3(r.userData.seatedNow)); } console.log(JSON.stringify({ y, s }));""", EXTRA)
    sentado = d["y"][3:66]
    assert max(sentado) - min(sentado) < 0.05, sentado                                 # la cadera no se mueve del cojín en toda la escena
    assert d["y"][-1] - d["y"][30] > 0.12 and d["s"][-1] == 0, d                       # y cuando se levanta, se levanta


@needs_node
def test_con_la_mesa_delante_las_manos_van_encima():
    d = _node(BASE + """const mesa = ["dine_table", 0, 0.25, 0, { w: 2.9, c: "#7aa0c8", bare: 1 }], G2 = [actor("mom", -0.5, -0.42), actor("dad", 0.5, -0.32, { seq: [{ t: 0, pose: "sit", mood: "sad" }] })];
      const ver = (props) => { const b = sitio(props); sienta(b); const M = TO.flats(b.s).filter((s) => s.hu > 1).sort((a, c) => c.at.y - a.at.y)[0], out = { alto: M ? R3(M.at.y) : 0, manos: [], mete: 0 };
        for (const u of [0.4, 1.0, 1.7, 2.5]) { pinta(b, u); for (const r of gente(b)) { for (const i of [0, 1]) out.manos.push(R3(mano(r, i).y)); if (M) for (const a of CLR.armsIn(r)) if (a.en === "mesa") out.mete = Math.max(out.mete, a.m); } } return out; };
      console.log(JSON.stringify([ver([mesa, ...G2]), ver(G2)]));""", EXTRA)
    con, sin = d
    assert con["alto"] > 0.5 and con["mete"] < 0.025, d                                # nadie tiene medio brazo dentro del tablero
    papa = [y for i, y in enumerate(con["manos"]) if i % 4 > 1]
    assert min(papa) > con["alto"] and min(sin["manos"]) < con["alto"] - 0.1, d        # el que la tiene encima, las manos en la mesa; sin mesa, en el regazo como siempre


@needs_node
def test_la_mano_no_da_saltos_al_pasar_del_regazo_a_la_mesa():
    """Empujando solo hacia arriba, una mano que asomaba por debajo del borde saltaba 30 cm de un fotograma al siguiente."""
    d = _node(BASE + """const F0 = { hu: 1.4, hv: 0.45, round: false }, W = new THREE.Matrix4().makeTranslation(0, 0.4, -0.75), plano = { F: new THREE.Matrix4().makeTranslation(0, 0.75, 0).invert(), at: new THREE.Vector3(0, 0.75, 0), ...F0, thick: 0.05, m: null }, S = TO.slabsFor([plano], W, 1.0), D = new THREE.Vector3(), Wi = W.clone().invert();
      let peor = 0, dentro = 0; for (const h of [0.05, 0.12, 0.2, 0.3, 0.4]) { let antes = null; for (let z = -0.6; z < 0.2; z += 0.01) { const p = new THREE.Vector3(0.2, 0.75 - h, z), q = p.clone().applyMatrix4(Wi), m = TO.onTop(S, q, 0.03, D); const fin = q.clone().addScaledVector(m > 0 ? D : new THREE.Vector3(), m).applyMatrix4(W); if (antes) peor = Math.max(peor, fin.distanceTo(antes)); antes = fin; if (fin.z > -0.45 + 0.02) dentro = Math.max(dentro, 0.75 - fin.y); } }
      console.log(JSON.stringify({ n: S.length, peor: R3(peor), dentro: R3(dentro) }));""", EXTRA)
    assert d["n"] == 1 and d["peor"] < 0.045, d      # un centímetro de la mano, como mucho cuatro y medio de lo que se corrige
    assert d["dentro"] < 0.01, d                     # y lo que queda dentro del borde, siempre por encima


@needs_node
def test_lo_que_cae_resbala_por_la_gente_y_se_queda_en_el_sofa_o_en_el_suelo():
    d = _node(BASE + """const b = sitio([["sofa", 0, -0.42, 0, { w: 2.7 }], actor("mom", 0, -0.16), actor("dad", 1.6, 0.3, { seq: [{ t: 0, pose: "stand", mood: "happy" }] }), ["falling", 0.8, 0.1, 0, { of: "cash", n: 26, w: 2.6, d: 0.9, h: 2.6 }]]); sienta(b);
      const g = b.s.children.find((o) => o.userData.pieza === "falling"), D = new THREE.Vector3(), alto = []; let peor = 0, bajo = 9, vistas = 0; for (let f = 6; f < 84; f += 3) { pinta(b, f / 30); const F1 = CLR.fleshOf(b.s); g.traverse((o) => { if (!o.userData.drop || !o.visible || o.scale.x < 0.9) return; vistas++; const p = V3(o); bajo = Math.min(bajo, p.y); for (const q of F1) peor = Math.max(peor, CLR.fleshOut(q, p, 0, D, "cabeza"), CLR.fleshOut(q, p, 0, D, "tronco")); }); }
      const sofa = TO.flats(b.s, true).map((s) => s.at.y); console.log(JSON.stringify({ vistas, peor: R3(peor), bajo: R3(bajo), sofa: sofa.length }));""", EXTRA)
    assert d["vistas"] > 60 and d["peor"] < 0.03 and d["bajo"] > -0.005, d


@needs_node
def test_lo_que_llevan_no_se_mete_en_el_de_al_lado_ni_en_el_suelo():
    d = _node(BASE + """const fila = sitio([["bench", 0, -0.2, 0, { w: 3 }], ...[-0.72, 0, 0.72].map((x, i) => actor(["dad", "hero", "brother"][i], x, -0.1, { seq: [{ t: 0, pose: "sit", mood: "happy", prop: "fishing_rod" }] }))]); sienta(fila); let cana = 0; for (const u of [0.3, 1.1, 2.0]) { pinta(fila, u); for (const [, k, en, m] of TH.thingsIn(fila.s, 0.02)) if (k === "fishing_rod" && /cabeza/.test(en)) cana = Math.max(cana, m); }
      const b2 = sitio([actor("grandma", -0.6, 0, { y: 0, seq: [{ t: 0, pose: "stand", mood: "happy", prop: "cane" }] }), actor("hero", 0.6, 0, { y: 0, seq: [{ t: 0, pose: "stand", mood: "happy", prop: "cane" }] })]), pie = []; for (const u of [0.3, 1.4]) { pinta(b2, u); for (const r of gente(b2)) for (const o of TH.heldBy(r)) pie.push(R3(Math.min(...TH.pointsOf(o).map((l) => l.clone().applyMatrix4(o.matrixWorld).y)))); }
      console.log(JSON.stringify({ cana: R3(cana), pie }));""", EXTRA)
    assert d["cana"] < 0.03, d
    assert len(d["pie"]) == 4 and all(-0.02 < y < 0.09 for y in d["pie"]), d           # el bastón llega al suelo y no lo atraviesa


@needs_node
def test_lo_que_cae_del_cielo_choca_tambien_con_el_segundo():
    d = _node(BASE + """await MOD.initPhysics(); const cae = (otros) => { const objs = [0, 1, 2].map((i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.3, 0.3), new THREE.MeshBasicMaterial()); m.position.set(1.2 + 0.05 * i, 3 + 0.8 * i, -0.02); return m; }), up = MOD.physicsDrop(objs, { seconds: 3, seed: 5, person: { X: 0, Z: 0 }, others: otros }); let cerca = 9; for (let t = 0; t < 3; t += 0.02) { up(t); for (const m of objs) cerca = Math.min(cerca, m.position.distanceTo(new THREE.Vector3(1.2, 1.5, 0))); } return R3(cerca); };
      console.log(JSON.stringify([cae([]), cae([{ X: 1.2, Z: 0 }])]));""", EXTRA)
    assert d[0] < 0.25 and d[1] > 0.4, d             # sin él, las cajas pasaban por donde está su cabeza


@needs_node
def test_sale_igual_se_dibuje_el_fotograma_que_se_dibuje_antes():
    d = _node(BASE + """const mk = () => { const b = sitio([["sofa", 0, -0.42, 0, { w: 2.7 }], ["dine_table", 0, 0.55, 0, { w: 2.2 }], actor("mom", -0.5, -0.2, { seq: [{ t: 0, pose: "sit", mood: "happy" }, { t: 0.8, pose: "eat", mood: "happy", prop: "fork" }] }), actor("dad", 0.5, -0.2, { seq: [{ t: 0, pose: "sit", mood: "sad", prop: "cane" }] }), ["falling", 0, 0, 0, { of: "cash", n: 14, w: 1.6, d: 0.6, h: 2.4 }]]); sienta(b); return b; };
      const foto = (b) => { const L = []; for (const r of gente(b)) for (const i of [0, 1]) L.push(...mano(r, i).toArray(), ...V3(brazo(r, i).el).toArray()); b.s.traverse((o) => { if (o.userData.drop && o.visible) L.push(...V3(o).toArray()); }); return L; };
      const a = mk(), c = mk(); for (const u of [0.2, 0.9, 1.9]) pinta(a, u); pinta(a, 1.0); pinta(c, 2.6); pinta(c, 0.1); pinta(c, 1.0); const x = foto(a), y = foto(c); console.log(JSON.stringify({ n: x.length === y.length, dif: Math.max(...x.map((v, i) => Math.abs(v - y[i]))) }));""", EXTRA)
    assert d["n"] and d["dif"] < 1e-4, d             # menos de una décima de milímetro


def test_el_ensayo_tambien_lo_mira():
    s = src("Ensayo.ts")
    assert "thingsIn(" in s and "bodiesIn(" in s
    assert json.dumps("mesa") in src("Clear.ts")
