"""Las 12 mejoras visuales del 19-12-2026 (Luis: «haz las 10»): conectadas y con control en el validador."""
import json
from pathlib import Path

from cutaway.engine import sfx2, validate as V

SRC = Path(__file__).resolve().parents[1] / "render" / "src"


def test_render_wiring():
    toon = (SRC / "Toon3D.tsx").read_text()
    for k in ("cartoonPass(e3.root", "setLook(", "LOOK_GLSL_DEPTH", "impactAt(", "pov.g.visible = true", "sides?.forEach", "buildMotes(", "popScale(stage!.bt)", "glance:"):
        assert k in toon, k
    assert '"thumbs_up"' in toon and "thumbs_up" in V.POSES_3D
    assert set(V.LOOK_GRADES) == set(__import__("re").findall(r"\b(\w+): \[[\d.-]+, [\d.-]+, [\d.-]+, [\d.-]+, \[", toon.split("export const GRADES")[1].split("};")[0]))
    info = (SRC / "InfoScene.tsx").read_text()
    assert "FreezeTag" in info and "pov: !!g.pov" in info and "grade={tbc && bt" in info
    arms = (SRC / "ClayArms.ts").read_text()
    assert "handRig" in arms and "armSide" in arms
    eyes = (SRC / "ClayEyes.ts").read_text()
    assert "glance" in eyes


def _ep(beat: dict, gr: dict | None = None) -> dict:
    g = {"type": "mascot", "who": "earl", "pose": "stand", **(gr or {})}
    return {"scenes": [{"id": "s1", "visual": {"kind": "info", "bg": "toon_office", "beats": [{**beat, "graphic": g}]}}]}


def test_look_rules():
    e = lambda ep: (lambda errs: (V._look_rules(ep, errs), errs)[1])([])
    assert e(_ep({"freeze": "YEP. THAT'S ME."})) == []
    assert e(_ep({"freeze": "x" * 60}))
    assert e(_ep({"grade": "party"})) == [] and e(_ep({"grade": "rainbow"}))
    assert e(_ep({}, {"glance": "up"})) == [] and e(_ep({}, {"glance": "behind"}))
    assert e(_ep({}, {"sides": {"left": "EGO", "right": "WALLET", "talk": "left"}})) == []
    assert e(_ep({}, {"sides": {"left": "EGO"}}))
    assert e(_ep({}, {"pov": True})) == [] and e(_ep({"stage": "powerup"}, {"pov": True}))


def test_sounds():
    assert len(sfx2.record_scratch()) > 0


def test_second_batch_rules():
    """Segunda tanda (19-12-2026 19:14, «mete todo»)."""
    e = lambda ep: (lambda errs: (V._look_rules(ep, errs), errs)[1])([])
    for tk in V.TAKES:
        assert e(_ep({}, {"take": tk})) == []
    assert e(_ep({}, {"take": "explode"}))
    assert e(_ep({}, {"ride": "cart"})) == [] and e(_ep({}, {"ride": "tank"}))
    assert e(_ep({}, {"sign": "I REGRET NOTHING"})) == [] and e(_ep({}, {"sign": "x" * 30}))
    assert e(_ep({"smash": "cake"})) == [] and e(_ep({"smash": "car"}))
    assert e(_ep({"tv": "BREAKING: EARL WINS"})) == []
    assert e(_ep({"slowmo": True})) == [] and e(_ep({"slowmo": True, "freeze": "YEP. THAT'S ME."}))
    assert e(_ep({"panels": 3})) == [] and e(_ep({"panels": 5}))
    assert e(_ep({"texts": [{"from": "MOM", "msg": "WHERE ARE YOU"}]})) == [] and e(_ep({"texts": [{"from": "MOM"}]}))


def test_second_batch_wiring():
    cart = (SRC / "Cartoon.ts").read_text()
    for k in ("export function takePass", "export function buildPoof", "export function buildSpeed", "export function buildSmash", "export function buildRide"):
        assert k in cart, k
    import re
    def ts_list(name):
        return tuple(re.findall(r'"(\w+)"', cart.split(f"export const {name} = [")[1].split("]")[0]))
    assert ts_list("TAKES") == V.TAKES and ts_list("RIDES") == V.RIDES and ts_list("SMASHES") == V.SMASHES
    toon = (SRC / "Toon3D.tsx").read_text()
    for k in ("takePass(e3.root", "speed?.update(", "poof.update(", "smashObj?.update(", "ride?.update(", "signObj", "tvObj", "focus2:", "cámara en mano"):
        assert k in toon, k
    info = (SRC / "InfoScene.tsx").read_text()
    for k in ("slowmo", "pnl", "Notifs", "poof:"):
        assert k in info, k
    assert "visemeAt" in (SRC / "Speech.ts").read_text() and "setViseme(visemeAt" in (SRC / "Episode.tsx").read_text()
    assert len(sfx2.boing()) > 0


