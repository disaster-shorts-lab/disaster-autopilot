"""MÚSICA DE DIBUJOS (25-12-2026): ocho piezas originales para los vídeos de humor, escritas nota a nota aquí y tocadas con instrumentos muestreados
(FluidSynth + FluidR3_GM, licencia MIT). Hasta hoy el humor llevaba las músicas de suspense de los crímenes reales («mystery», «pursuit»).

Cada pieza crece como los guiones: empieza con bajo y chasquidos y va sumando instrumentos hasta el final. Uso:
    python3 compose.py <carpeta de salida> [nombre ...]      # necesita fluidsynth, fluid-soundfont-gm, ffmpeg y mido
"""
import json, random, re, subprocess, sys
from pathlib import Path
import mido

SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
N = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
P = dict(pizz=45, bass=32, bassoon=70, clar=71, marimba=12, xylo=13, glock=9, nylon=24, tuba=58, mute=59, trumpet=56, bone=57, picc=72, flute=73, whistle=78, accord=21, banjo=105, fiddle=110, vibes=11, strings=48, oboe=68, celesta=8, sax=66, harp=46, trem=44, steel=25, melod=22, organ=16, clavi=7)
D = dict(kick=36, snare=38, stick=37, clap=39, hat=42, ohat=46, ride=51, crash=49, tamb=54, cow=56, bongoH=60, bongoL=61, cabasa=69, marac=70, claves=75, wbH=76, wbL=77, tri=81, triM=80, cast=85, brush=40, tom=45)


def midi(n):
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", n); return 12 * (int(m[3]) + 1) + N[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]]


class Song:
    def __init__(s, bpm, swing=0.5, seed=1, beats=4):
        s.bpm, s.swing, s.ev, s.r, s.beats = bpm, swing, [], random.Random(seed), beats; s.ch = {}; s.tr = 0

    def at(s, bar, step, per=2):   # posición en negras; `per` pasos por negra (2 = corcheas con swing)
        b, k = divmod(step, per); off = k / per
        if per == 2 and k == 1:
            off = s.swing
        if per == 4:
            off = {0: 0, 1: s.swing / 2, 2: s.swing, 3: s.swing + (1 - s.swing) / 2}[k]
        return bar * s.beats + b + off

    def note(s, inst, n, t, d, v=88, pan=None):
        v = max(1, min(127, int(v + s.r.uniform(-6, 6)))); j = s.r.uniform(-0.008, 0.012)
        s.ev.append((inst, (n if isinstance(n, int) else midi(n)) + (s.tr if inst != "drum" else 0), max(0, t + j), d, v))

    def line(s, inst, bar, txt, v=88, oct=0, gate=0.85, per=2, accent=8):
        """Melodía por pasos: nota, «.» silencio, «-» alarga la anterior."""
        toks = txt.replace("|", " ").split(); i = 0
        while i < len(toks):
            if toks[i] in ".-":
                i += 1; continue
            k = i + 1
            while k < len(toks) and toks[k] == "-":
                k += 1
            t0, t1 = s.at(bar, i, per), s.at(bar, k, per)
            for q in toks[i].split("+"):
                s.note(inst, midi(q) + 12 * oct, t0, (t1 - t0) * gate, v + (accent if i % (per * 2) == 0 else 0))
            i = k

    def drums(s, bar, bars=1, **pat):
        """Batería por semicorcheas: x fuerte, o normal, · flojo."""
        for b in range(bars):
            for name, p in pat.items():
                per = len(p) // s.beats
                for i, c in enumerate(p):
                    if c in "xo-":
                        s.note("drum", D[name], s.at(bar + b, i, per) if per in (2, 4) else (bar + b) * s.beats + i / per, 0.1, {"x": 104, "o": 78, "-": 46}[c])

    def comp(s, inst, bar, chord, steps, v=66, d=0.3, per=2):
        half = [c.split() for c in chord.split("/")]   # «X / Y»: un acorde por medio compás
        for st in steps:
            for q in half[-1 if st >= s.beats * per / 2 else 0]:
                s.note(inst, q, s.at(bar, st, per), d, v)

    def save(s, path, vols, pans=None, end=None):
        mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(s.bpm)))
        insts = sorted({e[0] for e in s.ev if e[0] != "drum"}); chan = {n: (i if i < 9 else i + 1) for i, n in enumerate(insts)}; chan["drum"] = 9; msgs = []
        for n in insts:
            base = n.split("_")[0]; tr.append(mido.Message("program_change", channel=chan[n], program=P[base])); tr.append(mido.Message("control_change", channel=chan[n], control=7, value=vols.get(n, 90)))
            tr.append(mido.Message("control_change", channel=chan[n], control=10, value=(pans or {}).get(n, 64)))
        tr.append(mido.Message("control_change", channel=9, control=7, value=vols.get("drum", 80)))
        for inst, n, t, d, v in s.ev:
            msgs += [(t, 1, mido.Message("note_on", channel=chan[inst], note=n, velocity=v)), (t + max(0.04, d), 0, mido.Message("note_off", channel=chan[inst], note=n))]
        msgs.sort(key=lambda q: (q[0], q[1])); last = 0
        for t, _, m in msgs:
            k = round(t * 480); m.time = k - last; last = k; tr.append(m)
        mf.save(path)


