"""Andar de verdad por el escenario (Luis, 18-12-2026): path del personaje, pasos al ritmo de lo que avanza y cámara que le sigue."""
from pathlib import Path

from cutaway.engine import validate

SRC = Path(__file__).resolve().parents[1] / "render" / "src"


def _errs(g, bg="toon_kitchen"):
    e: list[str] = []
    validate._path_rules({"scenes": [{"id": "s1", "visual": {"beats": [{"bg": bg, "graphic": g}]}}]}, e)
    return e


def test_path_rules():
    assert _errs({"type": "mascot", "path": [[0.2, 0], [0.7, -3]]}) == []
    assert _errs({"type": "mascot", "path": [[0.2, 0]]})
    assert _errs({"type": "mascot", "path": [[1.4, 0], [0.5, 0]]})
    assert _errs({"type": "mascot", "path": [[0.2, 0], [0.5, 0]]}, bg="paper")
    assert _errs({"type": "mascot", "path": [[0.2, 0], [0.5, 0]], "move": [0.2, 0.5]})


def test_render_wiring():
    ts = (SRC / "Toon3D.tsx").read_text(encoding="utf-8")
    assert "export function travelWorld" in ts and "la cámara le sigue" in ts
    assert ts.count("p.dist !== undefined ? p.dist * (run ? 3.5 : 5.0)") == 4          # pasos sin patinar en los 4 humanos
    assert ts.count("(p.heading ??") == 4                                               # mira hacia donde va
    assert "path: g.path" in (SRC / "InfoScene.tsx").read_text(encoding="utf-8")