def test_viseme_shapes():
    import subprocess, json as _j
    # la lógica de la boca es simple y vive en TS; aquí se comprueba que las 4 formas existen
    sp = (SRC / "ClaySpeech.ts").read_text()
    for k in ('A: [1, 1]', 'O: [', 'E: [', 'M: [1, 0]'):
        assert k in sp


def test_third_batch():
    """Tercera tanda (19-12-2026 19:35): mareo, símbolos, grieta, fuegos artificiales y lanzar."""
    cart = (SRC / "Cartoon.ts").read_text()
    for k in ("export function buildDizzy", "export function buildEmanata", "export function buildCrack", "export function buildFireworks", "export function throwArc"):
        assert k in cart, k
    toon = (SRC / "Toon3D.tsx").read_text()
    for k in ("dizzy.update(", "ema.update(", "crack.update(", "fireworks?.update(", "throwArc(from, to"):
        assert k in toon, k
    assert "throw" in V.POSES_3D and '"throw"] as const' in toon
    e = lambda ep: (lambda errs: (V._look_rules(ep, errs), errs)[1])([])
    assert e(_ep({"fx": "fireworks"})) == [] and e(_ep({"fx": "lasers"}))


def test_fourth_batch():
    """Cuarta tanda (19-12-2026 19:46): pensamiento, sudor, explosión, rayos, cosas que suben, onda, alma, cabezón, foco y líneas de manga."""
    cart = (SRC / "Cartoon.ts").read_text()
    for k in ("buildThink", "buildSweat", "buildBoom", "buildZap", "buildStream", "buildShock", "buildSoul", "bigHeadScale"):
        assert f"export function {k}" in cart, k
    toon = (SRC / "Toon3D.tsx").read_text()
    for k in ("think?.update(", "sweat.update(", "boom?.update(", "zap?.update(", "stream?.update(", "shock.update(", "soul?.update(", "spot.z > 0.5"):
        assert k in toon, k
    assert "MangaLines" in (SRC / "InfoScene.tsx").read_text()
    e = lambda ep: (lambda errs: (V._look_rules(ep, errs), errs)[1])([])
    for fx in V.FX:
        assert e(_ep({"fx": fx})) == []
    assert e(_ep({"lines": "focus"})) == [] and e(_ep({"lines": "zigzag"}))
    assert e(_ep({"spotlight": True})) == []
    assert e(_ep({}, {"think": "FREE SNACK?"})) == [] and e(_ep({}, {"think": "x" * 40}))
    assert e(_ep({}, {"take": "soul"})) == [] and e(_ep({}, {"take": "bighead"})) == []


def test_fifth_batch():
    """Quinta tanda (19-12-2026 19:55): clones, hielo, tiznado, globos, ángel, diablo, pantalla rota, TO BE CONTINUED, sueño y película antigua."""
    cart = (SRC / "Cartoon.ts").read_text()
    assert "export function buildClones" in cart and "export function buildCostumes" in cart
    toon = (SRC / "Toon3D.tsx").read_text()
    assert "clones?.update(" in toon and "costumes?.update(" in toon and "costumes.lift(" in toon
    info = (SRC / "InfoScene.tsx").read_text()
    for k in ("ScreenCrack", "ToBeContinued", "DreamFrame", "OldFilm"):
        assert k in info, k
    e = lambda ep: (lambda errs: (V._look_rules(ep, errs), errs)[1])([])
    for tk in ("frozen", "burnt", "float", "angel", "devil"):
        assert e(_ep({}, {"take": tk})) == []
    assert e(_ep({"fx": "clones"})) == []
    for fl in ("crack_screen", "tbc", "dream"):
        assert e(_ep({fl: True})) == [] and e(_ep({fl: "yes"}))
    assert e(_ep({"tbc": True, "freeze": "YEP. THAT'S ME."}))
    assert e(_ep({"grade": "oldfilm"})) == [] and e(_ep({"grade": "sepia"})) == []