def walk(s, inst, bar, roots, v=84, gate=0.55):
    """Bajo en negras: lista de 4 notas por compás."""
    for i, r in enumerate(roots.split()):
        if r != ".":
            s.note(inst, r, bar * s.beats + i, gate, v + (8 if i == 0 else 0))


# ---------------------------------------------------------------------------------------------------------------- 1. de puntillas (do menor)
def puntillas():
    s = Song(114, 0.6, 1); B = ["C3 . G2 .", "C3 . G2 B2", "F2 . Ab2 .", "G2 . B2 D3", "C3 . G2 .", "Eb3 . Bb2 .", "Ab2 . G2 .", "C3 G2 C3 ."]
    M = ["C5 . Eb5 . F#5 G5 . .", "Eb5 . C5 . . . . .", "F5 . Ab5 . B4 . D5 .", "G5 F#5 F5 . Eb5 D5 . .", "C5 . Eb5 . F#5 G5 . .", "Bb5 . G5 . . Eb5 . .", "Ab5 G5 . F5 . Eb5 D5 .", "C5 . G4 . C5 . . ."]
    BB = ["F2 . C3 .", "Bb2 . F2 .", "Eb3 . Bb2 .", "Ab2 . Eb2 .", "D3 . Ab2 .", "G2 . D3 .", "C3 . G2 .", "C3 B2 Bb2 A2"]
    MB = ["Ab4 - - G4 F4 . C5 .", "D5 - - C5 Bb4 . F4 .", "G4 - - F4 Eb4 . Bb4 .", "C5 - - Bb4 Ab4 . Eb4 .", "F4 . Ab4 . C5 . F5 .", "B4 . D5 . F5 . Ab5 .", "G5 . F#5 G5 . Eb5 . C5", ". . G4 . C5 . . ."]
    CH = ["C4 Eb4 G4", "C4 Eb4 G4", "C4 F4 Ab4 / D4 F4 Ab4", "B3 D4 F4", "C4 Eb4 G4", "Bb3 Eb4 G4", "C4 Eb4 Ab4 / B3 D4 F4", "C4 Eb4 G4"]; CB = ["C4 F4 Ab4", "D4 F4 Bb4", "Bb3 Eb4 G4", "C4 Eb4 Ab4", "C4 D4 F4", "B3 D4 F4", "C4 Eb4 G4", "C4 Eb4 G4"]
    for sec, (kind, tr) in enumerate([("A", 0), ("B", 0), ("A", 0), ("A", 2)]):
        b0 = sec * 8; s.tr = tr
        for i in range(8):
            b = b0 + i; walk(s, "bass", b, (B if kind == "A" else BB)[i], 92); walk(s, "pizz_low", b, (B if kind == "A" else BB)[i], 66)
            m = (M if kind == "A" else MB)[i]
            if kind == "A":
                s.line("pizz", b, m, 96, gate=0.5)
                if sec >= 1 or i >= 4:
                    s.line("bassoon", b, m, 74, -2, 0.55)
                if sec >= 2:
                    s.line("xylo", b, m, 62, 0, 0.4); s.comp("marimba", b, CH[i], [1, 3, 5, 7], 56, 0.2)
                if sec == 3:
                    s.line("glock", b, m, 50, 1, 0.5); s.line("clar", b, m, 60, 0, 0.6)
            else:
                s.line("clar", b, m, 88, gate=0.92); s.comp("pizz", b, CB[i], [1, 3, 5, 7], 58, 0.2)
            s.drums(b, stick="........" + "........", triM="....o.......o...") if sec == 0 and i < 2 else s.drums(b, wbH="....o.......o...", triM="o.......o.......", **({"hat": "..-...-...-...-."} if sec >= 1 else {}), **({"kick": "o.......o.......", "brush": "....o.......o..-"} if sec >= 2 else {}), **({"tamb": "..o...o...o...o."} if sec == 3 else {}))
        if sec == 1:
            s.line("harp", b0 + 7, "C4 Eb4 G4 C5 Eb5 G5 C6 G6", 66, per=2, gate=1.4)
    s.save_args = dict(vols=dict(bass=104, pizz=108, pizz_low=70, bassoon=84, xylo=70, marimba=78, glock=60, clar=88, harp=74, drum=84), pans=dict(pizz=50, bassoon=80, xylo=84, marimba=40, clar=58, glock=90, harp=36)); return s


