"""¿SE ENTIENDE CADA PALABRA? (C-74, 26-12-2026). Un reconocedor de voz escucha la voz sola y la mezcla final, las dos como suenan en el altavoz de un móvil: la palabra que oye en la
voz sola y no en la mezcla la está tapando la música o un efecto.

    python3 scripts/dev/entiende.py <voz.wav> <mezcla.wav> [ruido en dB]      # p. ej. 12 = en la calle; sin él, en silencio

Necesita `sherpa_onnx` y el modelo libre Parakeet TDT 0.6B v2 (CC-BY-4.0) en $ASR_MODEL; es una herramienta de revisión: no corre en la producción.
La idea de pasar un reconocedor por la mezcla es de `Emp021/pov-horror-shorts` (MIT)."""
from __future__ import annotations

import difflib
import os
import re
import subprocess
import sys

import numpy as np

SR = 16000
MODEL = os.environ.get("ASR_MODEL", "/home/claude/lab/asr/m/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8")
_R = None


def load(path: str, phone: bool = True) -> np.ndarray:
    af = ["-af", "highpass=f=320,highpass=f=320,lowpass=f=7000"] if phone else []
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.concatenate([np.frombuffer(raw, np.float32), np.zeros(int(1.2 * SR), np.float32)])   # con silencio detrás: si no, se come la última palabra


def noise(n: int, seed: int = 3) -> np.ndarray:
    """Ruido de calle (rosa)."""
    r = np.random.default_rng(seed); X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); X /= np.sqrt(np.maximum(f, 60)); y = np.fft.irfft(X, n)
    return (y / (np.sqrt(np.mean(y ** 2)) + 1e-9)).astype(np.float32)


def hear(x: np.ndarray) -> list[tuple[str, float]]:
    """Palabras oídas con su segundo."""
    global _R
    import sherpa_onnx
    if _R is None:
        p = lambda n: os.path.join(MODEL, n)
        _R = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=p("encoder.int8.onnx"), decoder=p("decoder.int8.onnx"), joiner=p("joiner.int8.onnx"), tokens=p("tokens.txt"), num_threads=2, sample_rate=SR, feature_dim=80, model_type="nemo_transducer")
    out: list = []; step = 24 * SR; i = 0
    while i < len(x):
        j = min(len(x), i + step)
        if j < len(x):   # corta en el hueco más callado de los últimos 4 s
            w = np.abs(x[j - 4 * SR:j]); e = np.convolve(w, np.ones(1600) / 1600, "same"); j = j - 4 * SR + int(np.argmin(e))
        s = _R.create_stream(); s.accept_waveform(SR, x[i:j]); _R.decode_stream(s); r = s.result
        for tok, t in zip(r.tokens, r.timestamps):
            if tok.startswith((" ", "▁")) or not out:
                out.append([tok.strip(" ▁"), i / SR + t])
            else:
                out[-1][0] += tok
        i = j
    clean = [(re.sub(r"[^a-z0-9']", "", w.lower()), t) for w, t in out]
    return [q for q in clean if q[0]]


def level(x: np.ndarray, db: float, seed: int) -> np.ndarray:
    a = np.abs(x); act = x[np.convolve(a, np.ones(800) / 800, "same") > 0.1 * a.max()]; return x + noise(len(x), seed) * np.sqrt(np.mean(act ** 2)) * 10 ** (-db / 20)


def lost(voice: str, mix: str, snr: float | None = None) -> tuple[list, int]:
    v, m = load(voice), load(mix)
    if snr is not None:
        v, m = level(v, snr, 3), level(m, snr, 4)
    A, B = hear(v), hear(m); s = difflib.SequenceMatcher(None, [w for w, _ in A], [w for w, _ in B], autojunk=False); bad = []
    for op, a0, a1, b0, b1 in s.get_opcodes():
        if op in ("delete", "replace"):
            bad.append((round(B[min(b0, len(B) - 1)][1], 1), " ".join(w for w, _ in A[a0:a1]), " ".join(w for w, _ in B[b0:b1])))
    return bad, len(A)


if __name__ == "__main__":
    q = lost(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)
    print(f"{q[1]} palabras; distintas en la mezcla: {len(q[0])}")
    for t, a, b in q[0]:
        print(f"  {t:6.1f} s  «{a}» → «{b}»")
