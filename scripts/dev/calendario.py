#!/usr/bin/env python3
"""Datos del calendario visual de Luis (30-12-2026): qué vídeo sale, cuándo y en qué red, en los dos canales.

Uso: python3 scripts/dev/calendario.py <carpeta> [--desde AAAA-MM-DD] [--logs EARL ROCCO]
Pregunta a Buffer con los flujos de solo lectura de cada repo (buffer-post-status / motor-buffer-status) y deja en la carpeta
datos.json y fotos.json (las portadas en pequeño, dentro del propio archivo: así se publican dos archivos y no cincuenta). La página se publica aparte (nota «claude/calendario-videos.md» del proyecto).
No crea, mueve ni borra nada en ninguna red. --logs: usa registros ya bajados en vez de lanzar los flujos.
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

MAD = ZoneInfo("Europe/Madrid")
HERE = os.path.dirname(os.path.abspath(__file__))
CANALES = {
    "earl": ("disaster-shorts-lab/disaster-autopilot", "buffer-post-status.yml", "episodes"),
    "rocco": ("Astroman12454/YouTube-autopilot", "motor-buffer-status.yml", "motor/episodes"),
}


def gh(*a, raw=False):
    r = subprocess.run(["gh", *a], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode()[:300])
    return r.stdout if raw else r.stdout.decode()


def contenido(repo, ruta, ref):
    return gh("api", f"repos/{repo}/contents/{ruta}?ref={ref}", "-H", "Accept: application/vnd.github.raw", raw=True)


def lanza(repo, flujo, ids):
    def ultimo():
        return gh("api", f"repos/{repo}/actions/workflows/{flujo}/runs?per_page=1", "--jq", ".workflow_runs[0].id").strip()
    for _ in range(6):
        antes = ultimo()
        gh("workflow", "run", flujo, "-R", repo, "--ref", "main", "-f", "episode=" + " ".join(ids))
        run = fin = antes
        for _ in range(60):
            time.sleep(5)
            run = ultimo()
            fin = run != antes and gh("api", f"repos/{repo}/actions/runs/{run}", "--jq", '.conclusion // ""').strip()
            if fin:
                break
        else:
            raise RuntimeError(f"{flujo}: no ha terminado")
        texto = "\n".join(x.split("\t", 2)[-1].split(" ", 1)[-1] for x in gh("run", "view", run, "-R", repo, "--log").splitlines())
        if fin == "success":
            return texto
        malo = re.search(r"^(\S+): en Buffer no aparece|releases/(\S+)\.json'", texto, re.M)   # un vídeo que nunca se publicó tumba la consulta entera: se quita y se repite
        malo = malo and (malo[1] or malo[2])
        if malo not in ids:
            break
        ids = [i for i in ids if i != malo]
    raise RuntimeError(f"{repo}: la consulta a Buffer ha fallado (no se escribe nada a medias)")


def lee(texto):
    ep, out = None, {}
    for x in texto.splitlines():
        m = re.match(r"== (\S+)", x)
        if m:
            ep = m[1]
            continue
        m = re.match(r"(instagram|tiktok|youtube) (\{.*\})", x)
        if m and ep:
            out.setdefault(ep, {})[m[1]] = json.loads(m[2])
    return out


def hora(s):
    s = re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", s.replace("Z", "+00:00"))
    return dt.datetime.fromisoformat(s).astimezone(MAD)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("carpeta")
    p.add_argument("--desde")
    p.add_argument("--logs", nargs=2)
    a = p.parse_args()
    ahora = dt.datetime.now(MAD)
    desde = a.desde or (ahora - dt.timedelta(days=3)).strftime("%Y-%m-%d")
    extra = json.load(open(os.path.join(HERE, "calendario_datos.json")))
    os.makedirs(os.path.join(a.carpeta, "fotos"), exist_ok=True)
    videos, sin_nombre = [], []
    for n, (canal, (repo, flujo, carpeta)) in enumerate(CANALES.items()):
        corte = (dt.date.fromisoformat(desde) - dt.timedelta(days=3)).isoformat()   # los de madrugada son de días antes
        prod = json.loads(contenido(repo, f"{carpeta}/_produced.json", "main"))["episodes"]
        prod = {e["id"]: e for e in (prod if isinstance(prod, list) else prod.values()) if isinstance(e, dict) and e.get("id")}
        ids = [i for i in gh("api", f"repos/{repo}/contents/cutaway_out?ref=renders", "--jq", ".[].name").split() if i >= corte and not re.search("ensayo|cine", i)]
        for ep, redes in lee(open(a.logs[n]).read() if a.logs else lanza(repo, flujo, ids)).items():
            info, fijo, sale = prod.get(ep, {}), extra["horas"].get(ep, {}), []
            for red, r in redes.items():
                cuando, estado, enlace = r.get("sentAt") or r.get("dueAt"), r.get("status"), r.get("externalLink")
                if r.get("via") == "direct":   # YouTube sin Buffer: se queda en privado con hora puesta
                    cuando, enlace = fijo.get(red) or info.get("scheduled_at"), r.get("url")
                    estado = "sent" if fijo.get("salio") else "directo"
                if r.get("error") or estado in ("error", None):
                    estado = "error"
                if cuando:
                    sale.append({"red": red, "hora": hora(cuando).isoformat(timespec="minutes"), "estado": estado, "enlace": enlace})
            if not any(s["hora"][:10] >= desde for s in sale):
                continue
            corto = re.sub(r"^\d{4}-\d\d-\d\d-|-\d\d-en$", "", ep)
            if corto not in extra["titulos"]:
                sin_nombre.append(ep)
            foto = os.path.join(a.carpeta, "fotos", ep + ".jpg")
            if not os.path.exists(foto):
                try:
                    img = contenido(repo, f"cutaway_out/{ep}/cover.jpg", "renders")
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-vf", "scale=208:-2", "-q:v", "5", foto], input=img, check=True)
                except Exception as err:   # noqa: BLE001 — sin portada, la página pone el nombre
                    print("sin portada:", ep, str(err)[:120])
            videos.append({"id": ep, "canal": canal, "titulo": extra["titulos"].get(corto, corto.replace("-", " ")),
                           "prueba": bool(info.get("prueba")), "foto": os.path.exists(foto), "sale": sale})
    for ep, cuando in extra.get("previstos", {}).items():   # hueco reservado, aún sin programar
        if any(v["id"] == ep for v in videos):
            continue
        h, corto = hora(cuando), re.sub(r"^\d{4}-\d\d-\d\d-|-\d\d-en$", "", ep)   # la hora es la de su hueco
        canal, guion = "earl", {}
        for c in ("rocco", "earl"):   # de qué canal es y en qué redes sale lo dice su guion (2-1-2027: los de Rocco salían en la columna de Earl y las pruebas, también en YouTube)
            try:
                canal, guion = c, json.loads(contenido(CANALES[c][0], f"{CANALES[c][2]}/{ep}.json", "main"))
                break
            except (RuntimeError, ValueError):
                canal = "earl"
        pronto = h - dt.timedelta(hours=3)
        horas = {"instagram": pronto, "tiktok": pronto if canal == "rocco" else h, "youtube": h}
        if guion.get("prueba") and not guion.get("a_youtube"):
            horas.pop("youtube")
        horas = {r: x for r, x in horas.items() if r in (guion.get("nets") or horas)}
        videos.append({"id": ep, "canal": canal, "titulo": extra["titulos"].get(corto, corto), "prueba": bool(guion.get("prueba")),
                       "foto": os.path.exists(os.path.join(a.carpeta, "fotos", ep + ".jpg")),
                       "sale": [{"red": r, "hora": x.isoformat(timespec="minutes"), "estado": "previsto", "enlace": None} for r, x in horas.items()]})
    videos.sort(key=lambda v: min(s["hora"] for s in v["sale"]))
    with open(os.path.join(a.carpeta, "datos.json"), "w") as f:
        json.dump({"leido": ahora.isoformat(timespec="minutes"), "desde": desde, "videos": videos}, f, ensure_ascii=False, indent=0)
    fotos = {v["id"]: "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(a.carpeta, "fotos", v["id"] + ".jpg"), "rb").read()).decode()
             for v in videos if v["foto"]}
    with open(os.path.join(a.carpeta, "fotos.json"), "w") as f:
        json.dump(fotos, f, indent=0)
    print(len(videos), "vídeos;", "sin nombre en español: " + ", ".join(sin_nombre) if sin_nombre else "todos con nombre")
    malos = [(v["id"], s["red"]) for v in videos for s in v["sale"] if s["estado"] == "error"]
    print("con error:", malos or "ninguno")


if __name__ == "__main__":
    sys.exit(main())