# ---------------------------------------------------------------------------------------------------------------- 2. patitas (fa mayor, saltarina)
def patitas():
    s = Song(122, 0.54, 2); B = ["F2 . C3 .", "D3 . A2 .", "Bb2 . F2 .", "C3 . G2 E2", "F2 . C3 .", "D3 . F#2 .", "G2 . C3 .", "F2 C3 F2 ."]
    CH = ["A3 C4 F4", "A3 D4 F4", "Bb3 D4 F4", "Bb3 C4 E4", "A3 C4 F4", "A3 C4 F#4", "Bb3 D4 E4", "A3 C4 F4"]
    M = ["C5 . A4 C5 . D5 C5 .", "A4 . F4 . A4 . . .", "D5 . Bb4 D5 . F5 D5 .", "C5 . . E5 D5 C5 Bb4 .", "C5 . A4 C5 . D5 F5 .", "F#5 . E5 . D5 . . .", "Bb4 D5 G5 . F5 E5 . D5", "F5 . C5 . F5 . . ."]
    BB = ["Bb2 . F2 .", "B2 . F2 .", "C3 . F2 .", "D3 . A2 .", "G2 . D3 .", "C3 . G2 .", "A2 . D3 .", "G2 . C3 C2"]; CB = ["Bb3 D4 F4", "B3 D4 Ab4", "A3 C4 F4", "A3 C4 F#4", "Bb3 D4 G4", "Bb3 C4 E4", "C4 E4 G4 / C4 D4 F#4", "Bb3 C4 E4"]
    MB = ["F5 - - D5 Bb4 . D5 .", "F5 - - D5 B4 . D5 .", "C5 . F5 . A5 . F5 .", "F#5 - - . D5 . A4 .", "Bb4 . D5 . G5 . Bb5 .", "A5 G5 . E5 . C5 . .", "E5 . G5 . F#5 . A5 .", "G5 . E5 . C5 D5 E5 G5"]
    for sec, (k, tr) in enumerate([("A", 0), ("A", 0), ("B", 0), ("A", 2)]):
        s.tr = tr
        for i in range(8):
            b = sec * 8 + i; A = k == "A"; walk(s, "bass", b, (B if A else BB)[i], 90); s.comp("nylon", b, (CH if A else CB)[i], [1, 3, 5, 7] if A else [1, 2, 5, 6], 74, 0.18); m = (M if A else MB)[i]
            if sec == 0 and i < 4:
                s.line("marimba", b, m, 94, gate=0.6)
            else:
                s.line("marimba", b, m, 88, gate=0.6); s.line("whistle" if k == "A" else "flute", b, m, 58 if A else 74, 0, 0.8)
            if sec >= 1:
                s.line("pizz", b, ". " + " . ".join([(CH if A else CB)[i].split("/")[0].split()[-1]] * 3) + " . .", 52, 1, 0.4)
            if sec == 3:
                s.line("glock", b, m, 54, 1, 0.6); s.line("picc", b, m, 46, 0, 0.6)
            s.drums(b, clap="....x.......x...", cabasa="o.-.o.-.o.-.o.-.", **({"kick": "o.....o.o......."} if sec >= 1 or i >= 4 else {}), **({"tamb": "..o...o...o...o."} if sec >= 2 else {}), **({"wbH": "x..x..x...x.x..."} if sec == 3 else {}))
    s.save_args = dict(vols=dict(bass=106, nylon=86, marimba=108, whistle=62, flute=78, pizz=74, glock=62, picc=56, drum=82), pans=dict(nylon=44, marimba=70, whistle=58, flute=54, pizz=90, glock=88)); return s


