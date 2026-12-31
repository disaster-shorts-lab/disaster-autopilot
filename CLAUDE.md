# What If Earl (antes Mayday Atlas) — motor común de los canales de humor de Luis

Responde a Luis en español. Este repo es el canal **What If Earl** (Shorts de humor en inglés con Earl, público de EE. UU.) y el **motor común**
que usa también ORYNAX (Rocco el mapache). Normas adelgazadas el 14-12-2026 para ahorrar uso de Claude (Luis): todo lo de los casos reales
(análisis, corte transversal, infografía, 3D de investigación, viralidad de casos, nicho, partes) está en `docs/historico.md`; léelo solo si
Luis vuelve a los casos reales. La tabla completa de errores está en `docs/errores.md`.

## ⭐⭐⭐ ANTES DE NADA: `NORMAS.md` (Luis, 22-12-2026 19:13)
Luis: «cuando envíes el chat le envíes las normas; si tiene que crear algo nuevo, que lo cree… debería verse cada cosa que se narra, al
detalle en la pantalla, siempre». Cada chat nuevo (producción, guiones de prueba, mejora) lee primero [`NORMAS.md`](NORMAS.md): una
página con las normas fijas de los dos canales. Manda sobre el texto de cualquier tarea programada más antigua. Nuevo el 22-12:
- **Arranque (Luis, 23-12: «analiza por qué los vídeos no se están haciendo virales y haz los cambios necesarios»;
  `validate._opening_scene_rules`, bloquea desde el 23-12):** todos los vídeos se quedaban en la tanda de prueba (~1.000 en YouTube,
  ~250 en TikTok, la gente fuera a los 3,5–5,8 s) y todos abrían igual, con el protagonista solo y quieto. Ahora: fotograma 0 con la
  situación entera (él y lo que provoca el lío), con los gestos ya completos, y primera frase ≤10 palabras. `length: long`
  deja de planificarse. Detalle y cifras en `NORMAS.md` §2. Si falta el personaje, el objeto o la acción para abrir así, se construye.
- **Objetos narrados** (`validate._object_rules`, bloquea desde el 23-12): el objeto que la frase mete en la historia («brings his own
  recliner», «hide the remote», «rolls in a generator and a hot tub») tiene que estar en la escena (`prop`, `insert`, pieza del sitio o
  de la acción). Otra pieza que lo enseña: `"seen": {"recliner": "armchair"}`; figurado: `"figurative"`. Si no existe, se construye.
- **Portada** (misma regla): si el gancho nombra a una persona («your brother…»), está en el beat 0. Nunca el protagonista solo ante un fondo vacío.
- **Primer plano en YouTube**: `cam: face` ya vale fuera de las pruebas (1–3 por vídeo, nunca dos seguidos, sin `insert`): la reacción
  del remate. `validate.advice` avisa si un vídeo no tiene ni un primer plano ni un `insert`.
- **Luz de cara de noche** (`Atmos.buildNightKey`): con `time_of_day: night` un foco suave desde la cámara ilumina a los protagonistas.
- **Plano lleno** (aprobado por Luis el 22-12 a las 19:35): `Framing.frameCast` hace un zoom ×1,2 (`BIG`) sobre los pies; el personaje queda en ≈ 0,40 del alto. Sustituye al «≈ 1/3» de las secciones antiguas. No se cambia `size` ni `fitPerson`: es óptico.
- **Detalles** (Luis, 22-12 19:35): silla también bajo el segundo personaje que se sienta (`seat2`); con `take: eyes_pop` la textura de la cara pinta cuencas vacías (`ClayEyes.drawEyes`).
- **Muebles pegados al personaje** (Luis, 22-12 23:47: «atraviesan las sillas los personajes»). Causa real: `stackedBehind` ocultaba el mueble con `visible = false`, pero `mergeStatic` ya había fundido sus mallas en la malla común del escenario y no desaparecía nada (el arreglo del 21-12 solo funcionaba con lo que se mueve). Ahora las piezas con `kind` de la zona de actuación se funden POR PIEZA y la malla cuelga de la pieza. Además los muebles pequeños (< `NEAR.max` m) justo detrás del personaje (`NEAR.back`, `NEAR.side`) se quitan aunque no le toquen: con la cámara alta se leen como «metido en la silla». La silla de quien se sienta va detrás de las caderas según `turn` (`SEAT_BACK`). Si añades un `visible = false` sobre piezas del escenario, comprueba en un fotograma que desaparece de verdad.
- **La silla se ajusta a quien se sienta** (Luis, 23-12 00:21: «pone el culo debajo de donde está el asiento»): `Actions3D.fitSeat` mide la cadera ya sentada (`sitHip`) y pone el asiento justo bajo el muslo, centrado bajo los muslos y girado como el cuerpo; el respaldo conserva su alto. Antes la silla iba siempre a 0,48 m y detrás de la cadera: el cuerpo se hundía en el asiento. Vale para el protagonista (`seat`) y el acompañante (`seat2`).
- **«Doble cara»** (Luis, 23-12 00:31, en el hermano y más personajes). Dos causas: (1) la cabeza llegaba a ~55° de la cámara (cuerpo 3/4 + gesto + estar a un lado) y el ojo y la boca del lado lejano corrían pegados al contorno; ahora `cheatToCamera` gira solo la cabeza para que la cara no pase de `FACE_CAM.max` rad de la cámara (el cuerpo sigue girado; de espaldas no se toca). (2) El borde de la calcomanía de la cara contaba como arista en el pase de normales y la tinta lo repasaba (línea en la barbilla): `isFaceDecal` la saca de ese pase. Solo protagonista y acompañante (`e3`, `e2`); el público y los terceros no.
- **Revisión plano a plano de los 14 vídeos del 22-12** (Luis, 23-12 00:42: «no te los tengo que decir yo»). Controles en `tests/test_review_22dec.py`. Arreglado en el motor:
  - cabeza nunca bajo el titular: `Framing.keepHeadsBelowTitle` (volar, saltar, cabeza gigante, primer plano del que habla);
  - beats con rótulo 2D (`InfoScene.OVERLAY_KEYS`: sello, VS, chat, recibo…) van SIN el zoom del plano lleno (`setWideFrame`); el sello esquiva la cabeza (`stampSpot`) y el recibo va al borde;
  - nadie en la línea de visión detrás del protagonista (`inSight`, hasta 11 m) ni postes entre la cámara y él;
  - `take: jaw_drop` hasta el pecho (`JAW_DROP`), `bighead` ×1,4;
  - tumbarse (`lie`) = encima de la cama si hay una (`nearestBed`); al levantarse la silla no crece (`fitSeat(..., rising)`);
  - `crowd` nunca con maniquíes: como mucho `DETAIL_MAX` personas, todas personajes completos;
  - cartel de mano (`sign`) nunca detrás de la cabeza (`SIGN_CLEAR`).
  Visto y SIN arreglar: letreros del sitio bajo el titular; figurantes cortados por el borde; la gráfica (`chart`) sobre las piernas; papeles de `stage` (reno del juicio) pegados detrás del protagonista; figurante asomando tras la cabeza de Rocco en `toon_porch`; «TO BE CONTINUED» sobre las piernas.
- Pendiente (no hecho): letrero del sitio asomando bajo el titular en los interiores con `sign`; figurantes cortados por el borde.

## ⭐⭐⭐ QUE SALTEN: `NORMAS.md` §18 (Luis, 25-12-2026: «analiza qué cambiar para que se expandan, se compartan, se comenten… impleméntalos»)
Análisis con los ~80 vídeos por red: 4 compartidos y 5 comentarios en total; en Instagram los de 16–18 s nunca pasan de 240 visitas y los
que saltan duran 34–61 s y parten de algo que le pasa a todo el mundo. Normas nuevas para TODO guion (detalle y cifras en `NORMAS.md` §18):
40–60 s (100–160 palabras), premisa reconocible y el absurdo como consecuencia, algo que comentar DENTRO del vídeo (`easter_egg`, final
discutible o fallo a propósito, apuntado en `"comment_hook"`), 1 de cada 3 sobre un tipo de persona que se comparte, segunda parte de lo que
salte, «POV:» como mucho en 1 de cada 3 títulos y nunca la misma premisa en los dos canales. `validate._spread_advice` avisa (no bloquea)
desde el 26-12. Corrige la retirada de `length: long` del 23-12 (medía % visto, no segundos ni alcance). Pendiente de Luis: frase de cierre
fija de Earl y de Rocco, formato propio de Rocco, renombrar TikTok e Instagram (`@mayday.atlas`) y cuántos vídeos al día en TikTok.

## ⭐⭐⭐ TODO LO QUE SE NARRA SE VE, Y SIN DATOS REALES (Luis, 21-12-2026 19:03; norma fija en los DOS canales)
Luis: «cada cosa que se diga en el guion se vea representada; eso es lo que le da la viralidad… si usas una analogía de un chef y unas
gambas, que se vea un chef friendo gambas. No tiene que ser todo 3D: gráficos, notas o recetas pueden verse en 2D». Y: «eliminar por
completo los datos reales; cortan el rollo de humor y no hacen nada; no usarlos nunca más».
- **Cada frase, su plano**: una escena 3D lleva al menos un beat por frase (`on` = palabra de esa frase) y ese beat ENSEÑA lo que la frase
  cuenta: la acción (pose, `stage`, `take`, `drop`, `fx`…), el objeto o la comparación (`prop`, `insert`, `tv`, `receipt`, `news`, rótulos,
  `figure` o pieza del kit haciendo eso) y, si es una analogía o algo que no está en el sitio, un corte a otro escenario o un gráfico 2D.
  Si no hay manera de enseñarlo, se reescribe la frase. Antes de lanzar, repasar la hoja de planos frase a frase: «¿se ve lo que dice?».
- **La gente del sitio también hace lo que dice la frase** (Luis, 22-12-2026 08:23: «dice que se sube a una camioneta y no se sube; que toda
  la discoteca baila y nadie baila; que hay una reunión y no hay nadie»): beat `"crowd": "<acto>"` o `"<acto>:<n>"` (3–40; `Crowd3D.ts`):
  dance, cheer, chant, stare, laugh, point, clap, panic, follow (conga detrás de él), lift (le llevan en volandas: va tumbado encima),
  sit_around (sentados en las sillas del sitio o en sillas propias: reuniones, clases) y lineup (rueda de reconocimiento a sus lados con
  gorra roja). Salen alrededor y detrás de él, nunca delante, ni dentro de un mueble, ni al otro lado de una pared; en sitios pequeños, a los
  lados; con la sala llena, sentados en las sillas. La gente del escenario (`figure`, `fans`) se suma al acto. **Grupos de hasta 24 con detalle** (Luis, 22-12-2026 09:30: «en una reunión de 8, que se vean bien, no monigotes iguales»): cada persona del `crowd` es un personaje del reparto (cara cast_v2, peinado, ropa, gafas, bigote, altura y complexión distintas; en oficinas camisa y traje, en la rueda gorra roja; `crowdSpec`/`crowdMaker` en `Toon3D.tsx`) con pose y cara propias por acto (`ACT_POSE` en `Crowd3D.ts`); los monigotes simples solo pasan de 24 (`DETAIL_MAX`) y las gradas siguen instanciadas. Coste medido: +7 % en los fotogramas con grupo. **Cada uno haciendo algo según el sitio** (Luis, 22-12-2026 09:45–09:55: «nunca dos sincronizados; en la reunión uno con el ordenador, otro con papel y boli; en el campo bebida, palomitas, pancarta… y orientados a la mesa, no a cámara: el mundo le acompaña con normalidad»): `CROWD_ROLES`/`crowdRole` en `Toon3D.tsx` reparte papeles por sitio (`crowdKind`: office, stadium, club, casual) y acto, en orden de cercanía y sin dos vecinos iguales: portátil, libreta y boli, café, papeles, móvil, pensar; vaso, palomitas, perrito, pancarta con texto, mano de espuma, bandera, grabar con el móvil; bailar con vaso. Cada uno con su semilla y su ritmo (`fx: seed`, `spd`): nadie se mueve a la vez que otro. Los objetos van en un asa que se queda derecha aunque el brazo se mueva (`held`). En las sillas del sitio se sientan mirando hacia donde mira la silla (la mesa), primero las del otro lado de la mesa (se les ve la cara) y luego las de espaldas; con algo en las manos y de pie, de cara y apenas girados hacia él. De un conjunto grande que atraviesa al protagonista (mesa con sillas) solo se oculta la pieza que le toca (`stackedBehind`). Más sitios (22-12-2026): clase (libreta, levantar la mano, libro; la clase tiene ya dos filas de pupitres), boda (brindar con copa, grabar, aplaudir), restaurante (comer la hamburguesa a bocados, vaso, brindar) y gimnasio (pesas con curl de bíceps, sacar músculo). De pie, nadie da la espalda a cámara (giro hacia él como mucho 1,2 rad). La rueda de reconocimiento (`crowd: lineup`) solo en `toon_lineup` (el validador lo exige: en la comisaría normal salía vacía). El grupo sigue ahí entre beats seguidos con el mismo acto (antes volvía a aparecer con rebote en cada beat) y, si está desde el principio de la escena, ya estaba allí: no aparece (`crowdT` de `InfoScene.tsx`). Con lo gordo que le pasa a él (caída, grito, golpe, `take`, `drop`) el grupo da un respingo con cara de susto, cada uno con su retraso, y vuelve a lo suyo. Y entre ellos tienen vida: cada uno con su propio reloj (2,4–3,3 s) a ratos mira lo suyo, a ratos le mira a él y a ratos charla con el de al lado (gira la cabeza; uno habla y el otro escucha); la cara nunca pasa de 1,3 rad de la cámara (`lookYaw`/`chatOpen` en `Crowd3D.ts`). Bailando se emparejan: el de al lado baila con él, medio girados el uno hacia el otro (los que se quedan solos, hacia Earl). Subirse a algo: en la mascota
  `"ride": "truck|bar|table"` (aparece debajo y sube encima en 0,5 s). **Control** `validate._crowd_rules` (bloquea desde el 22-12): frase
  con un grupo (everybody, the whole room/lot/club…, people, fans, strangers, «60,000 fans»…) haciendo algo sin `crowd` de ese acto; «climb/jump
  onto a truck/bar/table» sin `ride`; «meeting/class/party/wedding» en un sitio sin gente y sin `crowd`. **No usar `figurative` para saltarse
  esto**: el 22-12 se usó en «the crowd lifts you up» y salió Earl solo.
- Control (`validate._seen_rules`, bloquea desde el 22-12): verbo de acción narrado que ningún beat de su escena enseña (`_SEEN`; un uso
  figurado se declara en la escena con `"figurative": ["fights"]`) y escena 3D con más frases que beats.
- **Sin datos reales nunca**: `fact: none` fijado en `focus_exp` y `test_focus_exp` de los dos canales, las opciones end/start/woven
  retiradas del banco y `validate._no_facts` (desde el 22-12) rechaza `exp.fact` ≠ none, `claims` y «real fact/fun fact…» en la voz.
  Las menciones a «dato real» de secciones antiguas de este archivo ya no valen.

## ⭐⭐⭐ CADA GUION, SUS ESCENARIOS Y SUS ACCIONES A MEDIDA (Luis, 22-12-2026 09:35; norma fija en los DOS canales, también en las pruebas)
Luis: «para todos los guiones hay que crear sus escenarios personalizados si no están creados y sus acciones personalizadas… todo al
detalle. Si hay un juego de pickleball, la pista y las acciones de jugar entre él y su abuela; si hay un concurso de perritos hay que
montar todo eso; si hay batalla de la propina hay que crearlo… escenas que pones que está batallando contra un jefe y no sale ningún jefe».
- Al escribir un guion (YouTube o prueba): por cada cosa que se narra, si el motor no tiene el sitio, el objeto o la ACCIÓN exactos, **se
  construyen antes de mandar el guion** (ya no vale «las pruebas usan solo lo que existe»): sitio en `kit_places.json`, pieza en `KitSets.ts`
  (`PROPS`), acción en `stages.json` (piezas + papeles con su ropa y objeto + pasos con su plano) y, si hace falta, ropa/objeto/gesto en
  `Stage3D.ts` u objeto de mano en `Toon3D.tsx` (`commonProps`). Luego hoja de planos y fotogramas sueltos (`node tools/stills.mjs <props> <dir> <n,n>`).
