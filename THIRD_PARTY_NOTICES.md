# Avisos de terceros
- **Ricks Clips Style Kit** (@caesarscales), licencia MIT: `cutaway/engine/motion_qa.py` adapta sus herramientas `tools/study/qa_motion.py` y `motion.py`;
  copia de consulta de sus reglas en `docs/style_kit/` con su LICENSE. El kit no está afiliado al canal Ricks Clips.
- **ZzFX** (Frank Force, https://github.com/KilledByAPixel/ZzFX), licencia MIT: `cutaway/engine/zzfx.py` es una adaptación a Python de su generador.
- **wav2vec2-base-960h** (Meta AI, https://huggingface.co/facebook/wav2vec2-base-960h), licencia Apache-2.0: modelo de la alineación forzada
  (`cutaway/engine/force_align.py`, técnica de WhisperX, https://github.com/m-bain/whisperx, BSD-2; no se usa su código).
- **@remotion/motion-blur** y **@remotion/lottie** (Remotion License) y **lottie-web** (Airbnb, MIT) en `cutaway/render`.
- Animaciones Lottie en `cutaway/render/public/lottie/`: `pulse_ring.json` es propia del canal. Cualquier animación de terceros que se añada
  debe permitir uso comercial y anotarse aquí con su autor y licencia.

## Estilo investigación (1-12-2026)
- three.js 0.170.0 — MIT — https://github.com/mrdoob/three.js
- Fuentes en `cutaway/render/public/fonts/`: Anton, Bitter, Crimson Text (SIL Open Font License 1.1, ver `OFL-*.txt`);
  DejaVu Sans Mono (licencia libre de Bitstream Vera / DejaVu, ver `LICENSE-DejaVu.txt`).

## Añadidos el 26-12-2026
- **CMUdict 0.7b** (Carnegie Mellon University, licencia BSD de 2 cláusulas) — https://github.com/cmusphinx/cmudict — pronunciación del inglés para la boca de los personajes: `cutaway/engine/data/cmudict.gz`
  (aviso completo en `cutaway/engine/data/README.md`).

## Añadidos el 12-12-2026
- **librosa** (ISC) — https://github.com/librosa/librosa — ritmo del audio en `cutaway/engine/beats.py`.
- **Rapier** (`@dimforge/rapier3d-compat`, Apache-2.0, Dimforge) — https://github.com/dimforge/rapier.js — física 3D en
  `cutaway/render/src/rapier3d.ts` (es el motor de React Three Rapier; el envoltorio de React no se usa porque el 3D es Three.js directo).
- **Lemo-Opuscar** (LemoLab; código MIT, guías CC BY-NC 4.0 con permiso para hacer vídeos propios, también comerciales) —
  https://github.com/lemomo-ai/lemo-opuscar — NO se incluye en el repo: se descarga con `scripts/dev/fetch_opuscar.sh`.
  Las notas de `cutaway/engine/opuscar.py` son nuestras. Clawd (Anthropic) y las voces de sus demos quedan excluidos.
