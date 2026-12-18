# Taller de mejora — lista de mejoras del motor

Luis (14-12-2026): «que el bot se vaya automejorando solo: mejores gráficos, mejores vídeos». Cada noche la tarea «Taller de mejora
nocturno» construye UNA mejora de esta lista (la primera `pendiente`, salvo que el análisis diario haya subido otra arriba), la mete detrás
de un nombre en `cutaway/render/src/upgrades.ts` + `spec.json` → `upgrades` + opción de la pieza `upgrade` de `cutaway/experiments.json`
(con `boost: true`), saca un antes/después y se lo manda a Luis. La audiencia decide: `python -m cutaway.engine.experiments report`.
La prioridad del plan se calcula por mediana frente al carril. Para convertir una mejora en permanente se conserva el criterio del taller de al menos tres vídeos y una puntuación media superior a 1,2 frente a `none`. Anota aquí la decisión y respeta las aprobaciones de aspecto.

Reglas: una mejora por noche · nunca rompe las normas comunes (tamaños, Earl ≤1/3, nada flota ni atraviesa, escenarios completos) ·
nada que haga el render >10 min (medir 60 fotogramas en local antes y después) · cambios grandes de aspecto (rediseñar a Earl o a Rocco,
cambiar el estilo, personajes nuevos) NO: se proponen a Luis. Quien añade ideas: el análisis diario, las producciones y Luis.

| # | Nombre (`upgrades`) | Qué es | Por qué | Estado |
|---|---|---|---|---|
| 1 | `impact_frame` | En cada remate (`reveal` o último beat de escena): 2–3 fotogramas de impacto (destello blanco, líneas de velocidad radiales, sacudida corta) | Los Shorts de animación virales marcan el chiste con un golpe visual; nuestros remates pasan sin énfasis | en prueba |
| 2 | `squash_stretch` | El personaje se estira y se aplasta como en los dibujos animados al saltar, al asustarse y en los remates (idea aprobada por Luis el 12-12) | Personaje más vivo y exagerado; idea aprobada que aún no está construida | en prueba |
| 3 | `cartoon_face` | Ojos que saltan, gotas de sudor, venas de enfado y mejillas rojas según `mood` | La cara se lee mejor en el móvil y transmite la emoción sin sonido | en prueba |
| 4 | `cam_sfx` | Efecto de sonido en cada movimiento de cámara (whoosh en `whip`, golpe en `crash`, risas o público en el remate) (idea de Luis del 12-12, «a prueba») | Ritmo y dopamina; muchos virales lo usan | en prueba |
| 5 | `hook_freeze` | Fotograma 0: congelado de 0,4 s con el titular gigante y un círculo rojo o una flecha sobre lo absurdo, luego arranca | TikTok: la gente se va a los 3–4 s; el primer segundo tiene que explicar el chiste sin sonido | en prueba |
| 6 | `pop_words` | Palabras clave del remate que saltan en grande con un emoji o pegatina (aparte del karaoke) | Refuerza el chiste para quien lo ve sin sonido | en prueba |
| 7 | `impact_particles` | Polvo y estrellitas al asustarse o recibir un golpe, confeti al celebrar y chispas al señalar: ráfagas 3D de 0,7 s pegadas al protagonista, nunca en la portada ni delante de la cara | Escenas más ricas y físicas | en prueba (2026-12-18) |
| 8 | `rim_light` | Luz de contorno y un ligero bloom en el personaje para separarlo del fondo | Más calidad de imagen; el personaje se ve mejor en pantallas pequeñas | en prueba |
| 9 | `secondary_char` | Personaje secundario con voz propia (vecino Gary / humano de Rocco) | Pedido por Luis; **espera a que Luis apruebe el diseño** | espera a Luis |

En prueba significa disponible en el banco, aún sin resultados. El contorno de `rim_light` se calcula sobre el material, sin bloom. `pop_words` sustituye al karaoke en la última palabra. `cam_sfx` usa barridos y golpes. `hook_30` solo se ofrece en pruebas. La fluidez completa `smooth_30` se mide solo en local.

