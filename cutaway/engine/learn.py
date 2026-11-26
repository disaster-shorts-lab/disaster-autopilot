"""Aprender de nuestros propios vídeos (26-11-2026).

episodes/_performance.json guarda, por vídeo publicado, las cifras de cada red (de vidIQ/YouTube Studio, TikTok o lo que Luis pase).
Este script las cruza con lo que el motor sabe de cada episodio (estilo, gancho, pilar, duración, bucle, subtítulos) y dice qué
funciona mejor en Mayday Atlas. Uso: python -m cutaway.engine.learn  (añade --json para la salida en bruto).

Métrica principal: retención media (% del vídeo visto) y, si no hay, visitas a las 48 h. Con menos de 3 vídeos por grupo solo orienta.
"""
from __future__ import annotations

import json
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EP_DIR = ROOT / "episodes"
FEATURES = ("style", "hook", "pillar", "duration_bucket", "loop", "captions_style")


def _features(ep_id: str) -> dict:
    f = EP_DIR / f"{ep_id}.json"
    if not f.exists():
        return {}
    ep = json.loads(f.read_text())
    words = sum(len(s.get("narration", "").split()) for s in ep.get("scenes", []))
    secs = words / 3.0
    return {"style": ep.get("style", "cutaway"), "hook": (ep.get("hook") or {}).get("type", "none"), "pillar": ep.get("pillar", "?"),
            "duration_bucket": "<45s" if secs < 45 else "45-60s" if secs <= 60 else "60-90s" if secs <= 90 else ">90s",
            "loop": bool(ep.get("loop")), "captions_style": ep.get("captions_style", "chunk")}


def score(entry: dict) -> float | None:
    nets = entry.get("stats") or {}
    ret = [n.get("avg_view_pct") for n in nets.values() if isinstance(n.get("avg_view_pct"), (int, float))]
    if ret:
        return st.mean(ret)
    views = [n.get("views_48h", n.get("views")) for n in nets.values() if isinstance(n.get("views_48h", n.get("views")), (int, float))]
    return float(sum(views)) if views else None


def report(perf: dict) -> dict:
    rows = []
    for e in perf.get("videos", []):
        sc = score(e)
        if sc is None:
            continue
        rows.append({"id": e["id"], "score": sc, **_features(e["id"])})
    out = {"videos": len(rows), "metric": "avg_view_pct" if any("avg_view_pct" in str(e) for e in perf.get("videos", [])) else "views", "by": {}}
    for f in FEATURES:
        groups: dict[str, list[float]] = {}
        for r in rows:
            groups.setdefault(str(r.get(f)), []).append(r["score"])
        out["by"][f] = sorted(({"value": k, "n": len(v), "mean": round(st.mean(v), 1)} for k, v in groups.items()), key=lambda x: -x["mean"])
    return out


def main(argv=None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    path = EP_DIR / "_performance.json"
    perf = json.loads(path.read_text()) if path.exists() else {"videos": []}
    rep = report(perf)
    if "--json" in args:
        print(json.dumps(rep, indent=1, ensure_ascii=False))
        return 0
    print(f"{rep['videos']} vídeos con datos · métrica: {rep['metric']}")
    for f, gs in rep["by"].items():
        print(f"\n{f}:")
        for g in gs:
            print(f"  {g['value']:>14}  {g['mean']:>8}  (n={g['n']}{', orientativo' if g['n'] < 3 else ''})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
