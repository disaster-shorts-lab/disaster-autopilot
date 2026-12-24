"""OÍDO DEL MOTOR (25-12-2026): Claude monta los sonidos sin poder oírlos, así que los escucha Gemini (plan gratuito) y dice qué ha oído.

    python -m cutaway.engine.oido --bank [--only crash,burp]     # los sonidos sueltos de piece_sounds, a ciegas y con su nombre
    python -m cutaway.engine.oido --episode episodes/<id>.json   # la pista de efectos de un episodio, sin voz ni música
    python -m cutaway.engine.oido --file final.mp4               # la mezcla final

A ciegas = se le mandan numerados y sin decirle qué son: si no reconoce una casa cayéndose, el público tampoco."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

from . import piece_sounds as P
from . import sfx as S

WHAT = {   # lo que tiene que oírse (en inglés, para comparar con lo que contesta)
    "clink": "small metal screw or glass clink", "clatter": "pile of metal parts clattering", "hammer": "hammer hitting a nail", "creak": "wood or hinge creaking", "thud": "heavy thud",
    "collapse": "wooden house collapsing", "quake": "huge deep impact", "glass": "glass breaking", "crash": "a TV or appliance smashing on the floor", "wood_crash": "wooden furniture crashing",
    "car_crash": "car crash", "pop": "cartoon pop", "clunk": "heavy metal plug or switch clunk", "lid": "metal trash can lid", "clang": "jail cell door clang", "slam": "door slam",
    "strike": "striking a match", "flame": "burst of flame", "rip": "ripping wrapping paper", "tape": "duct tape being pulled off a roll", "crumple": "crumpling paper", "zipper": "zipper",
    "burp": "big cartoon burp", "tv_on": "old TV switching on", "tv_off": "old TV switching off", "power_down": "power going out, winding down", "power_up": "power coming back up", "zap": "electric zap",
    "ding": "small bell ding", "shop_bell": "shop door bell", "beep2": "two electronic beeps", "wrong": "wrong answer buzzer", "cash": "cash register", "horn": "car horn", "speaker": "drive-thru intercom crackle",
    "slide_open": "window sliding open", "shutter": "camera shutters", "bells": "wedding bells", "fall_whistle": "cartoon falling whistle", "flop": "fish flopping", "salt": "salt shaker shake", "bark": "dog bark",
    "boing": "cartoon spring boing", "gasp": "crowd gasp", "sparkle": "magic sparkle", "splash": "water splash", "whoosh": "whoosh", "gavel": "judge gavel knock", "jingle": "TV news jingle", "feedback": "microphone feedback squeal",
    "stretch": "rubber stretching", "rattle": "door rattling", "scrape": "heavy object scraping along the ground", "diesel": "bulldozer engine", "rotor": "helicopter", "fire": "fire burning", "sizzle": "sizzling pan",
    "slurp": "slurping through a straw", "water": "water hose", "birds": "birds chirping", "waves": "ocean waves", "belt": "conveyor belt", "jet": "jet engine", "alarm": "alarm", "static": "TV static", "vacuum": "vacuum cleaner",
    "purr": "cat purring", "siren": "siren", "paper": "paper crackling", "printer": "office printer", "gulls": "seagulls", "club_bass": "club music bass through a wall", "crickets": "crickets at night", "tick": "clock ticking",
    "snore": "snoring", "cheer": "crowd cheering", "crowd_laugh": "crowd laughing", "screams": "crowd screaming", "sobs": "people sobbing"}


def mp3(x: np.ndarray) -> bytes:
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "x.wav"; m = Path(d) / "x.mp3"; ch = 1 if x.ndim == 1 else x.shape[1]
        with wave.open(str(w), "wb") as f:
            f.setnchannels(ch); f.setsampwidth(2); f.setframerate(S.SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(w), "-b:a", "128k", str(m)], check=True); return m.read_bytes()


def reel(names: list[str]) -> tuple[np.ndarray, list[tuple[int, str, float, float]]]:
    """Los sonidos en fila, uno cada pocos segundos, y la lista [(número, nombre, desde, hasta)]."""
    out, marks, t = [], [], 0.0
    for i, n in enumerate(names, 1):
        x = P.LOOP[n](8300 + i, 2.0) if n in P.LOOP else P.HIT[n](8300 + i); x = 0.6 * x / max(1e-9, float(np.max(np.abs(x)))); pad = np.zeros(int(S.SR * 1.2))
        marks.append((i, n, round(t, 1), round(t + len(x) / S.SR, 1))); out += [x, pad]; t += (len(x) + len(pad)) / S.SR
    return np.concatenate(out), marks


def _json(txt: str):
    m = re.search(r"\[.*\]", txt, re.S)
    return json.loads(m.group(0)) if m else []


def bank(names: list[str], ask=None, size: int = 10) -> list[dict]:
    from .free_ai import preguntar
    ask = ask or (lambda q, a: preguntar(q, audios=[a], solo=["gemini"])[0]); rows = []
    for i in range(0, len(names), size):
        part = names[i:i + size]; x, marks = reel(part); audio = mp3(x); where = "\n".join(f"#{n}: {a:.1f}s-{b:.1f}s" for n, _, a, b in marks)
        blind = {int(r["n"]): r for r in _json(ask("You will hear a reel of short cartoon sound effects separated by silence. Their positions:\n" + where + "\nFor EACH number say honestly what a viewer would think it is, "
                 "without guessing kindly. Answer ONLY a JSON array: [{\"n\": 1, \"hears\": \"max 10 words\"}]", audio))}
        named = {int(r["n"]): r for r in _json(ask("Same reel of cartoon sound effects. Positions and what each one is SUPPOSED to be:\n" + "\n".join(f"#{n}: {a:.1f}s-{b:.1f}s = {WHAT.get(k, k)}" for n, k, a, b in marks)
                 + "\nYou are a strict sound designer of a funny animated series. For EACH number: score 1-10 how convincing and pleasant it is under a narrator's voice (10 = broadcast quality, 5 = clearly synthetic but readable, "
                 "3 = wrong or annoying) and, in max 14 words, what to fix. Answer ONLY a JSON array: [{\"n\": 1, \"score\": 7, \"fix\": \"...\"}]", audio))}
        for n, k, _, _ in marks:
            rows.append({"sound": k, "should": WHAT.get(k, k), "hears": (blind.get(n) or {}).get("hears"), "score": (named.get(n) or {}).get("score"), "fix": (named.get(n) or {}).get("fix")})
    return rows


def episode(path: str, ask=None) -> str:
    from . import timeline as T
    from .free_ai import preguntar
    ep = json.loads(Path(path).read_text(encoding="utf-8")); ws = [w for s in ep["scenes"] for w in T.words(s["narration"])]; tl = T.build(ep, T.proportional(ws, len(ws) / 3.0), 30)
    ups = ep.get("upgrades") or []; x = S.build(tl["scenes"], 30, tl["duration_s"] + 0.5, cam_sfx="cam_sfx" in ups, punch="punch_sfx" in ups, loop=bool(ep.get("loop")))
    lines = "\n".join(f"{s['start'] / 30:.1f}s: {q['narration']}" for s, q in zip(tl["scenes"], ep["scenes"]))
    return (ask or (lambda q, a: preguntar(q, audios=[a], solo=["gemini"])[0]))("This is ONLY the sound-effects track (no voice, no music) of a funny animated short. The narration that goes on top, with its times:\n" + lines
        + "\nAs a strict sound designer, list the moments (time in seconds) where an effect is annoying, much louder than the rest, unrecognizable or does not match what is being told, worst first, max 12 lines. Then one line with the overall score 1-10.",
        mp3(x * (0.8 / max(0.8, float(np.max(np.abs(x)))))))


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--bank", action="store_true"); ap.add_argument("--only", default=""); ap.add_argument("--episode", nargs="*", default=[]); ap.add_argument("--file"); a = ap.parse_args()
    if a.bank or a.only:
        rows = bank([n for n in a.only.split(",") if n] or [*P.HIT, *P.LOOP])
        for r in sorted(rows, key=lambda r: r["score"] or 0):
            print(f"{r['score']!s:>4}  {r['sound']:12s} debe: {r['should']:42s} oye: {r['hears']}  → {r['fix']}")
    for e in a.episode:
        print("==", e); print(episode(e))
    if a.file:
        from .free_ai import preguntar
        with tempfile.TemporaryDirectory() as d:
            m = Path(d) / "x.mp3"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.file, "-vn", "-b:a", "128k", str(m)], check=True)
            print(preguntar("Final mix of a funny animated short. As a strict sound designer: is every word of the voice clear? Which effects or music moments cover it, are annoying or too loud (time in seconds)? Max 10 lines, worst first. "
                            "Then the overall score 1-10.", audios=[m.read_bytes()], solo=["gemini"])[0])


if __name__ == "__main__":
    main()
