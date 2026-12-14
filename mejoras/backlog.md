# Taller de mejora — lista de mejoras del motor

Luis (14-12-2026): «que el bot se vaya automejorando solo: mejores gráficos, mejores vídeos». Cada noche la tarea «Taller de mejora
nocturno» construye UNA mejora de esta lista (la primera `pendiente`, salvo que el análisis diario haya subido otra arriba), la mete detrás
de un nombre en `cutaway/render/src/upgrades.ts` + `spec.json` → `upgrades` + opción de la pieza `upgrade` de `cutaway/experiments.json`
(con `boost: true`), saca un antes/después y se lo manda a Luis. La audiencia decide: `python -m cutaway.engine.experiments report`.
Cuando una mejora gana (≥3 vídeos con puntuación media > 1,2 frente a `none`) pasa a ser lo normal (activada siempre) y se anota aquí.

Reglas: una mejora por noche · nunca rompe las normas comunes (tamaños, Earl ≤1/3, nada flota ni atraviesa, escenarios completos) ·
nada que haga el render >10 min (medir 60 fotogramas en local antes y después) · cambios grandes de aspecto (rediseñar a Earl o a Rocco,
cambiar el estilo, personajes nuevos) NO: se proponen a Luis. Quien añade ideas: el análisis diario, las producciones y Luis.

| # | Nombre (`upgrades`) | Qué es | Por qué | Estado |
|---|---|---|---|---|
| 1 | `impact_frame` | En cada remate (`reveal` o último beat de escena): 2–3 fotogramas de impacto (destello blanco, líneas de velocidad radiales, sacudida corta) | Los Shorts de animación virales marcan el chiste con un golpe visual; nuestros remates pasan sin énfasis | pendiente |
| 2 | `squash_stretch` | El personaje se estira y se aplasta como en los dibujos animados al saltar, al asustarse y en los remates (idea aprobada por Luis el 12-12) | Personaje más vivo y exagerado; idea aprobada que aún no está construida | pendiente |
| 3 | `cartoon_face` | Ojos que saltan, gotas de sudor, venas de enfado y mejillas rojas según `mood` | La cara se lee mejor en el móvil y transmite la emoción sin sonido | pendiente |
| 4 | `cam_sfx` | Efecto de sonido en cada movimiento de cámara (whoosh en `whip`, golpe en `crash`, risas o público en el remate) (idea de Luis del 12-12, «a prueba») | Ritmo y dopamina; muchos virales lo usan | pendiente |
| 5 | `hook_freeze` | Fotograma 0: congelado de 0,4 s con el titular gigante y un círculo rojo o una flecha sobre lo absurdo, luego arranca | TikTok: la gente se va a los 3–4 s; el primer segundo tiene que explicar el chiste sin sonido | pendiente |
| 6 | `pop_words` | Palabras clave del remate que saltan en grande con un emoji o pegatina (aparte del karaoke) | Refuerza el chiste para quien lo ve sin sonido | pendiente |
| 7 | `impact_particles` | Polvo, confeti, chispas o estrellitas al chocar, caer o explotar algo (con `physicsDrop` cuando haya caídas) | Escenas más ricas y físicas | pendiente |
| 8 | `rim_light` | Luz de contorno y un ligero bloom en el personaje para separarlo del fondo | Más calidad de imagen; el personaje se ve mejor en pantallas pequeñas | pendiente |
| 9 | `secondary_char` | Personaje secundario con voz propia (vecino Gary / humano de Rocco) | Pedido por Luis; **espera a que Luis apruebe el diseño** | espera a Luis |

## Arreglos vistos por el análisis diario (van directos, sin nombre de upgrade)
- [pendiente] 14-12: interior de avión (`toon_*` de cabina, vídeo de los reposabrazos, 4–13 s): media pantalla es una pared gris lisa; encuadrar asientos y pasillo.
- [pendiente] 14-12: el titular puede pisar carteles del escenario (BAGGAGE CLAIM bajo «ARMREST WAR»).
- [hecho] 14-12: fotograma 0 sin Earl ni titular (latigazo en el primer beat).
