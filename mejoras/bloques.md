# Mejora continua del motor por bloques

Luis (20-12-2026, 22:26): «divide todo lo que estamos haciendo en bloques y que cada hora salte un aviso automático para seguir
mejorándolo todo, sin que yo tenga que estar detrás; cuando se acaben las partes, nueva revisión, partes nuevas y a aplicarlas otra vez».

La tarea programada «Mejora del motor por bloques» se despierta cada hora, coge UNA tarea de esta lista, la hace, la comprueba, la sube
y lo apunta aquí. Este archivo es la memoria entre ejecuciones: cada sesión empieza de cero y solo sabe lo que pone aquí y en `CLAUDE.md`.

## Candado
<!-- Una sola línea. La ejecución que empieza escribe «LIBRE
     al acabar la deja en «LIBRE». Un «EN CURSO» de hace más de 90 min se considera caído y se puede pisar. -->
LIBRE · 25-12 23:45: los 12 vídeos del 26 están cerrados en los dos `_lote.json`, cada uno con su commit fijo (Earl `39c3c55`, Rocco `22d99e1`): el motor puede seguir cambiando sin afectarles. No tocar esos dos `_lote.json` ni los 12 guiones del 26. Sesión del aspecto de serie: una mejora cada vez, enseñada a Luis.

## Ramas en espera
<!-- Cambios de gráficos terminados que no se pudieron subir a main porque había una producción en marcha (`prod_busy.py` = 1).
     Formato: `taller/<nombre>` · qué es · fecha. La siguiente ejecución con las producciones libres las sube ANTES de empezar nada. -->
(ninguna)

## Cómo se elige la tarea
1. Primero, las «Ramas en espera» (si las producciones están libres).
2. Después, la primera tarea `[ ]` del bloque que toca. Los bloques rotan: el que toca es el siguiente al de la última línea del «Diario»
   (B1 → B2 → … → B10 → B1). Si ese bloque no tiene tareas `[ ]`, el siguiente que tenga.
3. Si hay una producción en marcha, se elige una tarea que no toque gráficos (bloques B7–B10, o auditoría/medición de cualquier bloque) o se
   deja el cambio en una rama `taller/<nombre>` apuntada arriba.
4. Antes de hacer una tarea: `grep` en `CLAUDE.md` y en el código por si ya existe. Si ya está hecha, se marca `[x] ya estaba` y se pasa a la
   siguiente (no cuenta como trabajo de esa hora).
5. Si una tarea es demasiado grande para una hora, se parte: se hace el primer trozo y se añaden los demás como tareas nuevas debajo.
6. Tareas que cambian el aspecto de Earl/Rocco, un estilo o añaden personajes: detrás de un nombre en `upgrades` con `ready: false`,
   antes/después a Luis y `[?] espera a Luis`. Nunca se activan solas.

Marcas: `[ ]` pendiente · `[x] AAAA-MM-DD qué se hizo` · `[~] a medias: qué falta` · `[?] espera a Luis` · `[-] descartada: por qué`.

## Ciclo 1 (empieza el 20-12-2026)

### B1 · Aspecto de dibujos animados (`Toon3D.tsx` → `INK_GLSL`, pase final, materiales, luz)
- [ ] (revisión 21-12) **De noche las caras quedan casi negras** (botón rojo, escena del cambio de guardia): luz de relleno/contraluz en los personajes con `time_of_day: night` para que la cara se lea en el móvil.
- [ ] Auditoría con fotogramas reales de los 3 últimos renders de cada canal: dónde el personaje y el fondo no parecen del mismo dibujo (materiales «plástico», brillos, sombras grises). Lista corta aquí debajo y arreglar el peor.
- [ ] Paleta de serie de dibujos: revisar la saturación y el contraste por escenario (interiores apagados, exteriores lavados) y unificar con una corrección de color por tipo de sitio.
- [ ] Luz de dibujos: contraluz y sombra de color en el personaje en todos los escenarios, no solo en los que ya lo llevan; comprobar de noche y en interiores oscuros.
- [ ] Líneas interiores en la cara y en la ropa de Earl y Rocco (arrugas, costuras) que se lean en el móvil sin ensuciar.

### B2 · Personajes y actuación (`Natural.ts`, `Acting.ts`, `ClayArms.ts`, `ClayEyes.ts`, `ClaySpeech.ts`, `gestures.py`)
- [x] 2026-12-21 (fallo señalado por Luis) personajes encimados: `keepApart`, `stackedBehind`, alias `gary` → `secondary`, nunca muñeco plano en 3D, `validate._who_rules`. Antes/después enviado.
- [ ] (revisión 21-12) Figurante justo detrás de un protagonista que ANDA (muro gigante del botón rojo): hoy solo se ocultan cuando está parado; usar el punto de llegada del recorrido.
- [ ] (revisión 21-12) El vecino con `phone`/`drink` se gira de perfil dando la espalda a Earl (cubículo): que los gestos de brazos hacia delante giren hacia el otro personaje.
- [ ] Hoja de planos: en escenas con dos personajes o con `walk`/`path`/`sit`, añadir un fotograma de CADA plano (también los `extra` que parte `shots.py`) y el último fotograma de la escena; el fallo del pasillo solo se veía en el 2.º plano.
- [ ] Control automático en `check_sets.mjs`/`review`: medir en cada plano la distancia en pantalla entre las cabezas de los dos personajes principales y bloquear si se solapan.
- [ ] El acompañante que llega andando (`path`) se queda medio de espaldas en el plano siguiente (pasillo del gimnasio): al llegar, girarlo hacia el protagonista (`faceTurn`).
- [ ] Sentado junto a una mesa del escenario: la silla de Earl aparece delante de la mesa, de cara a cámara; sentarlo EN una silla libre del sitio cuando la haya.
- [ ] (de `viral_gap`) **Huecos donde solo se ve la acción**: los virales contados van a 1,8 palabras/s porque callan mientras pasa el gag; nosotros hablamos sin parar a 2,85. Campo de beat `"hold": 0.6–1.5` (silencio con la acción y el efecto de sonido, sin narración) en `timeline.py` + voz, y usarlo en el remate visual de cada escena.
- [ ] Labios: comprobar fotograma a fotograma la sincronía boca–voz en 2 episodios (Earl y Rocco) y corregir desfases o bocas que se quedan abiertas en los silencios.
- [ ] Ciclo de andar y correr de dibujos (rebote, brazos, pies que no patinan sobre el suelo) en `walk`/`run` y en los desplazamientos entre marcas.
- [ ] Anticipación y exageración en las acciones grandes (saltar, caerse, salir corriendo, susto): preparación antes y rebote después.
- [ ] Reparto y figurantes: que los secundarios que escuchan reaccionen al remate (risa, susto, mirar al protagonista) y no se queden en bucle.

