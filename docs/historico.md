# CLAUDE.md completo hasta el 14-12-2026 (histórico)

Copia íntegra de las normas antes de adelgazarlas (Luis, 14-12-2026: ahorrar uso de Claude). Aquí siguen los análisis de los casos reales, las normas del corte transversal, la infografía y el 3D de investigación, viralidad de casos reales, nicho, partes, etc. Solo hace falta leerlo si se vuelve a los casos reales.

# Canal de desastres y supervivencias (disaster-autopilot) — guía para Claude Code

Responde a Luis en español. Proyecto: Shorts verticales en inglés sobre desastres y supervivencias reales
("how it went wrong / how they survived"), generados y publicados automáticamente con el motor heredado de ORYNAX.

## Reparto
- **NORMA DE LUIS (12-12-2026, hasta nuevo aviso): solo se renderizan vídeos de HUMOR con Earl.** Nada de casos reales (corte transversal, infografía, 3D de investigación) aunque lo pida la regla de variedad o haya prisa. No decidir el formato por cuenta propia.
- **MÁQUINA EN AUTOMÁTICO (Luis, 12-12-2026; sustituye a la pausa del 30-11):** 3 vídeos de humor con Earl al día, uno por producción
  programada (tareas «Mayday Atlas – humor HH:MM»). Publicación con **aprobación por defecto**: cada producción programa su vídeo en Buffer
  para su hora y avisa a Luis al móvil con el enlace; si Luis responde «no»/«para» antes de la hora, se borra (`buffer-delete-posts.yml`);
  si no dice nada, sale. Horas de salida (Madrid): **19:00, 21:30 y 00:00**. YouTube: Buffer gratis solo sube 2 Shorts/24 h, el 3.º va por la
  API (`youtube_via=auto`), ya funcional (credenciales del 12-12-2026). Cada producción lanza el render de SU vídeo (+1 reintento al día en total).
  Ideas de partida: `Astroman12454/nave` → `guiones/propuestos/mayday-atlas-humor/` (bot ideas_humor). Objetivos y ánimo: `nave/panel/objetivos.md`.
- **Norma de Luis (24-11-2026): no lanzar ningún render en GitHub Actions sin que Luis lo pida.** Las mejoras se prueban con la vista previa local (`cutaway.engine.preview`) y renders locales; el workflow es solo manual.
- **Excepción autorizada por Luis (24-11-2026, opción B):** la tarea programada diaria puede lanzar el render de sus **2 vídeos del día** (un vídeo de 2 partes son 2 renders; más 1 reintento al día si el QA falla). Ningún otro render sin permiso.
- Registro de casos producidos y series pendientes: `episodes/_produced.json` (no repetir casos salvo la siguiente parte de una serie).
- Este canal lo lleva **solo Claude** (sin ChatGPT): investigación, guiones con fuentes, storyboards, render, QA y publicación.
- Luis solo aprueba gastos, da permisos y crea cuentas. Trabajo **paso a paso**: un paso cada vez, el siguiente solo cuando el anterior está hecho.

## Motor común para 2 canales (Luis, 13-12-2026: «el objetivo es llevar 2 canales»)
- El motor (cutaway/ + partes de video_engine/ y publisher/) vive AQUÍ y se instala en ORYNAX (Astroman12454/YouTube-autopilot) en `motor/`
  con `python scripts/dev/install_motor.py <repo>`; ORYNAX lo actualiza solo cada día con `motor-sync.yml` (tests verdes → main).
- Lo de cada canal NO es motor: `channel.json` (marca, cuentas, hashtags, `humor.narrator` y `humor.voice`) y `episodes/`.
- Todo cambio del motor se hace aquí y debe servir a los dos canales: nada de marca ni de Earl escritos a mano; los tests que usan
  episodios de Mayday van por `cutaway/tests/refdata.py` (`ref()`, `mayday_only`), y `export_motor.py` copia esos episodios de referencia.
- ORYNAX: humor con personaje PROPIO, **Rocco el mapache** (voz Puck, elegido por Luis el 13-12-2026). **Claude produce ORYNAX** igual que
  Mayday Atlas (ChatGPT solo propone ideas en la nave). Los escenarios nuevos de ORYNAX también se construyen aquí (son motor) y llegan a
  `motor/` con la sincronización o con `install_motor.py`. Primer vídeo de prueba: cubo con Face ID (`toon_curb*`, `toon_attic*`, 13-12-2026).

## Elegir caso (norma de Luis, 27-11-2026)
- Lo que más se vuelve viral: gancho muy fuerte, accidente muy trágico (más víctimas), explicación clara y sencilla de la causa, y caso conocido en EE. UU.
  Valorar estos cuatro criterios por encima de la rotación de pilares al elegir caso (la rotación decide solo entre casos parecidos).
- Duración: mejor 50–60 s; por encima de 70 s la retención cae.

## Análisis de rendimiento (norma de Luis, 30-11-2026: contar SIEMPRE con ellos al pensar los siguientes vídeos)
- Antes de elegir caso, estilo y gancho, leer el último análisis (esta sección) y `episodes/_performance.json`. Para refrescar cifras:
  lanzar `buffer-post-metrics.yml` (solo lectura) y leer la tabla en el log del job (el artefacto no se descarga desde la nube);
  guardarlas en `_performance.json` y pasar `python -m cutaway.engine.learn`. Cada análisis nuevo se añade aquí con su fecha.
