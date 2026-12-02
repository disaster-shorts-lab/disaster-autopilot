"""Catálogo de escenarios del estilo investigación (2-12-2026).

Norma de Luis: «en los vídeos de avión siempre es lo mismo: la misma mesa, la misma pantalla… deberíamos tener una base
mucho más amplia para que en los cambios de plano también cambie el fondo», con unos 50 escenarios por formato
(AIRE, MAR, TIERRA, CIUDAD).

- BASES: cada escenario base (constructor 3D en Inv3D.tsx / InvAir.ts / InvSea.ts / InvLand.ts / InvCity.ts / InvCommon.ts),
  con sus familias, los escenarios relacionados que se pueden intercalar y qué cielos y climas admite.
- catalog(): todas las variantes (id «base-n»); cada una cambia paleta, luz, clima, ángulo de cámara y distribución (`lay`).
- assign(): para un episodio, una variante por escenario base. Dos episodios seguidos nunca usan la misma variante de un
  mismo escenario (se elige por el orden del episodio, no por azar).
- plan_locs(): reparte escenarios entre los planos de una escena (el principal y los relacionados alternando), de modo que
  al cambiar de plano también cambie el fondo.
"""
from __future__ import annotations

import json
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EPISODES = ROOT / "episodes"

FAMILIES = ("air", "sea", "land", "city")
ALL_SKIES = ["night", "dusk", "day", "storm"]
OUT = ["none", "rain", "fog", "none", "snow"]          # climas de exterior
IN = ["none", "none", "smoke", "dust"]                  # interiores: como mucho humo o polvo en el aire
WATER = ["none", "rain", "fog", "none"]


def _b(fams, related, skies=ALL_SKIES, weathers=OUT, emergency=True):
    return {"fams": list(fams), "related": list(related), "skies": list(skies), "weathers": list(weathers), "emergency": emergency}


