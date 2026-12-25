"""MÚSICA DE DIBUJOS, SEGUNDA TANDA (25-12-2026, Luis: «mejorar la parte de audio, música, sonidos y todo eso»): nueve piezas originales más, para que la música cambie con
la escena (fiesta, amor, duelo, susto, playa, espacio, héroe, Navidad, dormir), y los golpes de orquesta que rematan un gag («¡tachán!», el trombón del fracaso…).
Escritas nota a nota aquí y tocadas como las primeras (FluidSynth + FluidR3_GM, licencia MIT). Las elige `cutaway/engine/score.py`.
    python3 scripts/dev/compose_comedy2.py cutaway/music_lib            # necesita fluidsynth, fluid-soundfont-gm, ffmpeg y mido
"""
import json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_comedy as A
from compose_comedy import D, P, Song, walk

P.update(box=10, tubular=14, pipe=19, harpsi=6, ep=4, twang=27, mguit=28, slap=36, violin=40, cello=42, trem=44, harp=46, timp=47, choir=52, horn=60, brass=61, alto=65, tenor=66, ocarina=79, square=80, pan=114)
D.update(sleigh=83, crash2=57, snare2=40, tom2=47, tom3=50)


def bars(s, secs, n=8):
    for sec, tr in enumerate(secs):
        s.tr = tr
        for i in range(n):
            yield sec, i, sec * n + i


def nana():   # do mayor, vals de caja de música: dormir, la noche, la cama
    s = Song(92, 0.5, 21, 3); R = ["C2 . .", "A1 . .", "F1 . .", "G1 . .", "E1 . .", "A1 . .", "D2 . G1", "C2 . ."]; C = ["E4 G4 C5", "E4 A4 C5", "F4 A4 C5", "D4 G4 B4", "E4 G4 B4", "E4 A4 C5", "F4 A4 D5 / F4 G4 B4", "E4 G4 C5"]
    M = ["E5 - G5 - C6 -", "B5 - A5 - E5 -", "F5 - A5 - C6 -", "B5 - - - G5 -", "G5 - B5 - E6 -", "D6 - C6 - A5 -", "F5 - A5 - B5 D6", "C6 - - - . ."]
    for sec, i, b in bars(s, [0, 0, 0]):
        s.line("box", b, M[i], 92, 0, 1.0); s.comp("harp", b, C[i], [2, 4], 60, 0.8)
        if sec: s.line("flute", b, M[i], 56, -1, 0.95); walk(s, "pizz", b, R[i].replace("1", "2").replace("2 . G2", "2 . G2"), 74)
        if sec == 2: s.line("glock", b, M[i], 44, 0, 0.9); [s.note("strings", q, b * 3, 2.9, 48) for q in C[i].split("/")[0].split()]
    s.save_args = dict(vols=dict(box=112, harp=78, flute=70, pizz=80, glock=54, strings=52), pans=dict(harp=40, flute=78, glock=92)); return s