# ---------------------------------------------------------------------------------------------------------------- 3. golpe maestro (re menor, swing)
def golpe():
    s = Song(134, 0.64, 3); B = ["D3 F3 A3 F3", "D3 C3 B2 A2", "G2 Bb2 D3 F3", "A2 C#3 E3 G3", "D3 E3 F3 A3", "Bb2 D3 F3 Ab3", "A2 G2 E2 A2", "D3 A2 D2 ."]
    CH = ["F4 A4 B4", "F4 A4 B4", "F4 Bb4 D5", "G4 C#5 E5", "F4 A4 C5", "Ab4 D5 F5", "G4 Bb4 C#5", "F4 A4 B4"]
    M = [". . D5 F5 A5 . G#5 A5", ". . F5 . D5 . . .", ". . G5 Bb5 D6 . C#6 D6", "Bb5 A5 . G5 . E5 C#5 .", "D5 . F5 . A5 . . G#5", "Ab5 . F5 . D5 . Bb4 .", "A4 C#5 E5 G5 . F5 E5 .", "D5 . . . . . . ."]
    BB = ["G2 Bb2 D3 G3", "C3 E3 G3 Bb3", "F2 A2 C3 F3", "Bb2 D3 F3 Bb3", "E3 D3 Bb2 G2", "A2 C#3 E3 G3", "D3 C3 Bb2 A2", "G2 F2 E2 A2"]; CB = ["F4 Bb4 D5", "E4 Bb4 D5", "E4 A4 C5", "F4 A4 D5", "G4 Bb4 D5", "G4 C#5 E5", "F4 A4 C5", "G4 C#5 E5"]
    MB = ["D5 - . Bb4 . G4 Bb4 D5", "E5 - . C5 . Bb4 G4 .", "C5 - . A4 . F4 A4 C5", "D5 - . Bb4 . A4 F4 .", "G4 . Bb4 . D5 . E5 F5", "E5 . . C#5 . . A4 .", "F5 E5 D5 . C5 . A4 .", "Bb4 . G4 . C#5 E5 G5 ."]
    for sec, k in enumerate(["I", "A", "B", "A", "A"]):
        s.tr = 1 if sec == 4 else 0; n = 4 if sec == 0 else 8; b0 = 0 if sec == 0 else 4 + (sec - 1) * 8
        for i in range(n):
            b = b0 + i; A = k != "B"; walk(s, "bass", b, (B if A else BB)[i], 98, 0.8); s.comp("vibes", b, (CH if A else CB)[i], [3, 6] if i % 2 else [1, 5], 60, 0.35)
            if k == "A":
                s.line("mute", b, M[i], 90, 0, 0.7)
                if sec >= 3:
                    s.line("sax", b, M[i], 62, -1, 0.7); s.comp("bone", b, " ".join(CH[i].split()[:2]), [3], 60, 0.25)
            elif k == "B":
                s.line("clar", b, MB[i], 84, 0, 0.85)
            else:
                s.line("pizz", b, [". . . . . . A4 G#4", "A4 . . . . . . .", ". . . . . . D5 C#5", "D5 . . . . C#5 . ."][i], 84, 0, 0.5)
            s.drums(b, ride="o..-o.-.o..-o.-." if sec else "................", hat="....o.......o...", stick="....x.......x..." if sec < 2 else "................", **({"brush": "....o..-....o.--"} if sec >= 2 else {}), **({"kick": "o.......o......."} if sec >= 1 else {}))
        if sec in (1, 3):
            s.drums(b0 + 7, snare="........o.o.oxxx")
    s.save_args = dict(vols=dict(bass=112, vibes=76, mute=92, clar=88, sax=70, bone=66, pizz=92, drum=78), pans=dict(vibes=40, mute=74, sax=84, bone=48, clar=56)); return s


# ---------------------------------------------------------------------------------------------------------------- 4. desfile de uno (si bemol, marcha tonta)
def desfile():
    s = Song(118, 0.55, 4); B = ["Bb1 . F2 .", "Bb1 . F2 .", "F2 . C2 .", "F2 . A1 .", "Bb1 . D2 .", "G2 . B1 .", "C2 . F2 .", "Bb1 F2 Bb1 ."]
    CH = ["D4 F4 Bb4", "D4 F4 Bb4", "C4 Eb4 A4", "C4 Eb4 A4", "D4 F4 Bb4", "D4 F4 B4", "C4 Eb4 A4", "D4 F4 Bb4"]
    M = ["F5 F5 . D5 F5 . Bb5 .", "A5 G5 F5 . D5 . . .", "Eb5 Eb5 . C5 Eb5 . A5 .", "G5 F5 Eb5 . C5 . . .", "D5 . F5 . Bb5 . D6 .", "B5 . . A5 G5 . F5 .", "Eb5 G5 F5 Eb5 D5 C5 A4 C5", "Bb4 . F4 . Bb4 . . ."]
    BB = ["Eb2 . Bb1 .", "E2 . Bb1 .", "F2 . Bb1 .", "G2 . D2 .", "C2 . G2 .", "F2 . C2 .", "Bb1 . Ab1 .", "G1 . F1 ."]; CB = ["Bb3 Eb4 G4", "Bb3 Db4 G4", "Bb3 D4 F4", "B3 D4 F4", "C4 Eb4 G4", "C4 Eb4 A4", "Bb3 D4 F4", "A3 C4 Eb4"]
    MB = ["G4 - - Bb4 Eb5 - - .", "E5 - - Db5 Bb4 - - .", "D5 - - Bb4 F4 - - .", "B4 - - G4 D5 - - .", "Eb5 . D5 . C5 . G4 .", "A4 . C5 . Eb5 . G5 .", "F5 . D5 . Bb4 . Ab4 .", "G4 A4 B4 C5 . A4 . ."]
    for sec, (k, tr) in enumerate([("A", 0), ("B", 0), ("A", 0), ("A", 1)]):
        s.tr = tr
        for i in range(8):
            b = sec * 8 + i; A = k == "A"; walk(s, "tuba", b, (B if A else BB)[i], 96, 0.5); s.comp("accord" if sec < 2 else "bone", b, (CH if A else CB)[i], [2, 6], 62, 0.22); m = (M if A else MB)[i]
            if A:
                s.line("clar", b, m, 84, 0, 0.6)
                if sec >= 2 or i >= 4:
                    s.line("picc", b, m, 62, 0, 0.55)
                if sec >= 2:
                    s.line("xylo", b, m, 58, 0, 0.4); s.line("bassoon", b, m, 62, -2, 0.55)
                if sec == 3:
                    s.line("trumpet", b, m, 66, 0, 0.55)
            else:
                s.line("bone_lead", b, m, 82, -1, 0.95); s.line("oboe", b, m, 62, 0, 0.9)
            s.drums(b, kick="o.......o.......", **({"snare": "....o..-....o.-o"} if sec >= 1 or i >= 2 else {}), **({"crash": "x...............", "tamb": "....o.......o..."} if sec >= 2 and i % 4 == 0 else {}), triM="..o...o...o...o.")
        s.drums(sec * 8 + 7, snare="....o.o.oo-ooxxx")
    s.save_args = dict(vols=dict(tuba=110, accord=66, bone=64, bone_lead=84, clar=92, picc=60, xylo=66, bassoon=74, trumpet=66, oboe=66, drum=76), pans=dict(accord=40, bone=44, clar=70, picc=80, xylo=86, trumpet=56)); return s