- **Análisis 30-11-2026** (13 vídeos, 2–5 días de vida, cifras de Buffer; tendencias, no conclusiones firmes):
  - Ranking total (YT+IG+TT): Deepwater Horizon 3.020 · Tham Luang 2/3 2.647 · Hyatt 1.871 · Aloha 243 1.851 · mineros de Chile 1.552 ·
    I-35W 1.509 · Tenerife 1.368 · United 232 489 · Tham Luang 3/3 445 · AF447 429 · Titanic 244 · Tham Luang 1/3 202.
  - YouTube (red principal): **corte transversal ≫ infografía** (los 5 cutaway con datos >1.000 vistas, media ~1.200; infografías 128 y 267).
  - Instagram: los dos estilos parecidos (~630 vs ~710 de media); Tenerife (infografía) tiene la mejor retención del canal (51 %).
  - Temas que funcionan: desastres famosos en EE. UU. con un hecho físico espectacular y gente dentro (explosión, techo arrancado,
    derrumbe) y rescates (Tham Luang 2, Chile). Peor: aviación contada por la causa técnica (United 232, AF447) y temas archiconocidos sin ángulo nuevo (Titanic).
  - Ganchos: mejor `ending_first` (Deepwater) y `contradiction` (Hyatt en YT, Tenerife en IG); `number` peor (AF447, I-35W). Hyatt retuvo solo 13 % en IG.
  - Duración: los de >70 s (United, I-35W, Tenerife) flojean en YouTube → 55–62 s.
  - TikTok no despega: los 7 primeros vídeos 0–4 vistas (probablemente no distribuidos); después ~270–340 (mínimo del algoritmo) y solo 4–5 s
    de visionado medio → el primer fotograma y los 2 primeros segundos deben mostrar ya el desastre ocurriendo.
  - Decisiones: ~2 de cada 3 vídeos en corte transversal; infografía solo para un dato brutal o causa que se cuenta mejor con mapas (tipo Tenerife).
    Priorizar EE. UU. + muchas víctimas + hecho físico visible + personas atrapadas o rescatadas; menos aviación técnica salvo casos muy famosos.
  - Datos que faltan: vidIQ conectado a otra cuenta (no Mayday Atlas) y sin créditos → sin retención de YouTube; sin cifras de YT de Tenerife,
    Titanic, Tham Luang 1 y 3; Damascus Titan sin cifras en ninguna red; AF447 dio error en YouTube.
- **Análisis 3-12-2026** (19 vídeos con cifras de Buffer; YouTube medido el 2-12 a las 22:55, IG/TT el 3-12; tendencias, no pruebas):
  - YouTube es **todo o nada**: 6 vídeos entre 1.023 y 1.367 vistas (Aloha, Tham Luang 2, Chile, Deepwater, Hyatt, Goldsboro; todos corte
    transversal 2D) y el resto entre 116 y 286 (United, I-35W, Silver Bridge = infografía; El Faro = corte; Quecreek y Hudson = 3D, con 5–23 h de vida).
  - Títulos de los que despegan en YT: suceso físico enorme + personas («Plane Lost Its Roof», «33 Men Were Dead», «Hydrogen Bomb Fell on North
    Carolina», «Skywalks on a Dance»). Los que no: la causa técnica o algo vago («One Half-Inch Plate», «Tiny Crack», «Throttles Only»,
    «Captain Didn't Turn Away», «One Idea Nobody Had Tried»).
  - Instagram (% del vídeo visto de media): infografía ~34 %, corte ~31 %, 3D ~25 % (Hudson 10 %, Quecreek 18 %, Fitzgerald 28 %, Ralston 46 %
    con solo 71 vistas — el primero con plano a plano). Mejores: Tenerife 51 %, Ralston 46 %, Deepwater 45 %. Peores: Hudson 10 %, Hyatt 13 %.
  - TikTok: todos atascados en 265–400 vistas (alcance = vistas: solo el grupo de prueba) y 4–8 s vistos de media; ninguno pasa al siguiente grupo.
  - Interacción casi nula: en total 9 comentarios, 9 guardados y 1 compartido en 19 vídeos; YT ~2–3 likes por 100 vistas (Hudson 4,9).
  - Hashtags: todos llevan #Shorts #TrueStory + 1–3 del caso → no hay contraste para medirlos; no explican las diferencias (#AviationDisaster
    está en el mejor y en los peores). Hora y duración (50–76 s) tampoco separan ganadores de perdedores con estos datos.
  - Decisiones: títulos de YouTube con el suceso físico y las personas (regla en EPISODE_FORMAT.md); vigilar el 3D frente al corte 2D con
    cifras de YT de ≥3 días antes de seguir solo en 3D (decide Luis); la pregunta de comentarios también dicha/escrita al final del vídeo.
- **Análisis 4-12-2026** (22 vídeos, cifras de Buffer del 4-12 a las 06:30; los del 3-12 llevan <1 día):
  - Récord de likes: Deepwater 59 (YT 26 + IG 28) · Chile 41 · Hyatt 39 · Tham Luang 2 36 · Goldsboro 34 · Ralston 28. Likes de media
    por vídeo: corte 2D ~28, 3D ~17, infografía ~14. Los 5 primeros en likes son corte transversal o rescate.
  - YouTube sigue todo o nada: 7 vídeos >1.000 vistas (Aloha, Tham Luang 2, Chile, Deepwater, Hyatt, Goldsboro y **Ralston, el primer 3D**) →
    lo que decide es el caso y el título (suceso físico enorme + personas + caso famoso en EE. UU.), no el estilo. Tasa de likes en YT ~2,5–3,3 %.
  - Comentarios y compartidos siguen casi a cero (9 comentarios en 22 vídeos).
  - Decisión: corte 2D para buscar récord de likes; caso estadounidense muy conocido, con suceso físico visible y víctimas o rescatados.
- **Análisis 5-12-2026 y corrección de `learn`** (17 vídeos con ≥3 días de vida; medianas por red; muestras pequeñas):
  - **`learn` estaba roto hasta hoy:** si un vídeo no tenía retención, puntuaba con la SUMA de visitas (BA 5390 = 744, Koepcke = 502,
    Apollo 13 = 442) y la promediaba con porcentajes. Por eso decía «investigation 161» y «stakes 251». Ahora mide cada red por separado,
    en sus unidades, solo con vídeos de ≥3 días (`tests/test_info.py::test_learn_never_mixes_units_or_young_videos`).
  - Con las cifras bien medidas, el 3D **no** es el mejor estilo en YouTube ni en Instagram: YT mediana cutaway 1.235 · infografía 124 ·
    3D 114 (n=2); IG % visto cutaway 34 % · infografía 32 % · 3D 23 % (n=2). En TikTok el 3D sale mejor (4,7 s vs 1,3 s), pero los
    cutaway incluyen los 7 primeros vídeos que TikTok no distribuyó: no es comparable. La orden «todo en 3D» la decide Luis.
  - TikTok: mediana ~4 s vistos en todos los estilos → el problema común es el primer segundo, no el estilo.
  - Fuente de cifras: **Buffer** (Luis, 5-12-2026: tiene todas las estadísticas necesarias; no usar vidIQ).

## Horario (norma de Luis, 26-11-2026): público de EE. UU.
- Publicación a las **19:00** y a las **00:00** de Madrid (1 PM y 6 PM en la costa este). Producciones automáticas a las 17:46 y 22:46;
  al decir Luis «publica», el vídeo se programa en Buffer (mode `later`) para su hora. Del 14 al 28-3-2027 todo una hora antes.
