# Formato de episodio — motor de corte transversal (Mayday Atlas)

Un episodio es un JSON en `episodes/AAAA-MM-DD-slug-NN-en.json`. Al subirlo a `main`, GitHub Actions lo valida,
genera la voz, renderiza y deja el MP4 en la rama `renders` (`cutaway_out/<id>/`).

```bash
python -m cutaway.engine.preview episodes/<id>.json          # 2 fotogramas por escena → out/preview/<id>/sheet.jpg (≈20 s)
python -m cutaway.engine.run episodes/<id>.json --voice kokoro # vídeo completo en local (≈6 s de render por segundo de vídeo)
python -m pytest cutaway/tests -q                             # valida todos los episodios del repo
```

## Reglas editoriales (las comprueba el validador)
- Inglés de EE. UU. 60–190 palabras en total (objetivo: 110–150 → 45–65 s). Escena: 3–40 palabras. Gancho (escena 1): ≤ 22 palabras.
- Cada escena que afirma un hecho lleva `claim_ids`; cada claim, `source_ids` de `sources` (https). Solo `"framing": true` puede ir sin claims
  (cierres tipo «Follow for part two»). Nada de citas, cifras ni transcripciones inventadas.
- Los números se escriben como se leen («twenty five», «2018» vale). Sin guiones sueltos «—» ni símbolos como palabra.
- Series: `part`/`parts`. La última escena de una parte termina en gancho hacia la siguiente.

## Estructura
```json
{
  "episode_id": "2026-11-25-tham-luang-cave-01-en", "title": "The Tham Luang Cave", "part": 1, "parts": 3,
  "pillar": "air|sea|land|survival|coldwar", "music": "dread|mystery|pursuit|tension_v2|cold_case|conspiracy",
  "captions": true, "title_card": true,
  "characters": [{"id": "boys", "label": "Wild Boars", "color": "#2f6bff", "style": "solid|neon"}],
  "sources": [{"id": "wiki", "title": "...", "url": "https://..."}],
  "claims": [{"id": "c1", "text": "...", "source_ids": ["wiki"]}],
  "scenes": [{"id": "s1", "narration": "...", "claim_ids": ["c1"], "visual": {...}}],
  "metadata": {"youtube_title": "...", "hashtags": ["#..."]}
}
```
`style`: cartoon (por defecto: cara, ropa del color del personaje, pantalón, zapatos), neon, mannequin, bean, stick, solid.
`skin`: light, medium, tan, dark (solo si el rasgo está documentado); `pants`: color del pantalón. Con `gear: mask` el personaje va en neopreno.
`age`: child (0,68), teen (0,82), adult (1) — tamaño del personaje; los túneles se ensanchan solos para que quepa de pie
quien camina por ellos (o arrastrándose, si gatea). `gear` (accesorio en la cabeza): none, helmet, hardhat, cap, hair, long_hair, mask, hood — distingue grupos de un vistazo
(p. ej. buzos `mask`, rescate `hardhat`, niños `hair`). En mapas, `zoom_in: false` desactiva el acercamiento inicial.
Colores de personajes recomendados: azul `#2f6bff` (protagonistas), amarillo `#ffcc1a` (líder), naranja `#ff7a1a` (rescate),
blanco neón `#e8f4ff` con `"style": "neon"` (buzos, figuras en la oscuridad), rojo `#ff3b30` (peligro).

## Coordenadas
Todo punto es `[x, y]` normalizado al **mundo** de la escena: x 0→1 de izquierda a derecha, y 0→1 de arriba abajo.
El mundo mide 1080 px de ancho y `aspect`×1080 de alto (por defecto 1,78 = una pantalla vertical). Un adulto mide ~0,1 de alto.
La cámara (`camera.from/to`: x, y, zoom 0,5–4) encuadra una parte del mundo; con zoom 2 se ve la mitad del ancho. No dejes
personajes a menos de 0,5/zoom del borde: la cámara no sale del mundo.

## visual.kind = "world" (corte transversal)
| campo | qué es |
|---|---|
| `sky` | day, dusk, night, storm, overcast, none (none = todo subterráneo) |
| `ground` | `{y, material, profile?}` superficie; con `profile` (puntos) se hace una ladera/colina. Todo lo de debajo es ese material |
| `tunnels` | `[{points, width (px, 90–420), material?}]` galerías talladas en el terreno (cuevas, minas, conductos) |
| `water` | `{y o [desde, hasta], inTunnelsOnly?, x?: [x0, x1], color?}` mar/lago (todo el ancho) o agua dentro de túneles; `x` limita a un sifón |
| `seabed` | `{y, material?}` fondo marino |
| `mountain` | `{points, snowline}` montaña con nieve por encima de `snowline` |
| `building` | `{x, y(base), w, floors 1–14, tilt?, damage?: [plantas en llamas], collapse?: [s0, s1]}` |
| `shapes` | polígonos libres `{material o #color, points}` (bocas de cueva, rocas, icebergs, escombros) |
| `supports` | `true` = entibado de madera en los túneles (minas) |
| `actors` | personajes (abajo) |
| `vehicles` | `{type, x, y (número o [desde, hasta]), tilt, scale, facing, smoke, fire, lights}` |
| `props` | `{type, at, scale, rotate, color, to (cuerda/tubo/viga), fall: [y0, y1]}` |
| `fx` | `{type, at?, intensity?, start?, end?}` |
| `callouts` | `{text ≤22, at, side up/down/left/right, color, start}` flecha con rótulo |
| `hud` | `[{label, from, to, unit, decimals, pos tl/tr/bl/br}]` contador (profundidad, altitud, días…) |
| `camera` | `{from, to, follow?: id_personaje, ease}` |