- Hechas el 22-12: `stage: pickleball` (red, pelota que va y viene, palas; pasos serve, rally, smash, lose; la pareja juega con
  `prop: "paddle"`, que vale para Earl, Rocco, Gary y la familia), `tip_screen` (mostrador con la tableta «ADD A TIP? 25% 30% 50%», quien cobra
  y la cola: flip, choose —la pantalla de cerca—, watch, zero, judged, hero), `doorbell` (puerta con timbre-cámara que parpadea, felpudo y
  paquete: sneak, caught —el timbre de cerca—, frozen, dance, wave), `microwave` (microondas con el pescado dando vueltas: heat, spin, stink)
  y `eating_contest` ampliado (pirámides de perritos, marcador, campeón; pasos nuevos arrive y stare). Piezas: `pb_ball`, `tip_tablet`,
  `doorbell_door`, `parcel`, `microwave_cart`, `hotdog_tower`, `score_sign`; ropa `granny`, `champ`, `barista`; gestos `swing`, `stare`.
- **Pista de pickleball reglamentaria** (Luis, 22-12 10:30: «la pista no parece una pista de pickleball»): pieza `pickleball_court` (13,4 × 6,1 m,
  cocina naranja de 2,13 m a cada lado de la red, líneas blancas, red de banda a banda; vista como en la tele: la red cruza en z y él queda
  delante) y sitio `toon_pickleball` rehecho con tres pistas, `"dress": false` (nadie del relleno en la pista) y sin la calcomanía de «pista»
  con arco de baloncesto (`surfaceOf` → `none`). En `stage: pickleball` la rival juega al otro lado de la red. La gente de una acción la pone
  `crowd` (personajes con detalle), no papeles `figure` de la acción: en `tip_screen` solo queda quien cobra (Luis: «que la gente sea como los cambios de antes»).
- Más acciones a medida (22-12, repaso fotograma a fotograma): `email` (mesa con el monitor y el correo «TO: ALL STAFF» + botón REPLY ALL: type,
  screen —la pantalla de cerca—, sent), `bank_teller` (mostrador de caja con quien atiende detrás: deposit, signal, approved) y `sponsor` (cubo
  de la marca en su peana, mesita con el contrato y representante: sign, face). Piezas `email_desk`, `brand_can`, `contract_table`. En
  `eating_contest` los pasos arrive, eat y win van en plano `two` (en `wide` quedaban diminutos). En `toon_cubicle` y `toon_office` el `crowd`
  se sienta en mesas que quedan fuera de plano: las reacciones de «toda la oficina» se ruedan en `toon_boardroom` / `toon_ceooffice`.
- Un paso sin `hero` deja la pose al guion. El plano de detalle mira a lo que la pieza enseña (`k.focus`) y ya no la oculta (antes las
  piezas con `focus: "piece:N"` se tapaban a sí mismas). Para que el secundario con voz (`says`) sea el mismo que juega, el papel se llama `partner`.
- **Control** `validate._boss_rules` (bloquea desde el 22-12): rótulo `boss` sin jefe en plano (otra mascota o `stage`).
- En ORYNAX lo nuevo no existe hasta que corre `motor-sync.yml`: lanzarla (y esperar con `send_later`) antes de meter en su cola un guion que lo use.

## ⭐⭐⭐ LOS GUIONES LOS ESCRIBE CLAUDE (Luis, 21-12-2026; norma fija en los DOS canales, manda sobre cualquier encargo anterior)
Luis: «quiero que a partir de ahora seas tú quien genera los guiones, las IAs gratis no están generando buenos guiones. Todos: los de
YouTube y los de prueba de TikTok e Instagram».
- **Vídeos de verdad (YouTube + TikTok + Instagram)**: la producción de Claude escribe ELLA la idea, la premisa y el guion entero, a partir
  de lo que Luis quiere (las secciones ⭐ de arriba que sigan vigentes, «Humor de Earl», «Qué ideas elige Luis para el humor» de
  `cutaway/EPISODE_FORMAT.md`, el experimento del plan y lo que funcionó en `_performance.json`). Las premisas, borradores y guiones de las
  IAs gratuitas de la nave y de ChatGPT (`guiones/propuestos/…`) **ya no se usan como guion ni como premisa**: como mucho se miran para
  no repetir un tema. Sí valen como lista de ideas las que escribió Claude y aprobó Luis (`foco-us_satire.json`, `ideas/serie/`). Una idea que dé Luis en persona manda siempre.
- **Pruebas (solo TikTok e Instagram)**: también las escribe Claude. Su tarea diaria «Guiones de las pruebas» deja los guiones en
  `episodes/cola/` (ORYNAX: `motor/episodes/cola/`), 3 del día + 1 de reserva por canal; cada hueco coge el más antiguo
  (`testlane.take_queued`) y GitHub hace lo demás (render, QA, revisión visual, Buffer). Vídeo rechazado → sale el siguiente de la cola.
  **Cadena del día** (Luis: «que lo cree todo y lo publique a las horas que hagan falta»): la tarea deja la cola y lanza la primera prueba
  de cada canal; al acabar cada una, `pruebas-auto.yml` lanza la siguiente de hoy (`testlane next`): se renderizan por la mañana y Buffer
  las publica a su hora. La tarea «Lanzar las pruebas…» de cada hora ya no hace falta (pendiente de que Luis la apague; si lanza un hueco que ya tiene episodio no pasa nada); el reloj de GitHub queda de reserva.
  **Sin guion de Claude no hay prueba** (aviso): `TEST_WRITER = "claude"` en `testlane.py`; las IAs gratuitas no escriben (tests en
  `test_testlane_claude.py`). Antes de subir un guion a la cola: `python -m cutaway.engine.testlane queue-check <archivo> --out /tmp/ep.json`.
- Lo que SÍ siguen haciendo las IAs gratuitas: voz, revisión visual de la hoja de contacto, temas del día (`ideas/tendencias/`, solo como
  tema) y los bots de datos de la nave (explorador, analista, estadístico). Nunca el texto de un guion.

## ⭐⭐⭐ HOY, 20-12-2026: RECREAR VÍDEOS VIRALES (Luis, 10:10; MANDA sobre la serie del videojuego para todas las producciones de hoy)
Luis: «antes de subir cada vídeo busca vídeos virales de nuestro tipo y copia la idea: el tiempo, los cambios de plano, todo… vamos a
intentar recrear vídeos virales para que aprendas a hacerlos; si hay que crear escenarios o personajes secundarios, créalos».
- Cada salida tiene su vídeo viral de referencia ya analizado plano a plano en `ideas/virales/2026-12-20-<canal>-<hora>-*.md` (lo hace
  `viral-analyze.yml`: Gemini ve el vídeo y saca tiempos, planos, cámara, gancho, escaladas, ritmo y lo que hace falta construir). Léela ENTERA.
  Si tu ficha no está, analiza tú un vídeo: `gh api -X POST repos/disaster-shorts-lab/disaster-autopilot/actions/workflows/viral-analyze.yml/dispatches -f ref=main -f "inputs[urls]=<enlace>" -f "inputs[slots]=<canal>-<hora>"` (o elige otro de
  la misma lista de la ficha del día) y espera con `send_later`, nunca con sleep.
- **Qué se copia:** duración total (±10 %), número de planos y el tiempo de cada uno (±0,3 s), tipo de plano y movimiento de cámara de
  cada uno (`cam`, `stage` con sus planos wide/two/detail, `insert`, `pov`), el gancho de los 3 primeros segundos, la escalada (cuántas veces
  se pone más raro), el giro, el final y el ritmo de palabras (palabras por segundo de la ficha) y de subtítulos. Un beat por plano.
- **Qué NO se copia (derechos y que no nos marquen como copia):** la narración, las frases, los chistes, los personajes, los nombres y el
  dibujo de otro canal. Historia nueva NUESTRA con Earl (sátira de EE. UU.) o Rocco, en inglés, con la misma construcción.
- Construye los sitios que falten (kit + `check_sets.mjs`) y los personajes secundarios que pida la referencia con el reparto que ya hay
  (familia, Gary, cop, boss, doctor, cashier, grandma, `figure` con su ropa, `stage_partner`); si de verdad hace falta un personaje nuevo,
  constrúyelo (Luis lo autoriza hoy) y enséñalo en el aviso.
- En el episodio: `"viral_ref": "ideas/virales/<ficha>.md"` y en `"experiment"` «recreación de <título> (<visitas>)». En el aviso a Luis, una
  línea con el vídeo de referencia y qué se copió. El experimento (`exp`) se sigue pidiendo y cumpliendo; si choca con la referencia, manda
  la referencia y apúntalo en `experiment`.
- Mismas normas de calidad y de siempre (comprobaciones, hoja de planos, un render por producción + reintento diario).

## ⭐⭐ SERIE «SE COME ALGO RARO → HÉROE DE VIDEOJUEGO INVENTADO» (Luis, 19-12-2026 18:43: «haz más vídeos de este estilo»)
Vale para las producciones que quedan del 19-12 (ORYNAX 23:00, Earl 00:00) y TODAS las del 20-12, en los dos canales, salvo que Luis diga otra cosa
(manda sobre la dirección del 18-12 de zaza/alcohol). Idea: la primera sin `usado_por` de `ideas/serie/*.json` del canal (márcala con
`"usado_por": "<episode_id>"` al usarla; las pruebas automáticas también tiran de ahí). Misma construcción que el de las setas: algo raro que
se come (seta brillante, perrito de gasolinera, muestra gratis sin etiqueta, burrito de 11 minutos, chicle brillante, galleta de la suerte)
→ `stage: powerup` → traje `hero` + gráfico `arcade` → espiral de 4–5 giros sin sentido → jefe final con `stage: boss_fight` y `arcade mode boss`
→ final que no tiene nada que ver. Mismas prohibiciones de Mario/Nintendo y de juegos reales. Cada vídeo, además de los 3 sitios del videojuego
(`toon_mushroomwoods`, `toon_pixelworld`, `toon_bosslair`; reutilizarlos se justifica en `"set_reuse": {"mushroomwoods": "serie del héroe de videojuego inventado", …}` — clave SIN `toon_` y motivo de 20+ letras, si no el validador lo rechaza), lleva el sitio
real de SU historia (gasolinera, almacén, cocina, centro comercial, restaurante… del kit). Varía el jefe (casero, encargado, HOA, guarda del
centro comercial, la cuenta…), los giros y el final; nunca dos iguales.

## ⭐⭐ SIGUIENTE VÍDEO DE EARL (21:30 del 19-12-2026; idea de Luis, 18:24): «se come unas setas en el monte y se convierte en… → locura sin sentido»
Luis pidió que acabara convertido en Mario Bros. **Mario es un personaje protegido de Nintendo: NO se dibuja ni se imita** (nada de
gorra roja con letra, peto azul, bigote de fontanero, tuberías verdes, setas con puntos de power-up, monedas que suenan, bloques «?»,
princesa ni castillo; ni el nombre en pantalla ni en la voz). En su lugar, una transformación ORIGINAL: Earl se come unas setas
brillantes raras en el monte (`toon_forest` u otro bosque del kit; nunca setas reales identificables, nada de «magic»/«shrooms», sin
dosis) y se convierte en **héroe de un videojuego retro inventado** (titular tipo «PLAYER 1», contador de vidas, salto exagerado con
`jump`, `spin`, `flex`, `hud: game` si el plan lo permite, `glitch` en las transiciones) → espiral sin sentido de 4–5 giros cada uno más
loco (salta tan alto que aterriza en otro estado, le da un «jefe final» que es su casero, gana una vida extra y se la gasta en Costco…) →
final que no tiene nada que ver. Usa las poses nuevas (`hang`, `sneak`, `hide`, `scream`, `lie`, `punch` al aire) y `stage` si narra una
acción del catálogo. **Hecho para este vídeo (19-12, 19:00; Luis: «añade todas las animaciones que puedas»), úsalo:** sitios
`toon_mushroomwoods` (bosque al anochecer con setas gigantes con cara y setas brillantes), `toon_pixelworld` (nivel de videojuego inventado:
plataformas flotantes, gemas que giran, muelle, árboles de cubos, colinas de bloques, portal EXIT y tostadoras-robot enemigas) y `toon_bosslair`
(guarida del jefe final con cartel FINAL BOSS y barra de vida); `stage: powerup` (eat → glow → transform: se come la seta, brilla y saca
músculo con confeti) y `stage: boss_fight` (face_off → hit → win: el CASERO con chaqueta de punto y contrato es el jefe); `prop: mushroom`;
traje de héroe inventado `"outfit": {"kind": "hero", "c1": "#8a2ad6", "c2": "#ffd23a"}` (capa que ondea, cinta y estrella en el pecho; solo Earl);
gráfico `{"type": "arcade", "mode": "player1|level_up|extra_life|combo|boss|game_over|hud", "lives": 3, "score": 1200, "add": 800}` (marcador 1UP
con corazones y puntos + cartel que entra de golpe; `boss` con `name`, `hp`, `drain` = barra de vida por bloques) con su sonido chiptune propio.
En YouTube usa `arcade mode boss`, NO el gráfico `boss` (es `hud: game`, solo pruebas). Probado en hoja de planos el 19-12.
Solo para ESE vídeo; luego se vuelve al plan normal.

## ⭐ Dirección de Luis para HOY, 18-12-2026 (todas las producciones de hoy, Earl y ORYNAX; caduca el 19-12)
Luis vio «POV: You Got Cooked On Zaza» y dijo: «Me encanta, quiero que los vídeos de hoy sean del mismo rollo de guion». Modelo:
`episodes/2026-12-18-zaza-cooked-01-en.json` (léelo entero antes de escribir). Copia la CONSTRUCCIÓN, no el tema:
- Pregunta absurda de una situación cotidiana de EE. UU. → 4 giros, cada frase más loca y sin sentido, con saltos de tiempo y de sitio
  («You arrive Thursday», «You wake up in Canada») → final que no tiene nada que ver con el principio («married to a nacho»).
- Dos bandos que se pelean por Earl/Rocco frase a frase (allí el estómago contra el cerebro; busca otros: tu ego contra tu cartera, tu
  madre contra tu GPS…), y un dato real colado en mitad de un chiste.
- 40–50 palabras, 5 escenas, escenarios nuevos hechos para cada frase (si el plan pide `places: few`, como mucho 2) con un gag visual en cada
  uno (objetos absurdos con cara, como los nachos policía), caras exageradas (`mood`) y poses de cuerpo entero (`dance`, `fall`, `jump`).
- **TEMA (Luis, 14:45): todos los de hoy van de ir hasta arriba de ZAZA o de ALCOHOL** (alternando: unos de zaza, otros de borrachera).
  Nunca se dice «marijuana», «weed», «cannabis» ni nada parecido: siempre «zaza» («absolutely cooked on zaza»). Para el alcohol: «hammered»,
  «wasted», «one beer too many», sin nombrar marcas reales de bebida en pantalla (parodia). Cada vídeo con su situación distinta (boda,
  barbacoa, Black Friday, viaje en avión, cita, oficina…) y sin repetir los nachos, Taco Bell ni Canadá del de la zaza.
- **Uno de los de Earl de hoy (el primero que se produzca, 19:00) es idea de Luis (14:46): uno de cerveza que acaba con Earl al mando de un
  EJÉRCITO DE CERVEZAS** (latas y botellas con cara, brazos y casco marchando en formación; usa `fans`/piezas en fila o construye la pieza
  `beer_soldier` como el `nacho_cop`). La espiral sube de «una cerveza más» hasta que el ejército es suyo (o le da un golpe de estado).
- **GRÁFICOS AL MÁXIMO HOY (Luis, 14:46: «que los gráficos y los renders sean los mejores y más trabajados, que se vea una mejora hoy»)**:
  el motor ya pone solo el 3D a 30 imágenes por segundo en los vídeos cortos (`smooth_30`; desde el 24-12-2026, en TODOS los de humor: a tamaño real cuesta lo mismo que a 15) y codifica con más calidad (crf 18).
  En el guion, usa todo lo nuevo: personajes que ANDAN y CORREN de verdad por el sitio (`walk`/`run` + `path`), en cada beat `mood` (12 caras) y pose con intención (`dance`/`fall`/`jump` donde encajen), `prop` en la mano,
  `weather`/`time_of_day` cuando pegue (noche de fiesta, lluvia), `drop` en el gag que irrumpe, y `upgrades` además de la del plan:
  `rim_light`, `impact_particles`, `squash_stretch` y `cartoon_face`. Escenarios RICOS: cada sitio con 10+ piezas, gente haciendo lo que se
  hace allí (`figure`, `fans`), objetos absurdos con cara (como `nacho_cop`: haz `beer_soldier` y los que pida la historia), luces cálidas.
  Revisa la hoja de planos con lupa (nada vacío, nada cortado) antes de lanzar.
- Límites: nada de conducir borracho o colocado, nada de menores ni de dosis/cantidades; Earl/Rocco hacen el ridículo, nunca se hace daño a nadie.
  Sin marcas en pantalla (parodias), solo nombradas en la voz.

