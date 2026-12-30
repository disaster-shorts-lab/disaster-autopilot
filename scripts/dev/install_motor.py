"""Instala o actualiza el MOTOR COMÚN en el repo de otro canal (ORYNAX: Astroman12454/YouTube-autopilot).

Deja en <repo>/motor/ el motor exportado (export_motor.py) y en <repo>/.github/workflows/ sus flujos:
  motor-render.yml  (render de un episodio, mismo proceso y controles que Mayday Atlas)
  motor-publish.yml (publicar con el Buffer del canal; YouTube con respaldo directo si hay credenciales)
  motor-buffer-status.yml (comprueba si lo programado salió: solo lectura)
  motor-buffer-delete.yml (borra posts programados en el Buffer del canal: aprobación por defecto)
  motor-mover-hora.yml (cambia solo la hora de lo programado)
  motor-cambiar-video.yml (cambia solo el vídeo de lo programado: ni el texto ni la hora)
  motor-pruebas-auto.yml (vídeos de prueba solo IG + TikTok, sin Claude)
  motor-sync.yml    (trae cada día la última versión del motor desde Mayday Atlas, pasa los tests y la integra)
No toca nada fuera de motor/ ni los flujos propios del canal. channel.json y episodes/ del canal se crean solo si no existen.
Uso: python scripts/dev/install_motor.py <ruta_repo_canal>
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "dev"))
from export_motor import export  # noqa: E402

PATHS = ("cutaway/", "episodes/", "scripts/", "publisher/", "channel.json")


def motorize(wf: str, name: str, group: str) -> str:
    """Adapta un flujo de Mayday Atlas para que trabaje dentro de motor/."""
    wf = re.sub(r"^name: .*$", f"name: {name}", wf, count=1, flags=re.M)
    wf = wf.replace("group: cutaway-render", f"group: {group}").replace("group: mayday-publish", f"group: {group}")
    wf = re.sub(r"(\n    runs-on: [^\n]+\n)", r"\1    defaults:\n      run:\n        working-directory: motor\n", wf)   # todos los trabajos del flujo (el render se reparte en varios, 26-12-2026)
    wf = wf.replace("working-directory: cutaway/render", "working-directory: motor/cutaway/render").replace("./.github/workflows/cambiar-video.yml", "./.github/workflows/motor-cambiar-video.yml")
    for p in ("cutaway/requirements.txt", "cutaway/requirements-align.txt", "cutaway/render/package-lock.json"):
        wf = wf.replace(f"\n            {p}", f"\n            motor/{p}").replace(f": {p}", f": motor/{p}").replace(f"'{p}'", f"'motor/{p}'")
    wf = wf.replace("-- 'episodes/*.json'", "-- 'episodes/*.json' | sed 's#^motor/##'").replace("git diff --name-only --diff-filter=AM HEAD~1 HEAD -- 'episodes",
                                                                                          "git diff --name-only --diff-filter=AM HEAD~1 HEAD -- 'motor/episodes")
    wf = wf.replace('git config user.name "mayday-bot"', 'git config user.name "motor-bot"')
    # pasos que cambian de rama (renders) trabajan en la raíz del repo, no en motor/
    wf = re.sub(r"(- name: Guardar el resultado en la rama renders\n(\s+)if: always\(\)\n)", r"\1\2working-directory: ${{ github.workspace }}\n", wf)
    return wf


MARK = ("hashFiles('cutaway/**', 'publisher/**', 'scripts/**', 'channel.json')", "hashFiles('motor/cutaway/**', 'motor/publisher/**', 'motor/scripts/**', 'motor/channel.json')")   # la huella del motor que ya ha pasado las pruebas (pruebas-motor.yml)


def motorize_all(wf: str, name: str) -> str:
    """Flujos de varios trabajos (producción automática): todos trabajan en motor/ y llaman a los flujos motor-*."""
    wf = wf.replace(*MARK).replace('paths: ["cutaway/**", "publisher/**", "scripts/**", "channel.json"]', 'paths: ["motor/cutaway/**", "motor/publisher/**", "motor/scripts/**", "motor/channel.json"]').replace("group: pruebas-motor", "group: motor-pruebas")
    wf = re.sub(r"^name: .*$", f"name: {name}", wf, count=1, flags=re.M)
    wf = wf.replace("./.github/workflows/cutaway-render.yml", "./.github/workflows/motor-render.yml")
    wf = wf.replace("./.github/workflows/mayday-publish.yml", "./.github/workflows/motor-publish.yml")
    wf = wf.replace('git config user.name "mayday-bot"', 'git config user.name "motor-bot"')
    # rutas de la caché y carpetas de trabajo: van desde la raíz del repo, no desde motor/ (25-12-2026: las pruebas de Rocco fallaban siempre al
    # preparar Python —«No file matched cutaway/requirements.txt»— y ningún vídeo suyo se podía programar solo)
    wf = wf.replace("working-directory: cutaway/render", "working-directory: motor/cutaway/render")
    for p in ("cutaway/requirements.txt", "cutaway/requirements-align.txt", "cutaway/render/package-lock.json"):
        wf = wf.replace(f"\n            {p}", f"\n            motor/{p}").replace(f"path: {p}", f"path: motor/{p}").replace(f"'{p}'", f"'motor/{p}'")
    wf = re.sub(r"\npermissions:", "\ndefaults:\n  run:\n    working-directory: motor\n\npermissions:", wf, count=1)
    return wf


SYNC = """name: Motor - Actualizar desde Mayday Atlas

