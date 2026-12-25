"""25-12-2026 (Luis: «cómo se ve el cielo, el sol, la luna, los fondos…»): la hora que dice la frase, y la casa de noche."""
import json
from pathlib import Path

from cutaway.engine import daylight as D, validate
from cutaway.tests.test_grupos_25dic import _node

SRC = Path(__file__).parents[1] / "render" / "src"


def test_the_hour_a_phrase_says():
    for text, want in {"It's 3 AM": "night", "THURSDAY 3:12 AM": "night", "It was three AM.": "night", "3:00 PM": "day", "It's three PM.": "day", "12:30 PM": "day",
                       "12 AM": "night", "SUNDAY 6:30 PM": "sunset", "Three in the morning": "night", "The next morning": "day", "I steal one cookie every night": "night",
                       "The whole house is asleep": "night", "The lights go out": "night", "By sunset he owns the town": "sunset",
                       "Rocco hosts bingo night": None, "the night manager": None, "A dark secret": None, "You arrive Thursday": None}.items():
        assert D.hour_of(text) == want, (text, D.hour_of(text))


def _scene(start, text, beats):
    ws = [{"w": w, "s": start + 10 * i, "e": start + 10 * i + 8} for i, w in enumerate(text.split())]
    vis = [{"head": "", "hi": "", "at": 10 * at / 30, "bg": bg, **more} for at, bg, more in beats]
    return {"id": f"s{start}", "start": start, "frames": 10 * len(ws), "words": ws, "visual": {"kind": "info", "bg": beats[0][1], "beats": vis}}


def _run(*scenes, **ep):
    sc = list(scenes)
    D.apply({"format": "humor", **ep}, sc, 30)
    return [(b.get("time_of_day"), b.get("lights")) for s in sc for b in s["visual"]["beats"]]


def test_the_phrase_sets_the_light():
    # la frase partida en dos planos es de noche en los dos, aunque cambie el sitio; y a oscuras si todos duermen
    assert _run(_scene(0, "The first night, the family watches TV.", [(0, "toon_cookiekitchen", {}), (4, "toon_tvroom", {})])) == [("night", None)] * 2
    assert _run(_scene(0, "The whole house is asleep.", [(0, "toon_popkitchen", {}), (3, "toon_popkitchen", {})])) == [("night", "off")] * 2
    # sigue de noche en el mismo sitio, hasta que se dice otra cosa
    a = _scene(0, "It's 3 AM. You want popcorn.", [(0, "toon_tvroom", {}), (3, "toon_tvroom", {})])
    b = _scene(100, "You sit down. The next morning, nobody is home.", [(0, "toon_tvroom", {}), (3, "toon_tvroom", {})])
    assert _run(a, b) == [("night", None), ("night", None), ("night", None), (None, None)]
    # la hora de una tarjeta es de ese momento; en la escena siguiente ya no
    a = _scene(0, "You wake up Thursday.", [(0, "toon_mattress", {"timecard": "THURSDAY 3:12 AM"})])
    assert _run(a, _scene(60, "Forty strangers nap beside you.", [(0, "toon_mattress", {})])) == [("night", None), (None, None)]
    # el sitio nuevo que un beat después dice que son las 3 de la tarde, de día desde el principio
    a = _scene(0, "It's 3 AM.", [(0, "toon_popkitchen", {})])
    b = _scene(40, "You turn around. A family is staring at you.", [(0, "toon_popkitchen", {}), (5, "toon_popkitchen2", {}), (8, "toon_popkitchen2", {"timecard": "3:00 PM"})])
    assert _run(a, b) == [("night", None), ("night", None), (None, None), (None, None)]


def test_the_script_has_the_last_word():
    s = [_scene(0, "It's 3 AM on the moon.", [(0, "toon_moon", {})]), _scene(100, "It's 3 AM.", [(0, "toon_tvroom", {"time_of_day": "day"})]),
         _scene(200, "It's midnight.", [(0, "toon_suburbstreet", {"lights": "party"})])]
    assert _run(*s) == [(None, None), ("day", None), ("night", "party")]
    assert _run(_scene(0, "It's 3 AM.", [(0, "toon_tvroom", {})]), auto_hour=False) == [(None, None)]
    # apagar la luz con la noche puesta a mano: solo en una sala
    assert _run(_scene(0, "The lights go out.", [(0, "toon_tvroom", {"time_of_day": "night"})])) == [("night", "off")]
    assert _run(_scene(0, "The lights go out.", [(0, "toon_suburbstreet", {"time_of_day": "night"})])) == [("night", None)]
    assert "off" in validate.LIGHTS and "day" in validate.TIMES_OF_DAY


