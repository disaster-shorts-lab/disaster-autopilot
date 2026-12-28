#!/usr/bin/env python3
"""Tomas grabadas de `cutaway/sfx_lib` sacadas de colecciones de DOMINIO PÚBLICO (CC0) (26-12-2026).

    CC0_PD=<copia de github.com/lavenderdotpet/CC0-Public-Domain-Sounds> CC0_ESC=<carpeta audio/ de github.com/karolpiczak/ESC-50> \\
        python3 scripts/dev/build_takes.py [--out carpeta] [--only meow,boing]

De ESC-50 solo se usan los recortes que su LICENSE.txt marca [CC0] uno a uno (la colección entera no es libre). Cada toma se eligió pasando los 2.700
archivos por un reconocedor de sonidos (CED, 527 clases): se queda el trozo que, suelto, más se parece a lo que tiene que ser. Qué era cada uno antes y
qué es ahora: `docs/sonidos.md`. Los nombres de aquí son los que usan `piece_sounds.TAKES`/`BEDS` y `foley`."""
from __future__ import annotations

import argparse
import os
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 48000
ROOT = Path(__file__).resolve().parents[2]
PD, ESC = Path(os.environ.get("CC0_PD", "cc0/pd")), Path(os.environ.get("CC0_ESC", "esc/audio"))
CHM = "Micro Pack - Chairmat/"
BB, BOX, SW, BK, CUT, CAN, MEL, CAT = ("BB_Retail Therapy Sample Pack/", "bb - Toolbox Rummaging (Sept 2021)/", "bb - Slide Whistle (Aug 2021)/", "bb - Books, Paper, Writing (Jan 2021)/",
                                       "Micro Pack - Paper Cutter/", "Micro Pack - Small Can/", "Micro Pack - CaptSubtle - Melon/", "Micro Pack - Cat Meows/")