# ---------------------------------------------------------------------------------------------------------------- 5. tango travieso (la menor)
def tango():
    s = Song(120, 0.5, 5); B = ["A2 . E2 A2", "A2 . E2 A2", "E2 . B2 E2", "E2 . G#2 B2", "E2 . B2 E2", "E2 . G#2 E2", "A2 . E2 A2", "A2 . C#3 E3"]
    CH = ["C4 E4 A4", "C4 E4 A4", "B3 D4 G#4", "B3 D4 G#4", "B3 D4 G#4", "B3 E4 G#4", "C4 E4 A4", "C#4 E4 G4"]
    M = ["E5 . D#5 E5 . . C5 .", "A4 . . . C5 B4 A4 .", "D5 . C#5 D5 . . B4 .", "G#4 . . . B4 A4 G#4 .", "E5 . D#5 E5 . F5 E5 .", "D5 C5 B4 . G#4 . B4 .", "A4 . C5 . E5 . A5 .", "G5 . F5 . E5 . C#5 ."]
    BB = ["D3 . A2 D3", "D3 . A2 D3", "A2 . E2 A2", "A2 . E2 A2", "B2 . F2 B2", "E2 . B2 E2", "A2 G2 F2 E2", "A2 E2 A2 ."]; CB = ["D4 F4 A4", "D4 F4 A4", "C4 E4 A4", "C4 E4 A4", "D4 F4 A4", "D4 G#4 B4", "C4 E4 A4", "C4 E4 A4"]
    MB = ["F5 - - E5 D5 . A4 .", "F5 - - G5 F5 . D5 .", "E5 - - D5 C5 . A4 .", "E5 - - F5 E5 . C5 .", "D5 . F5 . A5 . F5 .", "E5 . G#5 . B5 . . .", "C6 B5 A5 . G5 F5 E5 .", "A5 . E5 . A4 . . ."]
    for sec, (k, tr) in enumerate([("A", 0), ("B", 0), ("A", 0), ("B", 0)]):
        s.tr = tr
        for i in range(8):
            b = sec * 8 + i; A = k == "A"; walk(s, "bass", b, (B if A else BB)[i], 96, 0.5); s.comp("accord", b, (CH if A else CB)[i], [0, 3, 4, 6], 58, 0.2); m = (M if A else MB)[i]
            s.line("pizz" if A else "fiddle", b, m, 92 if A else 76, 0, 0.5 if A else 0.85)
            if sec >= 1 and A:
                s.line("clar", b, m, 74, 0, 0.6)
            if sec >= 2:
                s.line("fiddle_two" if A else "flute", b, m, 58, 0, 0.6); s.comp("strings", b, (CH if A else CB)[i], [0, 4], 46, 0.9)
            s.drums(b, cast="x..o..x...o.x.oo" if sec else "x..o..x.........", **({"stick": "....o.......o..."} if sec == 0 else {}), **({"kick": "o.....o.o......."} if sec >= 1 else {}), **({"tamb": "....x.......x..."} if sec >= 2 else {}))
    s.save_args = dict(vols=dict(bass=106, accord=68, pizz=110, fiddle=78, fiddle_two=60, clar=78, flute=66, strings=52, drum=84), pans=dict(accord=42, pizz=70, fiddle=58, clar=82, flute=80, strings=60)); return s


