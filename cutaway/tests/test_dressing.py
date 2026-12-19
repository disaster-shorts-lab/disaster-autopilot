"""19-12-2026 (Luis: «escenarios muy vacíos, mejora los fondos y los personajes de fondo»)."""
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "render" / "src"


def test_kit_sets_are_dressed():
    kit = (SRC / "KitSets.ts").read_text(encoding="utf-8")
    assert 'import { dress } from "./Dressing"' in kit and "dress(A, k, PROPS" in kit
    d = (SRC / "Dressing.ts").read_text(encoding="utf-8")
    # cada pieza añadida se prueba y se quita si choca, se sale o queda delante del personaje
    assert "intersectsBox(nb)" in d and "nb.max.z < b.stand - 0.6" in d
    assert "function walkers" in d and "function wallDecor" in d and "function floorMarks" in d
    assert 'if (TALL && Math.abs(x) < 1.8) continue' in d          # lo alto no tapa el centro del fondo


def test_background_people_vary_and_move():
    kit = (SRC / "KitSets.ts").read_text(encoding="utf-8")
    assert "SKINS[Math.floor(rr(3)" in kit and "glasses: o.glasses ??" in kit and "beard: o.beard ??" in kit
    assert "1.94 / h0" in kit                                       # escala real: nunca más de 2 m con pelo o gorra
    fig = (SRC / "ClayFigures.ts").read_text(encoding="utf-8")
    for name in ('"gesto"', '"piernaL"', '"piernaR"', '"afro"', '"barba"', '"gafas"'):
        assert name in fig
    ts = (SRC / "Toon3D.tsx").read_text(encoding="utf-8")
    assert "function bodyBox" in ts                                 # el brazo que gesticula no cuenta como «atravesar» la mesa


def test_dark_rooms_get_light():
    kit = (SRC / "KitSets.ts").read_text(encoding="utf-8")
    assert "lightDarkRoom(A, k, p, z0, hx);" in kit and '"mood" === "dark"' not in kit and '(p as O).mood === "dark"' in kit
