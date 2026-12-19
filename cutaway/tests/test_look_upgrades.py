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
    assert "FreezeTag" in info and "pov: !!g.pov" in info and "grade={(cur.b" in info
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