## Reparto y producción
- **Solo vídeos de HUMOR** (Luis, 12-12-2026, hasta nuevo aviso): nada de casos reales. **3 vídeos al día por canal** (Luis, 14-12-2026).
- Máquina en automático con **aprobación por defecto**: cada producción programada hace su vídeo, lo programa en Buffer y avisa a Luis;
  si Luis responde «no»/«para» antes de la hora, se borra (`buffer-delete-posts.yml`). Salidas (Madrid): Earl **19:00, 21:30 y 00:00**;
  ORYNAX 18:00, 20:30 y 23:00. Cada producción lanza SU render (+1 reintento al día en total por canal); ningún otro render sin permiso de Luis.
- **Vídeo que falla = se sube igual y se avisa** (Luis, 22-12-2026 19:26, norma fija en los DOS canales): ningún vídeo se queda sin subir. Antes de avisar se prueban todas las vías: Buffer (premium en los dos canales) y, en Earl, la API de YouTube (`youtube_via=direct`; ORYNAX aún no tiene API). Ojo con el tope de Buffer para Shorts de YouTube: **3 por canal en 24 h móviles** (el 22-12 Papá Noel de Earl rebotó porque las 00:00 salieron tarde y duplicadas; el 4.º de ORYNAX también): si un vídeo choca, se reprograma unos minutos después de que caduque el más antiguo de las 24 h, o por la API. Y SIEMPRE un mensaje a Luis cuando algo falla, diciendo qué falló y cómo quedó.
- Idea y guion: los escribe Claude (norma del 21-12-2026, arriba). `guiones/propuestos/mayday-atlas-humor/` de la nave ya no es el punto de partida. Registro: `episodes/_produced.json`.
- Luis aprueba gastos, permisos, cuentas y el aspecto de personajes y estilos. Trabajo paso a paso.
- Tareas programadas con modelo Sonnet (Luis, 14-12-2026, para ahorrar): producciones, análisis diario y taller.

## Trabajo que hace GitHub sin IA (Luis, 14-12-2026: «que GitHub asuma más trabajo» sin perder calidad)
- **Lote del día** (24-12-2026, Luis: «los hagas todos de una y los programes todos de una»): la voz buena da ~10 peticiones al día por clave y se renueva a las 09:00 de Madrid. Los guiones revisados la noche antes se apuntan en `episodes/_lote.json` (`date`, `launched: null`, `items: [{episode, slot, sha, key}]`; `key: "pruebas"` en las pruebas) y `lanzar-lote.yml` (ORYNAX `motor-lanzar-lote.yml`; lógica en `cutaway/engine/lote.py`) lanza `auto-produce.yml` para cada uno. `auto-produce` va con `voice: gemini`: nunca con la voz de respaldo. **Desde el 28-12-2026 graba él las voces que falten a las 09:01**, una toma por personaje, encima del commit aprobado (rama `lote/<día>-<sha>`): un vídeo con la hoja aprobada y sin voz buena se deja la víspera con su `sha` y sale solo. GitHub arranca los horarios hasta ocho horas tarde: al dejar listo el lote la víspera se lanza a mano, `gh workflow run lanzar-lote.yml --ref main`, y espera dentro hasta las 09:01, relevándose a sí mismo (`-f solo_voces=si`: graba y no lanza; `-f fecha=AAAA-MM-DD`: como si fuera ese día y sin esperar).
- **Retocar un vídeo ya hecho** (29-12-2026, Luis: «no tener que volver a renderizar un vídeo entero solo por 5 segundos»; NORMAS §49): `python -m cutaway.engine.retouch <trozo del nombre>` (qué ha cambiado y sus fotos), `--lanza` (dibuja solo eso y une el resto), `--ver` (cómo va; al acabar, vídeo y antes/ahora). Nunca un render entero por un cambio pequeño. `--cambiar` lo pone en lo programado: solo con el sí de Luis.
- `auto-produce.yml`: tras el guion, `scripts/dev/launch_render.sh <ep> --slot HH:MM` → MISMO render (commit exacto aprobado) y QA → Buffer → `_produced.json`. `auto-confirm.yml` (cada 30 min) confirma la salida y guarda enlaces.
- Portada: `cover_s` del manifest va a Buffer como `thumbnailOffset` en las 3 redes; si Buffer la rechaza, se publica sin ella.
- **Pruebas automáticas** (`pruebas-auto.yml`; ORYNAX `motor-pruebas-auto.yml`; `cutaway/engine/testlane.py`; encargo en la nave
  `bandeja/claude/pruebas-tiktok-ig.md`): vídeos de PRUEBA solo IG + TikTok (nunca YouTube) a horas alternas (Luis, 15-12-2026: «una hora cada uno»): Earl **14:00, 16:00 y 18:00**, ORYNAX 13:00, 15:00 y 17:00 (`humor.test_slots`);
  desde el 21-12-2026 las lanza la cadena del día (arriba). Se empiezan hasta 2 h 50 min antes (crons con retraso); si llegan tarde salen en cuanto estén (hasta 1 h 40 min).
  **Guion de Claude** sacado de `episodes/cola/` (21-12-2026; antes: idea de la nave → guion con `nave/bots/ia.py`) → validador → mismo render y QA + revisión
  visual con Gemini → sitio en el Buffer gratis (`humor.buffer_limit` 10, reserva 3) → Buffer. `"prueba": true` en el episodio, `_produced.json`
  y `_performance.json`. **Se arregla solo** (Luis, 14-12-2026: «que el motor arregle los fallos y lo suba él; yo solo miro TikTok e IG»):
  vídeo rechazado → sale el siguiente guion de la cola de Claude y se renderiza (3 vídeos por hueco); Buffer → se reintenta la
  publicación. Nunca se publica algo que no pasó. Solo si el hueco se pierde del todo llega un aviso. Estado en `episodes/_testlane.json`.
  **Clave propia**: todo Gemini de las pruebas (guion, voz, revisión) va con el secreto `GEMINI_API_KEY_PRUEBAS` (otro proyecto de Google): la voz
  gratis da ~10 peticiones/día y con la misma clave las pruebas dejaban sin voz a los vídeos de verdad (14-12-2026). Sin ese secreto no hay pruebas.
  Escenarios ya hechos (pueden repetirse: `lane: "test"`). Pausa: archivo `PAUSA_PRUEBAS` junto a `channel.json`. Lo que destaque lo rehace Claude para YouTube.

## Motor común para 2 canales (Luis, 13-12-2026)
- El motor (`cutaway/` + partes de `video_engine/` y `publisher/`) vive AQUÍ y se instala en ORYNAX (`Astroman12454/YouTube-autopilot`, carpeta
  `motor/`) con `python scripts/dev/install_motor.py <repo>`; ORYNAX lo actualiza cada día con `motor-sync.yml`.
- De cada canal (no motor): `channel.json` (marca, cuentas, hashtags, `humor.narrator`, `humor.voice`) y `episodes/`. Nada de marca ni de Earl
  escritos a mano en el motor; tests con episodios de este canal vía `cutaway/tests/refdata.py` (`ref()`, `mayday_only`).
- Escenarios nuevos de ORYNAX también se construyen aquí (son motor).

## Lema (Luis, 14-12-2026): «Hay que hacer más de lo que hace el resto para conseguir más de lo que consigue el resto.»
Análisis TODOS los días y fijarse en todos los detalles. Desde el 19-12-2026 lo hace **GitHub sin IA** tras las cifras de la mañana
(`metrics-daily.yml` → `python -m cutaway.engine.daily_report` → `analisis/AAAA-MM-DD.md` + aviso a Luis con las alertas: caídas/subidas por red,
mejor y peor, rechazos del QA por motivo, fallos de publicación, experimentos). La tarea con Claude dejó de correr el 14-12 (límite de uso).

## Análisis de rendimiento
- Cifras automáticas: `metrics-daily.yml` (06:23 y 15:23 UTC, Buffer + API de YouTube) → `episodes/_performance.json` (ORYNAX: `motor-metrics.yml`).
- Base del humor (14-12-2026): YouTube ~900–1.400 visitas por vídeo; Instagram 120–1.330 (CAPTCHA 1.330 y 49 % visto; autopago 54 %);
  TikTok ~250–340 visitas y solo 11–13 % visto (3–4 s): el primer segundo es el problema.
- El análisis diario añade aquí 3 líneas por día bajo «Análisis AAAA-MM-DD (humor)».

**Análisis 2026-12-14 (humor)**
- El fotograma 0 salía sin personaje ni titular con `cam: whip` (arreglado en el motor); vigilar si sube el % visto de TikTok (11–14 %).
- CAPTCHA 2,61 (IG 1.330, 49 %): abrir con un objeto conocido a pantalla llena → opción nueva `object_closeup`. YouTube estable en 900–1.400.
- Sin datos de experimentos aún. Ojo: Buffer refresca una vez al día; TikTok/IG de vídeos con pocas horas no sirven.

## Experimentos del humor (Luis, 14-12-2026: «probar 1000 cosas; repetir lo que sobresale, analizar lo que va mal»)
- Banco en `cutaway/experiments.json`: entrada, formato, final, dato real, duración, narrador, chiste, ritmo, música, tema, título, reparto y
  mejora en prueba. Añadir opciones nuevas (con `how`; `ready: false` si falta motor; `boost: true` si Luis quiere probarla pronto; `retired`).
- Cada vídeo de humor lleva `"exp"` (pídelo con `python -m cutaway.engine.experiments plan`; el validador comprueba que se cumple). Con `exp` NO
  son obligatorios: dato real, pregunta final, `ending_first`, protagonista/promesa, 55–100 palabras. Se elige la idea que encaje con el plan.
- Entrada `action_open` (18-12-2026, `boost`): fotograma 0 con el protagonista ya en plena acción y el objeto del chiste (pose de acción + prop o insert, sin `cam`, titular ≤ 4 palabras); el render pone el gesto entero, líneas de impacto y, en pruebas, el primer segundo a 30 imágenes.
- **Final en bucle** (`ending: loop`, `loop: true`, `boost`, 18-12-2026): la última frase queda a medias y la primera la termina (control `_loop_tail_ok`); el motor funde imagen y música del final con el principio (`run.loop_music`) y quita el ba-dum-tss.
- **Un solo cambio por vídeo** (18-12-2026): `plan` deja todo igual que el vídeo anterior del mismo carril (o la ganadora con datos) y cambia UNA pieza (`changed`; primero lo `boost` sin probar). `report` muestra «UN SOLO CAMBIO»: cada vídeo frente al anterior cuando solo difieren en una pieza.
- **Aprendido de repos externos** (18-12-2026, `claude/investigacion-github-dic-2026.md` del proyecto): piezas nuevas `mix` (loud: música ~11 dB bajo la voz, `boost`), `places` (few: ≤ 2 escenarios por vídeo con otros ángulos, `boost`), `captions: none` (solo titulares) y formatos `in_this_town` e `invention_ladder`. El motor deja **un solo latigazo por vídeo** (`timeline.whip_budget`: los demás pasan a `track`), parpadeo cada 0,5–2,3 s (`ClayEyes.blinkAt`), paso con el pie apoyado y bote, y el vídeo final lleva etiquetas de color BT.709.
- **Duración libre** (Luis, 19-12-2026: «si para que un guion se explique bien el vídeo tiene que ser más largo, sin limitaciones»): `length: free`
  fijado en `focus_exp` y `test_focus_exp` de los dos canales. El guion dura lo que pida la historia (25–500 palabras, `validate.HUMOR_WORDS`;
  único tope: YouTube Shorts ≤ 3 min), sin relleno. Al medir se apunta la banda real (`experiments.real_length`: short/medium/long/xlong).
  El render crece con la duración (≈ 10 s de render por segundo de vídeo; ≤ 55 palabras sigue a 30 imágenes/s): nunca se baja calidad por durar más.
- Medir: `python -m cutaway.engine.experiments report`. **Producción se puntúa con el % visto** desde el 21-12 (`experiments.TARGET["main"] = "retention"`: en cada red, media del % visto y de los segundos vistos, cada uno frente a SU mediana, tope ×2 — solo el % premiaba a los cortos por aritmética: en TikTok se ven 3–6 s dure lo que dure —; media de las redes con dato; YouTube entra cuando haya retención; sin % visto vuelve a las visitas), no con las visitas de YouTube. El informe dice qué franja de índice es ruido (`experiments.spread`: cuartiles de la cifra objetivo) y avisa «CIFRA PLANA» si casi todos los vídeos sacan lo mismo (20-12: YouTube 880–1.040 visitas en la mitad de los vídeos; las visitas se paran a las ~24 h y no distinguen opciones: mirar % visto). Autopsia (`autopsy` en `_performance.json`) de lo que saque < 0,5; lo > 1,5 se repite.
- **Formato fijado (Luis, 14-12-2026): sátira de la vida en EE. UU.** (`topic: us_satire`, fijado con `humor.focus_exp` en `channel.json`:
  todos los vídeos lo llevan hasta que Luis diga otra cosa; quitarlo de ahí para volver a explorar). Ideas primero de la nave
  `foco-us_satire.json`. Earl hace el ridículo, cada bando caricaturizado por igual; marcas nombradas, logos solo de parodia; famosos
  reales nunca con su cara ni su voz (personaje inventado parecido).
- Ideas locas que Luis quiere (14-12-2026): vida alternativa en otra época con ascenso épico, ciencia ficción cotidiana, guerra con el vecino,
  pareja absurda, la vida entera en 45 s. Nunca chistes con la esclavitud ni con víctimas reales.

- **Nosotros frente a los virales** (`python -m cutaway.engine.viral_gap`, 20-12-2026): compara con las fichas de `ideas/virales/` duración, palabras/s, segundos por plano, planos con cámara quieta y primeros planos. Hoy, frente a los virales CONTADOS (≈ 60 s): hablamos ×1,6 más rápido (2,85 vs 1,76 palabras/s: ellos dejan huecos donde solo se ve la acción), cortamos el doble (1,6 s vs 3,4 s por plano), movemos la cámara en el 97 % de los beats (ellos la dejan quieta en la mitad) y no tenemos primeros planos (ellos 19 %; los MUDOS de 15–22 s, 48 %). Las recreaciones (`viral_ref`) ya copian eso; el resto de guiones, no.

## Taller de mejora nocturno (Luis, 14-12-2026: «que el bot se vaya automejorando solo»)
Cada noche (01:37) UNA mejora de `mejoras/backlog.md`, detrás de un nombre (`cutaway/render/src/upgrades.ts` + `spec.json` → `upgrades` +
opción de la pieza `upgrade`; el episodio la activa con `"upgrades": [...]`), con pruebas y antes/después para Luis. La audiencia decide.
Cambios grandes de aspecto (rediseñar personajes, estilo nuevo, personajes nuevos) solo con Luis.

## Mejora continua por bloques (Luis, 20-12-2026 22:26: «cada hora, sin que yo esté detrás»)
La tarea programada «Mejora del motor por bloques» hace cada hora UNA tarea de `mejoras/bloques.md` (10 bloques que rotan: dibujos,
personajes, escenarios, cámara, acciones, fluidez, sonido, gancho, robustez, datos). Ese archivo es la memoria entre ejecuciones: candado
(`EN CURSO`/`LIBRE`), ramas en espera `taller/<nombre>` cuando hay producción en marcha, y diario. Al acabarse las tareas, revisión nueva y
ciclo nuevo. Cualquier sesión que mejore el motor a mano: mira el candado antes y apunta lo hecho en el diario. Pausa: archivo `mejoras/PAUSA_MEJORAS`.
- B9 (20-12): **guardar estado desde un flujo** = hacer el commit y `bash scripts/dev/git_save.sh "mensaje de error"` (nunca un bucle de `git pull --rebase` a mano: se atasca con un conflicto). Mezcla `_testlane.json`, `_produced.json` y `_performance.json` por estructura (`json_merge.py`). En ORYNAX los flujos `motor-*.yml` cambiados se instalan a mano con `install_motor.py`.
- B9 (20-12): `cutaway/tests/test_errores_controles.py` = controles de errores de `docs/errores.md` que solo tenían instrucción: listas de reparto iguales en validador/`Toon3D`/`InfoScene`/`Comedy`, pruebas sin `dutch` en exteriores del kit (`testlane.autofix` → `orbit`) y render con el commit revisado (`prod/<id>`, `inputs.sha`).

## Humor de Earl (Luis, 11–12-12-2026)
- `"format": "humor"`: remate en cada frase, voz rápida (voz del humor: **Achird**; Rocco: Puck), cortes secos, subtítulos karaoke, cuenta atrás.
  Detalle en `cutaway/EPISODE_FORMAT.md` (lee solo las secciones del humor: «Estilo del humor», «Experimentos del humor», «Personaje secundario», «Qué ideas elige Luis»,
  «Cámara dinámica en el humor 3D»).