def disco():   # mi menor, funk de discoteca: fiesta, bailar, bajar del autobús como un rey
    s = Song(118, 0.5, 22); B = dict(E="E2 . E3 . . E2 . E3 E2 . E3 . D2 . D3 .", A="A2 . A3 . . A2 . A3 A2 . A3 . G2 . G3 .", C="C2 . C3 . . C2 . C3 C2 . C3 . B1 . B2 .", D="D2 . D3 . . D2 . D3 D2 . D3 . D#2 . D#3 .", B="B1 . B2 . . B1 . B2 B1 . D#2 . F#2 . A2 .")
    H = ["E", "E", "A", "A", "C", "D", "E", "B"]; C = dict(E="G4 B4 D5", A="G4 C5 E5", C="G4 B4 E5", D="F#4 A4 C5", B="F#4 A4 D#5")
    M = [". . E5 E5 . G5 . E5", "D5 . E5 . . . B4 D5", "E5 . A5 . G5 . E5 .", "C5 . D5 . E5 - - .", ". . E5 E5 . G5 . B5", "A5 . F#5 . D5 . . A4", "B4 . D5 . E5 - - .", "F#5 . D#5 . B4 . . ."]
    for sec, i, b in bars(s, [0, 0, 0]):
        h = H[i]; s.line("slap", b, B[h], 100, 0, 0.7, per=4, accent=8); s.comp("clavi", b, C[h], [2, 3, 6, 8, 10, 11, 14], 62, 0.1, per=4)
        if sec or i >= 4: s.line("tenor" if sec < 2 else "brass", b, M[i], 90, 0, 0.6)
        if sec: s.comp("strings", b, C[h], [0], 66, 1.6)
        if sec == 2: s.line("alto", b, M[i], 66, 0, 0.6); s.line("picc", b, M[i], 44, 0, 0.5); s.drums(b, tamb="o.oxo.oxo.oxo.ox")
        s.drums(b, kick="x...x...x...x...", clap="....x.......x...", ohat="..x...x...x...x.", hat="o.-.o.-.o.-.o.-.")
        if i == 7: s.drums(b, tom3="........x.x.....", tom="............x.xx")
    s.save_args = dict(vols=dict(slap=112, clavi=72, tenor=88, brass=86, alto=70, strings=62, picc=48, drum=96), pans=dict(clavi=36, tenor=74, alto=88, strings=50)); return s


def bolero():   # fa mayor, bolero de guitarra y violín: enamorarse, besos, bodas, una cita
    s = Song(98, 0.5, 23); B = ["F2 . . C3 F2 . C2 .", "D2 . . A2 D2 . A2 .", "G2 . . D3 G2 . D2 .", "C2 . . G2 C2 . E2 .", "A2 . . E3 A2 . E2 .", "D2 . . A2 D2 . F#2 .", "G2 . . D2 C2 . G2 .", "F2 . . C2 F2 . . ."]
    C = ["A3 C4 E4", "F3 A3 C4", "F3 Bb3 D4", "E3 Bb3 C4", "G3 C4 E4", "F#3 A3 C4", "F3 Bb3 D4 / E3 Bb3 C4", "A3 C4 D4"]
    M = ["C5 - - A4 C5 - E5 -", "D5 - - - A4 - . .", "Bb4 - - G4 Bb4 - D5 -", "C5 - - - E4 - G4 -", "E5 - - C5 E5 - G5 -", "F#5 - - - D5 - C5 -", "Bb4 - D5 - E5 - G5 -", "F5 - - - - - . ."]
    for sec, i, b in bars(s, [0, 0, 2]):
        s.line("bass", b, B[i], 88, 0, 0.8); s.comp("nylon", b, C[i], [0, 3, 4, 7], 70, 0.35); s.line(["violin", "tenor", "violin"][sec], b, M[i], 92, 0, 0.98)
        if sec: [s.note("strings", q, b * 4, 3.9, 50) for q in C[i].split("/")[0].split()]
        if sec == 2: s.line("tenor", b, M[i], 66, -1, 0.95); s.comp("harp", b, C[i], [0, 1, 2, 3], 58, 0.5)
        s.drums(b, marac="o.-.o.-.o.-.o.-.", bongoH="x..o..x...x.o...", **({"bongoL": "....x.......x.o."} if sec else {}))
    s.save_args = dict(vols=dict(bass=100, nylon=88, violin=96, tenor=88, strings=58, harp=64, drum=74), pans=dict(nylon=42, violin=70, tenor=60, harp=94)); return s