### B3 · Escenarios (`KitSets.ts`, `kit_places.json`, `Dressing.ts`, `Ground.ts`, `ClaySky.ts`, `check_sets.mjs`)
- [ ] Pasar todos los escenarios por los extremos de cámara (`orbit`/`spin` ±0,55 rad, `whip`, `track`) y sacar la lista de los que enseñan hueco, borde o vacío; arreglar los 5 peores. Repetir la tarea hasta que no quede ninguno.
- [ ] Que `check_sets.mjs` falle solo cuando un escenario enseña vacío en un extremo de cámara (control automático, para que no vuelva a pasar).
- [ ] Fondo vivo: gente y cosas que hacen algo detrás (coches que pasan, pájaros, gente que camina, pantallas que cambian) en los 10 escenarios más usados.
- [ ] Clima y hora del día por historia (lluvia, nieve, atardecer, noche) aplicables a cualquier exterior desde el guion.
- [ ] Interiores: lo que se ve por ventanas y puertas (calle, jardín, pasillo) en todas las salas del kit.

### B4 · Cámara y montaje (`shots.py`, `timeline.py`, `Transitions.tsx`, `transitions.py`)
- [x] 2026-12-21 (de `viral_gap`) **Cámara quieta**, 1.ª parte: `validate.advice(ep)` (avisos que no bloquean) avisa si > 60 % de los beats 3D lleva `cam`, con cuántos sobran y en cuáles quitarla primero; sale en los avisos de la vista previa (`review`) y el prompt de las pruebas pide la mitad de los beats sin `cam`. Hoy lo dispara todo guion que no sea recreación (91–100 %).
- [ ] **Cámara quieta**, 2.ª parte (gráficos; necesita mirar fotogramas seguidos y probar con Rocco): comprobar que un beat sin `cam` no queda muerto (deriva suave de la cámara) con el mismo episodio con y sin `cam` en la mitad de los beats; antes/después a Luis.
- [ ] **Cámara quieta**, 3.ª parte: cuando la 2.ª esté comprobada, que `testlane.autofix` quite solo el `cam` sobrante en las pruebas (mismo orden que propone `advice`) y medir el % visto de TikTok con y sin.
- [ ] (de `viral_gap`) **Primeros planos en producción**: 0 % frente a 19–48 %. Hoy `camera: closeup`/`cam: face` es solo de pruebas (Luis, 15-12). Preparar antes/después con un plano de reacción a la cara en el remate y [?] preguntar a Luis si pasa a YouTube.
- [x] 2026-12-21 protagonista con la cámara de su plano (personWorld) y parejas con margen para el track y los brazos (pairWorld). (revisión 21-12) **Personaje cortado por el borde** en planos laterales (`extra`): Earl a medias en «UNDER A LASAGNA» (lotería) y Gary en «YOUR WALLET SAYS YES» (botón rojo). Encuadrar a los DOS personajes en todos los planos que parte `shots.py`, también cuando andan.
- [~] 2026-12-21 plano y contraplano con `says` (talkFocus); falta plano de reacción en el remate. Planos de reacción y contraplanos automáticos cuando habla un secundario o cae un remate.
- [ ] Zoom con golpe en la palabra del remate, sincronizado con el efecto de sonido.
- [ ] Buscar segundos muertos: medir en 5 renders cuánto pasa sin cambio de plano ni acción y poner un control en `validate.py` (norma de Luis: la pantalla nunca quieta).
- [ ] Variedad: que un vídeo no repita el mismo movimiento de cámara ni la misma transición dos veces seguidas.

### B5 · Lo que se narra se ve (`Stage3D.ts`, `stages.json`, `Cartoon.ts`)
- [ ] Repasar los 10 últimos guiones: lista de acciones que se narraron y no se vieron en pantalla; construir las 3 más repetidas como `stages`. **Lista ya medida (21-12, 16 guiones, `validate._unseen_actions`):** despertarse 5, coger/robar 5, gritar 2, beber 2, esconderse 2, pagar 1, comer 1, abrazar 1, llamar 1. Las dos primeras ya tienen pose (`lie`/`stand_up`, `grab`): lo que falta es un `stage: wake_up` (tumbado → se incorpora → mira alrededor) y que `grab` coja un objeto del sitio (gráficos: necesita producciones libres y probar con Rocco).
- [ ] Objetos en la mano y uso de objetos (comer, beber, móvil, volante, micrófono) bien agarrados, sin flotar ni atravesar.
- [x] 2026-12-21 `validate.advice` avisa (sin bloquear, máx. 4 por guion, también en recreaciones) de 24 verbos de la vida diaria narrados en una escena 3D que ningún beat enseña (tabla `validate._SEEN`), con el arreglo exacto; sale en la vista previa (`review`). De paso: el aviso de cámara leía `graphics` en vez de `graphic` (no veía las poses de movimiento).
- [ ] Que las pruebas automáticas se corrijan solas con ese aviso: `testlane.autofix` pone la pose que propone `_SEEN` en el beat cuya frase (`on`) lleva el verbo, cuando ese beat tiene una pose de hablar (`talk`/`stand`/`point`).
- [ ] Añadir al análisis diario cuántos avisos de «acción narrada sin verse» llevaba cada vídeo publicado y cruzarlo con el % visto.