- **Límite de Buffer (1-12-2026): el plan gratuito publica como mucho 2 YouTube Shorts por canal en 24 h móviles** (límite de Buffer, no de YouTube;
  el canal está verificado). Antes de programar, contar los Shorts enviados a YouTube por Buffer en las 24 h anteriores a la hora de salida;
  si ya hay 2, YouTube fallará («daily posting limit»): mover la salida o que Luis lo suba a mano. Pasó con el Edmund Fitzgerald (3.º en 24 h).
- **Respaldo directo (Luis, 12-12-2026: «subir los vídeos directamente cuando Buffer no los consiga subir»):** `mayday-publish` con `youtube_via=auto` (por defecto) intenta Buffer y, si falla, sube con la API de YouTube (`publisher/youtube_upload.py`, secretos `YT_OAUTH_CLIENT_ID/SECRET/REFRESH_TOKEN`; `direct` = solo API; test `test_publish_fallback.py`). Desde el 2-11-2026 YouTube ya no deja en privado lo subido por proyectos sin auditar; si aun así pasara, el log lo avisa. Comprobar credenciales: `youtube-direct-check.yml` (solo lectura). **Credenciales puestas por Luis el 12-12-2026** (proyecto Google Cloud «Mayday Atlas Uploader», app OAuth en producción sin verificar, política en `PRIVACY.md`); comprobación 12-12 19:42: «listo para subir», canal Mayday Atlas. Auditoría: ya NO hace falta (revisión de la API del 2-11-2026: los vídeos de proyectos sin verificar ya no se quedan en privado); la primera subida real lo confirma (`youtube_upload` avisa si YouTube lo deja privado). El refresh token lleva además el permiso `cloud-platform` (se coló en el Playground); Luis decide dejarlo así de momento y cambiarlo solo si da problemas (pasos: quitar acceso en myaccount.google.com/connections → Playground con solo youtube.upload + youtube.readonly → nuevo `YT_OAUTH_REFRESH_TOKEN`).

## Antes de escribir y antes de renderizar (26-11-2026)
- **Aniversarios primero:** `python -m cutaway.engine.anniversary` — si un caso pending/drafted cumple años HOY o en los próximos 2 días (★),
  va antes que pillar_rotation, y el guion lo dice («Thirty-seven years ago today…»). Los casos nuevos del backlog llevan `date`.
- **Revisión visual:** `python -m cutaway.engine.preview` deja `sheet.jpg` con un fotograma por titular y la frase que suena debajo, y
  `review.json`. Mirar cada fotograma contra su frase; los errores bloquean y los avisos (cifras que no se oyen, texto al borde,
  fotograma vacío) se corrigen o se justifican antes del render.
- **Voz que actúa:** marcar `reveal: true` en la escena de la gran revelación (pausa + ritmo lento), `pace: "fast"` en la tensión y
  `pause` en el beat de un dato que debe caer solo. **Zoom desde el espacio** (`globe`) para presentar el lugar y **foto real** (`photo`,
  solo dominio público o CC con crédito) para el «así está hoy» cuando exista.
- **Ficha de publicación:** siempre con `"question"` (pregunta de opinión o dilema para los comentarios; ver EPISODE_FORMAT.md).
  En el corte transversal, dar a los personajes `mood` o `emote` en los momentos clave para que se les vea la cara.

