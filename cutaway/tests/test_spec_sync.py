"""El validador (spec.json) y el renderizador TypeScript deben conocer exactamente los mismos nombres."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = json.loads((ROOT / "cutaway" / "spec.json").read_text())
SRC = ROOT / "cutaway" / "render" / "src"


def _src(name):
    return (SRC / name).read_text(encoding="utf-8")


def test_poses_exist_in_rig():
    keys = set(re.findall(r"^\s{2}([a-z_]+): \(", _src("Figure.tsx"), re.M))
    assert set(SPEC["poses"]) <= keys, set(SPEC["poses"]) - keys


def test_vehicles_props_fx_cards_are_drawn():
    veh = set(re.findall(r'case "([a-z_]+)":', _src("Vehicles.tsx") + _src("Vehicles2.tsx")))
    props = set(re.findall(r'case "([a-z_]+)"', _src("Props.tsx") + _src("Props2.tsx")))
    fx = set(re.findall(r'case "([a-z_]+)"', _src("World.tsx")))
    fx2 = set(re.findall(r'case "([a-z_]+)"', _src("Fx2.tsx")))
    routed = {f for f in SPEC["fx"] if f in fx2}
    assert routed <= fx, routed - fx                                 # World enruta cada efecto nuevo hacia Fx2
    assert set(SPEC["vehicles"]) <= veh, set(SPEC["vehicles"]) - veh
    assert set(SPEC["props"]) <= props, set(SPEC["props"]) - props
    handled_elsewhere = {"shake", "waves", "rising_water"}          # cámara / superficie del agua / water.y animado
    assert set(SPEC["fx"]) - handled_elsewhere <= fx, set(SPEC["fx"]) - handled_elsewhere - fx
    for style in SPEC["card_styles"]:
        assert f'"{style}"' in _src("Card.tsx")


def test_gear_and_skies_exist():
    fig = _src("Figure.tsx"); util = _src("util.ts")
    for g in SPEC["gear"]:
        assert g == "none" or f'"{g}"' in fig, g
    for s in SPEC["skies"]:
        assert f"{s}:" in util or s == "none", s


def test_textures_and_fonts_exist():
    for m in SPEC["materials"]:
        assert (ROOT / "cutaway" / "render" / "public" / "textures" / f"{m}.png").exists(), m
    assert len(list((ROOT / "cutaway" / "render" / "public" / "fonts").glob("*.woff2"))) >= 4


def test_music_styles_exist():
    from video_engine import music
    assert set(SPEC["music"]) <= set(music.STYLES)


def test_skies_known_to_renderer():
    util = _src("util.ts")
    for s in SPEC["skies"]:
        assert f"{s}:" in util or f'"{s}"' in util, s