def duelo():   # mi menor, duelo del Oeste: dos frente a frente, el desierto, el orgullo
    s = Song(100, 0.5, 24); H = ["E", "E", "C", "D", "E", "G", "A", "E"]; R = dict(E=("E3", "B3"), C=("C3", "G3"), D=("D3", "A3"), G=("G2", "D3"), A=("A2", "E3"), B=("B2", "F#3")); C = dict(E="G3 B3 E4", C="G3 C4 E4", D="F#3 A3 D4", G="G3 B3 D4", A="A3 C4 E4", B="F#3 B3 D#4")
    M = ["E5 - - B4 E5 - G5 -", "F#5 - E5 - B4 - - -", "C5 - - G4 C5 - E5 -", "D5 - - - A4 - - -", "E5 - - B4 E5 - G5 -", "B5 - A5 - G5 - D5 -", "C5 - E5 - D#5 - F#5 -", "E5 - - - - - . ."]
    for sec, i, b in bars(s, [0, 0, 0]):
        h = H[i]; r, f = R[h]; pat = f"{r} . {r} {r} {f} . {r} {r} {r} . {r} {r} {f} . {r} {r}"
        if i == 6: q, g = R["B"]; pat = f"{r} . {r} {r} {f} . {r} {r} {q} . {q} {q} {g} . {q} {q}"
        s.line("twang", b, pat, 84, 0, 0.5, per=4, accent=10); s.note("bass", r, b * 4, 1.8, 92); s.note("bass", R["B"][0] if i == 6 else r, b * 4 + 2, 1.6, 84)
        if sec or i >= 2 or True: s.line("whistle", b, M[i], 90, 0, 1.0)
        if i in (0, 4): s.note("tubular", "E4", b * 4, 3.5, 92)
        if sec: [s.note("choir", q, b * 4, 3.8, 58) for q in (C["A"] if i == 6 else C[h]).split()]
        if sec == 2: s.line("trumpet", b, M[i], 88, 0, 0.92); s.comp("strings", b, C["B"] if i == 6 else C[h], [0, 4], 56, 1.7)
        s.drums(b, snare2="o.--o.--o.--o.oo" if sec else "................", stick="x.......x.......", **({"kick": "x.......x.......", "tamb": "..o...o...o...o."} if sec == 2 else {}), **({"cast": "............x.xx"} if i % 4 == 3 else {}))
    s.save_args = dict(vols=dict(twang=92, bass=100, whistle=92, tubular=84, choir=62, trumpet=84, strings=56, drum=80), pans=dict(twang=44, whistle=66, trumpet=78)); return s


def susto():   # la menor, vals de casa encantada: ruidos de noche, sótanos, monstruos de mentira
    s = Song(138, 0.5, 25, 3); R = ["A2", "E2", "A2", "E2", "D2", "A2", "B2", "A2"]; C = ["A3 C4 E4", "G#3 B3 D4", "A3 C4 E4", "G#3 B3 D4", "A3 D4 F4", "A3 C4 E4", "B3 D4 G#4", "A3 C4 E4"]
    M = ["A4 - C5 - E5 -", "G#4 - B4 - E5 D5", "C5 - E5 - A5 -", "G#5 - - - E5 -", "F5 - D5 - A4 -", "E5 - C5 - A4 -", "D5 - F5 - G#5 -", "A5 - E5 - A4 -"]
    for sec, i, b in bars(s, [0, 0, 0]):
        s.note("tuba" if sec else "bassoon", R[i], b * 3, 0.8, 92); s.comp("harpsi", b, C[i], [2, 4], 74, 0.3)
        s.line("bassoon" if sec == 0 else "ocarina", b, M[i], 94 if sec == 0 else 86, -1 if sec == 0 else 0, 0.92)
        if sec: s.comp("pipe", b, C[i], [2, 4], 46, 0.5)
        if sec == 2: s.line("xylo", b, M[i], 80, 0, 0.4); [s.note("trem", q, b * 3, 2.9, 54) for q in C[i].split()]
        s.drums(b, wbL="x...........", stick="....o...o...", **({"tri": "x..........."} if i % 4 == 0 else {}))
        if sec == 2 and i in (3, 7): s.note("timp", "E2" if i == 3 else "A2", b * 3, 1.2, 96)
    s.save_args = dict(vols=dict(tuba=96, bassoon=100, harpsi=84, ocarina=90, pipe=56, xylo=84, trem=60, timp=90, drum=78), pans=dict(harpsi=44, ocarina=70, xylo=90)); return s