## Errores que NO se repiten (norma de Luis, 2-12-2026: «los mismos errores se cometen muchas veces»)
**Regla de trabajo:** cuando Luis señala un error (o se repite uno), no basta con apuntarlo: se arregla la causa y se añade un
**control automático que bloquee** (validador, comprobación antes del render, QA o test) y una línea en esta lista. Antes de dar un
vídeo por bueno, repasar la lista entera.
| Error | Control que lo bloquea |
|---|---|
| Esperar renders con bucles de sondeo (gasta créditos de Claude mientras trabaja GitHub) | **Prohibido** `sleep`/bucles para esperar Actions: lanzar el job y programar una comprobación con `send_later` (cada 20 min) |
| Cambios de plano como cortes secos (14 en el Hudson; norma ≤2) y tramos quietos en planos lejanos | Inv3D: cada cambio de plano es un viaje de cámara de 0,45 s y cada plano tiene deriva + zoom lento; QA bloquea `tramo quieto` (medido: Hudson v2 0 cortes secos, 0,07 s quieto, 1,7 s por composición) |
| Planos lentos en el 3D (una escena = un plano de 6–13 s; Hudson 4,4 s de media) — norma ≤2,2 s por composición | `cutaway/engine/shots.py` planifica un corte en cada beat y como mucho cada 2 s; `review` y `run` rechazan planos >2,2 s; QA bloquea `cambio de composición` y `tramo quieto`; `tests/test_rhythm.py` |
| El 3D usaba los objetivos de movimiento de la infografía (QA permisivo) | `motion_qa`: investigation se mide como cutaway (test) |
| Cámara saliendo de un decorado cerrado (tramo negro, Quecreek) | `bounds` en mine/bridge; QA de tramos negros |
| 3.er YouTube Short en 24 h por Buffer → «daily posting limit» (Fitzgerald) | contar antes de programar (sección Horario) |
| Planos sin relación con la frase (Ralston: cañón que no parece cañón, brazo que no se ve atrapado, personaje pobre, rellenos automáticos) | Plano a plano escrito a mano (`visual.plan`, obligatorio desde 3-12-2026 en el validador); escenarios a medida ANTES del render; personaje articulado `InvFigure.ts`; hoja de planos `python -m cutaway.engine.shotsheet` revisada plano a plano y aprobada (`--approve`, ligada al episodio y a los gráficos): `launch_render.sh` no lanza sin ella |
| Render de Actions que suspende el QA de movimiento (Ralston: tramo quieto 1,47 s y 3 cortes secos) — Luis: «no debería fallar; antes de la producción asegúrate de que está todo en el motor» | `python -m cutaway.engine.preflight episodes/<id>.json`: proxy local del episodio entero + el mismo control de movimiento, dice segundo/escena/sitio de cada fallo; `launch_render.sh` no lanza sin pasarlo (`tests/test_preflight.py`) |
| Render lanzado con un cambio hecho después de la última pasada de pruebas (Ralston: el job murió en «Pruebas del motor») | Lanzar renders solo con `scripts/dev/launch_render.sh episodes/<id>.json` (pasa pytest, exige todo commiteado y en main, y entonces lanza) |
| `final.mp4` de 108 MB (acabado ink, Koepcke): GitHub rechaza >100 MB y el render falló al guardar | Mezcla con `-maxrate 8M` (`run.MAX_VIDEO_RATE`); QA bloquea >90 MB (`qa.MAX_FILE_MB`); `tests/test_preflight.py` |
| Acabado «ink» (papel con líneas detrás) — Luis: «queda fatal» | validador: `look: ink` prohibido en episodios desde el 3-12-2026 (`tests/test_validate.py`) |
| Render que suspende el QA por poco después de pasar el preflight justo (Apolo 13: proxy 2,04 s / 4,4 %, real 2,29 s / 4,6 %) | `preflight` exige un 10 % de holgura en cambio de composición, fotogramas muertos y con movimiento (`MARGIN`; `tests/test_preflight.py`) |
| Primer fotograma que no dice qué desastre es (Boston: casa + monigote diminuto; mediana ~4 s vistos en TikTok) | **Gancho fijo arriba** `hook.header` (+ `header_hi` en rojo) desde el fotograma 0 y todo el vídeo; obligatorio en corte transversal desde el 6-12-2026 (validador; `test_hook_header_fixed_on_top`) |
| Fotograma 0 del 3D blanqueado por el `flash` del primer beat y sin titular (entraba a los ~0,3 s; Andes 571) | `InvScene` con `opener`: en la primera escena el titular y la tarjeta de fecha están enteros en el fotograma 0 y el `flash` del primer beat no se aplica (comprobado con `remotion still --frame=0`) |
| Render muerto en el paso FFmpeg: `ubuntu-latest` pasó a Ubuntu 26.04 y apt no encuentra ffmpeg (Indianapolis, 10-12-2026) | `cutaway-render.yml` fijado a `runs-on: ubuntu-24.04` (`test_render_workflow_pins_runner`) |
| Mezcla de audio colgada 30 min en el render (Indianapolis, 10-12-2026): con ffmpeg 6.1 (Ubuntu 24.04) `loudnorm` sale a 192 kHz y `sidechaincompress` se bloquea | `aresample=48000` tras cada `loudnorm` de entrada + `apad=whole_dur` (`test_mix_resamples_after_loudnorm`; reproducido y probado en local: 35 s) |
| Fotogramas rotos en medio del vídeo (imagen repetida en bandas; demo 3D de dibujos, 11-12-2026): el WebGL por software con varias pestañas en paralelo | `qa.broken_frames` bloquea el QA; `run.render` repite con `--concurrency=1` si aparece alguno en un vídeo 3D (`test_broken_frames.py`) |
| Earl gigante sobre el escenario, flotando y con la valla atravesándole (humor, 11-12-2026): el formato nuevo no aplicaba las normas de tamaño del motor | Normas comunes en `world_rules.py`; en 3D de dibujos el personaje se coloca y mide con la cámara (`personOnSet`, 1,8 m, tope 1/4) y el render se para si algo flota o queda delante; en 2D tope de 1/4 y sin balanceo (`test_world_rules.py`) |
| Demo enviada sin voz: Earl dejó de hablar y parecía que se había perdido la corrección anterior (11-12-2026) | Todo trozo para Luis se hace con `python -m cutaway.engine.clip <props con voz> <voz> <salida> --frames A-B`: se niega sin tiempos por palabra, pone la voz y comprueba fotogramas rotos (`test_clip.py`). Antes de enviar, repasar que siguen TODAS las correcciones aprobadas (boca, tamaños, suelo, 3D) |
| Vídeo de humor con escenarios 3D mezclados con fondos y objetos 2D (habitación, cuna, cohete en 2D; 11-12-2026) | Validador `_toon_rules`: con un `toon_*` todo el vídeo va en 3D, sin fondos planos, sin objetos 2D del decorado (`fire_river`, `rocket`, `shark`, `gull`) y sin personaje sentado sin asiento 3D (`test_world_rules.py`) |
| Pierna de Earl «bugueada» (11-12-2026): la rodilla derecha doblaba hacia atrás al andar y la bota derecha salía deformada (punta metida hacia dentro) | Rodillas siempre hacia delante al andar/correr; la bota se dibuja una vez y se refleja con `scale(d)`; de frente, punteras hacia fuera (`test_earl_boots_are_mirrored_not_deformed`). Revisar primeros planos de pies y manos antes de enviar |
| Coche de la carretera pasando por delante de Earl en pleno vídeo (coche a Ohio, 11-12-2026): el control «nada delante» solo miraba el escenario quieto | `Toon3D.camera` simula 40 s del escenario y para el render si algo en movimiento cruza por delante del personaje |
| Escenarios 3D de dibujos pobres y con fallos físicos (coche, 11-12-2026): coches que se atravesaban (dos del mismo carril en la misma posición; camioneta de la calle cruzando el coche aparcado), cartel de Ohio con un poste sobre el asfalto, calzada de 4,2 m, fondos planos a media resolución | `Toon3D.camera()` para el render si una pieza que no es vehículo pisa una calzada o arcén (`userData.road`) o si dos piezas sólidas (`k.solid`) se atraviesan en cualquier momento de 40 s simulados; `node tools/check_sets.mjs` construye TODOS los escenarios sin navegador, y comprueba además que el personaje nunca pisa la calzada (`walk` del escenario) ni sale del encuadre en ningún plano, y `test_every_toon_set_passes_the_common_rules_without_a_browser` lo exige (pytest → `launch_render.sh`). Acabado común: niebla del color del horizonte, colinas lejanas, suelo con manchas/hierba/flores/piedras, 3D a resolución completa, coches/casas/árboles detallados. Antes de enseñar un estilo, hoja de todos los escenarios |
| Render de 10 min y creciendo (11-12-2026, Luis: «no deberían tardar más de 10 minutos, sean como sean»): MSAA 4x en WebGL por software (+60 %), la rama renders (1,1 GB) se descargaba entera en cada render (69 s) | Sin MSAA: FXAA en el sombreador final; normales del cavity a media resolución; piezas quietas fundidas por material (`mergeStatic`); el 3D se reparte en 4 Chrome separados (`run.render_split`, `CUTAWAY_PROCS`; varias pestañas en un Chrome dan fotogramas rotos, varios Chrome no); `cutaway-render.yml` guarda en renders con la API (`scripts/dev/push_renders.py`), sin clonar la rama; `test_render_stays_fast`. Medido en Actions: solo FXAA y media resolución 16,5 min; repartido en 4 Chrome 1073 s de render (PEOR que uno solo, 744 s: el WebGL por software ya usa todos los núcleos) → vuelta a un proceso + 3D «a dos» (15 imágenes/s, `ON_TWOS`) y a 810×1440 (`Q = 0.75`): en local −58 %. Guardado por API: 14 s (antes 67). Medir SIEMPRE en el runner, no solo en local. Medir siempre en local (60 fotogramas) antes de añadir un efecto 3D |
| Siempre los mismos escenarios de humor (Casa Blanca, la misma casa, el mismo salón) porque ya estaban hechos, no porque los pidiera la historia (Luis, 12-12-2026) | `validate._humor_set_rules`: un vídeo de humor no repite ningún sitio 3D (`toon_<sitio>`, variantes incluidas) de los 3 vídeos de humor anteriores; se construyen escenarios de la historia (CAPTCHA: garaje, caravana, National Mall, Despacho Oval, cocina) (`test_humor_videos_do_not_reuse_sets_from_the_last_three`) |
| Planos de detalle en negro con el zoom de choque (móvil al 1 %, 12-12-2026: la distancia se medía después de mover la cámara) y la vista previa decía «0 avisos» | `review.dark_3d`: un fotograma 3D casi negro entre titular y subtítulos es ERROR (preflight → `launch_render.sh` no lanza) (`test_review_blocks_a_black_3d_frame`); acercamientos (`crash`, `push`) solo con `insert`, nunca a Earl (`test_camera_moves_match_the_renderer_and_keep_earl_size`) |
| Escenarios a medias: solo la parte que se veía (sala sin pared de delante ni techo, bolera con paneles lisos, colinas solo delante); con los giros de cámara se veía el vacío o una pared lisa (Luis, 12-12-2026: «lo que se genere tiene que ser completo en 3D, desde el techo hasta los exteriores que se ven por la ventana») | Interiores completos (`ROOMS` → `completeRoom`: laterales con rodapié, moldura, cuadros y apliques, pared de delante con puerta y reloj, techo con luces, ventanas con hueco y cristal, patio con valla, árboles y casas, cúpula de cielo); exteriores con suelo de 1,2 km y colinas en 360°; la cámara no sale de la sala (`confine`); `voidCheck` lanza rayos desde cada plano y movimiento y para la comprobación si alguno va al vacío (`test_sets_are_complete_3d_rooms_and_surroundings` + `check_sets`) |
| Voz del humor con cortes malos y poco natural (Luis, 12-12-2026): `tighten` dejaba las pausas en 0,12 s y `acting` troceaba la voz en cada frase para meter silencio digital y cambiar el tempo por escena, cortando a 40 ms de tiempos aproximados | Humor: la respiración se le pide a la voz (`HUMOR_STYLE`) y `tighten` la conserva (0,3 s, acelera ≤1,10); `acting` no trocea ni cambia tempo en el humor (solo la pausa de la revelación) y todo empalme cae en el punto más silencioso con fundido de 12 ms (`tests/test_voice_natural.py`). Para cambiar de voz: `voice-samples.yml` deja muestras en `cutaway_out/<id>-voces/` y el episodio elige con `"voice": {"name": …}`. Luis 18:50 («silencios después de los puntos y las comas»): `pauses.py` acorta cada hueco conservando su principio y final con fundido de potencia constante (ninguno > 0,22 s), la voz se pide «sin parar en las comas» y la pausa de remate del humor es 0,3 s (`test_humor_gaps_are_shortened_smoothly`). **Voz del humor: Achird** (Luis, por orden: Achird, Fenrir, Algenib, Puck) |
| Reinstalar el motor en ORYNAX (`install_motor.py`) borraba `motor/cutaway/render/node_modules` y el render local fallaba dos veces seguidas (vídeo de Rocco, 13-12-2026) | `export_motor.py` aparta y devuelve las dependencias instaladas (`KEEP`) (`test_export_keeps_deps.py`) |
| `learn` mezclaba % de retención con sumas de visitas (decía «3D 161») | `learn` por red y en sus unidades, solo vídeos ≥3 días (`test_learn_never_mixes_units_or_young_videos`) |
| Transcripciones o informes inventados | validador: el texto debe estar tal cual en una claim |
| Guion sin protagonista / respuesta adelantada | validador: tres reglas de historia |
| Siempre los mismos fondos en el 3D (misma mesa, misma pantalla, misma vista en todos los vídeos de avión) y «50 escenarios» que eran 15 con colores cambiados | ≥50 SITIOS distintos por formato (`locations.counts()` cuenta escenarios base, no variantes): constructores a mano + escenarios en datos (`cutaway/render/tools/scen_*.py` → `src/scenarios/*.json`, piezas en `InvProps.ts`); el fondo cambia cada dos planos con sitios de la historia (lista `related`, filtrada por formato); `run`/`review` bloquean <10 sitios por vídeo; `tests/test_locations.py` exige ≥50 por formato; hoja: `python -m cutaway.engine.locsheet air` |

