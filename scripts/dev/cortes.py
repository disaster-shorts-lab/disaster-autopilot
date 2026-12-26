"""Los cuatro primeros fotogramas de cada plano (0, 1, 2 y 4) en una hoja: ahí se esconden los fallos que duran una décima, como las rayas que quedaban del plano de antes (26-12-2026).

    python3 scripts/dev/cortes.py final.mp4 props.json hoja.jpg [ancho de cada foto]
"""
import json
import sys

import cv2
import numpy as np


def main() -> None:
    video, props, out = sys.argv[1:4]; w = int(sys.argv[4]) if len(sys.argv) > 4 else 150; d = json.load(open(props, encoding="utf-8")); fps = d.get("fps", 30); cuts = []
    for s in d["scenes"]:
        cuts += [int(round(s["start"] + float(b.get("at", 0)) * fps)) for b in s["visual"].get("beats") or [{"at": 0}]]
    cap = cv2.VideoCapture(video); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); rows = []
    for c in cuts:
        row = []
        for k in (0, 1, 2, 4):
            cap.set(cv2.CAP_PROP_POS_FRAMES, min(n - 1, c + k)); ok, i = cap.read()
            if not ok:
                i = np.zeros((1920, 1080, 3), np.uint8)
            h = i.shape[0]; i = i[int(0.2 * h):int(0.86 * h)]; i = cv2.resize(i, (w, int(w * i.shape[0] / i.shape[1])), interpolation=cv2.INTER_AREA); cv2.putText(i, str(c + k), (3, 12), 0, 0.38, (0, 0, 255), 1); row.append(i)
        r = np.hstack(row); r[:, -3:] = (0, 255, 255); rows.append(r)
    while len(rows) % 3:
        rows.append(np.zeros_like(rows[0]))
    sheet = np.vstack([np.hstack(rows[i:i + 3]) for i in range(0, len(rows), 3)]); cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 86]); print(f"{len(cuts)} planos en {out}")


if __name__ == "__main__":
    main()