- **Escenarios rellenos y gente de fondo variada** (Luis, 19-12-2026: «hay escenarios muy vacíos, mejora fondos y personajes de fondo»):
  `Dressing.ts` rellena SOLO cada sitio del kit al montarlo si la franja de detrás del protagonista está pobre: piezas del tema del sitio
  (por palabras del nombre/descripción) y figurantes, cuadros en la pared libre, 1–2 personas que pasan andando por un carril libre y
  alfombra o marcas en el suelo de delante (planas). Cada pieza se prueba y se quita si choca, se sale o queda delante; lo alto va a los
  lados (|x| ≥ 1,8) para no tapar el centro del fondo. `"dress": false` en el sitio lo desactiva. Los figurantes (`figure`) salen cada uno
  distinto (piel, peinado: corto/largo/moño/afro/pinchos/calvo, gafas, barba, ropa, altura 1,45–1,94 m), la mitad habla con las manos y
  tienen piernas que andan (grupos `gesto`, `piernaL/R` en `ClayFigures.ts`; el brazo que gesticula no cuenta para «atravesar», `bodyBox`).
  Actividades de los figurantes (19-12-2026): `figure` con `"sit": true` (sentado en su propia silla; rodillas `rodillaL/R`) y `"act": "drink"|"eat"|"read"`
  (vaso, hamburguesa o libro en la mano, que se lleva a la boca cada ~3,4 s). El relleno ya los usa por tema (bar: beben; restaurante: comen sentados;
  oficina y sala de espera: sentados, leyendo).
  **Los lados también** (Luis, 20-12-2026 02:46: «cuando la cámara balancea a izquierda y derecha se ve que el escenario está más vacío que
  en el centro; no se pueden ver vacíos en ningún momento»): `sideFill` rellena las dos franjas laterales (de 2,9 m hasta la pared, o hasta
  10 m en la calle; de la pared del fondo hasta la altura del protagonista) con piezas del tema, gente y, en la calle, coches, farolas,
  bocas de riego y árboles; `sideWallDecor` cuelga cuadros en las paredes laterales y `sideGround` pone manchas y grietas suaves en el
  suelo de los lados en exteriores. Comprobar con los extremos del giro de cámara (`orbit` ±0,55 rad), no con el plano central.
  **Luz de las salas oscuras** (19-12-2026): cuanto más oscuras la pared y el suelo del sitio, más luz ambiente cálida y 3 lámparas colgadas
  sobre la pared del fondo (`lightDarkRoom` en `KitSets.ts`); `"mood": "dark"` en el sitio lo deja oscuro a propósito.
- **100 escenarios nuevos** (Luis, 19-12-2026: «piensa en 100 historias y sus 100 escenarios y déjalos en el motor para GitHub»): lista de
  historias → escenario en `mejoras/historias-100.md` (DMV, HOA, jurado, DMV, bolera, escape room, comisaría de impuestos, Costco, drive-in,
  rodeo, crucero, plató de concurso, Mission Control…). En el kit como el resto (lo principal al centro del fondo); las pruebas los usan por su descripción.
  Iterar rápido con un escenario: `node cutaway/render/tools/check_sets.mjs --only toon_a,toon_b`.
- **Kit de escenarios** (Luis, 14-12-2026: «una base de escenarios muy amplia»): 80 sitios genéricos completos (oficina, colegio, hospital, playa,
  estadio, desierto…) descritos como datos en `cutaway/render/src/kit_places.json` y construidos con piezas a escala en `KitSets.ts`. Sitio nuevo =
  entrada en el JSON (+ pieza en `PROPS` si hace falta) y pasar `check_sets.mjs`. Las pruebas automáticas los usan primero.
- **Público** (14-12-2026): piezas `fans` (gente de pie), `pro_stands` (gradas profesionales con gente sentada) y `jumbotron` (pantalla
  gigante, colgada con `hang` o sobre postes); `anim`: cheer, wave, boo, clap, phones, idle; `colors`: colores de los bandos (parodia);
  `signs`: pancartas. Instanciadas (cientos de personas sin frenar el render). Sitios `toon_arena` (pabellón NBA, `size: "arena"`) y
  `toon_stadium` (estadio NFL). Los nombres de sitio son UNA palabra (`toonBase` corta en el segundo `_`).
  + 28 sitios de la sátira de EE. UU. (festival, concierto, discoteca y su pasillo, túneles del pabellón, zona de comida del estadio,
  parque temático, Comic-Con, almacén tipo Costco, Times Square, NASCAR, lucha libre, tailgate, gimnasio, mansión de reality, tienda de
  tecnología, graduación, Las Vegas, Hollywood, pantano, barbacoa de Texas, paseo marítimo, spring break, pickleball, streamer, piso
  diminuto, Black Friday): lista y piezas en `mejoras/backlog.md`.
- **Espiral de giros** (`format: spiral`, fijado en `humor.focus_exp`; referencia @elrizoloco «¿Y si te pierdes en Fabrik?», 14-12-2026):
  situación cotidiana → 4–5 giros absurdos → remate con sitio real. Caricaturas 3D `extras` (aspecto aprobado por Luis el 14-12-2026,
  `humor.caricatures_approved`), gags `maze`/`xray`/`sfx_words`, música `club`/`stadium`. Detalle en EPISODE_FORMAT («Espiral de giros…»).
- **Solo en PRUEBAS** (Luis, 15-12-2026: «esto es para los vídeos de prueba; todas estas cosas hay que ir probándolas»; referencia de
  300.000 likes «vas a la tienda a por agua»): opciones `test_only` del banco (formato `pov_paranoia`, `camera: closeup` con `cam: face`,
  `frame: rec`, `hud: game` con gráficos mission/scan/boss, `captions: word`). Las pruebas usan `experiments.plan(..., lane="test")` y su
  foco `humor.test_focus_exp` (solo el tema): exploran formatos (también `spiral`); los vídeos de YouTube siguen con `focus_exp`.
- **Familia y mascotas** (Luis, 18-12-2026: «su padre, su madre, hermano y hermana, novia, un perrete y un gato … cuando sea necesario»):
  gráfico mascota `who: dad|mom|brother|sister|girlfriend|dog|cat` (hueco del secundario: uno por beat, solo 3D `toon_`), `speaker: <el mismo>`
  con su voz (`channel.json → humor.family`); las mascotas no hablan. Solo cuando la historia lo pida. Aspecto y voces aprobados por Luis el
  18-12-2026 (`humor.family_approved`). Construidos en `Toon3D.tsx` (`FAMILY`, `PETS`); control `validate._family_rules`.
- **Reparto nuevo** (19-12-2026, APROBADO por Luis a las 15:50): `who: cop` (Officer Doug, voz Alnilam), `boss` (Mr. Hargrove,
  Charon), `doctor` (Dr. Reyes, Kore), `cashier` (Tasha, Despina), `grandma` (Grandma June, Gacrux); en ORYNAX, mapaches con su ropa. Van en el
  hueco del secundario como la familia. `humor.cast_approved: true` ya puesto en los dos canales; solo cuando la historia los pida.
- **Conversaciones con voces distintas** (Luis, 21-12-2026 09:26: «si el policía le está diciendo algo, que responda el policía con voces
  distintas»): en la escena, la frase del otro en estilo directo y `"says": [{"who": "cop", "text": "<trozo exacto de narration>"}]`; esa
  frase sale con su voz (`humor.family`/`secondary`) y su boca, el resto con el narrador, cambiando de voz a mitad de escena
  (`validate.says_pieces`, `run.speaker_runs`, `turns` de `timeline` → `speakerAt` en Episode.tsx). Desde el 22-12 el validador rechaza
  el diálogo contado de alguien que sale en plano («the cashier asks how I am», `_says_rules`). Detalle en EPISODE_FORMAT («Personaje secundario»).
  **Plano y contraplano** (21-12-2026, Luis: «ponte a probar eso»): mientras el otro dice su frase de `says`, la cámara corta a un plano medio
  suyo (cabeza y torso, un poco desde el lado de Earl, se ve su hombro), y cuando Earl contesta después, al de Earl; el primer turno de Earl
  sigue en el plano general. No con detalle, acción (`stage`), POV ni `insert`, y el encuadre automático (`frameCast`) no lo abre. `TurnCtx`
  (Episode.tsx `turnAt`) → `talkFocus` en Toon3D.tsx. Es automático: basta con escribir `says`.
- **Aspecto del reparto `cast_v2` = NORMA** (aprobado por Luis, 21-12-2026 14:32: «me parece bien las caras que has hecho nuevas»): en la
  familia y el reparto, ojos más grandes con brillo, flequillo de 3 mechones y patillas (tapa la línea de la frente), chaqueta, rebeca y bata
  redondeadas que dejan ver la camisa (`overShell`), y la camiseta de Earl sin la tabla plana del pecho. Lo añade `validate.hook_upgrades`;
  `check_sets` lo prueba. **Cuerpo `body_v2` = NORMA** (aprobado por Luis, 21-12-2026 15:09; lo añade `validate.hook_upgrades`): torso con forma (`torsoShape`), más ancho, hombros redondos,
  piernas con volumen, manos más grandes y zapatos con puntera; Earl, Rocco y Gary no cambian.
  **Cuerpo de los protagonistas `hero_body` = NORMA** (aprobado por Luis, 21-12-2026 15:39; lo añade `validate.hook_upgrades`): ese cuerpo en Earl, Rocco y Gary: piernas y brazos con más volumen, botas/zapatillas redondas con suela (`roundShoe`, misma altura de suela), hombros redondos y manos ×1,22 (`bigHands`); Gary además con el torso con forma y el cinturón a su medida.
  **Cinturones pegados al cuerpo** (Luis, 21-12-2026: «los cinturones se ven rarísimos, sobresalen del cuerpo»): `waistBelt` = aro elíptico
  que abraza la cintura con la hebilla delante, en Earl, Gary, la familia y el cinturón de servicio del policía (antes cajas más anchas y
  hondas que el tronco, como una bandeja).
- **Reacciones de fondo** (18-12-2026): si el guion NO pone `pose` al acompañante (familia, Gary, mascotas), reacciona solo al gesto del protagonista 0,25 s después (`REACT` en `InfoScene.tsx`: se asusta, se tapa la cara, celebra…). Con `pose` escrita manda el guion. Público: `gear: true` en `fans`/`pro_stands` (manos de espuma, vasos, palomitas) y pieza `stage_fx` (humo, fuego, confeti) en conciertos.
- **Vídeo de la discoteca** (Luis, 21-12-2026: «qué pasaría si te cagaras en una discoteca… crea todas las acciones, escenarios, el pantalón sucio»): en la mascota `"pants": "soiling"` (la mancha crece en 0,9 s con pedorreta y chof, y él se da la vuelta para mirarse el culo y vuelve) o `"soiled"` (ya está): mancha marrón en el culo con bulto y manchurrones, por detrás y por dentro de los muslos y churretes que bajan (`soilPants`, Earl y Rocco); pose `clench` (aguantarse: manos al trasero, rodillas juntas, de puntillas a ratos, temblando); `"gait": "waddle"` con `pose: walk` (andar de pato a 0,8 m/s, piernas abiertas y rígidas, balanceo, brazos abiertos; vale para todos); beat `"fx": "stink"` (líneas verdes onduladas y nubecillas detrás, tres moscas dando vueltas, zumbido; la gente del sitio se gira, se echa atrás y se tapa la nariz: `CROWD.stink`); `"drop": "tp"` (rollos de papel higiénico). Sitios `toon_clubloo` (baño de la discoteca: cabinas con neón, una OUT OF ORDER, encargada con mostrador de colonias, caramelos, piruletas y bote de propinas, secamanos, cola) y `toon_pantsad` (teletienda de madrugada: pantalones antimanchas en maniquíes, 1-800-OOPS). Piezas `loo_stalls`, `hand_dryer`, `attendant_tray`, `pants_display`. Validador: `validate.PANTS`, `GAITS`; sonidos `sfx2.fart`, `squelch`, `fly_buzz`.
- **Historias por días y la barbacoa del barrio** (idea de Luis, 26-12-2026; `NORMAS.md` §25): vecinos con cara propia (`loretta` con voz; `otis`, `bernice`, `odessa`, `marcus`, `tanya`, `denise`, `deejay`, `nia` y `jay` como gente del sitio), sitios `toon_ck*` (`Pieces12.ts`),
  `"tag": "DAY 5"`, la música que se para como un disco (`"music": "stop"`), la foto con destello (`"photo": "PIE"`), `"hit": true` para clavar un plano en su palabra, `"mark": false` para quitar el signo de encima de la cabeza y las músicas `barbacoa` y `entierro`.
- **Vista previa animada** (26-12-2026): `python3 scripts/dev/animatica.py episodes/<id>.json` monta el vídeo entero a mitad de tamaño con música, efectos y una voz provisional local (no es la del canal ni se publica): enseña el ritmo, que la hoja de planos no enseña. No gasta voz buena ni GitHub.
- **Apuros de cualquiera, voz por personaje y voz por adelantado** (27-12-2026; `NORMAS.md` §32): cómo se escribe un vídeo sobre algo que le ha pasado a todo el mundo, las piezas nuevas (coche por dentro y de frente, agua que sube, pasillo de
  supermercado, fila de avión o cine, tarta, banda…), `"dress"` y `"load"` en los actores, y `gh workflow run voz.yml -f episodes="…"` para grabar la voz buena antes del render: una petición por personaje.