C100, WM, CR, CR2, WAT, RPG, IMP = "100-CC0-SFX/", "100-CC0-wood-metal-SFX/", "80-CC0-creature-SFX/", "80-CC0-creature-sfx-2/", "40-cc0-water-splash-slime-sfx/", "80-CC0-RPG-SFX/", "kenney_impactsounds/Audio/"
# nombre: [toma, toma…]; toma = [(archivo, desde, hasta, velocidad, empieza en, volumen)…] (varias capas se suman)
S = lambda f, a=0.0, b=99.0, k=1.0, at=0.0, g=1.0: (f, a, b, k, at, g)
TAKES: dict[str, list[list[tuple]]] = {
    # golpes
    "door_knock": [[S("1-103995-A-30.wav", 0.0, 0.36)], [S("5-250026-A-30.wav", 0.37, 0.73)], [S("5-251426-B-30.wav", 0.37, 0.73)], [S("1-81001-A-30.wav", 0.0, 0.35)]],
    "meow": [[S("5-177614-A-5.wav", 0.0, 1.6)], [S("2-110011-A-5.wav", 0.0, 1.39)], [S("5-214759-A-5.wav", 0.0, 0.8)], [S(CAT + "Cat Meows - Food Time 10.wav", 0.0, 1.2)]],
    "boing": [[S(C100 + "spring_07.ogg", 0.0, 0.5)], [S(C100 + "spring_06.ogg", 0.0, 0.75)], [S(C100 + "spring_02.ogg", 0.0, 1.0)]],
    "whistle_down": [[S(SW + "Tone Drop Fast.wav", 0.0, 1.1)], [S(SW + "Tone Drop Fast.wav", 0.0, 1.1, 0.88)]],   # el silbato de émbolo de los dibujos
    "whistle_up": [[S(SW + "Quick Rise 2.wav", 0.0, 0.9)], [S(SW + "Quick Rise.wav", 0.0, 0.9)]],
    "creak": [[S("3-103401-A-33.wav", 1.18, 2.4)], [S("1-51805-G-33.wav", 1.8, 3.0)], [S("3-103401-A-33.wav", 1.18, 2.5, 0.88)]],
    "shards": [[S("2-112213-B-39.wav", 1.0, 2.7)], [S("4-204777-B-39.wav", 0.0, 1.66)], [S("2-173618-A-39.wav", 0.0, 1.8)]],
    "zipper": [[S("Micro Pack - Organic Wooshes/Twirl Smol 3.wav", 0.14, 0.92)], [S("Micro Pack - Organic Wooshes/Twirl Smol 6.wav", 0.55, 1.5)]],
    "tape_pull": [[S(BOX + "Pull Tape 2.wav", 0.0, 1.1, k)] for k in (1.0, 1.07, 0.93)],   # la 1 y la 3 no se reconocían
    "rip": [[S(BK + "Riffle Turn Page 1.wav", 0.48, 1.9)], [S(BK + "Riffle Turn Page 1.wav", 0.48, 1.9, 1.12)]],
    "paper_ball": [[S(BB + "Crumple Thick Plastic 2.wav", 0.0, 0.9)], [S(BOX + "Crinkly Plastic.wav", 0.88, 1.8)]],
    "pen": [[S(BK + "Mech Pencil Writing 1.wav", 0.0, 1.3)], [S(BK + "Mech Pencil Writing 2.wav", 0.0, 1.3)], [S(BK + "Pen Writing 3.wav", 0.0, 1.3)]],
    "ting": [[S(IMP + "impactMetal_light_003.ogg")], [S(IMP + "impactMetal_light_000.ogg")], [S(BB + "Silverware Ting 2.wav", 0.0, 0.5)]],
    "tins": [[S(CAN + "Small Crushed Can - Clatter 3.wav")], [S(CAN + "Small Crushed Can - Clatter 2.wav", 0.0, 1.3)]],
    "nail": [[S("75-cc0-breaking-falling-hit-sfx/bfh1_metal_hit_05.ogg")], [S(C100 + "hit_03.ogg")], [S(C100 + "slam_02.ogg")]],
    "splash": [[S(WAT + "splash_02.ogg")], [S(WAT + "splash_11.ogg")]],
    "clap_one": [[S("2-76408-C-22.wav", 2.89, 3.2)], [S("2-76408-B-22.wav", 1.32, 1.61)], [S("2-76408-B-22.wav", 1.71, 2.02)], [S("2-76408-D-22.wav", 2.59, 2.89)]],
    "punch": [[S(IMP + f"impactPunch_medium_00{n}.ogg")] for n in range(5)],   # golpe en el cuerpo; el sintético era un bombo de batería, 170 veces en 26 minutos
    "punch_big": [[S(IMP + f"impactPunch_heavy_00{n}.ogg")] for n in range(5)],
    "smack": [[S("100-cc0-sfx-2/sfx100v2_misc_30.ogg")], [S("100-cc0-sfx-2/sfx100v2_misc_05.ogg")]],
    "heart": [[S(BB + "Beefy Thud 1.wav")], [S(BB + "Beefy Thud 2.wav")]],
    "shutter": [[S(C100 + "other_02.ogg")], [S("bb - Smol Mechanisms (May 2021)/Spring Loaded Plastic 2.wav")]],
    "coins": [[S(RPG + "item_coins_04.ogg")], [S(RPG + "item_coins_04.ogg", 0, 9, 0.92)]],
    "clink_cup": [[S(BB + "Ceramic Bowl 1.wav", 0.0, 0.8)], [S(BB + "Ceramic Bowl 3.wav", 0.0, 1.25)], [S(BB + "Ceramic Bowl 5.wav", 0.0, 0.9)]],
    "door_big": [[S("kenney_rpgaudio/Audio/doorOpen_2.ogg")], [S("kenney_rpgaudio/Audio/doorClose_3.ogg")]],
    "slide_door": [[S("3-182710-B-35.wav", 0.0, 1.6)], [S("3-182710-B-35.wav", 0.0, 1.5, 1.08)]],
    "bite": [[S(MEL + "Uncomfortable Gooshy Sounds 3.wav", 0.47, 1.0)], [S(MEL + "Unimaginably Uncomfortable Gooshy Sounds 4.wav", 3.46, 4.0)], [S(MEL + "Unimaginably Uncomfortable Gooshy Sounds 1.wav", 0.0, 0.5)], [S("5-204114-A-29.wav", 1.78, 2.3)]],
    "gulp": [[S(WAT + "bubble_01.ogg", 0, 9, 1.0), S(WAT + "bubble_01.ogg", 0, 9, 1.12, 0.21, 0.85), S(WAT + "bubble_01.ogg", 0, 9, 1.25, 0.41, 0.7)], [S(WAT + "loop_bubbles_1.ogg", 0.0, 0.75)]],
    "burp": [[S("4-188191-A-29.wav", 0.25, 1.9)], [S(CR + "burp_02.ogg", 0.0, 9, 0.85)], [S("4-188191-A-29.wav", 0.25, 1.9, 0.88)]],
    "gasp": [[S("3-112557-A-23.wav", 2.52, 3.5)], [S("3-112557-B-23.wav", 0.0, 0.95)], [S("5-234335-A-23.wav", 1.66, 2.6)]],
    "pizz_d3": [[S("bb - Novice Cello (Nov 2021)/D3 - Pluck 1.wav", 0.0, 1.3)], [S("bb - Novice Cello (Nov 2021)/D3 - Pluck 2.wav", 0.01, 1.3)]],
    "pizz_a3": [[S("bb - Novice Cello (Nov 2021)/A3 - Pluck 1.wav", 0.0, 1.3)], [S("bb - Novice Cello (Nov 2021)/A3 - Pluck 2.wav", 0.005, 1.3)]],
    "snort": [[S("4-183882-B-28.wav", 0.0, 2.2)], [S("4-183882-A-28.wav", 0.0, 2.2)]],
    "ring_clock": [[S("1-74517-A-37.wav", 0.0, 2.5)], [S("2-96063-A-37.wav", 0.0, 2.5)]],
    # animales, máquinas y ruidos de la gente que nombra la frase (engine/heard.py)
    "cow": [[S("5-194899-B-3.wav", 0.08, 1.9)], [S("5-194899-C-3.wav", 0.7, 2.5)], [S("4-181955-A-3.wav", 0.0, 1.8)]],
    "pig": [[S("2-158746-C-2.wav", 0.0, 1.3)], [S("5-127990-A-2.wav", 0.0, 1.3)]],
    "sheep": [[S("3-140199-B-8.wav", 0.0, 1.5)], [S("3-140199-C-8.wav", 0.0, 1.5)]],
    "rooster": [[S("1-34119-B-1.wav", 0.0, 2.0)], [S("5-200334-A-1.wav", 0.56, 2.5)]],
    "hen": [[S("3-187549-B-6.wav", 0.0, 1.5)], [S("4-200330-B-6.wav", 0.0, 1.5)]],
    "crow": [[S("5-214869-A-9.wav", 0.0, 1.3)], [S("4-173865-A-9.wav", 0.0, 1.3)]],
    "frog": [[S("5-187201-B-4.wav", 0.0, 1.5)], [S("5-187201-A-4.wav", 0.0, 1.5)]],
    "fly": [[S("1-46938-B-7.wav", 0.0, 1.6)], [S("3-104761-B-7.wav", 0.0, 1.6)]],
    "baby": [[S("2-66637-A-20.wav", 0.0, 2.0)], [S("4-185575-A-20.wav", 0.0, 2.0)]],
    "sneeze": [[S("4-157297-A-21.wav", 3.4, 4.5)], [S("5-221518-A-21.wav", 2.96, 4.36)]],
    "cough": [[S("5-184871-A-24.wav", 0.1, 1.3)], [S("2-87795-A-24.wav", 0.0, 1.2)]],
    "flush": [[S("3-112356-A-18.wav", 0.1, 2.7)], [S("4-141365-A-18.wav", 0.1, 2.7)]],
    "typing": [[S("5-223099-A-32.wav", 0.0, 1.6)], [S("3-154781-A-32.wav", 0.0, 1.6)], [S("4-181708-A-32.wav", 0.0, 1.6)]],
    "train": [[S("3-136451-A-45.wav", 0.0, 2.6)], [S("5-188945-A-45.wav", 0.0, 2.6)]],
    "chainsaw": [[S("4-169127-A-41.wav", 2.6, 4.6)], [S("3-118972-B-41.wav", 0.0, 2.0)]],
    "saw": [[S("3-96606-B-49.wav", 0.0, 1.6)], [S("2-59321-A-49.wav", 0.0, 1.6)]],
    "fireworks": [[S("2-117617-A-48.wav", 0.0, 2.2)], [S("1-160563-B-48.wav", 0.4, 2.6)]],
    "toothbrush": [[S("4-144468-B-27.wav", 0.0, 1.5)], [S("5-218196-A-27.wav", 0.0, 1.5)]],
    "church_bell": [[S("2-56926-A-46.wav", 0.0, 3.0)], [S("5-219044-A-46.wav", 0.0, 3.0)]],
    # lo que dura (bucles)
    "applause": [[S("3-138114-A-22.wav")], [S("5-221567-A-22.wav")], [S("2-25292-A-22.wav")]],
    "snore": [[S("4-183882-B-28.wav")], [S("3-151557-B-28.wav")]],
    "sobs": [[S("3-151081-B-20.wav", 0, 5, 0.7)], [S("3-152007-A-20.wav", 0, 5, 0.68)], [S("4-185575-A-20.wav", 0, 5, 0.72)]],   # llorera de adulto: la de un crío, más grave (la de antes sonaba a risa)
    "rotor": [[S("1-172649-E-40.wav")], [S("2-37806-D-40.wav")]],
    "vacuum": [[S("5-231551-A-36.wav")], [S("2-141682-A-36.wav")]],
    "blaze": [[S("1-17808-B-12.wav")], [S("3-145774-A-12.wav")]],
    "hose": [[S(WAT + "loop_water_03.ogg")]],
    "drag": [[S(BB + "Metal Lid 4.wav", 0, 9, 0.75), S(BB + "Plastic Clatter 4.wav", 0, 9, 0.55, 0.0, 0.6)]],
    "paper_loop": [[S(CUT + "Paper Scraps.wav")]],
    "lid": [[S("75-cc0-breaking-falling-hit-sfx/bfh1_metal_falling_01.ogg")], [S("75-cc0-breaking-falling-hit-sfx/bfh1_metal_falling_01.ogg", 0, 9, 0.9)]],   # la tapa del cubo, que cae y bota
    "sizzle": [[S("4-164661-A-12.wav")]],
    "pills": [[S("bb - Pill Bottles (Jun 2021)/Prescription - Roll 1.wav")], [S("bb - Pill Bottles (Jun 2021)/Prescription - Roll 2.wav")]],
    "bubbles": [[S(WAT + "loop_bubbles_1.ogg")], [S(WAT + "loop_bubbles_02.ogg")]],
    # ruedas y motores de lo que se empuja o se conduce (foley.WHEELS)
    "roll_cart": [[S(CHM + "Chair Roll 1.wav", 0.35, 2.25), S(BB + "Coat Hangers.wav", 0.6, 2.5, 1.0, 0.0, 0.85)], [S(CHM + "Chair Roll 1.wav", 0.35, 2.25, 0.93), S(BB + "Coat Hangers.wav", 0.0, 2.04, 1.0, 0.0, 0.85)]],   # ruedas de silla y perchas de alambre: la cesta
    "roll_hard": [[S(CHM + "Chair Roll 2.wav", 0.3, 1.75)], [S(CHM + "Chair Roll 3.wav", 1.0, 2.05)]],
    "mower": [[S("4-186962-A-44.wav", 0, 4.2, 1.4), S("3-118972-A-41.wav", 0, 1.86, 0.62)]],
    "engine_car": [[S("4-186962-A-44.wav", 0.2, 3.2)]],
    "engine_boat": [[S("4-157611-B-41.wav", 0.0, 2.6, 0.8)]],
}