## Arreglos vistos por el análisis diario (van directos, sin nombre de upgrade)
- [hecho 18-12: control de plano vacío] 14-12: interior de avión (`toon_*` de cabina, vídeo de los reposabrazos, 4–13 s): media pantalla es una pared gris lisa; encuadrar asientos y pasillo.
- [hecho 18-12: titular protegido de los letreros (Codex, `cutFix`)] 14-12: el titular puede pisar carteles del escenario (BAGGAGE CLAIM bajo «ARMREST WAR»).
- [hecho] 14-12: fotograma 0 sin Earl ni titular (latigazo en el primer beat).

## Sátira de la vida en EE. UU. — escenarios y piezas que faltan (Luis, 14-12-2026)
Formato fijado (`topic: us_satire`). 50 ideas en la nave: `guiones/propuestos/mayday-atlas-humor/foco-us_satire.json`; 38 se pueden hacer
ya y 12 llevan `ready: false` hasta que exista su escenario (`sets_nuevos`). Al construir un escenario: entrada en `kit_places.json`
(+ piezas en `PROPS`), `check_sets.mjs` en verde, y poner `ready: true` en las ideas que lo esperaban. Escenarios = datos del kit (van
directos); personajes nuevos (el YouTuber millonario inventado, la mascota) se proponen a Luis antes.

Piezas del motor (por orden; casi todos los escenarios nuevos las necesitan):
| # | Nombre | Qué es | Estado |
|---|---|---|---|
| S1 | `crowd_live` | Público animado: gente de pie (no solo bloques en gradas) que salta, aplaude, levanta los brazos, hace la ola y abuchea según el beat; colores por bando | hecho 14-12 (piezas `fans`, `pro_stands`, `jumbotron`) |
| S2 | `big_stands` | Gradas profesionales de 3 pisos llenas, palcos y asientos a pie de pista (escala de pabellón/estadio, no de instituto) | hecho 14-12 (piezas `fans`, `pro_stands`, `jumbotron`) |
| S3 | `jumbotron` | Pantalla gigante con texto/imagen del propio vídeo (kiss cam, «MAKE SOME NOISE», repetición del ridículo de Earl) | hecho 14-12 (piezas `fans`, `pro_stands`, `jumbotron`) |
| S4 | `parody_kit` | Equipación de PARODIA para Earl/Rocco: camiseta con los colores del equipo y un número, ribetes y bufanda (`outfit` del gráfico mascota). Sin escudos ni nombres | hecho (2026-12-18) |
| S5 | `queue_crowd` (hecho con `fans` + `queue_rails`) | Colas largas de gente (tienda, barbacoa, entradas) que se pierden en el horizonte | pendiente |
| S6 | `phones_up` (hecho: `anim: phones`) | Público con móviles en alto grabando (festival, concierto, famoso en la calle) | pendiente |
| S7 | `stage_fx` | Humo bajo, chorros de fuego a ritmo y cañones de confeti cada 4 s (concierto y festival) | hecho (2026-12-18) |
| S8 | `fan_props` | `gear` en `fans`/`pro_stands`: manos de espuma del color del equipo, vasos y cubos de palomitas en la mano (pabellón, estadio, lucha, tailgate, NASCAR) | hecho (2026-12-18) |
| S9 | `mascot` | Mascota disfrazada de equipo (diseño propio) — **proponer a Luis** | espera a Luis |
| S10 | `youtuber_character` | «The billionaire YouTuber», famoso inventado (nunca uno real) con su equipo de cámaras — **proponer a Luis** | espera a Luis |

