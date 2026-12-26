"""MÚSICA DE DIBUJOS, TERCERA TANDA (26-12-2026, la barbacoa del barrio): el soul de porche con el que baila la manzana entera («barbacoa») y la marcha fúnebre para el entierro de una
ensaladilla («entierro»: el tema es la Marcha fúnebre de Chopin, op. 35, de 1839, en dominio público; el arreglo y la interpretación son nuestros). Escritas nota a nota aquí y tocadas
como las demás (FluidSynth + FluidR3_GM, licencia MIT). Las elige `cutaway/engine/score.py`.
    python3 scripts/dev/compose_comedy3.py cutaway/music_lib            # necesita fluidsynth, fluid-soundfont-gm, ffmpeg y mido
"""
import json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compose_comedy as A
from compose_comedy import D, P, Song
from compose_comedy2 import bars, lufs

P.update(fbass=33, organ2=17, church=19, gospel=52, mtr=59, conga=117)
D.update(congaM=62, congaH=63, congaL=64, shaker=82)


def barbacoa():   # fa mayor, soul de porche: la barbacoa del barrio, los vecinos, un domingo al sol
    s = Song(102, 0.55, 31); H = ["F", "F", "Bb", "Bb", "F", "Dm", "Gm", "C"]
    B = dict(F="F1 . . F1 . . A1 C2 . C2 D2 . C2 . A1 .", Bb="Bb1 . . Bb1 . . D2 F2 . F2 G2 . F2 . D2 .", Dm="D2 . . D2 . . F2 A2 . A2 C3 . A2 . F2 .", Gm="G1 . . G1 . . Bb1 D2 . D2 F2 . D2 . Bb1 .", C="C2 . . C2 . . E2 G2 . G2 A2 . Bb2 . B2 .")
    C = dict(F="A3 Eb4 G4", Bb="Ab3 D4 G4", Dm="A3 C4 F4", Gm="Bb3 D4 F4", C="Bb3 E4 A4"); K = dict(F="C4 Eb4 G4", Bb="D4 F4 Ab4", Dm="C4 F4 A4", Gm="D4 F4 Bb4", C="E4 G4 Bb4")
    M = ["C5 . D5 F5 . . D5 C5", "A4 . C5 . F4 - . .", "Bb4 . D5 F5 . . G5 F5", "D5 . Bb4 . F4 - . .", "C5 . D5 F5 . . A5 G5", "F5 . D5 . A4 - . .", "Bb4 . D5 . F5 . G5 .", "E5 . . C5 . . G4 ."]
    R = [". . . . . . F4 A4", "C5 . . . . . . .", ". . . . . . Bb4 D5", "F5 . . . . . . .", ". . . . . . F4 A4", "D5 . . . . . . .", ". . . . Bb4 D5 F5 .", "G5 . E5 . C5 . . ."]   # la respuesta de los metales
    for sec, i, b in bars(s, [0, 0, 0]):
        h = H[i]; s.line("fbass", b, B[h], 100, 0, 0.8, per=4, accent=10); s.comp("ep", b, C[h], [0, 3], 74, 0.9); s.comp("mguit", b, K[h], [2, 6, 7, 10, 14], 66, 0.09, per=4)
        s.line("whistle" if sec == 0 else "tenor", b, M[i], 90 if sec else 84, 0, 0.8)
        if sec: s.line("brass", b, R[i], 78, 0, 0.45); [s.note("organ2", q, b * 4, 3.8, 50) for q in C[h].split()]
        if sec == 2: s.line("trumpet", b, M[i], 60, 0, 0.7); [s.note("gospel", q, b * 4, 3.8, 54) for q in K[h].split()]
        s.drums(b, kick="x..x......x..x..", snare="....x.......x..-", hat="o-o-o-o-o-o-o-o-", tamb="....o.......o...", congaH="..o...o...o..o..", congaL=".......o......oo", shaker="-.-.-.-.-.-.-.-.")
        if i == 7: s.drums(b, tom="..........x.x.xx")
    s.save_args = dict(vols=dict(fbass=112, ep=88, mguit=70, whistle=88, tenor=92, brass=74, organ2=58, trumpet=62, gospel=54, drum=88), pans=dict(ep=44, mguit=86, tenor=70, brass=52, organ2=40, whistle=66)); return s