# Trae la última versión del MOTOR COMÚN (render, voz, validador, QA, publicación) desde el repo de Mayday Atlas,
# pasa los tests del motor con los episodios de ESTE canal y, si todo está verde, la integra en main.
# Lo propio del canal (motor/channel.json, motor/episodes/) nunca se toca.
on:
  schedule:
    - cron: "17 5 * * *"
  workflow_dispatch:
    inputs:
      force:
        description: "true = actualizar aunque haya una producción en marcha"
        default: "false"

permissions:
  contents: write
  actions: write   # para lanzar motor-pruebas.yml al acabar: lo que sube este flujo no la enciende solo

concurrency:
  group: motor-sync
  cancel-in-progress: false

jobs:
  sync:
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      # 20-12-2026: una sincronización a mitad de una producción cambió los gráficos y su hoja de planos aprobada dejó de valer
      - name: No actualizar con una producción en marcha
        id: busy
        run: |
          if [ "${{ inputs.force }}" != "true" ] && [ -f motor/scripts/dev/prod_busy.py ] && ! python3 motor/scripts/dev/prod_busy.py motor/episodes/_produced.json; then
            echo "skip=1" >> "$GITHUB_OUTPUT"; echo "::notice::Producción en marcha: el motor se actualiza en la siguiente pasada"
          fi
      - name: Motor de Mayday Atlas (repo público)
        if: steps.busy.outputs.skip != '1'
        run: git clone --depth 1 https://github.com/disaster-shorts-lab/disaster-autopilot /tmp/motor-src
      - uses: actions/setup-python@v5
        if: steps.busy.outputs.skip != '1'
        with:
          python-version: "3.12"
      - name: FFmpeg
        if: steps.busy.outputs.skip != '1'
        run: |
          sudo rm -f /var/lib/man-db/auto-update
          sudo apt-get update -q && sudo apt-get install -y -q --no-install-recommends ffmpeg
      - name: Exportar el motor a motor/
        if: steps.busy.outputs.skip != '1'
        run: python /tmp/motor-src/scripts/dev/install_motor.py "$GITHUB_WORKSPACE"
      - name: Dependencias
        if: steps.busy.outputs.skip != '1'
        working-directory: motor
        run: pip install -q -r cutaway/requirements.txt
      - name: Tests del motor con los episodios de este canal
        if: steps.busy.outputs.skip != '1'
        working-directory: motor
        run: pip install -q pytest-xdist && python -m pytest cutaway/tests -q -n 4 -p no:cacheprovider
      - name: Integrar en main
        if: steps.busy.outputs.skip != '1'
        run: |
          git add -A motor
          # el token de Actions no puede cambiar flujos (15-12-2026: «refusing to allow a GitHub App to create or update workflow»):
          # el motor se integra igual y los flujos motor-*.yml cambiados se avisan para instalarlos a mano (install_motor.py)
          if ! git diff --quiet -- .github/workflows; then echo "::warning::Flujos motor-*.yml cambiados en el motor: instálalos a mano con scripts/dev/install_motor.py"; git checkout -q -- .github/workflows; fi
          git diff --cached --quiet && { echo "El motor ya estaba al día"; exit 0; }
          git config user.name "motor-bot"; git config user.email "actions@users.noreply.github.com"
          git commit -qm "Motor: actualizado a $(cat motor/MOTOR_VERSION)"
          # las pruebas y las cifras escriben en main a la vez (15-12-2026: dos sincronizaciones perdidas por un push cruzado)
          bash motor/scripts/dev/git_save.sh "no se pudo integrar el motor en main"   # mezcla los estados JSON por estructura y sale de un rebase atascado
      - name: Pruebas completas de esta versión (una vez; los vídeos ya no las repiten)
        if: steps.busy.outputs.skip != '1'
        continue-on-error: true
        env:
          GH_TOKEN: ${{ github.token }}
        run: gh workflow run motor-pruebas.yml --ref main