Escenarios nuevos (por cuántas ideas desbloquean / cuánto rinden):
| Escenario | Qué tiene | Ideas | Estado |
|---|---|---|---|
| `pro_arena` → **`toon_arena`** | Pabellón NBA: pista, gradas de 3 pisos llenas, jumbotron, asientos a pie de pista, túnel de vestuarios | Celtics, Lakers, kiss cam | hecho 14-12 |
| `pro_stadium` → **`toon_stadium`** | Estadio NFL: gradas enormes, césped, porterías, jumbotron, zona de prensa | Cowboys, Eagles, tailgate | hecho 14-12 |
| `festival_stage` | Escenario de festival en el desierto: pantalla LED, foso de público de pie, palmeras, noria al fondo | Coachella | hecho 14-12 |
| `theme_park` | Parque temático de parodia: castillo propio, montaña rusa, colas en zigzag, cartel de espera | parque temático | hecho 14-12 |
| `warehouse_club` | Almacén gigante tipo club: estanterías de 6 m, palés, puestos de muestras, carros enormes | muestras gratis | hecho 14-12 |
| `times_square` | Plaza de neones con pantallas gigantes, multitud, la bola de Nochevieja | Nochevieja | hecho 14-12 |
| `speedway` | Óvalo de carreras con coches, gradas inmensas y boxes | carrera de coches | hecho 14-12 |
| `wrestling_arena` | Ring de lucha libre con cuerdas, rampa de entrada con fuego, sillas plegables | lucha libre | hecho 14-12 |
| `tailgate_lot` | Aparcamiento del estadio con camionetas, barbacoas, toldos y banderas de parodia | tailgate | hecho 14-12 |
| `convention_hall` | Feria de cómics: stands, disfraces, colas de firmas | Comic-Con | hecho 14-12 |
| `fitness_gym` | Gimnasio comercial: máquinas, espejos, pesas, trípodes de móvil | gym bros | hecho 14-12 |
| `reality_villa` | Mansión con piscina, sofás de exterior, cámaras de reality | programa de citas | hecho 14-12 |
| `tech_store` | Tienda de tecnología minimalista de cristal con mesas de móviles | lanzamiento de móvil | hecho 14-12 |
| `graduation_stage` / `college_campus` | Escenario de graduación con birretes y campus | préstamos de estudiante | hecho 14-12 |
| `concert_arena` | Concierto en estadio con escenario y público | entradas del concierto | hecho 14-12 |
| `vegas_strip` | Avenida de casinos con neones, capilla de bodas exprés | Las Vegas | hecho 14-12 |
| `hollywood_street` | Paseo de estrellas, bus turístico, verjas de mansiones | Lakers | hecho 14-12 |
| `everglades` | Pantano con caimanes, hidrodeslizador, manglares | Florida | hecho 14-12 |
| `bbq_joint`, `boardwalk_stage`, `beach_party`, `store_doors_crowd`, `pickleball_court`, `streamer_room`, `tiny_apartment`, `festival_camp` | Mejoran ideas que ya se pueden hacer con escenarios actuales | varias | hecho 14-12 |

Hecho el 14-12 (Luis: «quiero poder hacer las 50 situaciones; faltan conciertos, festivales, discotecas, pasillos»): 28 sitios nuevos
(`toon_festival`, `festcamp`, `concert`, `club`, `clubhall`, `backstage`, `concourse`, `themepark`, `convention`, `warehouse`,
`timesquare`, `speedway`, `wrestling`, `tailgate`, `fitness`, `villa`, `techstore`, `graduation`, `vegas`, `hollywood`, `swamp`, `bbq`,
`boardwalk`, `springbreak`, `pickleball`, `streamer`, `tinyflat`, `doorbuster`) y piezas `truss_lights`, `speaker_stack`, `dj_booth`,
`dance_floor`, `disco_ball`, `neon`, `velvet_rope`, `door`, `road_case`, `rack`, `sample_stand`, `coaster`, `castle`, `queue_rails`, `ring`,
`race_car`, `canopy`, `smoker`, `net`, `ring_light`, `billboard_tower`, `gator`, `airboat`, `star_tile`, `tour_bus`, `contest_table`,
`glass_table`, `squat_rack`. Las 60 ideas de `foco-us_satire.json` están listas. Pulido incluido en la propuesta del motor. Se iluminaron `streamer` y `clubhall`, se alejó el castillo de `themepark`, se llenó la pantalla de `techstore` y se bajó el rótulo de `hollywood`.

- [en prueba 2026-12-18] `punch_sfx`: efecto de dibujos en la palabra del remate según el gesto (bocina, frenazo de disco, silbato que cae, campanita, muelle) y ba-dum-tss al final; uno cada 2 s como mucho. Punto 6 de la lista de Luis.
- [hecho 2026-12-18] Un solo cambio por vídeo en `experiments.plan` y comparación «UN SOLO CAMBIO» en `report`. Punto 5 de la lista de Luis. Falta la retención segundo a segundo: necesita el token de YouTube con `yt-analytics.readonly` (pendiente de Luis).
- [hecho 2026-12-18] Clima y hora del día en el 3D: `weather` (rain, snow, storm, wind) y `time_of_day` (sunset, night) en el beat. Retención segundo a segundo de YouTube aparcada por Luis (18-12-2026): «dejémoslo para después».