def navidad():   # do mayor, cascabeles: solo historias de Navidad
    s = Song(128, 0.54, 26); B = ["C2 . G2 .", "G2 . D2 .", "A2 . E2 .", "F2 . C2 .", "C2 . G2 .", "D2 . A2 .", "G2 . B2 .", "C2 G2 C2 ."]; C = ["E4 G4 C5", "D4 G4 B4", "E4 A4 C5", "F4 A4 C5", "E4 G4 C5", "F4 A4 D5", "F4 G4 B4", "E4 G4 C5"]
    M = ["G4 . C5 . E5 . D5 C5", "D5 . B4 . G4 . . .", "A4 . C5 . E5 . G5 E5", "F5 - . . C5 . A4 .", "E5 . G5 . C6 . B5 G5", "A5 . F5 . D5 . . E5", "F5 . E5 D5 B4 . D5 .", "C5 . G4 . C5 . . ."]
    for sec, i, b in bars(s, [0, 0, 2]):
        walk(s, "tuba" if sec else "pizz", b, B[i], 92); s.comp("pizz_hi", b, C[i], [1, 3, 5, 7], 70, 0.2); s.line("glock", b, M[i], 92, 0, 0.8)
        if sec or i >= 4: s.line("clar", b, M[i], 80, 0, 0.75)
        if sec == 2: s.line("trumpet", b, M[i], 76, 0, 0.7); s.line("picc", b, M[i], 52, 0, 0.6); [s.note("strings", q, b * 4, 3.8, 50) for q in C[i].split()]
        s.drums(b, sleigh="x.o.x.o.x.o.x.o.", tamb="..-...-...-...-.", **({"snare2": "....o.......o.oo", "kick": "x.......x......."} if sec == 2 else {}))
    s.save_args = dict(vols=dict(tuba=96, pizz=92, pizz_hi=80, glock=92, clar=84, trumpet=76, picc=54, strings=52, drum=88), pans=dict(pizz_hi=40, glock=84, clar=56)); return s


def heroe():   # si bemol, marcha de héroe: ganar, la medalla, la entrada triunfal
    s = Song(120, 0.5, 27); B = ["Bb1 . F2 .", "Eb2 . Bb1 .", "F2 . C2 .", "Bb1 . F2 .", "G2 . D2 .", "Eb2 . Bb1 .", "C2 . F2 .", "Bb1 F2 Bb1 ."]; C = ["D4 F4 Bb4", "Eb4 G4 Bb4", "C4 F4 A4", "D4 F4 Bb4", "D4 G4 Bb4", "Eb4 G4 Bb4", "E4 G4 Bb4 / Eb4 F4 A4", "D4 F4 Bb4"]
    M = ["Bb4 . . F4 Bb4 D5 F5 .", "G5 - - F5 Eb5 - - .", "F5 . . C5 F5 A5 C6 .", "Bb5 - - - F5 - - .", "D5 . . Bb4 D5 G5 Bb5 .", "Bb5 - - G5 Eb5 - - .", "E5 . G5 . A5 . F5 .", "Bb5 - - - Bb4 . . ."]
    for sec, i, b in bars(s, [0, 0, 2]):
        walk(s, "tuba", b, B[i], 98); s.comp("horn", b, C[i], [1, 3, 5, 7], 70, 0.22); s.line("trumpet", b, M[i], 94 if sec else 84, 0, 0.82)
        if sec: s.line("brass", b, M[i], 70, -1, 0.85); [s.note("strings", q, b * 4, 3.8, 56) for q in C[i].split("/")[0].split()]
        if sec == 2: s.line("picc", b, M[i], 58, 0, 0.7)
        if i in (0, 4, 7): s.note("timp", ["Bb2", "G2", "Bb2"][(0, 4, 7).index(i)], b * 4, 1.0, 104)
        s.drums(b, snare="x..ox..ox..ox.oo", kick="x.......x.......", **({"crash": "x..............."} if i == 0 and sec else {}))
    s.save_args = dict(vols=dict(tuba=104, horn=76, trumpet=90, brass=74, strings=62, picc=58, timp=96, drum=84), pans=dict(horn=40, trumpet=70, picc=90)); return s