# Dichos por la voz local (Kokoro, Apache-2.0; pesos y código libres): nombre: [(voz, fonemas, prisa, tono al empezar, tono al acabar, dura como mucho)…]
# El hipo del borracho (28-12-2026): la síntesis no la reconocía nadie y el trozo de tos sonaba a tos; un «hic!» que sube de tono y se corta, a ciegas, «a cartoon hiccup sound».
VOICED: dict[str, list[tuple]] = {"hic": [("am_santa", "hˈɪk!", 1.0, 1.05, 1.6, 0.24), ("am_santa", "hˈɪk!", 1.2, 1.0, 1.55, 0.24), ("am_santa", "hˈɪk!", 1.0, 1.16, 1.72, 0.22)]}


def voiced(who: str, ph: str, speed: float, a: float, b: float, most: float) -> np.ndarray:
    import sys
    sys.path.insert(0, str(ROOT))
    from kokoro_onnx import Kokoro
    from video_engine import voice
    x, sr = Kokoro(*map(str, voice._kokoro_files())).create(ph, voice=who, speed=speed, lang="en-us", is_phonemes=True); x = np.asarray(x, float)
    m = int(0.004 * sr); e = np.convolve(np.abs(x), np.ones(m) / m, "same"); on = np.where(e > 0.06 * e.max())[0]; x = x[max(0, on[0] - m): on[-1] + m]; n = len(x); pos = [0.0]
    while pos[-1] < n - 2:
        pos.append(pos[-1] + (a + (b - a) * pos[-1] / n) * sr / SR)   # se lee cada vez más deprisa: el tono sube
    y = np.interp(np.array(pos[:-1]), np.arange(n), x)[: int(most * SR)]; f, g = int(0.006 * SR), int(0.002 * SR); y[-f:] *= np.linspace(1, 0, f); y[:g] *= np.linspace(0, 1, g)
    return 0.9 * y / np.abs(y).max()


