"""Busca en un vídeo terminado lo que el ojo nota y nadie apunta (C-72, 26-12-2026): trozos que cambian UN fotograma y vuelven (parpadeo) y cosas que aparecen o desaparecen de golpe
sin que haya corte (salto). Deja una hoja con el antes, el momento y el después de los más grandes. Muchos son normales (algo que cae deprisa, la tele que se enciende): se miran.

    python3 scripts/dev/parpadeos.py final.mp4 hoja.jpg [cuántos]
"""
import sys

import cv2
import numpy as np

W, H, B = 216, 384, 12      # se mira en pequeño (la quinta parte) y por cuadros de 12 puntos: 60 del vídeo
SIGNS = ((0, 1380, 1080, 1620), (840, 60, 1080, 240))      # el subtítulo se apaga en las pausas y el reloj de la esquina cambia cada segundo: no son saltos


def frames(path: str) -> np.ndarray:
    c, out = cv2.VideoCapture(path), []
    while True:
        ok, f = c.read()
        if not ok:
            return np.stack(out)
        out.append(cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA))


def blocks(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return cv2.resize(cv2.absdiff(a, b).max(2), (W // B, H // B), interpolation=cv2.INTER_AREA).astype(np.float32)


def spots(mask: np.ndarray, least: int) -> list[tuple[int, tuple[int, int, int, int]]]:
    k, _, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), connectivity=8); u = B * 1080 // W
    return [(int(st[j][4]), (int(st[j][0] * u), int(st[j][1] * u), int((st[j][0] + st[j][2]) * u), int((st[j][1] + st[j][3]) * u))) for j in range(1, k) if st[j][4] >= least]


def find(F: np.ndarray) -> list[tuple[str, int, int, tuple[int, int, int, int]]]:
    """[(parpadeo|salto, fotograma, cuadros, caja en puntos del vídeo de 1080)], del más grande al más pequeño."""
    n, out = len(F), []; d1 = [None] + [blocks(F[i], F[i - 1]) for i in range(1, n)]; cuts = [i for i in range(1, n) if d1[i].mean() > 26]
    near = lambda t, k: any(abs(t - c) < k for c in cuts)
    for t in range(1, n - 1):
        if not (t in cuts or t + 1 in cuts):
            m = np.minimum(d1[t], d1[t + 1]); out += [("parpadeo", t, a, q) for a, q in spots((m > 22) & (blocks(F[t + 1], F[t - 1]) < 0.35 * m), 3)]
        if 5 <= t < n - 5 and d1[t].max() >= 30 and not near(t, 5):
            still = np.maximum.reduce([blocks(F[t - 1], F[t - 3]), blocks(F[t - 1], F[t - 5]), blocks(F[t], F[t + 2]), blocks(F[t], F[t + 4])]); out += [("salto", t, a, q) for a, q in spots((d1[t] > 26) & (still < 7), 3) if not any(q[0] >= x0 and q[1] >= y0 and q[2] <= x1 and q[3] <= y1 for x0, y0, x1, y1 in SIGNS)]
    return sorted(out, key=lambda r: -r[2])


def sheet(path: str, rows: list, out: str, most: int) -> None:
    keep: list = []
    for r in rows:
        if len(keep) < most and all(abs(r[1] - k[1]) > 8 for k in keep): keep.append(r)
    c, R = cv2.VideoCapture(path), []; sw = c.get(cv2.CAP_PROP_FRAME_WIDTH) / 1080
    for kind, t, _, (x0, y0, x1, y1) in keep:
        s = max(420, min(1080, int(1.6 * max(x1 - x0, y1 - y0)))); X, Y = min(max(0, (x0 + x1) // 2 - s // 2), 1080 - s), min(max(0, (y0 + y1) // 2 - s // 2), 1920 - s); row = []
        for f in (t - 1, t, t + 1 if kind == "parpadeo" else t + 4):
            c.set(cv2.CAP_PROP_POS_FRAMES, f); _, im = c.read(); row.append(cv2.resize(im[int(Y * sw):int((Y + s) * sw), int(X * sw):int((X + s) * sw)], (230, 230), interpolation=cv2.INTER_AREA))
        b = np.hstack(row)
        for col, w in (((255, 255, 255), 5), ((0, 0, 200), 2)): cv2.putText(b, f"{kind} {t / 30:.2f}s", (6, 22), 0, 0.6, col, w)
        R.append(cv2.copyMakeBorder(b, 4, 4, 4, 4, cv2.BORDER_CONSTANT))
    while R and len(R) % 3: R.append(np.zeros_like(R[0]))
    if R: cv2.imwrite(out, np.vstack([np.hstack(R[i:i + 3]) for i in range(0, len(R), 3)]), [1, 88])


if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    rows = find(frames(sys.argv[1])); sheet(sys.argv[1], rows, sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 18)
    print(f"{sum(r[0] == 'parpadeo' for r in rows)} parpadeos y {sum(r[0] == 'salto' for r in rows)} saltos; los más grandes, en {sys.argv[2]}")
