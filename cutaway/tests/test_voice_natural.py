"""Luis (12-12-2026): «la voz no me convence, hay cortes malos, no suena natural». La voz del humor no se trocea frase a frase ni cambia
de tempo por escena; los empalmes que quedan (pausa de la revelación) caen en silencio y llevan fundido: sin chasquidos."""
import json
import wave
from pathlib import Path

import numpy as np

from cutaway.engine import acting, run

EP = Path("episodes/2026-12-12-xmas-lights-blackout-01-en.json")


def test_humor_voice_keeps_natural_pauses_and_no_scene_tempo():
    ep = json.loads(EP.read_text())
    pl = acting.plan(ep)
    assert all(abs(t - 1) < 1e-6 for _, _, t in pl), "el humor no cambia el tempo por escena"
    assert all(p > 0 for _, p, _ in pl), "solo hay empalmes donde se mete una pausa (revelación)"
    assert len(pl) <= 2, f"demasiados empalmes en la voz del humor: {pl}"
    assert run.HUMOR_KEEP_PAUSE >= 0.25 and run.HUMOR_MAX_TEMPO <= 1.12 and run.HUMOR_MIN_TEMPO >= 1.0


def _sine(path: Path, secs: float, sr: int = 24000) -> list:
    t = np.arange(int(secs * sr)) / sr
    env = np.clip(np.sin(2 * np.pi * 2.0 * t) * 1.5 + 0.3, 0, 1).astype(np.float32)   # «palabras» con huecos silenciosos y bordes suaves
    y = (0.6 * np.sin(2 * np.pi * 220 * t) * env * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
    return [(i * 0.5 + 0.15, i * 0.5 + 0.45, f"w{i}") for i in range(int(secs / 0.5) - 1)]   # tiempos algo desplazados, como los de verdad


def test_spliced_voice_has_no_clicks(tmp_path):
    src = tmp_path / "v.wav"; timed = _sine(src, 6.0)
    ep = {"format": "documentary", "scenes": [{"narration": " ".join(w for _, _, w in timed[:6]), "visual": {}},
                                               {"narration": " ".join(w for _, _, w in timed[6:]), "visual": {}, "reveal": True}]}
    out, _ = acting.perform(ep, src, timed, tmp_path / "o.wav")
    with wave.open(str(out)) as w:
        y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    with wave.open(str(src)) as w:
        y0 = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    jump, base = np.abs(np.diff(y)).max(), np.abs(np.diff(y0)).max()            # salto máximo de la propia señal
    assert jump <= base * 1.2, f"chasquido en un empalme: salto {jump:.0f} > {base:.0f}"
