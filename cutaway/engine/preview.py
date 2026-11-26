"""Vista previa barata de un episodio, sin voz ni render completo: 2 fotogramas por escena en una hoja de contacto.

Uso: python -m cutaway.engine.preview episodes/<id>.json [--out out/preview/<id>]
Sirve para revisar composición (personajes en el suelo, cámara, rótulos) antes de gastar minutos de Actions.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from . import timeline
from .run import RENDER, ROOT, narration_text
from .validate import load_and_validate, words


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--out", default=None)
    ap.add_argument("--motion", action="store_true", help="además, render de baja resolución y control de movimiento")
    a = ap.parse_args(argv)
    ep = load_and_validate(Path(a.episode))
    out = (Path(a.out) if a.out else ROOT / "out" / "preview" / Path(a.episode).stem).resolve()
    out.mkdir(parents=True, exist_ok=True)
    ws = words(narration_text(ep))
    tl = timeline.build(ep, timeline.proportional(ws, len(ws) / 3.0), 30)
    props = {"fps": 30, "width": 1080, "height": 1920, "total_frames": tl["total_frames"], "captions": ep.get("captions", True), "captionsStyle": ep.get("captions_style", "chunk"), "captionsPosition": ep.get("captions_position", "bottom"), "loop": bool(ep.get("loop")),
             "title": {"text": ep["title"], "part": ep.get("part") if (ep.get("parts") or 1) > 1 else None} if ep.get("title_card", ep.get("style") != "infographic") else None, "characters": {c["id"]: c for c in ep["characters"]}, "motionBlur": ep.get("motion_blur", True), "scenes": tl["scenes"], "header": ep.get("header")}
    (out / "props.json").write_text(json.dumps(props), encoding="utf-8")
    frames = []
    for s in tl["scenes"]:
        frames += [s["start"] + int(s["frames"] * 0.3), s["start"] + int(s["frames"] * 0.85)]
    for f in out.glob("f*.jpg"):
        f.unlink()
    subprocess.run(["node", "tools/stills.mjs", str(out / "props.json"), str(out), ",".join(map(str, frames))], cwd=RENDER, check=True, timeout=1800)
    cols = 6
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "1", "-pattern_type", "glob", "-i", str(out / "f*.jpg"),
                    "-vf", f"scale=270:-1,tile={cols}x{(len(frames) + cols - 1) // cols}", "-frames:v", "1", str(out / "sheet.jpg")], check=True)
    print(out / "sheet.jpg")
    if a.motion:   # vídeo de 270x480 (rápido) y control de movimiento con los umbrales de los Shorts virales
        cmd = ["npx", "remotion", "render", "src/index.ts", "Episode", str(out / "proxy.mp4"), f"--props={out / 'props.json'}", "--scale=0.25", "--log=error"]
        import os
        if os.environ.get("REMOTION_BROWSER_EXECUTABLE"):
            cmd.append(f"--browser-executable={os.environ['REMOTION_BROWSER_EXECUTABLE']}")
        subprocess.run(cmd, cwd=RENDER, check=True, timeout=3600)
        from . import motion_qa
        return motion_qa.main([str(out / "proxy.mp4"), ep.get("style", "cutaway")])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
