"""Tercera tanda del acabado de serie (25-12-2026, Luis: «las acciones, los escenarios, los personajes, toda esa parte mírala hasta el más mínimo detalle»):
lo grande cogido con las dos manos, los vehículos agarrados, los disfraces a la medida del cuerpo y las acciones narradas con gente del reparto."""
import json
import subprocess
from pathlib import Path

import pytest

RENDER = Path(__file__).resolve().parents[1] / "render"
needs_node = pytest.mark.skipif(not (RENDER / "node_modules/esbuild").exists(), reason="sin node_modules (la sincronización con Rocco no los instala)")
SRC = RENDER / "src"
src = lambda n: (SRC / n).read_text(encoding="utf-8")
STAGES = json.loads(src("stages.json"))["stages"]


@pytest.fixture(scope="module")
def measured():
    out = subprocess.run(["node", "tools/cast_hands.mjs"], cwd=RENDER, capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stderr[-1500:]
    return json.loads(out.stdout)


@needs_node
def test_big_things_are_held_with_both_hands_in_front(measured):
    """El regalo, el pavo o la tarta iban pegados a una mano, a un lado del cuerpo, con la otra abierta en el aire."""
    for who in ("earl", "rocco", "mom", "dad"):
        row = measured["both"][who]
        assert set(row) == {"gift", "turkey", "pie", "cookies", "trophy", "steering_wheel"}, (who, row)
        for prop, (left, right, front, side) in row.items():
            assert left < 0.09 and right < 0.09, (who, prop, left, right)     # las dos palmas, en el objeto
            assert abs(left - right) < 0.03, (who, prop)
            assert front > 0.2 and side < 0.08, (who, prop, front, side)       # delante de la barriga, no a un costado


@needs_node
def test_every_narrated_action_has_a_real_cast(measured):
    """Todos los figurantes de las acciones narradas nacían en el mismo punto: la misma piel, un solo brazo que se movía y ninguna cara."""
    s = measured["stage"]
    assert s["bad"] == []                                                      # nadie gemelo, de espaldas, sin cabeza ni con el objeto lejos de la mano
    assert s["people"] == sum(len(d["roles"]) for d in STAGES.values())
    assert s["skins"] >= 6 and s["hairs"] >= 15


@needs_node
def test_copies_of_a_material_follow_the_original(measured):
    """La camiseta del equipo salía siempre verde y la capa morada: se cambiaba el color del material de origen y la copia no se enteraba."""
    assert measured["look"] == {"copy": True, "color": True, "glow": True, "keeps": True}


def test_every_costume_and_object_of_the_actions_exists():
    cast = src("StageCast.ts")
    spec = cast[cast.index("export function stageSpec("):cast.index("// ------------------------------------------------------------------ lo que distingue")]
    items = cast[cast.index("export const STAGE_PROP"):cast.index("// ------------------------------------------------------------------ qué hace en cada paso")]
    acts = cast[cast.index("export function stageDo("):cast.index("/** Cuánto se vuelve hacia el protagonista")]
    for kind, d in STAGES.items():
        for who, r in d["roles"].items():
            assert f'case "{r["costume"]}"' in spec or f'costume === "{r["costume"]}"' in spec, (kind, who, r["costume"])
            if r.get("hold") and r["hold"] != "whistle":
                assert f'{r["hold"]}:' in items or f'hold === "{r["hold"]}"' in items, (kind, who, r["hold"])
        for step in d["steps"]:
            for who, a in (step.get("roles") or {}).items():
                assert a == "hold" or f'case "{a}"' in acts, (kind, step["n"], who, a)


def test_hands_fixed_to_what_they_hold():
    limbs, cartoon, t = src("Limbs.ts"), src("Cartoon.ts"), src("Toon3D.tsx")
    assert "export function pinHand(" in limbs and "userData.pin" in cartoon          # el pase de los gestos no abre la mano que está agarrando algo
    assert "gripRide(" in t and "celRide(" in t and "holdBoth(" in t
    rides = src("Rides.ts")
    for kind in ("scooter", "cart", "bumper", "golf", "truck", "jetski", "bar", "table"):
        assert f'"{kind}"' in rides or f"{kind}:" in rides or f"{kind}(" in rides, kind


def test_outfits_are_sewn_to_the_body():
    o = src("Outfits.ts")
    assert "export function celOutfits(" in o and "Trunk" in o and "patch(" in o      # sobre la superficie del tronco, no tablas delante
    assert src("Toon3D.tsx").count("celOutfits(") >= 2                                # Earl y Rocco


def test_drawn_fireworks_and_water():
    fx = src("CelFx.ts")
    assert "export function fireworks(" in fx and "crownGeo" in fx