- **Ensayo sin dibujar** (26-12-2026; `NORMAS.md` §28): `python3 -m cutaway.engine.ensayo episodes/<guion>.json` (o un `props.json`) mide el vídeo entero en ~30 s, sin dibujar ni gastar voz: saltos de cámara, cuerpos dentro de muebles, caras cortadas, lo que sale o entra de golpe. Pásalo a cada guion ANTES de lanzarlo y tras cualquier cambio de cámara o de encuadre. En producción corre solo y sus avisos van al control de calidad (`ensayo.json`).
- **Navidad / Papá Noel** (Luis, 21-12-2026: «pillas a un ladrón y es Papá Noel»): `who: santa` (Papá Noel: traje rojo con ribete blanco, barba, gorro, cinturón con hebilla dorada; voz Orus; en ORYNAX mapache de rojo), `hat: "santa"` para Earl/Rocco, piezas `reindeer` (con `y` vuela trotando; `angry`, `lamp`), `sleigh` (con `y` vuela), `fireplace` (calcetines, fuego, `chimney`), `chimney`, y `figure` con `"elf": true` (elfo bajito con gorro verde). Sitios `toon_xmasden` (salón de Nochebuena con chimenea), `toon_santayard` (jardín nevado de noche con trineo y renos sobre el tejado) y `toon_elfcourt` (tribunal del Polo Norte con un reno de juez: `shows: "trial"`). Sin Rudolph ni nariz roja (personaje protegido).
- **Nochevieja en Times Square / armadura casera** (Luis, 22-12-2026: «celebrar el año en Times Square, lo de Iron Man»): Iron Man es protegido, así que la armadura es ORIGINAL y de broma: `"outfit": {"kind": "armor"}` (Earl/Rocco: caja de mudanza con «HOMEMADE» a rotulador y cinta americana, hombreras de cartón, tubos de secadora en los brazos, dos sopladores de hojas VERDES a la espalda y casco de caja con la cara al aire, antena de percha y linterna; nada de rojo y dorado, ni círculo que brilla en el pecho, ni máscara). Vuela con `"fly": "up|hover|launch|land|sputter|crash"` en la mascota (solo con la armadura; `Flight.ts`: chorros de hojas y aire por las boquillas, humo negro y caída a 1,7 s con `sputter`, se estampa a 0,75 s con `crash`; zumbido de soplador `sfx2.leaf_blower`). Sitio `toon_nyeroof` (azotea con la bola de cristales en su mástil y «2027») y beat `"ball": "drop"` (la bola baja por el mástil en 2,4 s; solo ahí). Objeto `prop: "duct_tape"`.
- **Bomberos y pavo** (23-12-2026, prueba E5; maletas `suitcase_pile` en `inlawporch` e `inlawden`): `stage: "firefighters"` (arrive → spray con la manguera → dinner, comiendo muslos), ropa `firefighter` (casco rojo, bandas reflectantes) y `prop: "turkey"` (pavo asado en bandeja). Validador: una acción de `stage` cuyo paso tiene papeles comiendo/bebiendo/bailando cuenta como «se ve».
- **La Luna** (23-12-2026, prueba de Rocco elegida por Luis; y `toon_icerink`, pista de hielo con árbol gigante y pieza plana `ice_rink`): sitio `toon_launchpad` (plataforma con el cohete `rocket` y su torre, sin marcas) y `toon_moon` (polvo gris con cráteres planos que no cuentan como sólidos, rocas, módulo lunar `lunar_lander`, cielo negro con estrellas y la Tierra `earth_sky`, `"dress": false`) y objeto de mano `prop: "fries"` (cucurucho de patatas) y `prop: "cookies"` (plato de galletas de Papá Noel) y `prop: "ham"` (jamón de Navidad).
- **Todo lo narrado, con su objeto** (Luis, 23-12-2026: «si se pelea con una gamba gigante, que aparezca la gamba»; repaso de las 6 pruebas): `crowd` nuevos `vote` (sentados votando a mano alzada), `offer` (le tienden tazas de chocolate) y `flee` (gritan y salen corriendo en diagonal hacia el fondo, pegados a donde está él: si se van de lado se salen del plano); gente del sitio con su ropa: `samples` (señoras de las muestras con delantal, gorra y bandeja: `meatthrone`, `sample`) y `lab` (científicos con bata: `launch`, `space`, `moon`…); `hat: "crown"`; objetos `trash_bag`, `card`, `scanner` (lector amarillo con ventanita roja), `string_lights`, `mug`, `sample_tray`, `bomb`, y ahora la familia y el reparto llevan cualquier `prop` común (antes solo la pala); `drop` `samples`, `suitcases`, `fries`, `drumsticks`; beat `"launch": "go"` (el cohete de `rocket` despega con fuego y humo y la cámara lo sigue; mejor sin mascota en ese beat); piezas `shutter_door` (persiana bajada con candado y cadena) y `towel_castle`; sitios `toon_warehouseexit` y `toon_towelkingdom`; paso `date:steal` (se come la cena de ella). Para «se apagan las luces», `"lights": "off"` (sala a oscuras con la luna por la ventana, 25-12-2026; `spotlight` es un foco de teatro).
- **Borracho a la carrera y móvil perdido** (24-12-2026): correr de verdad todo el beat = `pose: run` sin `path` (con acompañante, `"dir": 1|-1` en los dos; el perro también persigue y con `pose: lie` se tumba jadeando); `"pole": true` + `hang` = vueltas a la farola; beat `"vista": 1.75` abre el plano (barco, cielo) y < 1 lo cierra (algo bajito); `fx`: `breach` (los del `crowd` bajan por cuerdas del techo) → `breached`, `dust` (nube de polvo), `feetfire`, `splash`; `prop: phone_light|phone_dead`; `"call": "911", "call_out": true` = llama él; un acompañante solo en el beat sale centrado y puede llevar `crowd`. Insertos: `phone_hand` (`screen: flash|dead|chat|call|text` con `text` y `msgs`, 25-12), `open_fridge`, `chopper_fleet`, `trace_screen`. Nunca partir «911» en dos líneas del titular (se lee 9/11).
- **Cena familiar y entrar en casa** (23-12-2026, Nochebuena en la casa equivocada): pieza `family_table` (4 sillas al otro lado mirando a cámara, una en cada cabecera —`endL: false` quita la izquierda—, plato y vaso por sitio, jamón; con `focus: true` el beat `insert` enseña el jamón de cerca); beat `"crowd_cast": ["grandma", "n_mom", "n_dad", "n_brother"]` con `crowd` = los primeros del grupo son esos personajes (familia/reparto o vecinos con jersey de Navidad `CROWD_CAST`), sentados a la mesa; `"door": "enter"` = la puerta del fondo se abre y él entra andando hacia la cámara (mejor en un recibidor sin muebles delante, `toon_neighborhall`); piezas `coat_rack`, `wreath`, `family_photos`; sitios `toon_xmasevestreet` (dos casas iguales), `toon_neighbordining`, `toon_neighborhall`. Para cenas: el protagonista de pie junto a la mesa (con `sit` su silla mira a cámara, de espaldas a la mesa).
- **Caídas con física** (18-12-2026): `"drop": "boxes|cans|balls|presents|money|pizza|tp|samples|suitcases|fries|drumsticks|donuts|burgers|tacos|hotdogs|cookies|sandwiches"` en un beat 3D: lluvia de objetos que caen a los lados y por detrás del protagonista y rebotan (Rapier, `buildDrop`). Para el gag que irrumpe: la tarta, los regalos, el dinero…
- **Clima y hora del día** (18-12-2026): en un beat 3D, `"weather": "rain|snow|storm|wind"` (lluvia, nieve con el suelo cubierto, tormenta con relámpagos, hojas volando; solo exteriores) y `"time_of_day": "sunset|night|day"` (cielo, luz y niebla de atardecer o noche con estrellas; también interiores). Con su sonido (`sfx._toon_weather`: lluvia, trueno en cada relámpago, viento, grillos de noche) y ventanas encendidas de noche. Con lluvia y tormenta el suelo se ve mojado (más oscuro y frío) y las gotas salpican en anillos que se abren en el suelo (`splashAt`, 20-12-2026). Solo cuando la historia lo pida (Black Friday nevando, barbacoa bajo la lluvia…). `Atmos.ts`, control `validate._atmos_rules`.
- **Poses de cuerpo entero** (18-12-2026): `pose: jump` (salto en bucle), `fall` (resbalón: de espaldas con las piernas al aire, pataleando) y `dance` (baile) en todos los humanos 3D (`bigPose` en `Toon3D.tsx`), con efecto de dibujos, partículas y reacción del acompañante; `jump` y `fall` valen para `action_open`.
- **Actitud / expresiones** (Luis, 18-12-2026: «cara de enfadado, de contento, expresiones faciales»): `mood` del gráfico mascota: happy, angry, sad, shock, scared, smug, love, evil, cry, disgust, confused, bored (sin mood = neutra). Cambia párpados, mirada, cejas, boca (cerrada y hablando), marcas (vena, sudor, lágrimas, rubor, «?», sombra) y cuerpo (cabeza gacha, temblor de rabia…) en Earl, Rocco, Gary y la familia (`ClayEyes.ts`, `ClaySpeech.closedMouth`, `Acting.ts` `MOODS`/`moodBody`). Las marcas ya van siempre; `cartoon_face` solo añade los ojos que saltan. Sin dientes con la boca cerrada (norma de la voz).
- **Fumado, borracho o de resaca es un ESTADO, no una cara** (Luis, 22-12-2026: «los ojos rojísimos, exageradamente rojos, y una cara de gilipollas»; 28-12: «hay que mejorar las caras de los de fumado y bebido»; NORMAS §41): sale solo de la narración («you're so drunk», «on zaza», «high», «hangover»: `engine/buzz.py`) y dura todo el vídeo; el `mood` queda libre para lo que siente en cada plano (contento, asustado…) y se ve a través del estado (`Tipsy.ts`). A mano: `"state": "drunk|stoned|hungover|sober"` en la mascota o en la pieza `actor`; `"hics": false` en el guion quita el hipo. Ya no hace falta `mood: "stoned"` en cada plano.
- **La hora sale sola de la frase** (25-12-2026, `engine/daylight.py`): «It's 3 AM», «every night», «the lights go out» o la tarjeta de hora ponen `time_of_day` (y `"lights": "off"` si duermen o se va la luz); a mano: `sunset|night|day`. Y «it starts snowing», «in the pouring rain» ponen `weather`, que ahora vale también en interiores con ventanas (`windows: true`): se ve caer fuera. Casa de noche: `Paint.nightRoom` (NORMAS §19).
- **Luces de fiesta** (19-12-2026): `"lights": "party"` en un beat 3D → sala en penumbra, 4 focos de colores que barren el suelo detrás del protagonista (sin taparle la cara) y bola de espejos con destellos (`Party.ts`, control `validate._lights_rules`). Para discoteca, boda, fiesta, concierto, bar… sobre todo en los de borrachera; con `time_of_day: night` en exteriores.
- **Efectos grabados** (Luis, 19-12-2026, Lumina SFX): lluvia, tormenta, viento, grillos y truenos ya son grabaciones reales (al mismo nivel que la síntesis de antes) y el motor añade solo pasos según el suelo (interior: baldosa/madera; exterior: hierba/grava) con `walk`/`run`, resbalón + golpe con `fall` y ruido de las cajas/pelotas de `drop`. `cutaway/sfx_lib/` (licencia en su NOTICE.md: no redistribuir como pack), `sfx_lib.py`; sin ffmpeg o sin archivo vuelve a la síntesis.
- **Andar de verdad por el escenario** (Luis, 18-12-2026: «que se mueva de verdad por la tienda, no en su sitio con la cámara moviéndose»): con `pose: walk|run` el personaje recorre el sitio a velocidad real (1,3 / 3,4 m/s) hacia el centro, mirando hacia donde va, con los pasos al ritmo de lo que avanza, y la cámara le sigue; con `"path": [[x 0–1, profundidad m], …]` en el gráfico mascota hace el recorrido que quieras (hacia el fondo, hasta otro personaje…) y al llegar se para. `travelWorld` en `Toon3D.tsx`, control `validate._path_rules`. Con `pose: fall` + `path` corre, resbala al llegar y patina por el suelo con inercia hasta frenar. Con dos personajes en plano se giran el uno hacia el otro (3/4, la cara sigue viéndose) y cualquiera de los dos con `path` puede andar hasta el otro (también el acompañante). Al caer, la cámara da un golpe de 7 fotogramas. La gente de los escenarios (`figure`) respira, se balancea y mira a otro lado cada ~2,5 s (`still: true` para estatuas y maniquíes). **El sitio reacciona** (19-12-2026): cuando el protagonista se cae, baila, salta, celebra, pone cara de susto/enfado/amor o hay `drop`, la gente del escenario (`figure` y el público `fans`) se gira a mirarle, cada uno con su retraso, y con lo gordo (caída, susto, objetos) se echa atrás y el público levanta las manos (`CROWD` en `KitSets.ts`). Úsalo en cada frase de movimiento («you run to…», «you walk into…»).
- **Acciones de la vida diaria** (Luis, 19-12-2026: «sentados, que se levanten, que no choquen, entrar en un establecimiento y que se abran
  las puertas, abrir una puerta, beber agua»): poses `sit` (aparece una silla debajo: ya no flota; el validador lo permite en 3D), `stand_up`
  (se levanta en 0,7 s), `drink` (botella o vaso a la boca y cabeza atrás, en bucle; sin `prop` lleva `water`; también `prop: "cup"`) y
  `open_door`. Campo del beat `"door": "slide"` (puertas automáticas de cristal: con `walk`/`run` va hacia ellas y se abren solas al
  acercarse; en la calle con su fachada) o `"swing"` (puerta de madera en la pared del fondo: llega, alarga la mano y la abre). Los
  recorridos (`walk`/`run`/`path`, también el del acompañante) rodean muebles y gente (`Actions3D.avoid`): nunca los atraviesan.
  `rigFor`/`actArms` en `Toon3D.tsx`, `Actions3D.ts`, control `validate._door_rules`.
- **Lo que se narra se ve** (Luis, 19-12-2026: «si se casa un tío debería aparecer un cura, las dos personas y la acción de casarse… al
  detalle, en cambios de plano, cambios de cámara»): campo del beat `"stage": "<acción>"` o `"<acción>:<paso>"` (25 acciones en
  `cutaway/render/src/stages.json`: wedding, proposal, arrest, trial, funeral, birth, graduation, fired, hired, checkout, date, award, news,
  speech, concert, party, doctor, bbq, army, dunk, touchdown, workout, eating_contest, flight, black_friday). `Stage3D.ts` monta alrededor del protagonista la gente con su ropa (cura con alzacuellos,
  novia con velo y ramo, policías con esposas, juez con toga y mazo sobre su tarima, doctora con fonendo…), su objeto en la mano, las piezas
  (arco de flores, estrado, ataúd, caja registradora…) y los gestos por pasos (votos → anillos → beso con confeti y corazón). Cada paso es un
  plano: `wide` (todos), `two` (él y su pareja) o `detail` (el objeto de cerca, de frente a quien lo enseña; lo que se cruza delante no sale
  en ese plano). Sin paso escrito el beat recorre los pasos con cortes (≥ 0,9 s cada uno); para elegir cada plano, un beat por paso.
  Pose `kneel`, objetos `ring`, `diploma`, `mic`. `"stage_partner": "nacho_cop"` = una pieza del kit hace de pareja. Sonido por paso
  (aplauso, mazo, destello, clic de esposas: `sfx._toon_stage`). Lo del escenario que estorba se oculta mientras dura; el protagonista
  quieto en ese beat. **Control** `validate.narrated_actions`: si la narración de una escena 3D cuenta una acción del catálogo (por sus
  `triggers`) y ningún beat la monta (`stage`), la enseña el escenario (`shows`) o una forma `alt` (luces de fiesta, trofeo en la mano…),
  el episodio se rechaza con el arreglo exacto. La revisión visual de las pruebas también rechaza acciones narradas que no se ven.
- **Transiciones entre escenas** (Luis, 19-12-2026: «transiciones chulas, que no sea un corte y ya está, que sigan el dinamismo»):
  `cutaway/engine/transitions.py` elige para cada escena del humor (desde el 19-12) `whippan` (barrido con líneas de velocidad en la
  dirección en que corría), `punch` (zoom de impacto: caídas, sustos, `drop`), `spin` (saltos de tiempo: «you wake up», «Thursday»),
  `swipe` (franjas de colores en diagonal: de dentro a fuera), `glitch` (fiesta, borrachera, zaza, tormenta), `smash` (destello y golpe:
  gag que irrumpe, `reveal`), `iris` (el remate final, como en los dibujos clásicos), `blink` (párpados: despertarse, desmayarse, soñar),
  `whipv` (barrido vertical: saltar, volar, tejado, cohete) y `star` (estrella desde el protagonista: ganar, fama, bodas, premios), sin
  repetir las dos anteriores. Van CENTRADAS en el corte (la mitad antes, con la escena nueva quieta en su primer fotograma con `Freeze`;
  el impacto `smash` justo en el corte). Se animan las DOS
  escenas a la vez y una capa de efecto encima (`Transitions.tsx`: `TrWrap`, `TrFx`), con su sonido (`sfx2.HUMOR_SOUNDS`). En el guion:
  `transition: auto` o una a mano; corte seco solo con `"hard_cut": true` en la escena. Titulares y subtítulos se leen durante la transición.
- **10 mejoras de viralidad** (Luis, 19-12-2026: «haz las 10»):
  1. `opening: teaser` (boost): 0,8 s del plano más loco del vídeo congelado con «⏪ REWIND», golpe y rebobinado, y luego la historia
     (`timeline.teaser`, `TeaserOpen` en Episode.tsx; el guion no cambia). 2. En PRUEBAS el único cambio de cada vídeo va primero al gancho
     (`opening`) hasta tener 3 medidos de cada uno (TikTok, % visto); el gancho que gane claro (×1,2) pasa solo a YouTube (`experiments.test_winner`).
  3. Final en bucle por defecto en YouTube (`focus_exp.ending: loop` en los dos canales). 4. Retención segundo a segundo (`retention.py`,
     YouTube Analytics `audienceWatchRatio`): dónde se va la gente, con segundo, escena y frase, en el análisis diario; necesita el permiso
     `yt-analytics.readonly` del token (paso pendiente de Luis). 5. Sobresalto cada 2–3 s: en un beat largo sin cambio el render mete un
     golpe de zoom con su sonido (`timeline.nudges`). 6. `cast: recurring` (boost): un personaje fijo dice su coletilla tal cual
     (`channel.json → humor.catchphrases`). 7. `ending: spot_it` (boost): `"easter_egg": "duck"` en el episodio y el motor esconde ese objeto
     en un rincón libre de cada escena 3D; la última frase pregunta si lo han visto. 8. Temas del día: `trends-daily.yml` (10:17) lee las
     tendencias de EE. UU. (Google Trends RSS), quita lo trágico y escribe premisas en `ideas/tendencias/`, que las pruebas usan primero.
  9. Portada = el beat con más acción y cara más exagerada (`packaging.cover_time`, nunca el avance); título puntuado (`packaging.score_title`,
     mínimo 55/100 desde el 20-12, con consejos). 10. Hora por red: el análisis diario calcula la mejor franja de TikTok e Instagram y, con datos
     claros (≥ 5 vídeos por franja y +25 %), guarda `humor.network_offsets` (±4 h; YouTube nunca se mueve) que usa la publicación (`best_hours.py`).
- **Movimiento de dibujos que se ve bien** (Luis, 19-12-2026: «que parezcan de dibujos y se vean bien; que el movimiento no te eche para atrás»):
  cada pose nueva sale DESDE la del beat anterior (`Person3D.from`; antes los brazos bajaban a cero y volvían a subir en cada beat) con
  anticipación de 2 fotogramas, arco rápido y rebote del ~10 % que se asienta en 0,35 s (`spring`); en las poses quietas los brazos derivan
  2–4° y el del gesto marca el ritmo de la voz (`alive`); el peso pasa de un pie a otro, la cabeza asiente al hablar y al llegar andando las
  piernas se asientan (`settle`); al andar y correr los hombros giran contra las piernas. Vale para Earl, Rocco, Gary, la familia y el reparto.
- **Acabado de dibujos animados `cartoon_ink`** (Luis, 20-12-2026 02:24: «que se acabe viendo como si fuera dibujos animados explicando
  historias locas»): contorno de tinta (siluetas y cantos, nada a ras de suelo, más tenue a lo lejos), sombras en 3 tonos planos (cel) y
  colores un poco más vivos, en el pase final (`INK_GLSL` en `Toon3D.tsx`): vale para personajes, fondos y objetos sin tocar modelos. Mismo
  tiempo de render. **NORMA desde el 20-12-2026 (aprobado por Luis, 02:40: «ponerlo en todos»)**: el motor lo añade siempre en el humor 3D
  (`validate.hook_upgrades`, junto a `clay_depth`), en YouTube y en pruebas, en los dos canales. No se escribe en el episodio.
- **Acabado de la imagen** (Luis, 19-12-2026 21:59: «sigue mejorando cómo se ven los vídeos»; revisado sobre el vídeo de las setas): en todo
  el 3D, viñeta suave (las esquinas bajan un 20 % y la vista va al personaje), sombras un pelo frías y resplandor de lo que brilla con color
  (setas luminosas, gemas, neones, focos; el cielo y el blanco casi no, `glow()` en el pase final). El cartel grande del marcador `arcade`
  ya no repite el titular («FINAL BOSS» bajo «FINAL BOSS YOUR LANDLORD», «PLAYER 1» bajo «PLAYER ONE», «+1 LIFE» bajo «BONUS HEART +1»:
  `arcadeDupe`); si no coinciden, sale.
- **Mejores movimientos** (Luis, 19-12-2026 21:43: «quiero mejores en los movimientos»; revisado con fotogramas seguidos): al andar y correr
  el cuerpo va 3/4 de cara a la cámara (`cheat3q`: antes iba de perfil o casi de espaldas), brazos con más vaivén y codo que se dobla al ir
  delante (`strideArms(…, s1)`), rodillas más altas, vaivén de cadera, y en la carrera más inclinación y vuelo en cada zancada; baile con
  tres coreografías que se turnan cada 2 s (`danceArms`: brazos alternos, «disco», manos arriba) con bote de rodillas y paso a los lados;
  salto en parábola de verdad (0,85, el doble de alto) con brazos atrás al coger impulso y arriba en el aire (`jumpArms`); al bailar o
  saltar el objeto no cambia de mano; estela de la carrera discreta (2 copias muy transparentes, antes 3 blancas que ensuciaban).
- **Gestos con vida** (Luis, 19-12-2026 22:09: «sigue mejorando cómo se mueven los personajes»): cinco poses que eran una foto fija ahora se
  mueven (`rigBase` con tiempo + `bigPose`): `panic` agita los brazos sin control y patalea en el sitio temblando, `wave` saluda de verdad
  (la mano va y viene), `cheer` bombea los puños botando, `shrug` sube hombros y palmas con la cabeza ladeada y vuelve cada 1,7 s, y al
  hablar (`talk`, `point`, `shrug`, `stand`…) las manos marcan la voz y cada ~2,3 s abren las palmas para remarcar (`alive`). Para todos.
- **Gestos que se entienden** (Luis, 19-12-2026 22:45: «sigue mejorando los personajes»): `think` lleva la mano a la barbilla dando
  golpecitos con el otro brazo cruzado, `facepalm` pone la palma en la frente y niega, `plead` junta las manos delante temblando y encorvado,
  `recoil` da un respingo hacia atrás (`actArms`/`bigPose`). El cartel `sign` no va con poses de manos a la cara o delante (el validador lo
  rechaza: lo tapaba). Arreglo: con dos personajes en plano el acompañante ya no sale de espaldas al mirar a Earl (`faceTurn`, como mucho 3/4).
- **22 movimientos nuevos** (Luis, 19-12-2026: «mira el canal, haz la lista de los que faltan y añádelos»; salen de lo que pedían los guiones
  y en 3D salía «de pie»): `flex`, `scream`, `salute`, `stretch`, `hang`, `hide` (agachado tapándose), `bow`, `kiss`, `sneak` (de puntillas),
  `spin`, `lie` (tumbado: desmayarse, dormir), `shiver`, `punch` (al aire), `hug`, `phone`, `cover` (manos a la cara), `clap`, `give` (pagar,
  dar), `grab` (robar, coger), `write` (firmar), `pull` (tirar de algo), `eat`. Alias: dead/faint/sleep→lie, struggle→pull, call→phone,
  pay→give, sign→write… (`POSE_ALIAS`). Los de brazos hacia delante giran el cuerpo 3/4 para que se lean de perfil. Lista en
  `validate.POSES_3D` = `Toon3D.POSES_3D`; objeto por defecto: eat→burger, phone→smartphone, give→cash.
- **12 mejoras visuales** (Luis, 19-12-2026: «haz las 10»; `Cartoon.ts`, pase final de `Toon3D.tsx`, `FreezeTag` en InfoScene, control `validate._look_rules`):
  solas (sin escribir nada): manos con forma (puño, señalar, pulgar, abierta; pose nueva `thumbs_up`), estirones del brazo en gestos rápidos,
  inercia de gorra y barriga, mirada que sigue al otro personaje y a lo que cae (`drop`), fotograma de impacto en blanco y negro con rayos
  (punch, scream, fall, golpe del `boss_fight`), fondo desenfocado en planos cerrados (`stage` two/detail, POV, tamaño ≥ 0,4), color según el
  momento (fiesta, jefe, transformación, triste, noche, atardecer), rayos de luz entre árboles (bosques), motas de polvo en salas oscuras,
  fiesta y guarida, y piezas de `stage` que aparecen con rebote. En el guion: beat `"freeze": "YEP. THAT'S ME."` (congela a los 0,45 s,
  rótulo, flecha y disco rayado), `"grade": "party|boss|power|sad|night|sunset|warm|cool|none"`; en la mascota `"pov": true` (plano en primera
  persona con sus brazos y lo que lleva; sin insert ni stage), `"sides": {"left": "EGO", "right": "WALLET", "talk": "left"}` (dos mini
  protagonistas con cartel sobre los hombros, para los guiones de dos bandos) y `"glance": "left|right|up|down|cam"`.
- **Segunda tanda visual** (Luis, 19-12-2026 19:14: «mete todo»; `Cartoon.ts`, control `validate._look_rules`). Solas: estela de velocidad al
  correr (3 copias, polvo al arrancar y remolino en las piernas), nube de humo «¡puf!» al cambiar de traje y en el `transform` de `powerup`,
  cámara en mano (pánico, huir, sustos), cambio de enfoque al que habla con dos personajes, y boca según el sonido (desde el 26-12, doce formas medidas en la voz: `lips.track`, NORMAS §22; `Speech.visemeAt` queda para las vistas previas sin voz).
  En la mascota: `"take": "eyes_pop|jaw_drop|steam|heart_eyes|money_eyes|flat"` (reacciones extremas; `flat` = aplastado como una tortita y
  vuelve con «boing»), `"ride": "cart|scooter|bumper|golf"` (va dentro del vehículo y se mueve con walk/run/path; `chimney` = atascado en una chimenea de ladrillo hasta la cintura, 23-12-2026) y `"sign": "TEXTO"` (cartel
  en la mano, ≤ 18). En el beat: `"slowmo": true` (acción a 1/4 con la cámara girando; no con freeze), `"smash": "vase|tv|cake|plate|piggy|lamp"` (se
  rompe en pedazos a los 0,25 s sobre una mesita a su lado), `"tv": "TEXTO"` (tele con el chiste, ≤ 22), `"panels": 2|3` (viñetas de cómic
  con primer plano y otro ángulo) y `"texts": [{"from": "MOM", "msg": "WHERE ARE YOU"}]` (1–3 notificaciones del móvil con su «ding»).
- **Tercera tanda visual** (Luis, 19-12-2026 19:35: «sigue con mejoras»; `Cartoon.ts`). Solas: estrellas de mareo dando vueltas sobre la
  cabeza (tras `fall`, tumbado o `take: flat`), símbolo que salta sobre la cabeza al empezar el beat según la cara («!» shock, «!!» scared,
  «?» confused, «#!» angry, «♥» love) y grieta en el suelo al caer o aplastarse. En el guion: pose `throw` (coge impulso, suelta a los 0,35 s
  y el `prop` vuela en arco hasta el otro personaje o a un lado; sin prop lanza `ball`) y beat `"fx": "fireworks"` (5 palmeras de colores en el
  cielo detrás, con sus estallidos; mejor con `time_of_day: night`).
- **Cuarta tanda visual** (Luis, 19-12-2026 19:46: «otras 10»; `Cartoon.ts`). Solas: gotas de sudor que saltan de la cabeza (scared, panic,
  shiver, huir) y onda expansiva en el suelo al caer o aplastarse. En la mascota: `"think": "TEXTO"` (bocadillo de pensamiento, ≤ 24) y
  `take` nuevos `soul` (se le sale el alma: copia blanca que sube) y `bighead` (cabezón ×1,8 con rebote). En el beat: `"fx"` nuevos `boom`
  (explosión de dibujos detrás con humo y temblor), `zap` (electrocutado: rayos azules y parpadeo) y `hearts|notes|zzz|cash` (cosas que
  suben flotando alrededor); `"spotlight": true` (foco de teatro: todo a oscuras menos él) y `"lines": "speed|focus"` (líneas de manga:
  velocidad por los bordes o rayas que convergen en el momento dramático).
- **Quinta tanda visual** (Luis, 19-12-2026 19:55: «sigue»; `Cartoon.ts`, overlays en InfoScene). En la mascota, `take` nuevos: `frozen`
  (bloque de hielo con carámbanos), `burnt` (tiznado de negro con humo en la cabeza, tras un `boom`), `float` (globos que se lo llevan hacia
  arriba), `angel` (aureola y alas) y `devil` (cuernos y cola). En el beat: `"fx": "clones"` (seis copias suyas detrás, a todo color),
  `"crack_screen": true` (se raja el cristal de la cámara), `"tbc": true` (se congela en sepia con la flecha «TO BE CONTINUED»; no con
  freeze/slowmo), `"dream": true` (borde de nubes de sueño) y `"grade": "oldfilm"` (película antigua en blanco y negro con grano y rayas;
  también `sepia` y `dream`).
- **Sexta tanda** (Luis, 19-12-2026 20:12: «sigue con mejoras»). **Gags automáticos** (`cutaway/engine/gags.py`, en `timeline.build`): si la
  frase de un beat 3D cuenta algo con efecto de dibujos y el guion no lo puso, el motor lo pone solo (explota → `fx: boom`, electrocutado →
  `zap`, clones → `clones`, se duerme → `zzz`, canta → `notes`, se enamora → `heart_eyes`, jackpot/millonario → `money_eyes`, se muere/se
  desmaya → `soul`, se congela → `frozen`, globos → `float`, cielo → `angel`, infierno → `devil`, mind blown → `bighead`, aplastado → `flat`,
  furioso → `steam`, sin palabras → `jaw_drop`, sueña → `dream`, flashback/años 40–60 → `oldfilm`, fuegos artificiales → `fireworks`, «make it
  rain» → `cash`, lotería → `money_eyes`, se encoge → `tiny`, en llamas → `burnt`). Los gags cuentan para elegir la portada y el avance (`timeline._gag_punch`). Máx. 1 por beat y 3 por vídeo, nunca con
  insert/stage ni si el campo ya está; `"auto_gags": false` lo apaga; queda en `visual.auto_gags`. Nuevos en el beat: `"news": "TITULAR"`
  (periódico que entra girando, ≤ 40), `"achievement": "TEXTO"` (logro desbloqueado, ≤ 30), `"receipt": [["PRETZEL", "$9"], ["TOTAL", "$84"]]`
  (ticket que sale línea a línea, 1–5) y `"travel": ["VEGAS", "OHIO"]` (mapa de aventuras con línea roja y avión, 2–4 paradas); `take: "tiny"` (se encoge).
- **Séptima tanda** (19-12-2026 20:21: «sigue mejorando todo lo que puedas»). Arreglo: lo que monta un beat (vehículo, tarta, explosión, clones,
  fuegos, rayos) se quita al pasar al beat siguiente de la misma escena (`owned()`; antes se quedaba congelado en pantalla; las fotos
  sueltas no lo veían: comprobar con fotogramas seguidos). Solos: pájaros en V cruzando el cielo (exteriores de día), polvo en cada pisada al
  andar o correr y destellos del sol en la lente (exteriores soleados, solo si el sol se ve).
- **Octava tanda** (19-12-2026 20:42, solas, sin escribir nada): zoom de reacción (con `take` eyes_pop, jaw_drop, heart/money_eyes, bighead
  o steam la cámara se acerca de golpe a su cara), el acompañante reacciona al `take` del protagonista (asco con ojos de corazón, susto con
  vapor o diablo, saluda si se va con globos…), la gente del sitio y el público se giran también con los gags (take, boom, zap, clones,
  fuegos, smash) y la explosión y lo que se rompe tienen su fotograma de impacto en blanco y negro.
- **Décima tanda: rótulos de la sátira** (19-12-2026 21:00, `InfoScene.tsx`). En el beat 3D: `"stamp": "DENIED"` (sello de goma que cae de
  golpe con rebote; verde si es APPROVED/PASSED/HIRED, ≤ 14), `"rating": {"stars": 1, "text": "WORST NAP EVER"}` (reseña: estrellas que se
  llenan una a una, texto ≤ 22 opcional), `"chat": ["W EARL", "bro is cooked"]` (chat de directo con LIVE, espectadores y nombres
  inventados, 1–6 mensajes ≤ 22) y `"loading": "BRAIN"` (barra que sube a 99 %, se atasca y da «ERROR: BRAIN NOT FOUND»). Cada uno con su
  sonido. Para el DMV, la HOA, los streamers, las reseñas de Yelp…
- **Undécima tanda: más rótulos** (19-12-2026 21:10, `InfoScene.tsx`). En el beat 3D: `"poll": {"q": "SHOULD EARL?", "a": ["YES", "NO"], "win": 0}`
  (encuesta tipo sticker: las barras se llenan y gana una), `"chart": "up|down|crash"` (gráfica de bolsa que sube, baja o se hunde a pique),
  `"vs": ["EGO", "WALLET"]` (cartel VS de juego de lucha inventado: para los guiones de dos bandos) y `"timecard": "THURSDAY 3:12 AM"` (salto
  de tiempo con reloj de agujas locas). Cada uno con su sonido.
- **Duodécima tanda: el móvil y el día a día** (19-12-2026 21:20, `InfoScene.tsx`). En el beat 3D: `"call": "MOM"` (llamada entrante que vibra
  y él cuelga a los 1,6 s), `"typing": "MOM"` («MOM IS TYPING… (7 MIN)» con los tres puntos que no acaban), `"gps": "RECALCULATING"` (navegador
  con la flecha dando vueltas: «tu madre contra tu GPS») y `"calendar": ["MON", "TUE", "WED"]` (hojas de calendario que se arrancan y salen
  volando: saltos de días). Con sonido. **Como mucho 2 rótulos por beat** (el validador lo rechaza: se tapan y no se leen).
- **Sombreros y gafas** (19-12-2026): en la mascota `"hat": "cowboy|chef|party|helmet|grad|sunglasses"` (sombrero vaquero, gorro de cocinero,
  gorro de fiesta, casco de astronauta, birrete, gafas de sol); van pegados a la cabeza y, salvo las gafas, sustituyen a la gorra mientras
  duran (`Cartoon.hatPass`). Para el rodeo, la cocina, el cumpleaños, el espacio, la graduación, la playa…
- **Objetos de mano** (18-12-2026): además de los de cada personaje, Earl, Rocco y Gary pueden llevar `prop`: burger, hotdog, coffee, taco, bag, megaphone, trophy, cash, popcorn, foam_finger (`COMMON_PROPS`, tamaño de dibujo animado). Van en la mano del brazo levantado (megáfono, trofeo y mano de espuma lucen con `point`/`cheer`).
- **Equipación de parodia** (18-12-2026): en el gráfico mascota de Earl/Rocco, `"outfit": {"kind": "jersey", "c1": "#552583", "c2": "#fdb927", "num": "23", "scarf": true}` (colores del equipo y número; nunca escudo ni nombre oficial). Para fans de la NBA, NFL, NASCAR…
- Escenarios 3D de dibujos (`toon_*`, `Toon3D.tsx`) y Earl 3D de dibujos (`buildEarl3D`) al 33 % del alto; acabado «clay»; objetos hechos de
  piezas a escala real.
- Cámara dinámica por beat (`cam`): whip, orbit, spin, track, crane, dutch, vertigo; `crash`/`push` solo con `insert` (nunca a Earl).
- Ideas aprobadas: Earl exagerado tipo dibujo animado, gag que irrumpe, personaje secundario fijo (**Gary**, vecino perfecto, voz Iapetus; `cast: secondary`, ver «Personaje secundario» en EPISODE_FORMAT), «What if…»,
  actualidad de EE. UU., efectos de sonido por movimiento de cámara. NO: pregunta final de dos opciones.
- **Escenarios:** cada historia lleva los suyos, pensados para ella; no se repiten los de los 3 vídeos de humor anteriores. Si la historia
  coincide de verdad (dos historias que pasan dentro de una casa), se puede reutilizar, justificándolo en `"set_reuse": {sitio: por qué}`.
  Nunca pensar o retorcer el guion para reciclar escenarios (Luis, 14-12-2026).

## Normas comunes de objetos y tamaños (Luis, 11-12-2026: iguales en TODOS los estilos)
Cifras en `cutaway/engine/world_rules.py`: persona de 1,8 m y todo a escala real · persona ≤ 1/4 del alto (Earl/Rocco ≤ 1/3) · lo que se
apoya toca el suelo · el personaje no se despega · nada delante del personaje · nada atraviesa nada (tampoco en movimiento) · nada que no sea
vehículo sobre la calzada (carril 3,5–3,7 m) · escenarios completos (4 paredes, techo, exteriores en 360°).

## Producciones en marcha: no tocar los gráficos (20-12-2026)
Varias sesiones mejorando el motor a la vez rompieron producciones: cada cambio en `cutaway/render/src`, `shots.py`, `timeline.py` o
`locations.py` invalida la hoja de planos aprobada. Antes de subir cambios ahí o de lanzar `motor-sync`, `python3 scripts/dev/prod_busy.py`
(Earl) y `python3 scripts/dev/prod_busy.py <ORYNAX>/motor/episodes/_produced.json`: si sale 1, se espera a que salgan (o se deja el
commit local). `motor-sync.yml` ya se salta sola con una producción en marcha (`force: true` para forzar). Y `launch_render.sh` guarda el
commit revisado en la rama `prod/<id>` y el render usa ese, aunque main vaya por delante.

## Errores que NO se repiten (tabla completa en `docs/errores.md`: repásala antes de dar un vídeo por bueno)
Regla: cuando Luis señala un error, se arregla la causa + control automático que bloquee + fila en `docs/errores.md`. Los controles ya
existentes que más afectan al humor: prohibido esperar Actions con `sleep` (usar `send_later`) · renders solo con
`scripts/dev/launch_render.sh` (pytest + hoja de planos aprobada + preflight) · nunca 3 Shorts a YouTube por Buffer en 24 h ·
`check_sets.mjs` (flotar, atravesar, calzada, vacío, encuadre) · fotogramas negros o rotos bloquean · todo trozo para Luis con
`python -m cutaway.engine.clip` (con voz) · `install_motor.py` conserva node_modules · `learn`/`experiments` miden cada red en sus unidades.

## Publicación
- `mayday-publish.yml` (mode `later`, `youtube_via=auto`: Buffer y, si falla o ya hay 1 Short de YouTube por Buffer a menos de 24 h —Buffer solo deja 1 al día desde dic-2026, `buffer_youtube_busy`—, API de YouTube). Estado real:
  `buffer-post-status.yml`. Cuentas en `channel.json` (YouTube `@Whatiifearl`, nombre «What If Earl»; TikTok e Instagram aún `@mayday.atlas`).
- **Cupo de YouTube leído en vivo** (22-12-2026, `youtube_slot` en `mayday_publish.py`): antes de programar YouTube por Buffer se leen de Buffer los Shorts del canal en las 24 h anteriores. Con API (Earl) y alguno ya en Buffer → subida directa; sin API (ORYNAX) y 3 en la ventana → se programa en Buffer 6 min después de que caduque el más antiguo. Las pruebas (`"prueba": true`) nunca van a YouTube aunque se pida (`nets`).
- Token de YouTube: permisos upload + readonly (+ cloud-platform colado). Para retención y para editar el canal falta regenerarlo con
  `yt-analytics.readonly` y `youtube.force-ssl` (pendiente de Luis).

## Dirección visual de humor en 3D

- Antes de elegir el encuadre, lee [la guía incluida en el motor](cutaway/DIRECCION_VISUAL.md). En una revisión local autorizada, `python -m cutaway.engine.preview episodes/<id>.json --direccion` compara la portada, el primer segundo y los escenarios sin gastar voz. Abre `out/preview/<id>/direccion/direccion.html`, `lectura.html` y la hoja completa. Para comparar justo antes y después de cada cambio elegido por el motor, usa `python -m cutaway.engine.cuts out/preview/<id>/direccion/props.json`. En el guion separa el contexto en `head` del remate en `hi` y elige `on` de la propia frase. No escribas marcas internas de fotograma.
- **Acabado de Codex = NORMA** (Luis, 18-12-2026: «integrarlas en todos los escenarios que ya tenemos y aplicarlas como norma para los que se
  vayan haciendo»): `clay_depth` (luz y sombras reales, materiales y suelos, nubes, ojos con relieve, labios, brazos unidos, titulares en relieve,
  estanterías con producto, cifras sincronizadas con la voz) va SIEMPRE en todo el humor 3D (`validate.clay_on` → props), en YouTube y en pruebas,
  en los dos canales. No se escribe en el episodio. Todo escenario, pieza o personaje nuevo se hace y se comprueba con ese acabado: `check_sets.mjs`
  ya lo prueba por defecto (`--base` para el aspecto antiguo) y los personajes nuevos usan `clayArm`/`poseArm`, `drawEyes` y `drawLips` como Earl.
  Coste medido en GitHub (`coste-visual.yml`): el vídeo más largo ~437 s de render (cabe en 10 min).

## Revisión completa del motor (Luis, 20-12-2026 03:20: «dibujos animados de verdad y más virales»)
- **Coste del render 3D medido por partes** (fotograma de 0,61 s en 2 núcleos: escena 0,10 · sombras 0,03 · normales 0,06 · pase final 0,13 · captura de Remotion 0,27): el resplandor pasa a un pase a 1/4 de resolución (−14 % por fotograma, misma imagen) y **30 imágenes/s hasta 110 palabras** (`validate.SMOOTH_MAX_WORDS`, antes 55): en el runner de GitHub cuesta ×1,10 (`coste-visual.yml`, 282 s → 311 s). Para subirlo más: medir antes.
- **3D en HD `hd_3d` = NORMA** (aprobado por Luis, 21-12-2026 15:57; lo añade `validate.hook_upgrades`): el 3D se dibuja a 1080×1920 en vez de a 810×1440 ampliado (`Qr()` en `Toon3D.tsx`); los efectos medidos en píxeles (tinta, resplandor, nitidez, desenfoque) siguen en píxeles de referencia de 810 de ancho (`makePost`: `rw`/`rh`), así que se ven igual de gruesos pero más limpios. Coste medido en local: 0,34 → 0,50 s por fotograma 3D (~+50 %); las producciones arrancan una hora antes (3 h 29 min antes de la salida) para llegar a tiempo.
- **Acabado de serie de dibujos `cel_look` = NORMA** (Luis, 24-12-2026 20:08: «mejorar los gráficos hasta que parezca un dibujo animado, que parezca una serie»; lo añade `validate.hook_upgrades`): `Cel.ts` cambia los sombreadores de Three al cargar (`installCel`): cada color, dos tonos con corte limpio, y un número por color en el alfa de la imagen (0,4 menudo sin línea · 1–1,5 sitio · 1,5–2 gente y animales del sitio · 2–3 reparto, con un paso propio para cada manga y cada mano · 3,5 pintado en la cara). `celLines` saca de ahí, de la profundidad y de las normales UNA línea redonda en tres pases. El reparto lleva luz de estudio propia (`castLight`: mapa de sombras solo del reparto, visto desde una luz que va con la cámara). Las normales se dibujan con la profundidad del color (`EqualDepth`, dos caras): solo lo visible hace línea. Materiales del reparto: `castMaterials`; lo menudo: `softMaterial`; calcomanías de la cara: `paintMask`. Brazos, piernas y manos: `Limbs.ts` (`limb`, `cartoonHand`, `stillHand`). Gags: `CelFx.ts`. Mismo coste por fotograma que antes. Ojo con GLSL dentro de TypeScript: palabras reservadas (`flat`, `sample`…) y comentarios `//` en líneas largas rompen el dibujo sin avisar (`test_cel_24dec.py` lo mira). Cabezas que se juntan (abrazo, secreto, beso): `Heads.ts` las separa en cada fotograma, después de la cámara y antes de la postura siguiente. Cola y orejas del mapache: `Critter.ts` (`tailFor`, `earsFor`, `actEars`; `TUCKED` = cosas en las que se mete y la cola no se ve). Fondos pintados y luz de ventana: `Paint.ts` (`PAINT_GLSL`, solo en lo que no se mueve: suelo, paredes de `roomLimits` y lo que está a más de 14 m). Zapatos y patas: `Shoes.ts`; parche de la gorra, orejas y barba de Earl: `HeadBits.ts`; humo, polvo y fuego: `puff()` de `FxShapes.ts` (nunca bolas); la boca del que habla: `BEAT.mouth`. Suelos: `finishPlainRoom` en cualquier habitación con ventanas, `deckFloor` en muelles y cubiertas, superficie `"path"` en parques, patios y mercados. Brazos cruzados: `Gestures.HANDS.cross_arms`. Barba: `Hair.beardGeo`. Sombreros, vehículos y explosiones: `castMaterials` para que lleven línea de personaje. **Tercera tanda (25-12-2026):** objetos grandes con las dos manos `Hold2.ts` (`WAY`, o `userData.way = ["side"|"under"|"rim", altura]`); mano fijada a lo que agarra: `pinHand(mano, {to, palm})` de `Limbs.ts` después de `Body.perform` (se borra sola en el fotograma siguiente); vehículos `Rides.ts` (`celRide`, `gripRide`, `RIM`); disfraces cosidos al tronco `Outfits.ts`; `follow`/`keepCel` en `Cel.ts`: la copia de un material sigue el color del original. Acciones narradas (`Stage3D.ts`): actores en `StageCast.ts` (`stageSpec` ropa, `dressStage` detalles, `stageItem` objetos, `stageDo` qué hace) y `Toon3D.stageActor`; piezas en `Pieces6.ts`; plano de detalle `detailCam` (los pases de cámara que siguen llevan `!stF`). Gente de los sitios: `KitSets.figure` deja su ficha en `userData.fig` y `Toon3D.castFigures` la cambia por reparto al terminar el sitio, después de las normas y antes de `mergeStatic` (`FigureCast.ts`: `figSpec`, `figState`; `FIG_LIVE` = 7 vivos). Público: `Audience.cartoonCrowd`. Grupos (`Crowd3D.ts`): colocación con la cámara del plano (`seen`), asiento de verdad (`underHips`), gente por sitio (`Toon3D.crowdFolk`); un obstáculo es una pieza, nunca una malla fundida. Copiar un personaje: siempre `CelFx.cloneRig` (con `clone(true)` three vuelca `userData` por JSON y pide 3 GB). Textos en el plano de detalle: `label` marca `userData.plate`, `Framing.liftTexts` los sube por encima del subtítulo. Caricaturas: `CaricatureCast.ts`. Comprobación sin navegador: `node tools/cast_hands.mjs` y `node tools/crowd_seen.mjs [sitios] [actos]`.
- **Calidad de la imagen** (29-12-2026, NORMAS §49): el 3D se dibuja a 1,5 veces el tamaño, cada fotograma se guarda sin pérdida y se comprime UNA vez (x264, CRF 15, preset slower). Sustituye a las dos compresiones del 21-12.
- **Coste por partes, medible** (B6, 21-12-2026): `python -m cutaway.engine.pass_cost <props.json>` cronometra cada pase sin tocar `src` (copia a `src_perf/`, lee 1 píxel tras cada pase —`gl.finish()` no espera en Chrome— y borra la copia). Local, 2 núcleos, ms por fotograma dibujado: pase final 236 · captura 202 · color 159 · sombras 56 · normales 41 · resplandor 12; el fotograma repetido «a dos» cuesta la captura. El color no depende de los triángulos: mandan los píxeles. Toda optimización del render se mide antes y después con esto.
- **Tinta de dibujos, 2.ª tanda** (`INK_GLSL`): grosor que varía (2,5 px cerca → 1,15 px lejos, más peso en el lado en sombra), silueta casi negra y pliegues interiores en el color de la pieza oscurecido, bandas más limpias y sombras violetas en vez de grises.
- **Nitidez** (`crisp()` en el pase final): devuelve el detalle fino que se pierde al dibujar al 75 % y ampliar (acotado, antes del desenfoque de fondo). Probado con Earl y con Rocco.
- **`tight_frame` = NORMA** (aprobado por Luis, 20-12-2026 09:57): plano un 19 % más cerrado (personaje ~0,39 del alto, menos suelo vacío) y mirada 0,28 m más baja para que los pies no rocen los subtítulos; lo añade `validate.hook_upgrades` y `check_sets.mjs` lo prueba.
- **Fondo lejano y cielo pintado** (Luis, 20-12-2026 09:57: «escenarios, fondos, cielo… mucho más detallados y realistas»): los exteriores del kit llevan detrás tres capas a 150–220 m que se aclaran hacia el horizonte (colinas con árboles, mesetas o perfil de ciudad según nombre y descripción: `farKind`/`farBackdrop` en `ClaySky.ts`) y un cielo con franja luminosa en el horizonte y nubes altas (`paintedSky`). Los exteriores hechos a mano tienen su propio cielo y no lo llevan.
- **Suelos con detalle** (`Ground.ts`): el suelo general y las explanadas ≥ 400 m² llevan una textura de 12 m que solo aclara/oscurece el color del sitio: hierba con rodales y briznas, losas con juntas, grietas y manchas, arena con ondas, nieve, tierra con piedrecitas (`groundKind` por color). Calzadas y alfombras, como estaban.
- **Pósteres del sitio** (22-12-2026): los cuadros de relleno de las paredes (`wallDecor`/`sideWallDecor` en `Dressing.ts`) ya no son barras de colores (parecían gráficas en todas partes): cada sitio cuelga lo suyo (`posterTheme`/`drawPoster` en `Art.ts`): gimnasio «NO PAIN NO GAIN» con pesa, cafetería y restaurante hamburguesa y batidos, oficina «TEAMWORK» y gráfica, colegio mapa y abecedario, boda corazones «J & M», comisaría «WANTED», discoteca conciertos inventados, hospital avisos, tienda ofertas; el resto, paisajes. Todo inventado, sin marcas.
- **Interiores** (Luis, 20-12-2026: «escenarios… mucho más detallados»): las salas del kit sin acabado propio (`roomFinish`) llevan suelo de madera, baldosa, linóleo o moqueta según su color y pared con matices, friso de madera de 1 m y rodapié (`finishPlainRoom` en `Ground.ts`); los cuadros que eran rótulos de un color llevan pintura (paisaje, mar, ciudad, bodegón, abstracto: `Art.ts`), en la pared del fondo del kit y en las laterales.
- **Actuación natural** (Luis, 20-12-2026 19:11: «los personajes no deberían repetir varias veces el mismo gesto; una manera de actuar natural»; `Natural.ts`): al hablar, gestos a intervalos irregulares (0,9–3,2 s) y nunca dos iguales seguidos (palmas, mano que marca, mano al pecho, explicar, palma a un lado o quieto), con anticipación, ataque y salida lenta; la cabeza asiente en esos golpes y se ladea a ratos; el peso y el reposo derivan con ruido, no con senos; los bucles (`shrug`, `wave`, `cheer`, `panic`, baile) cambian de ritmo y fuerza en cada repetición y entre personajes. Todo es función pura del tiempo. Vale para Earl, Rocco, Gary, familia y reparto.
- **Gestos que entienden la frase** (Luis, 20-12-2026: «hay que seguir con la naturalidad»; `engine/gestures.py` + `Natural.cueArms`): en la palabra exacta, manos a la cabeza con una mala noticia (broke, fired, lost…), brazos abiertos con algo enorme (million, huge…), pellizco con algo diminuto, contar con los dedos con una cifra, palmas arriba en una pregunta, palma delante con «wait», mano al pecho con «my/me» y señalar con «you» (una vez por escena). Solo el protagonista cuando habla él y en poses de hablar; ≤ 3 por beat y separados ≥ 1,3 s; sin gesto al azar encima. `cues` a mano en la mascota manda; `"auto_cues": false` lo apaga. La cara acompaña al gesto 0,85 s (`Natural.cueMood`: sorpresa con lo enorme, susto con la mala noticia, duda en la pregunta, chulería con me/you), solo cara y cuerpo: el `mood` del beat, que mueve al público y al símbolo, no cambia. El acompañante que escucha asiente en esos mismos golpes (`listenNod`), y el cuerpo ya no gira como un péndulo. El protagonista parpadea al acabar cada frase (`pauses` de `gestures.py` → `ClayEyes.gaze`), en cualquier pose, además de los parpadeos al azar. Los figurantes cambian de mirada y charlan con las manos a su ritmo (tiempo deformado con ruido), no cada 2,5 s exactos. Los ojos hacen pequeños saltos de mirada cada 0,5–1,6 s y a ratos apartan la vista un instante (`ClayEyes.saccade`; nunca en el primer medio segundo del plano ni con miedo). Las cejas ya no suben y bajan con cada sílaba: se levantan en los mismos golpes de énfasis que las manos, a veces una más que la otra (`ClayEyes.browAccent`). Con `weather` la gente de fondo reacciona: con lluvia unos sacan el paraguas (nunca dos a menos de 1,15 m) y los demás se encogen tapándose la cabeza; con nieve se abrazan y tiritan; con viento se inclinan (`KitSets.WEATHER`).
- **Ritmo más pausado** (Luis, 20-12-2026 19:36: «los vídeos van demasiado rápido»): tras cada frase queda una respiración de ~0,4 s para que el remate caiga (`pauses.SENTENCE_KEEP/MAX`; las comas siguen cortas), `HUMOR_WPS` 2,85 (atempo ya no acelera para comérsela) y la voz pide un ritmo «lively but relaxed». Medido con la voz real del Earl de las 19:00: 48,5 s → 51,9 s, 3,3 → 3,1 palabras/s.
- **Producción más rápida** (Luis, 20-12-2026 22:29: «el render está tardando demasiado»): en `auto-produce` las pruebas del motor corren a la vez que el render en otra máquina (job `pruebas`, mismo commit; `gate` las necesita: sin pruebas verdes no se publica) en vez de 2,5–5 min delante; la publicación baja solo `final.mp4` y `manifest.json` por la API (antes la rama `renders` entera, >1 GB, 100–140 s). Los renders ya no van en fila (grupo por episodio; una producción esperó 10 min a otra) y `push_renders.py` rehace el commit si otro render movió la rama entre medias. Medir varios Chrome en el runner: `medir-procesos.yml` (`cutaway.engine.procs_cost`). Medido el 20-12 (240 fotogramas del vídeo de la lotería, runner de 4 núcleos): 1 Chrome 240 s, 2 → 232 s, 3 → 228 s y 0 rotos: el WebGL por software ya usa los 4 núcleos, así que repartir no acelera; tampoco otro `--gl` (swangle, swiftshader, angle-egl y vulkan, iguales en local). El render cuesta ~1 s por fotograma en GitHub (~30 s por segundo de vídeo).
- **Personajes que no se pisan** (Luis, 21-12-2026: «aparecen dos personajes uno encima de otro… esas cosas se cargan los vídeos»): los dos personajes principales nunca quedan a menos de 1 m aunque anden (`keepApart` en `Toon3D.tsx`); los figurantes del escenario pegados detrás de uno de ellos se ocultan mientras está ahí (`stackedBehind`); en un escenario 3D nunca sale un muñeco plano 2D (solo con `look: "2d"`) y el vecino se escribe `who: "secondary"` (`gary` es alias en el render; el validador rechaza cualquier `who` que no exista, `_who_rules`). **Las escenas con dos personajes o con `walk`/`path`/`sit` se revisan con fotogramas seguidos de TODOS sus planos, no con uno por titular.**
- **Revisión plano a plano de los vídeos del día** (Luis, 21-12-2026): ningún rótulo sobre el cuerpo del protagonista (sello y VS en la franja entre titular y cabeza, `OVER_BAND_Y`; logro arriba, `OVER_TOP_Y`); el fotograma de impacto baja su umbral de noche y con focos (`impThr`: antes salía negro o blanco liso); el mueble que atraviesa a un personaje principal se oculta mientras está ahí y los figurantes guardan 0,8 m (`stackedBehind`). Pendiente en `mejoras/bloques.md`: titulares sobre los letreros del sitio, personajes cortados por el borde en planos laterales, caras muy oscuras de noche.
- **Cámara siempre dentro del escenario** (21-12-2026, auditoría de los 406 escenarios con la cámara en los extremos del giro): los planos laterales (±3,2 m) se quedan dentro de la sala (`poseCamera(…, room)`: en la cabina del avión enseñaban el exterior entre dos paredes), en la cabina la cámara no se mete bajo los portaequipajes (con `orbit` salía 2/3 del beat en negro), en el ático no sube entre las vigas (`camTop`) y lo que envuelve a la cámara en un giro (un árbol, una viga) no sale en ese fotograma (`camBlockers`). `check_sets` falla si la cámara queda dentro o pegada a una pieza que no se oculta. **Suelo de delante con detalle** (misma auditoría: el 40 % de abajo era asfalto, pista o suelo de un solo color): `foreGround` en `Dressing.ts` pone en todos los escenarios (kit y hechos a mano, con el acabado del humor) una calcomanía plana de 8 × 4,6 m entre los pies y la cámara según el suelo: grietas, manchas de aceite, chapitas y raya pintada en el asfalto; líneas y rozaduras en las pistas; rodales, matas de flores y hojas en la hierba; pisadas y conchas en la arena; pisadas en la nieve; rozaduras, charco de luz y un papel caído en interiores. El tipo sale del suelo que hay de verdad debajo (rayo hacia abajo: un aparcamiento sobre hierba es asfalto) y la calcomanía va encima de él; la tierra lleva surcos de rastrillo, herraduras y paja, y las conchas solo en la playa. El humo (parrilla, chimeneas) no escribe profundidad ni entra en el pase de normales: ya no sale como globos con borde de tinta. Las tablas de la fachada de las casas van solo en la parte plana de cada cara (sobresalían en las esquinas redondeadas) y la pantalla del autocine pone una peli inventada (`big_screen` con `"movie": true`). Los aparcamientos (centro comercial, estadio, tailgate, autocine) tienen su tema de relleno: coches, carritos, farolas y gente (antes caían en «tienda» o «pasillo del estadio» y quedaban casi vacíos).
- **Cámara quieta en la mitad de los beats** (B4, 21-12-2026, de `viral_gap`): `validate.advice(ep)` da avisos que NO bloquean; el primero, si más del 60 % de los beats 3D lleva `cam` (dice cuántos sobran y en cuáles quitarla antes: donde ya hay `stage`, `drop`, `take` o una pose de movimiento). Sale entre los avisos de la vista previa (`review`) y el prompt de las pruebas lo pide. Las recreaciones (`viral_ref`) siguen a su ficha. Al escribir un guion: `cam` solo donde hace falta.
- **Acción narrada que no se ve** (B5, 21-12-2026): `validate.advice` avisa también (sin bloquear, máx. 4 por guion, también en las recreaciones) si una escena 3D narra un verbo de la vida diaria (correr, entrar, saltar, caerse, bailar, gritar, esconderse, comer, beber, sentarse, dormir/despertar, llorar, reír, abrazar, pegar, lanzar, llamar, pagar, coger, firmar, trepar, suplicar, celebrar, conducir: tabla `validate._SEEN`) y ningún beat de esa escena lo enseña con su pose, rótulo, `stage` o campo; da el arreglo exacto. En 16 guiones del 18 al 21-12: 21 avisos; lo más repetido, «wake up» sin nadie tumbado o levantándose y «grab/steal» sin el gesto. Arreglado de paso: el aviso de cámara leía `graphics` (el campo es `graphic`) y no veía las poses de movimiento.
- **Cámara quieta de base** (Luis, 21-12-2026: «aunque los personajes estén parados, se mueve el suelo debajo o se mueven ellos: falso
  movimiento»): `poseCamera` ya no deriva (antes ±1,1 m de lado, ±0,15 m de alto y 1,2 m hacia delante en 5 s en TODOS los planos, también
  sin `cam`: el suelo se deslizaba por paralaje y, cerca del borde, el ajuste al encuadre movía al personaje). Medido en el vídeo del gimnasio:
  el suelo de delante pasaba de ~0,75 px/fotograma a 0. La cámara se mueve solo con `cam`, al andar (le sigue) o en los golpes.
  Temblores sin resbalar (misma petición): tiritar, gritar, tirar, esconderse, pánico y suplicar tiemblan con el TRONCO (`torso.rotation`), no
  con el cuerpo entero (los zapatos se deslizaban hasta 9 px); y la cámara en mano con susto, grito o frío solo tiembla al empezar el beat
  (0,7 s que se apagan), no todo el rato (pánico, huir, rayo y explosión sí mientras duran). Medido con 25 poses sin cámara: zapatos ≤ 0,6 px.
  **Pies que pisan al andar y correr** (`gaitLegs` en `Toon3D.tsx`, los 4 tipos de personaje): cada pie tiene fase de apoyo (se queda quieto
  en el suelo mientras el cuerpo avanza) y de vuelo (vuelve en arco); cadera y rodilla salen de resolver la pierna de dos huesos, el zapato
  gira por el tobillo y queda plano (`flatFoot`) y las piernas van en la dirección del recorrido aunque el cuerpo vaya 3/4 (`legsToTravel`).
  Antes el pie apoyado resbalaba ~1,4 m/s andando a 1,3 y se hundía hasta 7 cm. Cadencia al andar `WALK_K` 6,0 (2,5 pasos/s = `sfx.STEP_HZ`).
  Medir: `node cutaway/render/tools/foot_skate.mjs` (0,00–0,01 m/s, 0 cm; lo comprueba `test_feet_stay_planted_when_walking_and_running`).
  **Gestos sostenidos con vida** (`hold` en `actArms`): dar, teléfono, abrazar y tirar ya no se quedan como un maniquí; el brazo deriva
  suave, baja un poco tras ~1 s y al dar vuelve a ofrecerlo cada ~1,9 s. **Sin nuca a cámara**: el giro extra de los gestos hacia delante va
  hacia donde ya mira el personaje y como mucho 0,95 rad (`bigPose` → `bigPoseInner`); el acompañante girado hacia Earl enseñaba la nuca.
  **Llegar sin saltos** (`settle`): al acabar un recorrido andando o corriendo parte de la zancada en que iba y junta las piernas en 0,4 s,
  girando del rumbo a la postura de quieto y enderezando la inclinación de la carrera (antes pasaba a «de pie» en un fotograma).
  **Brazos relajados** (`relaxArms`): con el brazo abajo el codo se dobla ~17° hacia delante y la mano se adelanta un poco (colgaban rectos).
  **Encuadre en los planos laterales**: el sitio del personaje en pantalla (fx) se toma con la cámara de su plano (`personWorld`), no con la del
  central: en los laterales (±3,2 m) Earl quedaba a medias en el borde (lotería, «UNDER A LASAGNA»). La reverencia (`bow`) vuelve a subir.
  Con dos en plano (`pairWorld`) el margen al borde cuenta el medio recorrido del `track` y un brazo en alto, hasta donde caben los dos con su
  hueco; si no caben donde pide el guion se acercan entre sí (nunca a menos de 1 m) antes que salirse (Gary salía cortado en «YOUR WALLET SAYS YES»). El tope de giro de los gestos (0,95 rad) ya no fuerza el sentido: con «flex» Earl
  salía de espaldas al mirar a Gary.
- **Avance inicial vivo**: el `teaser` ya no es una foto fija 0,7 s; el plano sigue moviéndose a media velocidad (`teaserLocal` en `Episode.tsx`), sin salirse de su escena.

## 10 mejoras del 20-12-2026 (Luis, 19:05: «haz las 10 mejoras»)
- **Recreaciones de virales medidas**: el análisis diario (`daily_report`) compara los vídeos con `viral_ref` con el resto (14 días) y avisa
  si rinden ≥ ×1,2 o ≤ ×0,8. **Ritmo de la referencia** (`validate._viral_ref_rules`, desde el 21-12): con `viral_ref`, palabras y planos
  (escenas + beats) a ±25 % de la ficha (`.json` junto al `.md`); el 20-12 una recreación llevó un 37 % más de palabras.
- **Virales de la semana** (`viral-weekly.yml`, lunes 07:13 UTC, `cutaway/engine/viral_find.py`): busca con la API de YouTube Shorts de
  animación y humor de las 3 últimas semanas con ≥ 1 M de visitas, ordena por visitas al día (≤ 2 por canal, sin repetir analizados) y
  Gemini deja la ficha de 6 en `ideas/virales/` + resumen `semana-AAAA-MM-DD.md`. Banco de referencias para cuando se recree un viral.
- **QA con segunda opinión** (`qa.second_opinion`): si el control ve 1–3 fotogramas «rotos», Gemini mira ese fotograma con el de antes y
  el de después; solo libera si dice NORMAL en todos (transición, negro, destello). Sin Gemini o con dudas, se rechaza como siempre. Y el
  negro con reloj de la transición `blink` ya no cuenta como roto (`is_tiled`: las 3 franjas tienen que tener imagen). Lo tumbó dos veces el 20-12.
- **Pruebas que exploran más**: en el carril de pruebas el único cambio se reparte entre gancho, `captions: word` y `camera: closeup`
  (`experiments.TEST_PRIORITY`) hasta tener 3 medidos de cada uno; lo que gane claro (×1,2, TikTok) pasa solo a YouTube aunque fuera «solo pruebas».
- **Pruebas que recrean virales** (`testlane.pick_viral`): la 1.ª y la 3.ª prueba del día de Earl copian la construcción de una ficha de
  `ideas/virales/` que ningún episodio haya usado (primero las de la semana), con `viral_ref` puesto; la búsqueda semanal solo coge Shorts en
  inglés, ≤ 75 s y sin series protegidas. ORYNAX aún no (las fichas viven en este repo).
- **Cielo pintado en los exteriores hechos a mano** (antes solo los del kit), con el color de su horizonte.
- **Avisos que llegan**: sin ntfy ni Telegram, `auto_produce.notify` abre un «issue» con etiqueta `aviso` en el repo (GitHub avisa al móvil).
- **Personaje burlón** `who: mocker` (Brayden en Earl, Dex en ORYNAX, voz Sadachbia desde el 21-12 —antes Fenrir, la misma que el hermano—, coletilla «Bro, I'm literally crying.») y pose `laugh`
  (mano en la barriga y le señala, temblando de risa). **APROBADO por Luis el 20-12-2026 (20:04)**: `humor.mocker_approved: true` en los dos canales; solo cuando la historia lo pida.
- **Traje de héroe grande** `outfit.kind: "hero_plus"` (mono del color de la capa, emblema redondo con estrella, cuello, cinturón con hebilla,
  capa más larga). **APROBADO por Luis el 20-12-2026 (20:04)**: en la serie del héroe se usa `hero_plus` en vez de `hero`.

## Leer barato y pruebas
- No leas enteros archivos grandes (`Toon3D.tsx`, `EPISODE_FORMAT.md`, `Scene2D.tsx`, `Composer.tsx`…): `grep -n` y luego el tramo.
  Salidas de comandos cortas (`| tail`, `-q`). Para vídeo, hojas de contacto. No releas lo que ya está en el contexto.
- **Sonido del humor** (Luis, 25-12-2026; NORMAS §21): `score.py` (la pieza del vídeo, la de cada escena y los golpes de orquesta), `ambience.py` (cada sitio suena a lo que dice su `desc`), `mixdown.py` (mezcla
  pensada para el altavoz del móvil). En el beat: `"sting": "dun"` o `false`, `"ambience": false`; en el `visual` de la escena, `"tune": "duelo"`. Claude no oye: todo sonido nuevo pasa por el oído de Gemini
  (`gh workflow run oido.yml -f args="--places home city"`, `--stings`, `--bank`, `--ab antes.mp3 ahora.mp3`). Una muestra para Luis lleva la voz con los pitidos puestos (`bleep.apply`), nunca `voice_tight.wav` a pelo.
- **Pruebas por tandas** (Luis, 25-12-2026): entre mejora y mejora, solo las de lo que se ha tocado; las completas, UNA vez al cerrar la tanda y antes de subir: `bash scripts/dev/pruebas.sh todas` (sin `todas`, la pasada rápida: no mira los 627 sitios, solo los cambiados y uno de cada doce). Lo que gasta créditos no son las pruebas, son los pasos: juntar cambios y mirar una sola hoja de imágenes por mejora. Escenarios: `node cutaway/render/tools/check_sets.mjs`; vista previa:
  `python -m cutaway.engine.preview episodes/<id>.json` (`REMOTION_BROWSER_EXECUTABLE=/usr/bin/google-chrome`).
- Tareas mecánicas (localizar código, resumir un log) con subagentes baratos (`orynax-explorer`, `ci-log-reader`).

## Límites
- **Repo PÚBLICO**: nunca claves, tokens ni datos personales de Luis en archivos o commits; credenciales solo como secretos de Actions.
- No publicar ni alterar vídeos aprobados sin orden; las mejoras del motor van directas a main con pruebas verdes.