def test_windows_show_the_hour_and_glowing_things_are_known():
    out = json.loads(json.dumps(_node("""
const RES = {}, cam = new THREE.PerspectiveCamera(40, 9 / 16, 0.1, 400); cam.position.set(0, 1.6, 8);
for (const n of ["tvroom", "cookiekitchen", "popkitchen", "roccoden"]) { const b = R.SETS["toon_" + n](), at = MOD.Atmos.buildAtmos(), P = b.s.children.filter((o) => o.userData.deHora), S = b.s.children.filter((o) => o.userData.deDia);
  const see = (tod, dark) => { at.update(b.s, undefined, tod, true, cam, 0.5, undefined, !!dark); return [P.filter((o) => o.visible).map((o) => o.userData.deHora).join(), S.filter((o) => o.visible).length]; };
  RES[n] = { day: see(undefined), night: see("night"), dark: see("night", true), sunset: see("sunset"), again: see(undefined), own: b.s.userData.noche ?? null, lamps: MOD.Paint.nightLamps(b.s, false).length, left: MOD.Paint.nightLamps(b.s, true).length }; }
console.log(JSON.stringify(RES));""", 'export * as Atmos from "./Atmos"; export * as Paint from "./Paint";')))
    for n in ("tvroom", "cookiekitchen"):
        o = out[n]
        assert o["day"][0] == o["again"][0] == "" and set(o["night"][0].split(",")) == {"night"} and set(o["sunset"][0].split(",")) == {"sunset"}, (n, o)
        assert o["night"][1] == 0 and o["dark"][1] == o["day"][1], (n, o)      # el sol del suelo se va; a oscuras entra la luna
    assert out["popkitchen"]["own"] == "dark" and out["roccoden"]["own"] == "lamp" and out["tvroom"]["own"] is None
    assert out["tvroom"]["lamps"] >= 1 and out["roccoden"]["lamps"] >= 1


def test_night_is_painted_at_the_end():
    paint, cel, toon = ((SRC / f).read_text(encoding="utf-8") for f in ("Paint.ts", "Cel.ts", "Toon3D.tsx"))
    assert "c = nightRoom(c, id);" in paint and "id > 0.5 && id < 1." in paint       # lo que da luz no se oscurece
    assert "CEL_BASE + celN" in cel and "#elif defined( CEL_LAMP )" in cel
    assert 'setNight(pu, room && hour === "night"' in toon


def test_the_time_card_wears_the_sky_of_that_hour():
    """La tarjeta de salto de tiempo lleva el cielo de la hora que dice; el VS, sus dos bandas."""
    r = _node("""console.log(JSON.stringify(["THURSDAY 3:12 AM", "THE NEXT MORNING", "2 HOURS LATER", "SUNDAY 6:30 PM", "12:00 PM", "MIDNIGHT", "9 PM"].map((q) => MOD.Cards.hourOf(q))));""", 'export * as Cards from "./BandCards";')
    assert r == ["night", "morning", "later", "evening", "day", "night", "night"]
    info = (SRC / "InfoScene.tsx").read_text(encoding="utf-8")
    assert "return <TimeRibbon" in info and "return <VersusBands" in info


def test_a_flower_pot_does_not_weigh_a_million_points():
    """Las láminas con las esquinas redondas llevan solo los puntos que se notan: una maceta pasaba del millón de vértices en cada fotograma."""
    r = _node("""const RES = {}; for (const n of ["boardroom", "mattress", "villa"]) { let v = 0; R.SETS["toon_" + n]().s.traverse((o) => { if (o.isMesh) v += o.geometry.attributes.position?.count ?? 0; }); RES[n] = v; } console.log(JSON.stringify(RES));""")
    assert all(v < 2_100_000 for v in r.values()), r


def test_the_crowd_carries_drawn_things():
    toon = (SRC / "Toon3D.tsx").read_text(encoding="utf-8")
    for want in ("HG.popcorn(k", "HG.sampleTray(k", "HG.mug(k", "HP.foamFinger(k", "HG.flute(k", "HG.dumbbell(k", "HG.pennant(k", "HG.book(k", "HG.notepad(k"):
        assert want in toon, want