# ---------------------------------------------------------------------------------------------------------------- 6. bossa de ascensor (fa mayor)
def ascensor():
    s = Song(126, 0.5, 6); B = ["F2 . . C3", "F2 . . C3", "G2 . . D3", "G2 . . D3", "G2 . . D3", "C3 . . G2", "F2 . . C3", "Gb2 . . Db3"]
    CH = ["A3 C4 E4 G4", "A3 C4 E4 G4", "B3 D4 F4 A4", "B3 D4 F4 A4", "Bb3 D4 F4 A4", "Bb3 D4 E4 A4", "A3 C4 E4 G4", "Bb3 Db4 E4 Ab4"]
    M = ["C5 - - A4 . G4 A4 C5", "E5 - - - . D5 . C5", "D5 - - B4 . A4 B4 D5", "F5 - - - . E5 . D5", "C5 - . D5 . Bb4 . G4", "A4 - . Bb4 . C5 . E5", "D5 - C5 - . A4 . .", ". . Ab4 - Bb4 - Db5 -"]
    for sec in range(4):
        s.tr = 0
        for i in range(8):
            b = sec * 8 + i; r = B[i].split(); s.note("bass", r[0], b * 4, 1.3, 92); s.note("bass", r[3], b * 4 + 1.5, 0.45, 78); s.note("bass", r[3], b * 4 + 2, 1.2, 86); s.note("bass", r[0], b * 4 + 3.5, 0.45, 76)
            s.comp("nylon", b, CH[i], [0, 3, 6] if i % 2 == 0 else [1, 4, 7], 74, 0.35)
            lead = ["vibes", "flute", "whistle", "flute"][sec]; s.line(lead, b, M[i], 86, 0, 0.92)
            if sec >= 1:
                s.comp("pizz", b, " ".join(CH[i].split()[1:3]), [2, 5], 46, 0.2)
            if sec >= 2:
                s.line("marimba", b, M[i], 60, 0, 0.6)
            if sec == 3:
                s.line("glock", b, M[i], 48, 1, 0.8); s.comp("strings", b, " ".join(CH[i].split()[:3]), [0], 44, 3.8)
            s.drums(b, stick=["x..x..x...x..x..", "..x..x...x..x..."][i % 2] if sec or i >= 2 else "................", cabasa="o-o-o-o-o-o-o-o-", **({"kick": "o..oo..oo..oo..o"} if sec >= 1 else {}), **({"tri": "o..............."} if i == 0 else {}))
    s.save_args = dict(vols=dict(bass=104, nylon=88, vibes=96, flute=88, whistle=76, marimba=66, glock=56, pizz=62, strings=46, drum=74), pans=dict(nylon=42, vibes=72, flute=70, whistle=66, marimba=84, pizz=90)); return s


# ---------------------------------------------------------------------------------------------------------------- 7. a la carrera (re frigio, klezmer)
def carrera():
    s = Song(138, 0.5, 7); B = ["D3 . A2 .", "D3 . A2 .", "G2 . D3 .", "D3 . A2 .", "C3 . G2 .", "C3 . Bb2 .", "Eb3 . Bb2 .", "D3 A2 D2 ."]
    CH = ["F#4 A4 D5", "F#4 A4 D5", "G4 Bb4 D5", "F#4 A4 D5", "Eb4 G4 C5", "Eb4 G4 C5", "Eb4 G4 Bb4", "F#4 A4 D5"]
    M = ["D5 Eb5 F#5 G5 A5 . F#5 .", "A5 . G5 F#5 Eb5 . D5 .", "G5 A5 Bb5 A5 G5 . D5 .", "F#5 . Eb5 . D5 . . .", "C5 D5 Eb5 D5 C5 . G4 .", "Eb5 . G5 . F#5 . Eb5 .", "Bb5 A5 G5 F#5 Eb5 . G5 .", "F#5 . A4 . D5 . . ."]
    MB = ["A5 - . Bb5 A5 . G5 F#5", "A5 - . . F#5 . D5 .", "Bb5 - . C6 Bb5 . A5 G5", "A5 - . . F#5 . D5 .", "G5 F#5 Eb5 . C5 . Eb5 .", "G5 A5 Bb5 . G5 . Eb5 .", "F#5 G5 A5 Bb5 A5 G5 F#5 Eb5", "D5 . A4 . D5 . . ."]
    for sec, k in enumerate(["A", "B", "A", "B"]):
        for i in range(8):
            b = sec * 8 + i; s.tr = 0; walk(s, "bass" if sec == 0 else "tuba", b, B[i] if sec == 0 else " ".join(q if q in ".D2" else q[:-1] + str(int(q[-1]) - 1) for q in B[i].split()), 94, 0.45); s.comp("accord", b, CH[i], [1, 3, 5, 7] if sec else [2, 6], 60, 0.16); m = (M if k == "A" else MB)[i]
            s.line("clar", b, m, 90, 0, 0.7)
            if sec >= 1:
                s.line("fiddle", b, m, 60, 0, 0.6)
            if sec >= 2:
                s.line("xylo", b, m, 60, 0, 0.4); s.line("picc", b, m, 44, 0, 0.5)
            s.drums(b, tamb="..o...o...o...o." if sec else "....o.......o...", **({"kick": "o.......o......."} if sec or i >= 4 else {}), **({"snare": "....o..o....o..o"} if sec >= 1 else {}), **({"wbH": "x.o.x.o.x.o.x.oo"} if sec >= 2 else {}))
        s.drums(sec * 8 + 7, snare="....o.o.ooooxxxx")
    s.save_args = dict(vols=dict(bass=106, tuba=104, accord=70, clar=94, fiddle=66, xylo=66, picc=48, drum=78), pans=dict(accord=44, clar=60, fiddle=80, xylo=86)); return s