def entierro():   # si bemol menor, marcha fúnebre: el entierro de algo que no lo merece
    s = Song(88, 0.5, 32); L = [("Bb1", "F3 Bb3 Db4"), ("Gb1", "Gb3 Bb3 Db4")]
    M = ["Bb4 - - - Bb4 - - Bb4 Bb4 - - - Db5 - - C5", "C5 - - Bb4 Bb4 - - A4 Bb4 - - - - - . .", "Bb4 - - - Bb4 - - Bb4 Bb4 - - - Db5 - - C5", "C5 - - Bb4 Bb4 - - A4 Bb4 - - - - - . .",
         "Db5 - - - Eb5 - - F5 Ab5 - - - Gb5 - - F5", "F5 - - Eb5 Eb5 - - Db5 Db5 - - - - - . .", "Db5 - - - C5 - - Bb4 Bb4 - - - A4 - - Bb4", "C5 - - Bb4 Bb4 - - A4 Bb4 - - - - - . ."]
    for sec, i, b in bars(s, [0, 0, 0]):
        for q in (0, 1, 2, 3):   # dos acordes que se mecen, como en el original
            r, c = L[q % 2] if i % 8 < 4 or i % 8 > 5 else [("Db2", "F3 Ab3 Db4"), ("Ab1", "Gb3 Ab3 C4")][q % 2]
            s.note("tuba", r, b * 4 + q, 0.8, 100 if q in (0, 2) else 86); [s.note("church", n, b * 4 + q, 0.92, 62) for n in c.split()]
            s.note("timp", "Bb1" if q % 2 == 0 else "F2", b * 4 + q, 0.6, 96 if q == 0 else 74) if sec or q == 0 else None
        s.line("mtr" if sec == 0 else "brass", b, M[i], 98, 0, 0.96, per=4); s.line("bone", b, M[i], 80, -1, 0.94, per=4)
        if i % 2 == 0: s.note("tubular", "Bb3", b * 4, 3.6, 108)
        if sec: [s.note("gospel", q, b * 4, 3.9, 66) for q in L[0][1].split()]
        if sec == 2: s.line("trumpet", b, M[i], 74, 0, 0.94, per=4); s.comp("strings", b, L[0][1], [0, 4], 58, 1.8)
        s.drums(b, snare2="x.......x..x....", kick="x.......x.......")
    s.save_args = dict(vols=dict(tuba=104, church=74, mtr=112, brass=88, bone=78, tubular=92, gospel=66, trumpet=78, strings=58, timp=92, drum=64), pans=dict(mtr=60, bone=74, church=54)); return s


MORE = dict(barbacoa=barbacoa, entierro=entierro)

if __name__ == "__main__":
    out = Path(sys.argv[1]); only = sys.argv[2:] or list(MORE); A.SONGS.update(MORE); tmp = Path("/tmp/musica"); tmp.mkdir(exist_ok=True)
    for n in only:
        A.render(n, tmp); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / f"{n}.ogg"), "-c:a", "libvorbis", "-q:a", "5", str(out / f"{n}.ogg")], check=True)
    T = json.loads((out / "tunes.json").read_text(encoding="utf-8")); S = dict(barbacoa=[[0, 8], [8, 8], [16, 8]], entierro=[[0, 8], [8, 8], [16, 8]])
    for n in only: s = MORE[n](); T[n] = {"bpm": s.bpm, "beats": s.beats, "sections": S[n], "lufs": round(lufs(out / f"{n}.ogg"), 1)}
    (out / "tunes.json").write_text(json.dumps(T, indent=1) + "\n", encoding="utf-8")