### B6 · Fluidez y coste del render (`coste-visual.yml`, `validate.SMOOTH_MAX_WORDS`, render por trozos)
- [x] 2026-12-21 **Medido por partes** con herramienta nueva `python -m cutaway.engine.pass_cost <props.json>` (no toca `src`: copia, cronometra y borra). Vídeo del gimnasio (21-12, 127 palabras), 3 tramos, máquina local de 2 núcleos, ms por fotograma DIBUJADO: pase final 236 · captura de Remotion 202 · color 159 · sombras 56 · normales 41 · resplandor 12 = **705**. Un fotograma repetido (3D «a dos») cuesta solo la captura (~200). Lo nuevo frente al 20-12: (1) el pase final ya es lo más caro (tinta 2.ª tanda, nitidez, desenfoque); (2) el color cuesta lo mismo con 460.000 que con 1.000.000 de triángulos → lo que cuesta son los PÍXELES (810 × 1440 con 4–8 luces), no la geometría; (3) `gl.finish()` no espera en Chrome: las medidas antiguas con él no valen, hay que leer 1 píxel. **Ojo:** ese vídeo tardó 849,7 s de render en GitHub (tope ~600).
- [ ] **Pase final (236 ms, 33 %)**: `inkEdge` reconstruye la distancia 5 veces por píxel con una matriz 4×4 (`dist3`) y `cartoon`/`dof`/`rayLight` la vuelven a pedir. Guardar la distancia lineal UNA vez (canal libre o textura pequeña) y reutilizarla; medir con `pass_cost` y comparar imagen píxel a píxel (misma imagen o se descarta). Gráficos: producciones libres y probar con Rocco.
- [ ] **Captura (202 ms en TODOS los fotogramas, también los repetidos)**: en un vídeo «a dos» son ~1/3 del render. Probar con `pass_cost`: captura en PNG/JPEG a otra calidad, `--scale`, lienzo 3D sin `preserveDrawingBuffer`, y si Remotion puede saltarse el pantallazo cuando nada cambió (ni rótulos ni subtítulos). Calidad final idéntica o se descarta.
- [ ] **Color (159 ms, no depende de los triángulos)**: medir con `pass_cost` el mismo plano con 4 y con 8 luces (las 3 lámparas de `lightDarkRoom`, focos de fiesta): si cada luz cuesta > 10 ms, fundir las de relleno en una sola hemisférica con el mismo aspecto.
- [ ] **Vídeos de > 110 palabras fuera de tiempo**: el del gimnasio (127 palabras, 42 s) tardó 849,7 s (14 min). Con las cifras de arriba, calcular en `validate`/`preflight` el render estimado (dibujados × coste + repetidos × captura, × factor del runner) y avisar antes de lanzar si pasa de 10 min.
- [ ] Añadir `pass_cost` a `coste-visual.yml` (entrada `partes: true`) para tener las mismas cifras EN EL RUNNER de GitHub (4 núcleos), no solo en local.
- [ ] Render por trozos en varios jobs en paralelo y unión sin costura, para dar 30 imágenes/s a los vídeos de más de 110 palabras dentro de los ~10 min.
- [ ] Caché de lo que no cambia entre fotogramas (fondo lejano, sombras fijas, texturas).

### B7 · Sonido (`sfx2.py`, mezcla, voz, música)
- [ ] Escuchar/medir 3 renders: niveles de voz, efectos y música (LUFS, ducking); corregir lo que tape la voz o suene flojo.
- [ ] Ambiente por escenario (estadio, calle, oficina, bosque, discoteca) debajo de la voz en todos los sitios del kit.
- [ ] Efectos pegados a la acción que se ve (pasos, puertas, golpes, caídas), no solo a los movimientos de cámara.

### B8 · Gancho, portada, títulos y subtítulos (`packaging.py`, `InfoScene.tsx`, `experiments.json`)
- [ ] (revisión 21-12) **Titular encima del letrero del sitio** en los 3 vídeos («MY LIFE» sobre DELI GROCERY, «CHA-CHA» sobre DR. FINE, sobre CEO, CAFETERIA, POLICE, VAULT, SERENITY SPA): el letrero asoma por debajo de la placa. Bajar el letrero del kit fuera de la zona del titular o taparlo del todo cuando coinciden; control en `review` (texto del sitio dentro de la caja del titular).
- [ ] (revisión 21-12) Dos rótulos en la misma franja (sello + VS, o con `timecard`) se pisarían: repartirlos o rechazarlo en `validate._look_rules`.
- [ ] Primer segundo: mirar el fotograma 0 y el de 1 s de los 10 últimos vídeos; ¿se entiende sin sonido?; arreglar el patrón que más falle.
- [ ] Subtítulos: tamaño, zona segura de TikTok/Reels/Shorts y que nunca tapen la cara ni la acción.
- [ ] Final en bucle: que el último plano enlace con el primero.
- [ ] Portada: variantes automáticas y elegir la de más contraste y cara más expresiva.