def playa():   # sol mayor, calipso: la playa, la piscina, vacaciones
    s = Song(116, 0.5, 28); B = ["G2 . . D2 . . G2 .", "C2 . . G2 . . C2 .", "D2 . . A2 . . D2 .", "G2 . . D2 . . G2 ."] * 2; C = ["G4 B4 D5", "G4 C5 E5", "F#4 A4 D5", "G4 B4 D5"] * 2
    M = ["B4 . D5 . G5 . D5 B4", "C5 . E5 . G5 . E5 .", "D5 . F#5 . A5 G5 F#5 E5", "D5 . B4 . G4 . . .", "B4 . D5 . G5 . B5 .", "A5 . G5 . E5 . C5 .", "D5 E5 F#5 . A4 . D5 .", "G5 . . D5 G5 . . ."]
    for sec, i, b in bars(s, [0, 0, 2]):
        s.line("bass", b, B[i], 98, 0, 0.7); s.comp("nylon", b, C[i], [0, 1, 3, 4, 6, 7], 66, 0.18); s.line("pan", b, M[i], 96, 0, 0.8)
        if sec: s.line("marimba", b, M[i], 70, 0, 0.5)
        if sec == 2: s.line("flute", b, M[i], 66, 0, 0.7); s.comp("trumpet", b, C[i], [2, 5], 58, 0.2)
        s.drums(b, claves="x..x..x...x.x...", marac="o-o-o-o-o-o-o-o-", kick="x.....x.x.....x.", **({"bongoH": "..x..o..x..o..x.", "cow": "x...x...x...x..."} if sec else {}))
    s.save_args = dict(vols=dict(bass=104, nylon=82, pan=104, marimba=74, flute=66, trumpet=62, drum=80), pans=dict(nylon=40, pan=68, marimba=88)); return s


def espacio():   # re dórico, ciencia ficción de garaje: la luna, robots, naves, tecnología
    s = Song(106, 0.5, 29); H = ["Dm", "Dm", "G", "G", "Bb", "C", "Dm", "A"]; C = dict(Dm="F4 A4 C5", G="F4 B4 D5", Bb="F4 A4 D5", C="E4 G4 C5", A="E4 G4 C#5"); R = dict(Dm="D2", G="G2", Bb="Bb1", C="C2", A="A1")
    X = dict(Dm="D6 . A5 . F6 . . A5 . D6 . . F5 . A5 .", G="D6 . B5 . F6 . . B5 . D6 . . G5 . B5 .", Bb="D6 . Bb5 . F6 . . Bb5 . D6 . . F5 . Bb5 .", C="E6 . C6 . G6 . . C6 . E6 . . G5 . C6 .", A="E6 . C#6 . A6 . . C#6 . E6 . . A5 . C#6 .")
    M = ["D5 - - - F5 - E5 -", "D5 - - - A4 - - -", "B4 - - - D5 - F5 -", "E5 - D5 - B4 - - -", "F5 - - - D5 - Bb4 -", "G5 - - - E5 - C5 -", "A5 - - - F5 - D5 -", "C#5 - E5 - A4 - - -"]
    for sec, i, b in bars(s, [0, 0, 0]):
        h = H[i]; r = R[h]; s.line("slap", b, f"{r} . . {r} . . {r} . . . {r} . . . {r} .", 90, 0, 0.6, per=4); s.comp("ep", b, C[h], [0, 3, 6], 62, 0.5)
        s.line("ocarina", b, M[i], 92, 0, 1.02)
        if sec: s.line("square", b, X[h], 46, 0, 0.35, per=4, accent=6)
        if sec == 2: s.line("vibes", b, M[i], 70, 0, 0.9); [s.note("choir", q, b * 4, 3.9, 50) for q in C[h].split()]
        s.drums(b, kick="x.....x...x.....", stick="....x.......x...", hat="o-o-o-o-o-o-o-o-", **({"cow": "..........x....."} if sec else {}))
    s.save_args = dict(vols=dict(slap=104, ep=80, ocarina=96, square=50, vibes=76, choir=56, drum=80), pans=dict(ep=44, ocarina=66, square=96)); return s