COMMON = ("air", "sea", "land", "city")
BASES: dict[str, dict] = {
    # --- comunes (cuentan para las cuatro familias)
    "desk": _b(COMMON, ["press", "crisis"], weathers=IN),
    "press": _b(COMMON, ["desk", "crisis"], weathers=["none", "none", "none", "smoke"], emergency=False),
    "crisis": _b(COMMON, ["press", "desk"], weathers=IN),
    # --- AIRE
    "cockpit": _b(["air"], ["inflight", "cabin", "atc", "tracon"], weathers=["none", "none", "smoke", "none"]),
    "atc": _b(["air"], ["tracon", "runway", "inflight", "cockpit"], weathers=IN),
    "tracon": _b(["air"], ["atc", "inflight", "cockpit", "crisis"], weathers=IN),
    "cabin": _b(["air"], ["cockpit", "inflight", "terminal"], weathers=["none", "smoke", "none", "smoke"]),
    "inflight": _b(["air"], ["cockpit", "cabin", "atc", "crashsite"], weathers=["none", "rain", "fog", "none"]),
    "runway": _b(["air"], ["terminal", "atc", "inflight", "crashsite"]),
    "terminal": _b(["air"], ["runway", "press", "cabin"], weathers=["none", "rain", "none", "snow"]),
    "crashsite": _b(["air"], ["hangar", "inflight", "press", "runway"]),
    "hangar": _b(["air"], ["crashsite", "desk", "press"], weathers=IN),
    "ditching": _b(["air"], ["inflight", "cockpit", "cabin", "atc"], weathers=WATER),
    # --- MAR
    "bridge": _b(["sea"], ["freighter", "radioroom", "engineroom", "ocean"], weathers=["none", "none", "smoke", "none"]),
    "freighter": _b(["sea"], ["bridge", "ocean", "radioroom", "helo"], weathers=WATER),
    "ocean": _b(["sea"], ["freighter", "liferaft", "helo", "seabed"], weathers=WATER),
    "seabed": _b(["sea"], ["ocean", "freighter", "desk"], skies=["night"], weathers=["none", "none", "dust", "none"]),
    "engineroom": _b(["sea"], ["corridor", "bridge", "radioroom"], weathers=IN),
    "corridor": _b(["sea"], ["engineroom", "bridge", "liferaft"], weathers=["none", "smoke", "none", "none"]),
    "liferaft": _b(["sea"], ["helo", "ocean", "radioroom", "port"], weathers=WATER),
    "helo": _b(["sea", "land"], ["liferaft", "ocean", "port", "crisis"], weathers=WATER),
    "port": _b(["sea"], ["freighter", "press", "liferaft", "helo"]),
    "radioroom": _b(["sea"], ["bridge", "helo", "crisis", "port"], weathers=IN),
    # --- TIERRA
    "mine": _b(["land"], ["drillsite", "crisis", "press", "newsroom", "citymap", "hospital"], skies=["night"], weathers=["none", "dust", "none", "smoke"]),
    "drillsite": _b(["land"], ["mine", "crisis", "press", "newsroom", "hospital", "citymap"]),
    "roadbridge": _b(["land", "city"], ["street", "helo", "press", "citymap"]),
    "rail": _b(["land"], ["crashsite", "press", "newsroom", "hospital", "citymap", "forest"]),
    "dam": _b(["land"], ["plant", "roadbridge", "street", "helo", "newsroom", "citymap"]),
    "plant": _b(["land"], ["refinery", "crisis", "press", "newsroom", "citymap", "hospital"], weathers=IN),
    "refinery": _b(["land", "city"], ["plant", "street", "press", "hospital"]),
    "mountain": _b(["land"], ["forest", "helo", "cave", "crisis", "newsroom", "hospital"], weathers=["none", "snow", "fog", "snow"]),
    "cave": _b(["land"], ["forest", "crisis", "helo", "press", "newsroom", "hospital"], skies=["night"], weathers=["none", "none", "fog", "none"]),
    "forest": _b(["land"], ["mountain", "helo", "crashsite", "crisis", "newsroom"]),
    # --- CIUDAD
    "street": _b(["city"], ["rubble", "highrise", "hospital", "newsroom"]),
    "rubble": _b(["city"], ["street", "hospital", "crisis", "newsroom"]),
    "atrium": _b(["city"], ["street", "hospital", "courtroom", "rubble"], weathers=IN),
    "highrise": _b(["city"], ["street", "newsroom", "hospital", "helo"]),
    "subway": _b(["city"], ["street", "hospital", "crisis", "newsroom"], weathers=["none", "smoke", "none", "smoke"]),
    "hospital": _b(["city", "land", "sea"], ["street", "newsroom", "press", "rubble"], weathers=IN),
    "citymap": _b(["city", "land", "sea"], ["street", "crisis", "newsroom", "press"], weathers=["none"]),
    "courtroom": _b(["city"], ["desk", "newsroom", "press", "street"], weathers=["none"], emergency=False),
    "newsroom": _b(["city", "land", "sea"], ["street", "press", "courtroom", "crisis"], weathers=["none"], emergency=False),
}


def bases_for(fam: str) -> list[str]:
    return [b for b, d in BASES.items() if fam in d["fams"]]