"""


def install(repo: Path) -> None:
    motor = repo / "motor"
    motor.mkdir(parents=True, exist_ok=True)
    export(motor)
    (motor / "episodes" / "releases").mkdir(parents=True, exist_ok=True)
    prod = motor / "episodes" / "_produced.json"
    if not prod.exists():
        prod.write_text(json.dumps({"episodes": []}, indent=1) + "\n")
    wfd = repo / ".github" / "workflows"
    wfd.mkdir(parents=True, exist_ok=True)
    src = ROOT / ".github" / "workflows"
    (wfd / "motor-render.yml").write_text(motorize((src / "cutaway-render.yml").read_text(), "Motor - Render episodes", "motor-render"))
    (wfd / "motor-publish.yml").write_text(motorize((src / "mayday-publish.yml").read_text(), "Motor - Publicar episodio", "motor-publish"))
    (wfd / "motor-sync.yml").write_text(SYNC)
    (wfd / "motor-auto-produce.yml").write_text(motorize_all((src / "auto-produce.yml").read_text(), "Motor - Producción automática (render → QA → Buffer)").replace("gh workflow run mover-hora.yml", "gh workflow run motor-mover-hora.yml"))
    (wfd / "motor-previas.yml").write_text(motorize_all((src / "previas.yml").read_text(), "Motor - Vistas previas (hoja de fotos y vídeo a media calidad)"))
    (wfd / "motor-lanzar-lote.yml").write_text(motorize_all((src / "lanzar-lote.yml").read_text(), "Motor - Lanzar el lote del día (voz nueva a las 09:00)"))   # 28-12-2026: antes se copiaba a mano
    # repo privado: los minutos de Actions cuentan; se confirma poco después de cada salida (18:00, 20:30 y 23:00 de Madrid) y por la mañana
    conf = motorize_all((src / "auto-confirm.yml").read_text(), "Motor - Confirmar que los vídeos salieron")
    conf = conf.replace('    - cron: "7,37 * * * *"', '    - cron: "20 7,17,22 * * *"\n    - cron: "50 19 * * *"')
    (wfd / "motor-auto-confirm.yml").write_text(conf)
    # pruebas automáticas solo IG + TikTok a las 13:00, 15:00 y 17:00 (encargo de Luis, 14-12-2026). Repo privado: menos crons
    # (cada 30 min en la franja; el hueco se empieza hasta 2 h 50 min antes, así que el retraso de GitHub no lo deja sin hacer)
    tl = motorize_all((src / "pruebas-auto.yml").read_text(), "Motor - Pruebas automáticas (IG + TikTok, sin Claude)")
    tl = tl.replace('    - cron: "7,27,47 8-16 * * *"', '    - cron: "10,40 8-16 * * *"').replace("group: pruebas-auto", "group: motor-pruebas-auto")
    (wfd / "motor-pruebas-auto.yml").write_text(tl)
    # borrar lo programado cuando Luis dice «no» antes de la salida (aprobación por defecto en los dos canales, 13-12-2026)
    (wfd / "motor-buffer-status.yml").write_text(motorize((src / "buffer-post-status.yml").read_text(), "Motor - Estado en Buffer (solo lectura)", "motor-buffer-status"))
    (wfd / "motor-buffer-delete.yml").write_text(motorize((src / "buffer-delete-posts.yml").read_text(), "Motor - Borrar posts de Buffer", "motor-buffer-delete"))
    (wfd / "motor-cambiar-video.yml").write_text(motorize((src / "cambiar-video.yml").read_text(), "Motor - Cambiar el vídeo de lo programado (Buffer)", "motor-cambiar-video"))   # 29-12-2026
    (wfd / "motor-mover-hora.yml").write_text(motorize((src / "mover-hora.yml").read_text(), "Motor - Mover la hora de lo programado (Buffer)", "motor-mover-hora"))   # 29-12-2026
    (wfd / "motor-pruebas.yml").write_text(motorize_all((src / "pruebas-motor.yml").read_text(), "Motor - Pruebas (una vez por versión)"))   # 29-12-2026
    (wfd / "motor-voz.yml").write_text(motorize((src / "voz.yml").read_text(), "Motor - Voz por adelantado (sin render ni publicación)", "motor-voz"))
    if not (motor / "channel.json").exists():
        print("AVISO: falta motor/channel.json (identidad del canal): créalo antes de producir")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    install(Path(sys.argv[1]).resolve())
    print("motor instalado en", Path(sys.argv[1]).resolve() / "motor")