def load(name: str) -> np.ndarray:
    p = ESC / name if name[0].isdigit() and name[1] == "-" else PD / name
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def highpass(x: np.ndarray, hz: float = 45.0) -> np.ndarray:
    n = len(x); f = np.fft.rfftfreq(n, 1 / SR); return np.fft.irfft(np.fft.rfft(x) * np.clip((f - hz * 0.6) / (hz * 0.8), 0, 1), n)


def layer(f, a, b, k, at, g) -> tuple[int, np.ndarray]:
    x = load(f)[int(a * SR): int(b * SR)]; n = int(len(x) / k); x = np.interp(np.arange(n) * k, np.arange(len(x)), x); return int(at * SR), g * x / max(1e-9, float(np.abs(x).max()))


def make(layers) -> np.ndarray:
    L = [layer(*q) for q in layers]; x = np.zeros(max(i + len(y) for i, y in L))
    for i, y in L:
        x[i:i + len(y)] += y
    x = highpass(x); i, j = int(0.003 * SR), min(len(x) // 3, int(0.05 * SR)); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j)
    return 0.9 * x / max(1e-9, float(np.abs(x).max()))


def write(x: np.ndarray, dest: Path) -> None:
    with tempfile.TemporaryDirectory() as d:
        w = Path(d) / "x.wav"
        with wave.open(str(w), "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(w), "-c:a", "libvorbis", "-q:a", "7", str(dest)], check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(ROOT / "cutaway" / "sfx_lib")); ap.add_argument("--only"); a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for name, takes in TAKES.items():
        if a.only and name not in a.only.split(","):
            continue
        for old in out.glob(f"{name}_[0-9][0-9].*"):
            old.unlink()
        for i, layers in enumerate(takes, 1):
            write(make(layers), out / f"{name}_{i:02d}.ogg")
        print(name, len(takes), flush=True)
    for name, takes in VOICED.items():
        if a.only and name not in a.only.split(","):
            continue
        for old in out.glob(f"{name}_[0-9][0-9].*"):
            old.unlink()
        for i, q in enumerate(takes, 1):
            write(voiced(*q), out / f"{name}_{i:02d}.ogg")
        print(name, len(takes), flush=True)