def _nvar(base: str) -> int:
    """Variantes por escenario: 4, más las que hagan falta para llegar a 50 en su familia (sin contar los comunes)."""
    n = 4
    for fam in BASES[base]["fams"]:
        own = [b for b in bases_for(fam) if len(BASES[b]["fams"]) == 1]
        if not own or base not in own:
            continue
        shared = len(bases_for(fam)) - len(own)
        need = 50 - shared * 4
        n = max(n, -(-need // len(own)))
    return n


HUE = [0, 22, -22, 40, -36, 12]
LIT = [0, 0.05, -0.05, 0.03, -0.03, 0.06]
ANG = [0, 14, -14, 8, -8, 18]
HGT = [0, 0.35, -0.25, 0.6, -0.15, 0.2]


def variant(base: str, i: int) -> dict:
    d = BASES[base]
    h = zlib.crc32(base.encode()) % 7
    moods = ["neutral", "warm", "cool", "green"] + (["emergency"] if d["emergency"] else [])
    return {
        "id": f"{base}-{i + 1}", "base": base,
        "sky": d["skies"][(i + h) % len(d["skies"])],
        "hue": 0 if i == 0 else HUE[i % len(HUE)],
        "lit": 0 if i == 0 else LIT[(i * 3) % len(LIT)],
        "mood": "neutral" if i == 0 else moods[(i + h) % len(moods)],
        "weather": "none" if i == 0 else d["weathers"][i % len(d["weathers"])],
        "ang": ANG[(i * 2 + h) % len(ANG)] if i else 0,
        "hgt": HGT[i % len(HGT)],
        "lay": i % 4,
        "seed": i,
    }


def catalog() -> dict[str, dict]:
    return {v["id"]: v for b in BASES for v in (variant(b, i) for i in range(_nvar(b)))}


def counts() -> dict[str, int]:
    return {f: sum(_nvar(b) for b in bases_for(f)) for f in FAMILIES if bases_for(f)}


# ------------------------------------------------------------------ episodios
def _ordinal(ep_id: str) -> int:
    """Orden del episodio entre todos los episodios del repo (por nombre de archivo = fecha)."""
    names = sorted(p.stem for p in EPISODES.glob("20*.json"))
    return names.index(ep_id) if ep_id in names else len(names)


def assign(ep_id: str, bases: list[str]) -> dict[str, dict]:
    """Una variante por escenario base para este episodio: el episodio siguiente usa la siguiente variante de cada base."""
    n = _ordinal(ep_id)
    out = {}
    for b in bases:
        if b not in BASES:
            continue
        nv = _nvar(b)
        out[b] = variant(b, (zlib.crc32(b.encode()) + n) % nv)
    return out


def world(scenes_sets: list[str]) -> str:
    votes: dict[str, int] = {}
    for s in scenes_sets:
        fams = BASES.get(s, {}).get("fams", [])
        if len(fams) == 1:
            votes[fams[0]] = votes.get(fams[0], 0) + 1
    return max(votes, key=votes.get) if votes else "air"


def pool(main: str, fam: str, extra: list[str] | None = None, wide: bool = False) -> list[str]:
    """Escenarios que se pueden intercalar con `main`: solo los relacionados con la historia; con `wide`, también el
    resto de la familia (solo si el vídeo no llega a MIN_BACKGROUNDS con los relacionados)."""
    rel = [b for b in (extra if extra is not None else BASES.get(main, {}).get("related", [])) if b in BASES and b != main]
    if extra is not None or not wide:
        return rel
    rest = [b for b in bases_for(fam) if b not in rel and b != main and len(BASES[b]["fams"]) < 4]
    return rel + rest


def plan_locs(shots: list[dict], main: str, candidates: list[str], counter: list[int]) -> None:
    """Pone `base` en cada plano: el principal en los planos pares y uno de los candidatos (rotando por todo el
    episodio con `counter`) en los impares. Así el fondo cambia cada dos planos sin perder el hilo de la escena."""
    for i, s in enumerate(shots):
        if i % 2 == 0 or not candidates:
            s["base"] = main
        else:
            # rota por los relacionados (los 4 primeros) y de vez en cuando por el resto de la familia
            s["base"] = candidates[counter[0] % len(candidates)]
            counter[0] += 1


MIN_BACKGROUNDS = 8      # norma de Luis (2-12-2026): fondos distintos por vídeo
MAX_SAME_RUN = 2         # planos seguidos en el mismo escenario dentro de una escena


def check_props(props: dict) -> list[str]:
    errs = []
    used: set[str] = set()
    for s in props.get("scenes", []):
        v = s.get("visual") or {}
        if v.get("kind") != "inv":
            continue
        run, last = 0, None
        for sh in v.get("shots") or []:
            loc = (sh.get("loc") or {}).get("id")
            if not loc:
                errs.append(f"{s['id']}: plano sin escenario (loc)")
                break
            used.add(loc)
            run = run + 1 if loc == last else 1
            last = loc
            if run > MAX_SAME_RUN and len(v.get("shots")) > 3:
                errs.append(f"{s['id']}: {run} planos seguidos en el mismo escenario (máximo {MAX_SAME_RUN})")
                break
    if any((s.get("visual") or {}).get("kind") == "inv" for s in props.get("scenes", [])) and len(used) < MIN_BACKGROUNDS:
        errs.append(f"solo {len(used)} escenarios distintos en el vídeo (mínimo {MIN_BACKGROUNDS})")
    return errs


if __name__ == "__main__":
    print(json.dumps(counts()))
