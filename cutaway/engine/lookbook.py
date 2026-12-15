"""Compara el mismo plano con y sin una mejora visual. Todo en local y sin sintetizar voz.

python -m cutaway.engine.lookbook out/preview/episodio/props.json --frames 0,15,45 --out out/comparacion.html
"""
from __future__ import annotations

import argparse
import base64
import html
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from .run import RENDER
from .validate import SPEC


def frames_for(props: dict, requested: str | None) -> list[int]:
    """La portada más tres lugares distintos por defecto, o una selección exacta."""
    total = int(props["total_frames"])
    if requested is not None:
        picks = list(dict.fromkeys(int(f) for f in requested.split(",")))
    else:
        picks, places = [0], set()
        for scene in props["scenes"]:
            visual = scene["visual"]
            for beat in visual.get("beats", []):
                place = beat.get("bg", visual.get("bg", ""))
                if not place.startswith("toon_") or place in places:
                    continue
                places.add(place)
                frame = scene["start"] + round(props["fps"] * beat.get("at", 0))
                # Evitar el barrido inicial al comparar un decorado posterior.
                if frame > 0:
                    picks.append(min(frame + round(props["fps"] * .3), scene["start"] + scene["frames"] - 1))
                if len(places) == 4:
                    break
            if len(places) == 4:
                break
        if not places:
            raise ValueError("la comparación necesita un escenario toon_*")
    if not picks or len(picks) > 12 or min(picks) < 0 or max(picks) >= total:
        raise ValueError(f"elige entre 1 y 12 imágenes del intervalo 0–{total - 1}")
    return picks


def variants(props: dict, upgrade: str) -> tuple[dict, dict]:
    base = [u for u in props.get("upgrades") or [] if u != upgrade]
    return ({**props, "upgrades": base}, {**props, "upgrades": base + [upgrade]})


def comparison(props: dict, upgrade: str, frames: list[int]) -> str:
    """Incluye solo los JPEG de comparación. No incorpora el guion ni las rutas del equipo."""
    pairs = []
    with TemporaryDirectory() as tmp:
        for i, data in enumerate(variants(props, upgrade)):
            folder = Path(tmp) / str(i)
            folder.mkdir()
            spec = folder / "props.json"
            spec.write_text(json.dumps(data), encoding="utf-8")
            subprocess.run(["node", "tools/stills.mjs", str(spec), str(folder), ",".join(map(str, frames))],
                           cwd=RENDER, check=True, timeout=900)
        for f in frames:
            images = []
            for i, caption in enumerate(("Base", upgrade)):
                image = (Path(tmp) / str(i) / f"f{f:05}.jpg").read_bytes()
                src = base64.b64encode(image).decode("ascii")
                images.append(f'<figure><figcaption>{html.escape(caption)}</figcaption>'
                              f'<img alt="{html.escape(caption)}" src="data:image/jpeg;base64,{src}"></figure>')
            pairs.append(f'<article><h2>Fotograma {f} · {f / props["fps"]:.2f} s</h2>'
                         f'<div>{"".join(images)}</div></article>')
    return """<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Comparación de acabados 3D</title>
<style>body{margin:0 auto;padding:18px;max-width:1020px;background:#11182a;color:#fff;font:16px system-ui}
h1{font-size:clamp(23px,4vw,36px)}p{color:#c1cde3;line-height:1.55}h2{font-size:17px}
article{margin:2em 0;padding-top:.7em;border-top:1px solid #495269}
div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
figure{margin:0}figcaption{font-weight:bold;font-size:14px;color:#c5f78e;margin-bottom:8px}
img{display:block;width:100%;height:auto;border-radius:6px}</style>
<h1>El mismo plano, dos acabados</h1>
<p>Comprueba primero el gesto y el titular. Luego compara la luz, el fondo y el apoyo de los pies.
Las dos columnas usan la misma cámara y el mismo instante del guion.
Estas capturas permiten revisar la imagen. La fluidez se compara en movimiento.</p>""" + "".join(pairs) + "</html>"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("props", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--frames")
    ap.add_argument("--upgrade", choices=[u for u in SPEC["upgrades"] if u != "cam_sfx"], default="clay_depth")
    args = ap.parse_args(argv)
    if args.out.suffix.lower() != ".html" or args.out.resolve() == args.props.resolve():
        ap.error("elige un archivo de salida .html independiente")
    props = json.loads(args.props.read_text(encoding="utf-8"))
    try:
        frames = frames_for(props, args.frames)
    except ValueError as exc:
        ap.error(str(exc))
    report = comparison(props, args.upgrade, frames)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(report, encoding="utf-8")
    print(f"{len(frames)} pares de imágenes en {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
