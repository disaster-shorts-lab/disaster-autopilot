"""Estilo infografía: validación de beats y tiempos resueltos desde la narración."""
import copy
import json
from pathlib import Path

from cutaway.engine import timeline
from cutaway.engine.validate import beat_word_indices, validate, words

ROOT = Path(__file__).resolve().parents[2]
EP = json.loads((ROOT / "episodes" / "2026-11-26-united-232-01-en.json").read_text())


def test_example_episode_is_valid():
    assert EP["style"] == "infographic"
    assert validate(EP) == []


def test_beat_indices_are_sequential():
    beats = [{}, {"on": "fan"}, {"on": "fan disk"}]
    assert beat_word_indices("the fan stops and the fan disk breaks", beats) == [0, 1, 5]
    assert beat_word_indices("nothing here", [{}, {"on": "missing"}]) == [0, None]


def test_bad_on_and_slow_pacing_are_rejected():
    ep = copy.deepcopy(EP)
    ep["scenes"][0]["visual"]["beats"][1]["on"] = "zebra"
    assert any("no aparece" in e for e in validate(ep))
    ep = copy.deepcopy(EP)
    ep["scenes"][0]["visual"]["beats"] = ep["scenes"][0]["visual"]["beats"][:1]
    assert any("sin cambiar de titular" in e for e in validate(ep))
    ep = copy.deepcopy(EP)
    ep["scenes"][0]["visual"]["beats"][0]["graphic"] = {"type": "hologram"}
    assert any("hologram" in e for e in validate(ep))


def test_timeline_sets_beat_times_in_order():
    ws = words(" ".join(s["narration"] for s in EP["scenes"]))
    tl = timeline.build(EP, timeline.proportional(ws, len(ws) / 3.0), 30)
    for s in tl["scenes"]:
        ats = [b["at"] for b in s["visual"]["beats"]]
        assert ats[0] == 0 and ats == sorted(ats) and ats[-1] < s["frames"] / 30
    assert "at" not in EP["scenes"][0]["visual"]["beats"][1]   # el episodio original no se modifica


def test_info_graphics_known_to_renderer():
    spec = json.loads((ROOT / "cutaway" / "spec.json").read_text())
    src = (ROOT / "cutaway" / "render" / "src" / "InfoScene.tsx").read_text()
    for g in spec["info_graphics"]:
        assert f'case "{g}"' in src, g
    for i in spec["info_icons"]:
        assert f"  {i}: (c)" in src, i
    for b in spec["info_backgrounds"]:
        assert f"{b}: [" in src, b