## Normas comunes de objetos y tamaños (Luis, 11-12-2026: «tienen que ser las mismas siempre», en TODOS los estilos)
El estilo (2D, 3D, humor) puede cambiar; estas normas no. Cifras únicas en `cutaway/engine/world_rules.py` (`tests/test_world_rules.py`):
persona de **1,8 m** y todo a escala real · una persona **≤ 1/4 del alto de pantalla** (480 px; Earl, narrador del humor, **1/3** por decisión de Luis 11-12: se acerca a la cámara) · todo lo que se apoya **toca el suelo**
(o algo apoyado); solo flota lo que vuela o flota de verdad · el personaje **no se despega** del suelo · **nada delante** del personaje que
deba taparlo. · **nada atraviesa nada** (tampoco en movimiento) · **nada que no sea un vehículo sobre la calzada o el arcén**; calzadas a tamaño real (carril de 3,5–3,7 m). Al empezar un estilo o motor nuevo, aplicarlas antes de enseñar nada a Luis.

## Humor de Earl (Luis, 11-12-2026): voz, guion y transiciones como el Short de referencia de @elrizoloco
`"format": "humor"`: de tú al espectador, remate en cada frase, 55–100 palabras, voz masculina rápida casi sin pausas, cortes secos,
subtítulos karaoke y cuenta atrás; escenarios 3D de dibujos con Earl 2D que habla. Earl elegido por Luis (11-12): versión CLASSIC (rodillas hacia delante, manos con pulgar) al 33 % del alto. En escenarios 3D Earl es **3D de dibujos** (`buildEarl3D` en `Toon3D.tsx`: misma luz, contorno y sombra que el escenario, cara que habla con la voz, se gira al andar), elegido por Luis frente al 2D integrado. Detalle en EPISODE_FORMAT.md («Estilo del humor»).
**Acabado 3D «clay» (Luis, 11-12-2026, tras comparar con el taller de ChatGPT):** sombreado suave tipo plástico, bisel proporcional en cada caja, «cavity» (cantos claros, huecos oscuros) y contorno fino; los colores no cambian (`LOOK`/`CAVITY` en `Toon3D.tsx`, test). Lo que importa es la FORMA: objetos hechos de piezas a escala real (cajones, tiradores, juntas).
**Cámara dinámica (Luis, 12-12-2026: «cambios de cámara en el mismo plano, mucho dinamismo, dopamina pura»):** cada beat puede llevar `cam`: `whip` (latigazo al entrar), `orbit`/`spin` (gira alrededor de Earl), `track`, `crane`, `dutch`, `vertigo` (dolly-zoom: Earl igual, el fondo se estira) y, solo en planos de detalle, `crash`/`push`. Con `cam` el cambio de beat es corte seco. Ninguno agranda a Earl.
**Ideas aprobadas por Luis (12-12-2026, tras analizar Shorts virales de animación):**
- ~~Empezar por el momento más loco. Siempre.~~ Desde el 14-12-2026 es una opción más de la entrada (`opening: climax_first`): ver «Experimentos del humor».
- **Efecto de sonido en cada movimiento de cámara** (whoosh en el latigazo, golpe en el zoom de choque, público…): a prueba.
- **Earl exagerado tipo dibujo animado** (estirarse y aplastarse, ojos que saltan, sudor, piernas en remolino) cuando el vídeo lo pida.
- **Gag que irrumpe** (algo inesperado entra en plano cada pocos segundos) cuando tenga sentido en la historia.
- **Personaje secundario fijo** que le lleve la contraria a Earl (con su voz).
- **Formato «¿Qué pasaría si…?»** («What if…»): la situación absurda llevada al extremo.
- **Temas de actualidad en EE. UU.** (Navidad, Super Bowl, Hacienda…).
- NO: pregunta final de dos opciones (Luis: no encaja en este estilo). Bucle perfecto y bajar a 20–25 s: desde el 14-12-2026 son opciones del banco (`ending: loop`, `length: short`; Luis: «probar 1000 cosas»).
Luis irá ajustándolo: cada ajuste se añade ahí sin perder los anteriores.