### B9 · Robustez y limpieza del código (`validate.py`, `qa`, `docs/errores.md`, pruebas)
- [x] 2026-12-20 repasada la tabla (100 filas): 3 controles nuevos en `test_errores_controles.py` (listas de reparto iguales en 4 sitios; `dutch` en exteriores del kit se cambia solo en las pruebas; el render usa el commit revisado). Siguen sin control: esperar Actions con `sleep` (fila 1), `motor-sync` con `pull --rebase` (15-12, vive en ORYNAX), relanzado de pruebas solo con `busy` en el flujo (15-12) y fotograma 0 del 3D de casos reales (formato parado).
- [ ] Controles que faltan de `docs/errores.md`: prueba de texto de `install_motor.py`/`motor-sync` (integra solo `motor/` y reintenta con `pull --rebase`), de `pruebas-auto.yml` (relanzar solo con `busy`) y que ningún script/flujo nuevo espere Actions con bucles de `sleep`.
- [ ] `validate`: avisar (no bloquear) de `cam: dutch` en exteriores del kit también en los guiones de YouTube, con el arreglo (`orbit`/`track`).
- [ ] Código duplicado o sistemas que se pisan en `cutaway/render/src` (dos sitios que deciden la misma cosa): lista y unificar el peor.
- [x] 2026-12-20 19 runs en rojo en 7 días (Earl). Producción: 4 por QA (18-12 ×2 «cambio de composición»/duración; 20-12 ×2 «1 fotograma roto» de la transición `blink`) y 1 por hoja de planos (main se movió): los tres ya estaban arreglados (filas del 19 y 20-12 de `errores.md`); los 2 de «Publicar» del 20-12 son la puerta del QA haciendo su trabajo. **Sin arreglar hasta hoy:** guardado de estado atascado por conflicto en `_testlane.json` (19-12) → `git_save.sh` + `json_merge.py`. Pruebas 14–17-12: 5 `record` en rojo = pruebas rechazadas (aviso), no fallo.
- [x] 2026-12-20 (Luis: «que se aplique en todo») `git_save.sh` en `trends-daily`, `viral-analyze` y `viral-weekly` (antes perdían el cambio EN SILENCIO tras 3 intentos) y en el `motor-sync` de ORYNAX (`install_motor.py`); `auto-confirm` ya falla en voz alta al 5.º intento; control `test_every_workflow_that_saves_to_main_cannot_get_stuck_or_fail_silently` (ningún push a main fuera de `git_save.sh` o de un bucle con aviso).
- [ ] ORYNAX: instalar los flujos cambiados (`python scripts/dev/install_motor.py <repo>`) para que `motor-pruebas-auto.yml` use `git_save.sh`, y repetir allí el repaso de runs en rojo (necesita acceso al repo).
- [ ] Que el job `record` de las pruebas no salga en rojo cuando solo apunta una prueba rechazada que se va a corregir sola (ensucia la lista de fallos y esconde los de verdad).
- [ ] Tiempo de las pruebas (`pytest`, `tsc`, `check_sets`): si pasan de 5 min, acelerarlas sin quitar controles.

### B10 · Datos → cambios (`episodes/_performance.json`, `experiments.py`, `ideas/virales/`)
- [x] 2026-12-20 informe de Earl (ORYNAX sin acceso): **nada que retirar ni ganador claro**. Ninguna opción tiene ≥ 4 vídeos medidos claramente peor. Motivo de fondo: YouTube da ~1.000 visitas a casi todo (la mitad de los vídeos entre 880 y 1.040; se paran a las ~24 h) y TikTok ~240–260: las visitas son el reparto inicial, no una señal. Los índices bajos de `loop` (0,52, n=2), `mix quiet`, `places many` y `hook_freeze` son vídeos de 24–48 h aún creciendo + el megaclub (305), no la opción. El informe ya marca la franja de ruido y «CIFRA PLANA» (`experiments.spread`).
- [ ] Mismo informe en ORYNAX cuando la ejecución tenga acceso a su repo.
- [x] 2026-12-21 producción se puntúa con el % visto (cada red frente a su mediana; `experiments._target_values`), con vuelta a las visitas si no hay % visto. **Corregido el mismo día:** solo con el % visto ganaban los cortos por aritmética (en TikTok se ven 3–6 s dure lo que dure); ahora cada red puntúa con la media de % visto y segundos vistos. Con eso corto = medio = 1,00 y largo 0,93: la duración NO decide. Queda como pista (n pequeño): tercera persona 0,74 frente a segunda 1,00.
- [ ] Con 3+ vídeos más por opción, revisar si se confirma que la tercera persona retiene menos que la segunda.
- [ ] Comparar a la MISMA edad: guardar en `_performance.json` la cifra a las 48 h (del `history`) y puntuar con ella, para que un vídeo de 25 h no parezca peor que uno de 7 días.
- [?] APLAZADO por Luis (20-12, 23:59: «déjalo para después»): regenerar el token de YouTube con `yt-analytics.readonly`. No volver a pedírselo; se trabaja con el % visto de Instagram y TikTok.
- [x] 2026-12-21 herramienta `python -m cutaway.engine.viral_gap` (11 fichas). Frente a los virales CONTADOS: duración ×0,30 (17 s vs 59 s), palabras/s ×1,62 (2,85 vs 1,76), plano 1,6 s vs 3,4 s, cámara quieta 3 % vs 50 %, primeros planos 0 % vs 19 %. Frente a los MUDOS (15–22 s, sin narrador): primeros planos 0 % vs 48 %. Tareas nuevas en B4, B2 y B8.
- [ ] Añadir la tabla de `viral_gap` al análisis diario (`daily_report`) una vez por semana y falta por medir: texto en pantalla (palabras de titular por plano) frente a las fichas.
- [ ] Autopsia visual del peor vídeo de la semana de cada canal: qué se ve feo o confuso → tarea nueva en su bloque.