MORE = dict(nana=nana, disco=disco, bolero=bolero, duelo=duelo, susto=susto, navidad=navidad, heroe=heroe, playa=playa, espacio=espacio)


# -------------------------------------------------------------------------------------------------- golpes de orquesta
def stings():
    G = {}
    def new(name, bpm, seed, **vols):
        s = Song(bpm, 0.5, seed); s.save_args = dict(vols=vols); G[name] = s; return s
    s = new("fail", 104, 1, mute=112, bone=96, tuba=84)   # el trombón del fracaso
    for k, (n, d) in enumerate((("D4", 0.5), ("C#4", 0.5), ("C4", 0.5), ("B3", 1.9))): t = k * 0.62; s.note("mute", n, t, d, 104); s.note("bone", n, t, d, 92); s.note("tuba", A.midi(n) - 12, t, d * 0.8, 70)
    s = new("tada", 126, 2, brass=112, trumpet=104, timp=108, strings=80, drum=100)   # ¡tachán!
    for q in "G3 D4 G4 B4".split(): s.note("brass", q, 0, 0.2, 104)
    for q in "C4 E4 G4 C5 E5".split(): s.note("brass", q, 0.5, 2.1, 112); s.note("trumpet", A.midi(q), 0.5, 2.0, 92); s.note("strings", q, 0.5, 2.2, 84)
    s.note("timp", "G2", 0, 0.3, 100); s.note("timp", "C2", 0.5, 1.4, 116); s.note("drum", D["crash"], 0.5, 1.0, 100)
    s = new("dun", 112, 3, brass=110, cello=112, trem=100, timp=116, tuba=104)   # chan, chan, CHAAAN
    for k, (r, d) in enumerate((("C3", 0.35), ("C3", 0.35), ("Ab2", 2.8))):
        t = (0, 0.6, 1.2)[k]
        for q in ([0, 3, 7] if k < 2 else [0, 3, 6, 9]): s.note("brass", A.midi(r) + q, t, d, 96 + 8 * k); s.note("cello", A.midi(r) + q - 12, t, d, 104); s.note("trem", A.midi(r) + q + 12, t, d, 70 + 12 * k)
        s.note("tuba", A.midi(r) - 12, t, d, 108); s.note("timp", A.midi(r) - 12, t, d, 112)
    for name, up in (("sube", 1), ("baja", -1)):   # xilófono que trepa o rueda
        s = new(name, 120, 4 + up, xylo=116, pizz=96, picc=74, drum=90); sc = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19][::up]
        for k, q in enumerate(sc): t = k * 0.105; s.note("xylo", 72 + q, t, 0.12, 84 + 2 * k); s.note("pizz", 60 + q, t, 0.12, 76); s.note("picc", 72 + q, t, 0.1, 60)
        s.note("drum", D["wbH" if up > 0 else "tom"], 12 * 0.105, 0.2, 104)
    s = new("arpa", 120, 6, harp=118, glock=70, strings=56)   # salto de tiempo, sueño
    for k, q in enumerate([48, 52, 54, 58, 60, 64, 66, 70, 72, 76, 78, 82, 84, 88, 90, 94, 96]): s.note("harp", q, k * 0.13, 1.2, 74 + 2 * k)
    for q in (84, 88, 94): s.note("glock", q, 2.2, 1.2, 70)
    s = new("amor", 92, 7, violin=112, harp=100, strings=76, glock=60)   # se enamora
    for k, (n, d) in enumerate((("C5", 0.5), ("A5", 1.6), ("G5", 0.35), ("F5", 1.6))): s.note("violin", n, (0, 0.5, 2.05, 2.4)[k], d, 98)
    for k, q in enumerate("F3 C4 E4 A4 C5 E5 A5".split()): s.note("harp", q, 0.42 + k * 0.09, 1.8, 84)
    for q in "F3 A3 C4 E4".split(): s.note("strings", q, 0.4, 3.4, 60)
    s = new("redoble", 120, 8, drum=112, timp=100)   # redoble y platillo
    for k in range(26): s.note("drum", D["snare"], k * 0.075, 0.08, 44 + 2.2 * k)
    s.note("drum", D["crash"], 26 * 0.075, 1.2, 112); s.note("drum", D["kick"], 26 * 0.075, 0.3, 116); s.note("timp", "C2", 26 * 0.075, 1.0, 112)
    s = new("ups", 120, 9, bassoon=118, pizz=92, drum=96); s.note("bassoon", "Bb2", 0, 0.3, 104); s.note("bassoon", "E2", 0.42, 0.7, 108); s.note("pizz", "Bb3", 0, 0.2, 84); s.note("pizz", "E3", 0.42, 0.3, 88); s.note("drum", D["wbL"], 0.42, 0.2, 100)
    s = new("idea", 132, 10, glock=112, celesta=100, vibes=84, drum=80)   # se le enciende la bombilla
    for k, q in enumerate("G5 C6 E6".split()): s.note("glock", q, k * 0.16, 1.2, 98); s.note("celesta", q, k * 0.16, 1.0, 88); s.note("vibes", A.midi(q) - 12, k * 0.16, 1.2, 70)
    s.note("drum", D["triM"], 0.32, 0.8, 90)
    s = new("boton", 126, 11, tuba=112, pizz=108, clar=88, xylo=92, drum=104)   # punto final
    for t, ch in ((0, "G3 B3 F4"), (0.5, "C4 E4 G4")):
        for q in ch.split(): s.note("pizz", q, t, 0.25, 104); s.note("clar", q, t, 0.2, 80)
        s.note("tuba", ("G2", "C2")[t > 0], t, 0.3, 110); s.note("xylo", ("B5", "C6")[t > 0], t, 0.2, 96); s.note("drum", D["wbH" if t else "wbL"], t, 0.2, 110)
    s.note("drum", D["kick"], 0.5, 0.2, 100)
    s = new("intriga", 100, 12, trem=116, cello=100, timp=92, bassoon=88)   # algo no cuadra
    for q in (48, 51, 54, 57): s.note("trem", q + 12, 0, 2.6, 92); s.note("cello", q, 0, 2.6, 84)
    s.note("timp", "C2", 0, 0.5, 104); s.note("bassoon", "C3", 0.0, 0.3, 96); s.note("bassoon", "F#3", 0.5, 1.6, 100)
    return G