## Lema (Luis, 14-12-2026): «Hay que hacer más de lo que hace el resto para conseguir más de lo que consigue el resto.»
Análisis TODOS los días y fijarse en todos los detalles: tarea programada «Análisis diario de los canales» (07:52 Madrid) → `analisis/AAAA-MM-DD.md`
con cada vídeo, cada red y cada cifra, autopsias, lo que hacen los virales del día y cambios concretos en el banco de experimentos.

## Taller de mejora nocturno (Luis, 14-12-2026: «que el bot se vaya automejorando solo»)
Cada noche (01:37 Madrid) una tarea construye UNA mejora del motor de `mejoras/backlog.md`, detrás de un nombre (`upgrades.ts` + `spec.json`
→ `upgrades` + opción de la pieza `upgrade` del banco; el episodio la activa con `"upgrades": [...]`), con pruebas y antes/después para Luis.
Entra como experimento: la audiencia decide si se queda. Cambios grandes de aspecto (rediseñar personajes, estilo nuevo) solo con Luis.

## Experimentos del humor (Luis, 14-12-2026: «si tocamos siempre la misma tecla no vamos a cambiar nada; 6 intentos al día, repetir lo que sobresale, analizar lo que va mal»)
- Banco de variables en `cutaway/experiments.json` (motor, sirve a los dos canales): entrada, formato, final, dato real, duración, quién narra,
  mecánica de chiste, ritmo, música, tema y estilo de título, cada una con muchas opciones. **Añadir opciones nuevas cada día** que se te ocurran
  (con su `how`; `ready: false` si necesitan algo nuevo en el motor, y se construye antes de usarla).
- Cada vídeo de humor desde el 14-12-2026 lleva `"exp": {pieza: opción}` (validador: `experiments.check`, la opción se cumple de verdad en el
  guion y la ficha). Con `exp` ya NO son obligatorios en el humor: el dato real, la pregunta final, `ending_first`, protagonista/promesa ni
  55–100 palabras; la duración la marca `exp.length`. Siguen todas las normas de calidad (tamaños, escenarios completos, cortes secos, karaoke,
  tacos tapados, lo que se presente como dato real es verdad y con fuente).
- Antes de escribir un vídeo: `python -m cutaway.engine.experiments plan` → combinación propuesta. 2 de cada 3 vídeos **explotan** (lo que va
  ganando en cada pieza, cambiando solo una) y 1 de cada 3 **explora** (las opciones menos probadas). Se usa tal cual salvo que no encaje con la
  idea; entonces se cambia la idea, no el experimento.
- Medir: `python -m cutaway.engine.experiments report` (cada opción con sus vídeos y su puntuación: visitas y % visto relativos a la mediana del
  canal, solo con ≥24 h de vida). Cifras en `_performance.json` (Buffer).
- **Autopsia** de cada vídeo con puntuación < 0,5 (la mitad de la mediana): mirar el primer segundo, el título, el tema y la construcción, y apuntar
  en `_performance.json` (`autopsy`) por qué falló. Lo que sobresalga (> 1,5) se repite al día siguiente cambiando una sola pieza.

## Normas de viralidad (Luis, 3-12-2026: «haz los cambios necesarios para que tengan la mayor probabilidad de hacerse virales»)
Obligatorias desde el 3-12-2026 (Luis: «que se apliquen ya»); el validador (`_viral_rules`) y el publicador (`cutaway/engine/release_rules.py`) bloquean si no se cumplen.
Primera frase ≤10 palabras con el desastre ocurriendo (no pregunta) · última frase = pregunta para comentarios dicha en voz alta e igual a
`question` · narración ≤175 palabras · título de YouTube con suceso físico + personas (`yt_hook`), ≤70 caracteres, sin causa diminuta ·
hashtags A/B alternos (`hashtag_set`). Detalle en EPISODE_FORMAT.md («Normas de viralidad»). Elegir casos con suceso físico enorme y gente dentro.

## Tres reglas de historia (norma de Luis, 1-12-2026; obligatorias desde el 2-12-2026, el validador las exige)
1. **Primeros 5 s**: algo está pasando y hay riesgo (no un plano quieto con una pregunta).
2. **Protagonista** con nombre y una meta (`protagonist`), presentado en las 2 primeras escenas y de vuelta en las 2 últimas; mejor alguien a quien apoyar.
3. **Promesa en los primeros ~10 s y respuesta solo al final** (`promise.line` + `promise.payoff` en las 2 últimas escenas con `reveal`).
Ver EPISODE_FORMAT.md («Tres reglas de historia»). Al elegir caso, preferir los que tienen un protagonista claro (rescates, supervivientes, el que avisó y nadie le creyó).

