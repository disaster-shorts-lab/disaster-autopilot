"""Normas comunes de objetos y tamaños (Luis, 11-12-2026): las mismas cifras en todos los motores."""
import re
from pathlib import Path

from cutaway.engine import world_rules as W

SRC = Path(__file__).resolve().parents[1] / "render" / "src"


def test_toon3d_uses_the_common_numbers_and_blocks_floating_objects():
    s = (SRC / "Toon3D.tsx").read_text(encoding="utf-8")
    m = re.search(r"PERSON_M = ([\d.]+), MAX_PERSON_FRAC = ([\d.]+)", s)
    assert m and float(m.group(1)) == W.PERSON_M and float(m.group(2)) == W.MAX_PERSON_FRAC
    assert "flotando" in s and "delante del personaje" in s   # el render se para si algo flota o tapa al personaje


def test_2d_mascot_is_capped_and_never_bobs_off_the_ground():
    s = (SRC / "Comedy.tsx").read_text(encoding="utf-8")
    assert "const MAX_PX = 1920 / 4" in s and "MAX_PX / MASCOT_H" in s
    assert "4 * Math.sin(t * 2.4)" not in s   # el antiguo balanceo vertical que despegaba los pies
    assert "personOnSet(" in s   # en 3D se coloca con la cámara del escenario


def test_a_3d_toon_video_cannot_mix_flat_sets_or_flat_objects():
    """Luis, 11-12-2026: la habitación y la cuna salían en 2D en un vídeo con escenarios 3D."""
    from cutaway.engine.validate import _toon_rules
    beat = lambda bg, g=None: {"bg": bg, "graphic": g or {"type": "mascot"}}
    ep = {"scenes": [{"visual": {"kind": "info", "bg": "toon_river", "beats": [beat("toon_river")]}},
                     {"visual": {"kind": "info", "bg": "set_nursery", "beats": [beat("set_nursery", {"type": "rocket"})]}}]}
    errs: list = []
    _toon_rules(ep, errs)
    assert any("plano" in e for e in errs) and any("rocket" in e for e in errs)
    ok = {"scenes": [{"visual": {"kind": "info", "bg": "toon_river", "beats": [beat("toon_liftoff")]}}]}
    errs = []
    _toon_rules(ok, errs)
    assert errs == []