**Personajes** (`actors`): `character`, `pose`, y una de estas posiciones:
- `on_tunnel: n` + `progress: [a, b]` → recorre el suelo del túnel n (0–1 de su longitud) durante la escena.
- `on_tunnel: n` + `at: [x, 0]` → quieto sobre el suelo del túnel en esa x.
- `path: [[x,y], …]` (+ `progress`) → recorrido libre; en exteriores sin túneles se pega solo al suelo/ladera.
- `at: [x, y]` → punto fijo; en exteriores se apoya solo en el suelo (`snap: false` para flotar donde digas).
Extras: `facing` left/right/auto, `scale`, `label` (true o texto), `lamp` (linterna), `tank`, `bubbles`, `appear` (segundo de entrada).
Las poses en horizontal (crawl, swim, dive, struggle, lie) se inclinan con la pendiente del recorrido.

Poses: stand, walk, run, crawl, struggle, swim, dive, climb, sit, kneel, lie, float, fall, wave, point, carry, huddle, hang.
Vehículos: airliner, small_plane, jet, helicopter, ship, liner, boat, lifeboat, submarine, train, car, truck, rocket.
Objetos: rope, lamp, tank, crate, life_ring, flag, boulder, debris, tree, pine, beam, pipe, door, ladder, tent, rubble, barrel, pole, sign.
Efectos: rain, snow, dust, smoke, fire, bubbles, sparks, flash, shake, fog, lightning, spotlight, darkness, waves, explosion.
Materiales: rock, rock_tan, earth, sand, snow, ice, concrete, metal, wood, grass, seabed (o un color `#rrggbb`).

## visual.kind = "map"
`{bbox: [lon0, lat0, lon1, lat1] | center+zoom, highlight: ["Thailand"], points: [{lon, lat, label, pulse, color}],
route: {coords: [[lon, lat], …], vehicle?, dashed?}, title?}` — países con su nombre en inglés de Natural Earth.

## visual.kind = "card"
`style`: `stat` (value numérico que cuenta desde `from`, `unit`, `title`), `timeline`/`list` (≤5 items `{label ≤30, value}`),
`text` (frase grande en `value`), `compare` (2 items con `value`). `background`: material o color.

## Física real: `fx: debris`
Rocas, escombros o restos simulados con Matter.js: caen con gravedad, rebotan, ruedan por la ladera y se amontonan
sobre el terreno, el fondo marino o el suelo de los túneles. Es determinista (siempre sale igual).
```json
{"type": "debris", "at": [0.85, 0.2], "start": 0.3, "count": 22, "radius": 0.1, "size": 1, "material": "rock"}
{"type": "debris", "at": [0.5, 0.62], "start": 0.25, "count": 24, "burst": true, "size": 0.7, "material": "metal"}
```
- `at` punto de aparición · `radius` dispersión (fracción del ancho) · `count` ≤ 40 · `size` escala de los trozos.
- `burst: true` los lanza hacia fuera (combínalo con `explosion` en el mismo punto). Sin `burst` se sueltan (desprendimiento, derrumbe en mina).
- Recetas: desprendimiento en ladera (`at` encima de la cumbre), hundimiento de galería (`at` en el techo del túnel + `shake` + `dust`), explosión con restos.
- Suena solo: golpes de rocas cayendo sincronizados con `start`.

## Sonido (automático)
El motor genera solo la pista de efectos (`cutaway/engine/sfx.py`, sin muestras externas) a partir de lo que se ve:
- `fx: rain` → lluvia · cielo `storm`, `snow` o `mountain` → viento · `fx: lightning` → truenos en el mismo instante de cada destello.
- buceadores (`dive`/`swim`) en agua → ambiente subacuático + burbujas · túneles sin buceo → cueva con goteo y eco · agua del sifón → chapoteo suave · mar abierto → oleaje (`waves` lo sube).
- `fx: fire` o vehículo con `fire` → fuego · vehículos → su motor (avión, helicóptero, barco, tren, coche, cohete).
- `explosion` → explosión · `shake` y edificios que se derrumban → retumbo · `flash` y tarjetas → golpe · mapa → zoom con "whoosh" y un golpe por cada pin al caer · cada corte → whoosh suave.
- Para desactivarlo en un episodio: `"sfx": false`.

## Recetas
- **Cueva / mina**: `sky` day/storm/none, `ground` con `profile` (montaña), un túnel largo con subidas y bajadas; agua con `x` en los sifones;
  `darkness` + `lamp` dentro; `supports` en minas. Personajes con `on_tunnel`.
- **Naufragio**: `water.y` ~0,5, `seabed`, `liner`/`ship` con `tilt` [5, 20] y `y` que baja; `lifeboat`, nadadores `swim`/`float`, `waves`.
- **Avión**: `sky` dusk/night/storm, `airliner` con x [0,2, 0,8], `smoke`/`fire`, `hud` de altitud; `map` con ruta para el contexto.
- **Montaña**: `mountain` + escaladores con `path` (se pegan a la ladera), `snow` + `fog`, `tent`.
- **Edificio / terremoto**: `ground` concrete, `building` con `damage`/`collapse`, `dust`, `shake`, gente `run`.
- Cierra con `card` `text` o `stat` y gancho a la siguiente parte.