## Partes (norma de Luis, 25-11-2026)
- Cada caso es **un vídeo de 1 parte**. Solo si la historia es excepcional, **como mucho 2 partes**; nunca 3.
- Un caso de 2 partes cuenta como **un solo vídeo** del día: la misma producción hace y renderiza las dos partes, y al publicar
  la parte 2 sale como mucho **2 horas** después de la parte 1 (mayday-publish con mode `later`, delay_minutes ≤ 120). La otra producción del día hace su propio vídeo.

## Nicho (24-11-2026)
Cinco pilares en rotación: AIRE (accidentes, aterrizajes milagrosos, vuelos desaparecidos), MAR (hundimientos, náufragos),
TIERRA (trenes, puentes, presas, minas, nuclear, derrumbes), SUPERVIVENCIA EXTREMA (montaña, selva, desierto, atrapados),
GUERRA FRÍA / casi-catástrofes militares. Fuentes preferentes: informes oficiales (NTSB, BEA, AAIB, MAIB, CSB…).
Objetivo: 2 vídeos/día al inicio, 3/día cuando el motor sea estable. Sin audio real de torre/CVR inventado; transcripciones solo con fuente.

## Marca (24-11-2026)
- Nombre: **Mayday Atlas**. Google: mayday.atlas.files@gmail.com. YouTube: @MaydayAtlasHQ. TikTok: @mayday.atlas. Instagram: @mayday.atlas.

## Estilos (norma de Luis, 25-11-2026): se alternan según la historia
- **NORMA VIGENTE (Luis, 5-12-2026; sustituye a «todo en 3D»):** el estilo depende de cada vídeo y cada vídeo prueba algo distinto.
  **Nunca 3 vídeos seguidos del mismo pilar ni del mismo estilo** (validador `_variety_rules`, desde el 6-12-2026; las partes de un caso cuentan
  como un vídeo). Cada episodio lleva `"experiment"`: qué prueba frente a los anteriores (estilo, gancho, titular fijo, duración…), y `learn` lo cruza.
  Claude lleva el canal y decide el estilo sin preguntar a Luis.
- `cutaway` (corte transversal con personajes) y `infographic` (gráficos planos + titular cinético cada 2–3 s, `kind: "info"`,
  `cutaway/render/src/InfoScene.tsx`). Cada episodio lleva `"style"`; criterio en EPISODE_FORMAT.md («Qué estilo elegir»).
- **Tercer estilo (Luis, 1-12-2026): `investigation`** — decorados 3D low-poly (Three.js, `kind: "inv"`, `InvScene.tsx` + `Inv3D.tsx`),
  titular con palabra roja, tarjeta de hora y pantallas de prueba (transcripción, informe, ficha, periódico) solo con texto de claims.
  Para misterios y casos con pistas. Render más lento que el 2D: con el repo público (runners de 4 núcleos) ≈21 s por segundo de vídeo (Quecreek 56 s → 20 min de Remotion, ~30 min el job entero); con el repo privado eran ≈42–49 s. Lanzar el render con ~40 min de margen. Ver EPISODE_FORMAT.md («Tercer estilo»).
  Registrar `style` en `_produced.json` y no repetir el mismo dos veces seguidas si el caso encaja con ambos.

## Motor de producción (24-11-2026): `cutaway/` — corte transversal 2D
- **Este es el motor del canal.** `video_engine/` queda como biblioteca heredada (voz, música, alineación Whisper) y no se usa para producir.
- Episodios: `episodes/<id>.json` (formato y recetas en `cutaway/EPISODE_FORMAT.md`; nombres válidos en `cutaway/spec.json`).
- Flujo: validar → voz Gemini (respaldo Kokoro) en una sola llamada → tiempos por palabra con Whisper → `cutaway/render` (Remotion, SVG,
  sin WebGL) → música sintetizada + mezcla −14 LUFS → QA (`cutaway/engine/qa.py`) → `final.mp4`, `contact.jpg`, `manifest.json`.
- Vista previa barata antes de gastar Actions: `python -m cutaway.engine.preview episodes/<id>.json` (mirar `sheet.jpg`).
  En la nube sin acceso a remotion.media: `REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome`. En infografía el control de movimiento
  da valores parecidos al Short de referencia (~40 % de fotogramas con movimiento local): es propio del estilo, no un fallo.
- `.github/workflows/cutaway-render.yml` es solo manual (Run workflow con la ruta del episodio) y solo cuando Luis lo autoriza; salida en la rama `renders`, `cutaway_out/<id>/`.
- ~~Acabado `"look": "ink"`~~ **prohibido desde el 3-12-2026 (Luis: queda fatal)**; se mantiene el silencio + golpe antes de cada `reveal` (30-11-2026; ver EPISODE_FORMAT.md).
- Pruebas: `python -m pytest cutaway/tests -q` (validan todos los episodios y que spec.json y el renderizador coincidan).
- Al añadir pose/vehículo/objeto/efecto: dibujarlo en `cutaway/render/src`, añadirlo a `spec.json` y a EPISODE_FORMAT.md.
- Render ≈6 s por segundo de vídeo en 2 núcleos; un episodio de 60 s ≈ 10 min de Actions en total.

## Estado de la copia
- Motor copiado de Astroman12454/YouTube-autopilot (main, 24-11-2026), sin casos, storyboards, aprobaciones ni flujos de ORYNAX.
- Identidad del canal en `channel.json` (marca, cuentas, hashtags). Python: `video_engine/channel.py` y `publisher/channel_info.py`;
  Remotion: `render3d/src/brand.ts` (un test exige que coincida). Nunca escribir la marca a mano en el código.
- Storyboards de ORYNAX solo como fixtures de regresión en `video_engine/tests/fixtures/reference_storyboards/` (no se producen).
  `preproduction/` conserva los JSON de Julia Wallace solo porque los tests los usan.
- 13 tests fallaban ya en ORYNAX antes de la copia (mismo listado); no son regresiones de este repo.
- Pendiente: paquete visual propio del nicho (la carpeta `assets/orynax` y los prefijos internos `ORYNAX_*` siguen por compatibilidad),
  secretos (GEMINI_API_KEY ya creado por Luis, sin verificar; Buffer, Cloudinary y YouTube pendientes).
- Ningún flujo se ejecuta solo: todos son `workflow_dispatch` hasta que Luis active la producción.