# ---------------------------------------------------------------------------------------------------------------- 8. porche (sol mayor, banjo y cucharas)
def porche():
    s = Song(126, 0.56, 8); B = ["G2 . D3 .", "G2 . B2 .", "C3 . G2 .", "D3 . A2 .", "G2 . D3 .", "E3 . B2 .", "C3 . D3 .", "G2 D3 G2 ."]
    R = {"G": "G3 B3 D4 G4 B3 D4 G4 D4", "C": "G3 C4 E4 G4 C4 E4 G4 E4", "D": "A3 D4 F#4 A4 D4 F#4 A4 F#4", "E": "G#3 B3 E4 G#4 B3 E4 G#4 E4", "CD": "G3 C4 E4 G4 A3 D4 F#4 A4"}; H = ["G", "G", "C", "D", "G", "E", "CD", "G"]
    M = ["D5 . B4 D5 . E5 D5 .", "B4 A4 G4 . B4 . . .", "E5 . C5 E5 . G5 E5 .", "D5 . . F#5 E5 D5 C5 .", "D5 . B4 D5 . E5 G5 .", "G#5 . E5 . B4 . D5 .", "C5 E5 G5 . F#5 D5 . A4", "G4 . B4 . G4 . . ."]
    MB = ["G5 - . D5 . B4 D5 G5", "F#5 - . D5 . B4 . .", "E5 - . C5 . G4 C5 E5", "D5 - . A4 . F#4 . .", "G5 . F#5 G5 . B5 . G5", "E5 . G#5 . B5 . G#5 .", "A5 G5 E5 . D5 C5 A4 .", "G4 . D5 . G5 . . ."]
    for sec, (k, tr) in enumerate([("A", 0), ("B", 0), ("A", 0), ("A", 2)]):
        s.tr = tr
        for i in range(8):
            b = sec * 8 + i; walk(s, "bass", b, B[i], 98, 0.5); m = (M if k == "A" else MB)[i]
            if sec or i >= 2:
                s.line("banjo_roll", b, R[H[i]], 62 if sec else 54, 0, 0.6, accent=10)
            s.line("banjo" if k == "A" and sec == 0 else "fiddle", b, m, 92 if sec == 0 else 80, 0, 0.7)
            if sec >= 1:
                s.comp("steel", b, {"G": "B3 D4 G4", "C": "C4 E4 G4", "D": "A3 D4 F#4", "E": "B3 E4 G#4", "CD": "C4 E4 G4 / A3 D4 F#4"}[H[i]], [2, 6], 62, 0.25)
            if sec >= 2:
                s.line("whistle", b, m, 54, 0, 0.8)
            if sec == 3:
                s.line("picc", b, m, 44, 0, 0.6)
            s.drums(b, wbH="..o...o...o..oo.", wbL="o...o...o...o...", **({"kick": "o.......o......."} if sec >= 1 else {}), **({"clap": "....x.......x..."} if sec >= 1 else {}), **({"tamb": "..o...o...o...o."} if sec >= 2 else {}))
    s.save_args = dict(vols=dict(bass=108, banjo=104, banjo_roll=72, fiddle=84, steel=72, whistle=58, picc=44, drum=80), pans=dict(banjo=70, banjo_roll=40, fiddle=62, steel=86)); return s


