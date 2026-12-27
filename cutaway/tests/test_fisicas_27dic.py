"""FÍSICAS DE CONTACTO (27-12-2026, Contact.ts; Luis: «las físicas de los vídeos, cómo contactan los objetos, las acciones de los personajes»): lo que se chuta espera en el suelo, sale
despedido, le da al otro y acaba parado en el suelo; los billetes planean en vez de caer a plomo; lo que se le cae bota y se queda en su sitio."""
from cutaway.tests.test_grupos_25dic import _node, needs_node

EXTRA = 'export * as CO from "./Contact";'


@needs_node
def test_lo_que_se_chuta_espera_en_el_suelo_vuela_y_se_para():
    d = _node("""const C = MOD.CO, at = (o, bt) => { const k = C.kickFly(0, 0, o, 1, bt); return [k.pos.x, k.pos.y, k.pos.z, k.hit]; };
console.log(JSON.stringify({ solo: [0, 0.2, 0.4, 0.8, 6, 7].map((bt) => at(null, bt)), duo: [0.1, C.kickHit(1.3) - 0.02, C.kickHit(1.3) + 0.05, 2.5, 3.0].map((bt) => at({ X: 1.3, Z: 0 }, bt)) }));""", EXTRA)
    s, w = d["solo"], d["duo"]
    assert s[0][:3] == s[1][:3] and abs(s[0][1] - 0.12) < 1e-6, "antes del golpe está quieto en el suelo"
    assert s[2][1] > 0.5 and s[2][0] > s[1][0] + 0.3, "con la patada sale volando hacia donde chuta"
    assert abs(s[4][1] - 0.12) < 1e-6 and abs(s[5][0] - s[4][0]) < 0.05, "acaba en el suelo y parado"
    assert min(q[1] for q in s) >= 0.12 - 1e-6, "nunca se hunde en el suelo"
    assert w[1][3] < 0 and w[2][3] > 0, "le da cuando llega, no antes"
    assert w[2][0] < 1.3 and w[3][0] < 1.0, "rebota en el otro hacia quien chutó: no le atraviesa"
    assert abs(w[4][1] - 0.12) < 1e-6 and abs(w[4][0] - w[3][0]) < 0.05


@needs_node
def test_los_billetes_planean_y_se_posan():
    d = _node("""const C = MOD.CO; console.log(JSON.stringify([0, 1, 2].map((i) => [0.2, 0.6, 1.0, 9, 10].map((t) => { const f = C.flutter(i, 5, 3, t); return [f.x, f.y, f.rx, f.rz]; }))));""", EXTRA)
    for row in d:
        assert 0.3 < (row[0][1] - row[2][1]) / 0.8 < 2.2, "baja despacio (a plomo serían más de 4 m/s)"
        assert abs(row[3][1] - 0.012) < 1e-6 and abs(row[3][2]) < 0.01 and abs(row[3][3]) < 0.01, "acaba posado y plano"
        assert all(abs(a - b) < 1e-6 for a, b in zip(row[3], row[4])), "y quieto"
    assert len({round(r[1][0], 2) for r in d}) == 3, "cada billete va por su lado"


@needs_node
def test_lo_que_se_le_cae_bota_y_no_se_mueve_despues():
    d = _node("""const C = MOD.CO; console.log(JSON.stringify({ hop: [0.1, 0.18, 0.45, 0.8, 2].map(C.spillHop), out: [0.24, 0.5, 3].map(C.spillOut), gap: C.AIM_GAP, slide: [C.knockSlide("shove", 1), C.knockSlide("punch", 1), C.knockSlide("talk", 1), C.knockSlide("shove", -1)], last: [C.lastHit([0.5, 0.9], 0.4), C.lastHit([0.5, 0.9], 0.7), C.lastHit([0.5, 0.9], 1.0)] }));""", EXTRA)
    assert d["hop"][1] > 0.4 and d["hop"][2] > 0.05 and d["hop"][3] == 0 and d["hop"][4] == 0, "bota dos veces y se queda"
    assert d["out"][0] == d["out"][1] == d["out"][2], "a los 0,36 s del beat ya no cambia de sitio (NORMAS §27)"
    assert d["gap"] >= 1.4, "para tirarle algo hay sitio entre los dos"
    assert d["slide"][0] > 0.5 > d["slide"][1] > 0.1 and d["slide"][2] == 0 and d["slide"][3] == 0, "el empujón le saca del sitio; el puñetazo, un paso; hablar, nada"
    assert d["last"][0] == -1 and abs(d["last"][1] - 0.2) < 1e-9 and abs(d["last"][2] - 0.1) < 1e-9