## Mapa
- `video_engine/` motor: `generator.py` (orquestador), `animation_director.py` (escenas vivas), `sound_design.py`,
  `motion_qa.py`, `visual_gate.py`, `retention.py` (guion/historias), `qa_score.py` (QA por niveles), `learning/` (estadísticas), `config.yaml`. Render Remotion en `video_engine/render3d/src/` (`Scene2D.tsx`,
  `Composer.tsx`, `Living.tsx`, `Board2D.tsx`). Docs: `video_engine/LIVING_SCENES.md`, `TOOLING.md`, `AV3.md`, `ACTOR2D.md` (personajes, acciones, vestuario).
- `assets/orynax/` biblioteca visual (props, fondos por capas, personajes base, UI) generada por `tools/asset_factory/`; ver `assets/orynax/README.md`. No editar SVG a mano.
- `publisher/` publicación (YouTube, Buffer, Cloudinary, aprobaciones). `storyboards/*.json`, `library/<caso>/`.
- `.github/workflows/video-engine.yml` producción diaria (cron) y pilotos (`experimental: true`).
- Salidas de render: rama `renders` (`renders_out/` = producción, `experiments/` = pilotos). No está en `main`.

## Repos añadidos (Luis, 12-12-2026)
- **librosa** → `cutaway/engine/beats.py`: cada render guarda en manifest `audio_sync` (% de cortes que caen en un golpe de la voz; informativo,
  no bloquea). `snap()` encaja cortes en golpes sin romper 0,6–2,2 s. Estudiar un Short de referencia: `python -m cutaway.engine.beats analyze ref.mp4`.
- **Rapier** (motor de React Three Rapier; usamos el motor directo porque el 3D es Three.js sin React Three Fiber) → `cutaway/render/src/rapier3d.ts`:
  `k.ups.push(physicsDrop(piezas, {seconds, start, push, spin}))` para escombros, derrumbes y caídas reales. La simulación se calcula al construir el
  escenario (determinista; cada fotograma solo lee). Las piezas no pueden acabar delante del personaje (`Toon3D.camera`). Prueba: `node tools/check_rapier.mjs`.
  OJO: ya existe `Physics.tsx` (Matter.js, 2D); no crear `physics.ts` (en macOS chocan por mayúsculas).
- **Lemo-Opuscar** → `python -m cutaway.engine.opuscar list|show <slug>`: 99 estilos, selección del canal en `opuscar.py`. Sus guías son CC BY-NC:
  NUNCA subirlas ni copiarlas al repo (público); se descargan con `scripts/dev/fetch_opuscar.sh` a `vendor/` (ignorado). Leerlas para diseñar un
  estilo o técnica nueva sí. Nunca Clawd ni las voces de sus demos.
- **Pendiente (Luis):** Blender MCP, para más adelante (necesita Blender abierto en un ordenador; encaja con el MacBook de la nave).

## Leer barato (el contexto se relee en cada turno: un archivo grande leído una vez se paga cientos de veces)
- Nunca leas enteros: `Scene2D.tsx` (65 KB), `Composer.tsx` (42 KB), `publisher/backlog_v2_storyboards.py` (64 KB),
  `music.py` (33 KB), `scene_director.py`, `generator.py`, `Board2D.tsx`, `Scene3D.tsx`, `animation_director.py`, `Living.tsx`.
  Primero `grep -n` para localizar, luego `sed -n 'A,Bp'` o Read con offset/limit del tramo que necesitas.
- Storyboards (~30 KB): extrae solo lo necesario, p. ej.
  `python3 -c "import json;d=json.load(open(F));print([s['scene_id'] for s in d['scenes']])"`.
- No abras `package-lock.json`, `node_modules/`, MP4 ni manifests completos de `renders` (usa `python3 -c`/`jq` para campos).
- Salidas de comandos: limita con `| tail -n 20`, `-q`, `--log=error`. Para vídeo, revisa hojas de contacto (1 imagen)
  en vez de muchos fotogramas sueltos.
- Una vez leído un fragmento, no lo vuelvas a leer: trabaja con lo que ya está en el contexto.

## Pruebas (no repetir lo que no ha cambiado)
- `scripts/dev/test_cached.sh` — pytest rápido + `tsc`; se salta cada parte si sus archivos no cambiaron desde la
  última pasada verde. `--force` para repetir. Lento (integración ~45 s): `scripts/dev/test_cached.sh --slow`.
- Renders completos (10–15 min) solo cuando cambia algo visual y ya pasan las pruebas; para iterar usa fotogramas
  sueltos (`npx remotion still … --frame=N`).

## Modelos y subagentes
- Tareas mecánicas (localizar código, resumir un log de Actions, listar archivos): subagente `orynax-explorer`
  o `ci-log-reader` (Haiku, solo lectura). Su informe es lo único que entra en el contexto principal.
- Arquitectura, depuración compleja, decisiones sobre vídeo o publicación: modelo principal.

## Límites
- **Repositorio PÚBLICO desde el 1-12-2026** (Luis, para que los minutos de Actions sean gratis con el render 3D). Todo lo que se sube a
  `main` y a `renders` lo puede ver cualquiera: **nunca** claves, tokens, contraseñas, correos privados ni datos personales de Luis en
  archivos o commits; las credenciales solo como secretos de Actions. Los minutos de Actions ya no limitan el número de renders, pero la
  norma de no renderizar sin permiso de Luis sigue vigente.
- No publiques, no toques `publisher/approvals/` ni MP4 aprobados, no hagas push a `renders` salvo pilotos.
- Sin servicios de pago ni credenciales en el código. **Instrucción actual de Luis (22-11-2026): las mejoras completadas del motor se integran directamente en main y se prueban después.** No publicar ni alterar vídeos aprobados sin orden explícita.
- Consumo de Claude: `scripts/dev/claude_usage_report.sh` (ccusage, local y sin red).


## Narrative Evidence Engine v2 (22-11-2026)
- Diez módulos Remotion reales en video_engine/render3d/src/NarrativeEvidence.tsx,
  conectados a Board2D.tsx, evidence_scenes.py y evidence_motion.py.
- Para los próximos storyboards, seleccionar scene.narrative_evidence con
  objective + idea + nodes + relations y afirmaciones por claim_id y fuente.
  Ver video_engine/INTERFACE.md y NARRATIVE_EVIDENCE_ARCHITECTURE.md.
- Evitar paneles sin contenido narrativo: nunca convertir board.links=[0,1]
  en relación real. El renderizador no muestra esos enlaces legacy.
- No inventar cartas, fechas, citas, rutas, planos ni conexiones históricas;
  rechazar los módulos v2 cuando no existan datos sustentados.
- La compilación y los tests de fotogramas sintéticos no sustituyen
  inspección editorial de un vídeo real antes de publicarlo.