def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


if __name__ == "__main__":
    out = Path(sys.argv[1]); only = sys.argv[2:]; A.SONGS.update(MORE); tmp = Path("/tmp/musica"); tmp.mkdir(exist_ok=True)
    for n in only or MORE:
        if n in MORE: A.render(n, tmp); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / f"{n}.ogg"), "-c:a", "libvorbis", "-q:a", "5", str(out / f"{n}.ogg")], check=True)
    if not only or "golpes" in only:
        (out / "golpes").mkdir(exist_ok=True)
        for n, s in stings().items():
            A.SONGS[f"golpe_{n}"] = lambda s=s: s; A.render(f"golpe_{n}", tmp)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / f"golpe_{n}.ogg"), "-af", "silenceremove=start_periods=1:start_threshold=-55dB,areverse,silenceremove=start_periods=1:start_threshold=-52dB,areverse", "-c:a", "libvorbis", "-q:a", "5", str(out / "golpes" / f"{n}.ogg")], check=True)
    T = json.loads((out / "tunes.json").read_text(encoding="utf-8"))
    for n in MORE: s = MORE[n](); T[n] = {"bpm": s.bpm, "beats": s.beats, "sections": [[0, 8], [8, 8], [16, 8]]}
    for n in T: T[n]["lufs"] = round(lufs(out / f"{n}.ogg"), 1)
    (out / "tunes.json").write_text(json.dumps(T, indent=1) + "\n", encoding="utf-8")