# ---------------------------------------------------------------------------------------------------------------- 9. humo (la menor, reggae perezoso)
def humo():
    s = Song(77, 0.56, 9); C = {"Am": "A3 C4 E4", "Dm": "A3 D4 F4", "E": "G#3 B3 E4", "F": "A3 C4 F4", "G": "B3 D4 G4", "C": "G3 C4 E4"}
    H = ["Am", "Am", "Dm", "E", "Am", "F", "G", "Am"]; L = {"Am": "A2 . . A2 . . C3 . E3 . D3 . C3 . A2 .", "Dm": "D2 . . D2 . . F2 . A2 . G2 . F2 . D2 .", "E": "E2 . . E2 . . G#2 . B2 . . . G#2 . E2 .", "F": "F2 . . F2 . . A2 . C3 . A2 . F2 . . .", "G": "G2 . . G2 . . B2 . D3 . B2 . G2 . . ."}
    M = [". . . . E5 - D5 C5 A4 - - - . . . .", ". . . . E5 - G5 E5 D5 - C5 - A4 - - .", ". . . . F5 - E5 D5 A4 - - - . . D5 -", "E5 - - - . . B4 - G#4 - - - . . . .", "A4 - C5 - E5 - - - . . D5 C5 A4 - - -", "C5 - - - . . A4 C5 F5 - - - E5 - C5 -", "D5 - - - . . B4 D5 G5 - - - F5 - D5 -", "E5 - C5 - A4 - - - - - . . . . . ."]
    for r in range(3):
        for i in range(8):
            b = r * 8 + i; h = H[i]; s.line("bass", b, L[h], 100, 0, 0.8, per=4, accent=6); s.comp("steel", b, C[h], [2, 6, 10, 14], 70, 0.1, per=4)
            if r or i >= 4:
                s.comp("organ", b, C[h], [2, 3, 6, 7, 10, 11, 14, 15], 44, 0.1, per=4)
            if r or i >= 2:
                s.line(["melod", "bone", "melod"][r], b, M[i], 86, [0, -1, 0][r], 0.85, per=4)
            if r == 2:
                s.line("flute", b, M[i], 56, 0, 0.8, per=4); s.comp("clavi", b, C[h].split()[2], [0, 5, 8, 13], 48, 0.1, per=4)
            s.drums(b, kick="........x.......", stick="........x.......", hat="o.-.o.-.o.-.o.--", **({"bongoH": "...o..o....o..o.", "bongoL": "......-.......o."} if r else {}))
        s.drums(r * 8 + 7, snare="............o.oo")
    s.save_args = dict(vols=dict(bass=112, steel=78, organ=58, melod=88, bone=78, flute=58, clavi=58, drum=88), pans=dict(steel=42, organ=84, melod=60, clavi=92)); return s


SONGS = dict(puntillas=puntillas, patitas=patitas, golpe=golpe, desfile=desfile, tango=tango, ascensor=ascensor, carrera=carrera, porche=porche, humo=humo)


# secciones [(compás, cuántos)]: la primera empieza casi vacía y la última es la más llena (con subida de tono en casi todas)
SECTIONS = {n: [(0, 8), (8, 8), (16, 8), (24, 8)] for n in SONGS}; SECTIONS["golpe"] = [(0, 8), (12, 8), (20, 8), (28, 8)]; SECTIONS["humo"] = [(0, 8), (8, 8), (16, 8)]


def render(name, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); s = SONGS[name](); mid = out / f"{name}.mid"; raw = out / f"{name}_raw.wav"; s.save(mid, **s.save_args)
    subprocess.run(["fluidsynth", "-ni", "-g", "0.55", "-r", "48000", "-R", "1", "-C", "0", "-o", "synth.reverb.room-size=0.42", "-o", "synth.reverb.level=0.34", "-o", "synth.reverb.width=0.8", "-F", str(raw), SF, str(mid)], check=True, capture_output=True)
    # sitio para la voz (2–4 kHz un poco abajo), graves controlados y compresión suave
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", "highpass=f=55,equalizer=f=2800:t=q:w=0.9:g=-3.5,equalizer=f=180:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=2,loudnorm=I=-17:TP=-2:LRA=9,aresample=48000",
                    "-c:a", "libvorbis", "-q:a", "7", str(out / f"{name}.ogg")], check=True)
    return out / f"{name}.ogg"


if __name__ == "__main__":
    for n in sys.argv[2:] or SONGS:
        p = render(n, sys.argv[1]); print(n, p.stat().st_size // 1024, "KB")
    (Path(sys.argv[1]) / "tunes.json").write_text(json.dumps({n: {"bpm": SONGS[n]().bpm, "beats": 4, "sections": SECTIONS[n]} for n in SONGS}, indent=1) + "\n", encoding="utf-8")