## Cuando se acaba un ciclo
Cuando no quede ninguna tarea `[ ]` (las `[?]` no cuentan), la ejecución de esa hora NO mejora nada: hace la **revisión nueva**:
1. Renderiza en local hojas de contacto de los últimos vídeos de los dos canales y mira fotogramas SEGUIDOS de cada bloque.
2. Lee `_performance.json`, `experiments report`, `docs/errores.md` y las fichas de virales nuevas.
3. Mueve el ciclo terminado a `mejoras/ciclos/ciclo-N.md` (resumen de 10 líneas: qué se hizo, qué funcionó) y escribe aquí el
   «Ciclo N+1» con 3–5 tareas concretas por bloque, de mayor a menor impacto. Puede añadir, partir o quitar bloques.
4. Manda a Luis el resumen del ciclo y la lista nueva.

## Diario (una línea por ejecución, la más nueva abajo; se guardan las últimas 60)
<!-- AAAA-MM-DD HH:MM · Bn · tarea · resultado (subido a main / rama taller/x / descartado / nada que hacer) · commit -->
- 2026-12-20 22:40 · — · se crea la lista de bloques (ciclo 1) · subido a main
- 2026-12-20 23:35 · B9 · errores sin control automático (se saltó B1–B8: esta ejecución no tenía acceso a ORYNAX para `prod_busy`/pruebas con Rocco, así que nada de gráficos) · subido a main; **sin lanzar `motor-sync`** (sin acceso): lo recogerá la sincronización diaria · ver commit «B9: controles de errores»
- 2026-12-20 23:42 · B10 · experiments report (Earl) · nada que retirar; el informe marca la franja de ruido y la cifra plana · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B10: franja de ruido»
- 2026-12-20 23:48 · B10 · cifra objetivo de producción = % visto · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B10: producción se puntúa con el % visto»
- 2026-12-20 23:52 · B9 · fallos de producción de 7 días · lo repetido ya estaba arreglado; arreglado el guardado de estado atascado (`git_save.sh` + `json_merge.py`) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B9: guardado de estado»
- 2026-12-20 23:58 · B9 · `git_save.sh` en todos los flujos que guardan en main · subido a main; en ORYNAX falta instalar los flujos (sin acceso) · ver commit «B9: guardado robusto en todos los flujos»
- 2026-12-21 00:12 · B10 · comparación con virales (`viral_gap`) + corrección de la cifra de retención (ya no premia a los cortos) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B10: viral_gap»
- 2026-12-21 00:48 · B2/B3 · fallo de Luis: dos personajes uno encima de otro (3 causas) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «Personajes que no se pisan»
- 2026-12-21 01:10 · B1/B4/B8 · revisión plano a plano de los 3 vídeos del día (197 fotogramas) · arreglados rótulos sobre el personaje, impacto de noche, mueble que atraviesa y figurantes pegados; 6 tareas nuevas · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «Revisión de los vídeos del día»
- 2026-12-21 02:40 · B3 · (chat de Luis) cámara en los extremos del giro: cabina del avión, ático, árbol de la calle; control en check_sets · subido a main
- 2026-12-21 03:20 · B3 · (chat de Luis) suelo de delante con detalle según el tipo de suelo, en todos los escenarios · subido a main
- 2026-12-21 03:30 · B4 · cámara quieta, 1.ª parte: aviso no bloqueante en `validate.advice` + vista previa + prompt de las pruebas (sin tocar gráficos: esta ejecución no tenía acceso a ORYNAX ni a la nave; `PARAR` no se pudo mirar) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B4: aviso de cámara quieta»
- 2026-12-21 05:35 · B5 · aviso de acción narrada que no se ve (24 verbos, `validate.advice`) + arreglo del aviso de cámara (`graphic`) · sin tocar gráficos (esta ejecución no tenía acceso a ORYNAX ni a la nave; `PARAR` no se pudo mirar; el candado de las 03:14 se había quedado puesto) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B5: acción narrada sin verse»
- 2026-12-21 07:50 · B6 · coste del render por partes: herramienta `pass_cost` + cifras (pase final 236, captura 202, color 159, sombras 56, normales 41 ms) y 5 tareas nuevas en B6 · sin tocar gráficos (sin acceso a ORYNAX ni a la nave; `PARAR` no se pudo mirar) · subido a main (sin `motor-sync`: sin acceso a ORYNAX) · ver commit «B6: coste por partes»
- 2026-12-21 08:50 · B3 · (chat de Luis) humo sin borde de tinta; suelo de delante según el suelo real · subido a main
- 2026-12-21 09:30 · B3 · (chat de Luis) tablas de las casas sin aros; peli en la pantalla del autocine · subido a main
- 2026-12-21 (sesión manual, B3): aparcamientos (centro comercial, estadio, tailgate, autocine) con tema propio de relleno: coches, carritos, farolas y gente.
- 2026-12-21 (sesión manual, B7 sonido): conversaciones con voces distintas: `says` dentro de la escena (frase en estilo directo con la voz y la boca del personaje), rechazo desde el 22-12 del diálogo contado de alguien en plano y de dos que hablen con la misma voz.
- 2026-12-21 (sesión manual, B4 cámara): cámara de base quieta (quitada la deriva de poseCamera que deslizaba el suelo bajo personajes parados); voz del burlón a Sadachbia en los dos canales.
- 2026-12-21 (sesión manual, B6 fluidez): temblores en el tronco y no en el cuerpo entero (pies quietos), cámara en mano solo 0,7 s al empezar el susto; medido con 25 poses sin cámara.
- 2026-12-21 (sesión manual, B5 acciones): pies que pisan al andar/correr (gaitLegs + flatFoot + legsToTravel); medido con tools/foot_skate.mjs: de ~1,4 m/s de patinazo a 0.
- 2026-12-21 (sesión manual, B2 personajes): gestos sostenidos con deriva y peso (hold) y giro de los gestos hacia delante limitado a 0,95 rad (el acompañante enseñaba la nuca).
- 2026-12-21 (sesión manual, B6 fluidez): llegada de un recorrido mezclada desde la zancada (settle) y codos relajados en reposo (relaxArms).
- 2026-12-21 (sesión manual, B4 cámara): personaje encuadrado con la cámara de su propio plano (laterales); reverencia que vuelve a subir.
- 2026-12-21 (sesión manual, B4 cámara): parejas con margen para el track y brazos en alto; tope de giro sin forzar el sentido.
- 2026-12-21 (sesión manual, B4 cámara): plano y contraplano automáticos en las conversaciones con `says`.
- 2026-12-21 (sesión manual, B2 personajes): propuesta de aspecto `cast_v2` (ojos, flequillo, ropa redondeada, camiseta de Earl), inactiva hasta que Luis la apruebe.
- 2026-12-21 (sesión manual, B2 personajes): cast_v2 aprobado y puesto de norma; propuesta body_v2 (cuerpos) inactiva hasta que Luis la apruebe.
- 2026-12-21 (sesión manual, B2 personajes): body_v2 aprobado por Luis y puesto de norma.
- 21-12-2026 15:50 · propuesta `hero_body` (cuerpo de Earl, Rocco y Gary) detrás de su nombre, sin activar; imagen antes/después enviada a Luis. 574 pruebas verdes.
- 21-12-2026 20:00 · Norma de Luis: todo lo narrado se ve (validate._seen_rules: un beat por frase y verbos enseñados) y nunca datos reales (fact none fijado, opciones retiradas, validate._no_facts); desde el 22-12. push_renders sube con git los archivos de >25 MB.
- 21-12-2026 16:00 · `hero_body` = NORMA (Luis 15:39); calidad de codificación: captura JPEG 95 %, intermedio CRF 12, final CRF 16 slow 10 Mb/s; propuesta `hd_3d` (3D a 1080×1920) sin activar. 575 pruebas, check_sets 0.
- 21-12-2026 16:10 · `hd_3d` = NORMA (Luis 15:57): 3D a 1080×1920, efectos en píxeles de referencia; producciones adelantadas 1 h (3 h 29 min antes de cada salida). 576 pruebas, check_sets 0.
- 21-12-2026 17:00 · vídeo de la discoteca (idea de Luis): pantalón manchado, clench, waddle, fx stink con moscas y gente tapándose la nariz, drop tp, sitios clubloo y pantsad, sonidos.
- 21-12-2026 20:40 · Papá Noel (idea de Luis): reparto `santa`, gorro `santa`, renos, trineo, chimenea, elfos y sitios xmasden/santayard/elfcourt; auto-produce publica desde el commit revisado. Vídeo santa-burglar para el 22-12 a las 19:00.
- 22-12-2026 · Multitudes que actúan (`crowd`: dance/cheer/chant/stare/laugh/point/clap/panic/follow/lift/sit_around/lineup, Crowd3D.ts), subirse a cosas (`ride: truck|bar|table`), sitio `toon_lineup` y control `_crowd_rules` (Luis: «dice que se sube a una camioneta y no se sube»).
- 2026-12-22 10:40 · a mano · grupos de hasta 24 (`crowd`) con personajes del reparto con detalle, pose y cara por acto (Luis: «no monigotes iguales») · subido a main · 5b478fd
- 2026-12-22 10:12 · a mano · acciones a medida para los guiones de prueba (Luis: «hay que crearlo todo para cada guion»): stages pickleball, tip_screen, doorbell, microwave y eating_contest ampliado; pala en la mano; control `_boss_rules`; el plano de detalle ya no oculta su pieza · subido a main
- 2026-12-22 11:20 · a mano · grupos con papeles por sitio, ritmo propio y sentados mirando a la mesa (Luis 09:45/09:55) · subido a main · 9f2a827
- 2026-12-22 11:55 · a mano · grupos en clase/boda/restaurante/gimnasio, sin espaldas a cámara, rueda solo en toon_lineup · subido a main · a0f0df7
- 2026-12-22 12:30 · a mano · grupo continuo entre beats y respingo con caídas/gritos/takes · subido a main · fbdca63
- 2026-12-22 13:05 · a mano · grupos que miran a Earl y charlan entre ellos · subido a main · e10ee8d
- 2026-12-22 10:55 · a mano · pista de pickleball reglamentaria (`pickleball_court`, `toon_pickleball` rehecho) y cola de `tip_screen` con `crowd` (Luis: «no parece una pista de pickleball», «que la gente sea como los cambios de antes») · subido a main
- 2026-12-22 13:40 · a mano · pósteres de pared según el sitio (adiós barras que parecían gráficas) · subido a main · 66c621c
- 2026-12-22 11:55 · a mano · repaso fotograma a fotograma de las pruebas (Luis): acciones `email`, `bank_teller`, `sponsor`; microondas con `crowd`; concurso de comer en plano `two` · subido a main
- 2026-12-22 14:20 · a mano · baile por parejas y grupo en sitios pequeños sin espaldas a cámara · subido a main · 15367a5
- 2026-12-22 16:55 · a mano · Nochevieja en Times Square (idea de Luis): armadura casera original `outfit armor`, vuelo `fly` con chorros y zumbido, azotea `toon_nyeroof` con `ball: drop`, `prop: duct_tape`; episodio lanzado para las 21:30 · subido a main
- 2026-12-24 22:50 · a mano (B1, B2, B5) · acabado de serie de dibujos (Luis, 20:08): `cel_look` de norma, luz de estudio propia para el reparto, manos con dedos, brazos y piernas de una pieza, gags dibujados (esqueleto, alma, hielo, vapor), nubes y humo de dibujo, gente de fondo con dedos · normas en NORMAS.md, apartado 14
- 2026-12-24 23:20 · a mano (B2, B3, B5) · repaso de los 12 vídeos del 25-12 con el acabado de serie: cola y orejas de mapache que actúan, brazos cruzados de verdad, barbas con mechones, cabezas que nunca se meten una en otra (`Heads.ts`), nada atraviesa el cubo ni la bola de ropa, uniformes enteros, gorros y vehículos con línea de personaje
- 2026-12-25 00:40 · a mano (B2, B3, B4) · segunda tanda del acabado de serie: fondos pintados con luz de ventana (`Paint.ts`), suelos de interior y tarimas, cortinas con pliegues, zapatos y patas, orejas, coleta y melena, humo y fuego de dibujo, línea sin dientes · normas en NORMAS.md, apartado 14
- 2026-12-25 07:50 · a mano (B1, B2, B3, B4) · tercera y cuarta tanda del acabado de serie, unidas con el repaso plano a plano de los 12 vídeos: gente de los sitios y de las acciones con el reparto, manos y objetos, actuación con variedad (`Attitudes.ts`), cortes que cambian de tamaño y van a lo que pasa al lado (`Named.starFor`), paredes con vida (`WallLife.ts`, `WallArt.ts`), noche por las ventanas, tiendas que venden lo suyo, uniformes de cocinero, capitán y ejército (`Suits.TOPS`), bigote de una pieza; en los 12 guiones del 25-12, cada frase con el sitio que la otra sesión había hecho para ella (45 planos) · 1052 pruebas, los 350 interiores mirados uno a uno y un vídeo entero montado en local (1219 fotogramas, ninguno roto; 1,6 s por fotograma y proceso) · normas en NORMAS.md, apartados 14, 16 y 17
- 2026-12-25 21:10 · a mano (B1, B2, B3, B4, B5) · día entero con cómo se ve todo (Luis, 10:18: cielo, nubes, sol, luna, suelos, fondos, objetos, acciones, transiciones): cielo y tiempo dibujados, transiciones, veinte sitios y veinte muebles rehechos, 40 objetos de mano, 41 comidas que se comen del plato, doce asientos, gente metida en la cama, calle con vida, noche con luz de luna y farolas, la hora y el tiempo que dice la frase, casas con techo y ventanas de casa, y el móvil de cerca vivo (beat `phone`, `PhoneHand.ts`, `Avatar.ts`) · subido a main y a Rocco
- 2026-12-25 23:20 · a mano (sonido, Luis: «mejorar la parte de audio, música, sonidos y todo eso») · Música que sigue la historia y golpes de orquesta (`score.py`; 9 piezas y 12 golpes nuevos, `compose_comedy2.py`), ambiente de cada sitio (`ambience.py`, `sfx_lib/amb/`; antes todos sonaban a viento), mezcla para el altavoz del móvil con ninguna palabra tapada (`mixdown.py`). NORMAS §21. Pruebas: 1178 y 947 (Rocco). Oído de Gemini: `--places`, `--stings`, `--loose`, `--ab`, `--bank --blind`; de uno en uno, que de dos en dos aún confunde los cortos. Pendiente: efectos sueltos de Lumina que no se reconocen (Kenney y ESC-50 CC0 ya localizados) y volver a escuchar la última tanda de ambientes cuando haya cuota.
- 2026-12-25 23:45 · a mano (organización diaria, los 12 vídeos del 26): ~190 sitios, 60 piezas y 20 objetos de mano nuevos (`Pieces10.ts`, `Pieces11.ts`, `Props26.ts`), gente de verdad como parte del sitio (`actor`), falda que cae sobre las piernas (`Skirt.ts`), postura `hands_up`, una sola luna por vídeo (`Kin.moonPhase`), sin «¡puf!» falso, ambiente de perrera. Repaso en movimiento con vídeos proxy a baja resolución (`Qr` 0,42: 10 min por vídeo; dos a la vez con `CUTAWAY_CONCURRENCY=1`, con más se acaba la memoria). NORMAS §20.
- 2026-12-26 03:20 · a mano (B1, B2, B3, sonido; Luis: «haz todos los arreglos que puedas, ahora que es de noche») · Cuatro arreglos cortos; boca y actuación por la voz (`Natural.ts`, `foley.voice_hits`); 55 objetos de mano nuevos (`Props28`→`Props29.ts` y anteriores); el móvil en la mano enseña y hace sonar lo que dice la frase (`PhoneArt.ts`, `engine/phone.py`); **se ve lo que se dice** (`Named.ts`, `Framing.ts`): el segundo plano va a lo que nombra la frase, entero y a su lado en todos los ángulos, y empuja y tira tocando; gorro del oficio (`engine/roles.py`); rótulo `choice` (A o B con cuenta atrás); nada de cuadros en una bodega; de noche los muebles no cambian de color a la mitad. NORMAS §22 a §24. Repasados frase a frase los 12 guiones del 26 y otros 13 de Navidad. Pruebas: 1232 y 982 (Rocco). Para quien trae ramas: los objetos nuevos van en listas aparte, unir no choca.
- 2026-12-26 03:30 · a mano (vídeo de la barbacoa del domingo 27, idea de Luis; en revisión, sin programar) · diez vecinos con cara propia y Miss Loretta con voz, 25 sitios `toon_ck*`, `Pieces12.ts`, `Props28.ts`, dos piezas de música (`barbacoa`, `entierro`), la música que se para como un disco, la foto con destello, retratos de Earl y de los vecinos, y la vista previa animada (`scripts/dev/animatica.py`: el vídeo entero con voz provisional, sin gastar). De paso, para todos los vídeos: lo que se lleva con las dos manos también se mueve, la mano de consuelo va al hombro de cada cual, el afro cabe bajo los sombreros, falda sin picos, camiseta sin ranura y nube de cambio de ropa más corta. Normas en `NORMAS.md` §25.
- 2026-12-26 05:20 · a mano (sonido y encuadre; Luis: «haz todos los arreglos que puedas, ahora que es de noche») · Efectos sueltos con grabaciones de dominio público elegidas con un reconocedor de sonidos local (`docs/sonidos.md`, `scripts/dev/build_takes.py`; 63 sonidos, 25 nuevos), **se oye lo que se dice** (`engine/heard.py`), sin soplido en cada titular (`sfx.quiet_titles`), acento del remate que varía; **nadie con la cara partida por el borde** (`Framing.wholeFaces`/`cutFaces`). A ciegas, solo la pista de efectos de cuatro vídeos: antes 6,1, ahora 7,1 (Gemini, dos tandas, 16 votos cada uno; `oido.py --ab-fx`). Mirados un fotograma por frase de los 12 guiones del 26 y de la barbacoa con el antes al lado. Probado y descartado: que el cartel de la pared se corra en cada plano para no quedar detrás de su cabeza (en casi ningún sitio hay hueco, y un cartel que cambia de sitio se nota). NORMAS §21 y §26
- 2026-12-26 07:15 · a mano (repaso en movimiento de cuatro vídeos enteros; Luis: «haz todos los arreglos que puedas, ahora que es de noche») · **Los objetos son siempre los mismos** (`TrueThings.ts`, NORMAS §27): lo que está en el suelo no se mueve, descansa en su base y la mano llega hasta él; lo grande se recoge con las dos manos (`Hold2.liftBoth`); a otro se lo quita de las manos; lo que lleva no se estira con el brazo. Sin estelas sueltas recién cortado el plano ni cruzando un primer plano; linterna que alumbra hacia donde corre; salpicadura de agua (`Splash.ts`); nube de pensar limpia. Sonido: soplido de corte con movimiento, golpe de corte grabado, tapa, sartén y pastillas grabadas, todos igual de fuertes. Herramienta `scripts/dev/cortes.py`. Las pruebas ya no salen a la red. Pruebas: 1321 y 1063 (Rocco).
- 2026-12-26 07:45 · a mano · Lo que nadie recogería del suelo (comida, bebida, micro, trofeo) sale de detrás de la espalda (`Hold2.pullFromBack`, lista `FROM_FLOOR` también en `foley.py`), con las dos manos si es grande y su «pop»; la caja de pizza abierta ya no tapa la boca. Visto en tres guiones reales que usan `grab` (camioneta del estadio, regalo de la abuela, concurso de perritos). Pruebas: 1325 y 1065 (Rocco).
- 2026-12-26 08:20 · a mano · **Usar lo que lleva** (`"pose": "use"` + `prop`, `Tools.ts`): 19 herramientas con su recorrido, sus manos, su cuerpo y su sonido (escoba, aspiradora, pala, bate, golf, soplahojas, taladro, pesas, regadera, esponja, desatascador, llave, mando, abanico, caña, paraguas, cepillo de dientes, portátil, videojuego). El control de guiones lo pide cuando la frase lo dice (desde el 28-12) y rechaza `use` sin herramienta; en el buscador (`catalogo.USE_IS`). La barbacoa entera, mirada en movimiento con el motor de las 07:45: 0 saltos. Pruebas: 1334 y 1073 (Rocco).
- 2026-12-26 12:30 · a mano (C-74 a C-77 y C-83 de la lista del 25; Luis eligió dejar el acabado actual en C-81) · **El vídeo entero, ensayado sin dibujarlo** en ~25 s (`engine/ensayo.py`, `render/tools/ensayo.mjs`; NORMAS §28): cámara, caras, cuerpos contra muebles y lo que sale de golpe; en producción va con el control final y solo avisa. En 29 vídeos: saltos de cámara 9 → 0, tirones pequeños 102 → 40 (los que quedan son finales de carrera y entradas de plano), cuerpos dentro de muebles 18 → 4, cosas que desaparecen a mitad de plano 5 → 0. El encuadre se decide **una vez por plano**, así que sale igual aunque el vídeo se reparta en varias máquinas (comprobado empezando en cuatro sitios distintos). Al saltar salta el personaje, no la casa; con dos personas la mesa va detrás; tumbado en una cama se ve la cama; carta y nevera sin tirón y más grandes. Color medido como se ve (`color_qa.py`), palabras que se pierden en la mezcla (`scripts/dev/entiende.py`: 3-5 de 970) y guion en ocho tiempos para el carril de prueba (`format.eight_beats`).
- 2026-12-26 13:20 · a mano (chat de vídeos diarios) · **Vídeos a su hora y sin destellos**: cada vídeo se dibuja en cuatro máquinas a la vez (unos 25 min; antes 60–90 y el límite de una hora cortó siete); suelos de fuera y de dentro en trozos (`Ground.groundGrid`); los fotogramas sueltos mal dibujados se vuelven a dibujar y se cambian solos (`engine/repair.py`); la hora adelantada de TikTok nunca cae en el pasado (`best_hours.offset_due`); el rótulo del plató con su texto.
