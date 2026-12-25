"""AMBIENTES DE CADA SITIO (25-12-2026): prepara los archivos de `cutaway/sfx_lib/amb/` que usa `engine/ambience.py`.
Bucles de Lumina SFX y tomas CC0 de ESC-50 (ver NOTICE.md), y el murmullo de la gente, hecho con las voces de nuestros propios vídeos: trozos sueltos con otro tono, montados
unos encima de otros hasta que no se entiende nada.   python3 scripts/dev/build_ambiences.py <wav de lumina> <wav de esc> <wav de voces> cutaway/sfx_lib/amb"""
import subprocess, sys
from pathlib import Path
import numpy as np

SR = 48000; LUM, ESC, VOZ, OUT = map(Path, sys.argv[1:5]); OUT.mkdir(parents=True, exist_ok=True); R = np.random.default_rng(2512)


def read(p, ch=1, extra=()): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), *extra, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"], capture_output=True).stdout, np.float32).astype(float).reshape(-1, ch)


def save(name, x, rms_db=-26.0, peak=None):
    x = x if x.ndim == 2 else x[:, None]; x = x - x.mean(0)
    x = x * ((peak / np.abs(x).max()) if peak else 10 ** (rms_db / 20) / np.sqrt(np.mean(x ** 2))); m = np.abs(x).max(); x = x * min(1, 0.95 / m)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ac", str(x.shape[1]), "-ar", str(SR), "-i", "-", "-c:a", "libvorbis", "-q:a", "4", str(OUT / f"{name}.ogg")], input=x.astype(np.float32).tobytes(), check=True)


def loop(x, f=0.6):   # la cola se funde con el principio: da la vuelta sin salto
    n = int(f * SR); u = np.linspace(0, 1, n)[:, None]; y = x[:-n].copy(); y[:n] = x[:n] * np.sqrt(u) + x[-n:] * np.sqrt(1 - u); return y


def band(x, lo, hi):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)[:, None]; return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x), axis=0)


def room(x, rt, wet):   # eco de sala: ruido que se apaga
    n = int(rt * SR); ir = R.standard_normal((n, x.shape[1])) * np.exp(-6.9 * np.arange(n) / n)[:, None]; ir[:int(.012 * SR)] *= 0.2; ir = band(ir, 200, 4500); ir /= np.sqrt((ir ** 2).sum(0)); m = len(x) + n
    w = np.fft.irfft(np.fft.rfft(x, m, axis=0) * np.fft.rfft(ir, m, axis=0), m, axis=0)[:len(x)]; return x * (1 - wet) + w * wet


def lum(i): return next(iter(sorted(LUM.rglob(f"{i}*.wav"))))
for name, i in dict(meadow="autumn-meadow-edge-by-day-loop", dusk="autumn-meadow-edge-after-dusk-loop", canyon="narrow-sandstone-canyon-by-day-loop", alpine="alpine-treeline-by-day-loop", crest="high-mountain-crest-air-loop", lake="ripples-against-a-floating-pontoon-gentle-laps-loop",
                    pasture="dawn-at-a-cow-pasture-loop", coop="chicken-coop-morning-loop", plane="passenger-turbofan-cabin-over-the-wing-loop", car="commuter-sedan-windows-up-cabin-cruise-loop", rail="rail-cabin-rolling-loop", metro="electric-metro-rattle-between-cars-loop",
                    platform="empty-platform-between-services-loop", shop="quiet-farm-shop-interior-loop", nightroom="late-night-workshop-window-air-loop", room="glass-elevator-interior-air-loop", fan="desk-fan-running-loop", roof="rooftop-dusk-air-loop",
                    frogs="frogs-beyond-a-garden-wall-loop", hearth="hearth-fire-behind-an-iron-grate-low-simmer-loop", campfire="campfire-crackle-loop").items():
    save(name, read(lum(i)))
for name, i in dict(mug="ceramic-mug-set-down", keys="chiclet-keyboard-typed-word", pass1="car-highway-pass", pass2="car-wet-asphalt-pass", cow="cow-moo", hen="chicken-clucks", page="book-page-turn", truckhorn="heavy-truck-horn", chain="chain-rattle-short", clank="blacksmith-anvil-strike", metropass="subway-passing-under-bridge").items():
    save(name, read(lum(i))[:int(4.5 * SR)], peak=0.8)
esc = lambda i: read(ESC / f"{i}.wav")
def trim(x, top=5.0):   # quita el silencio de delante y de detrás
    a = np.abs(x[:, 0]); k = np.where(a > 0.03 * a.max())[0]; y = x[max(0, k[0] - 480):k[-1] + 2400][:int(top * SR)]; n = min(len(y), 1200); y[-n:] *= np.linspace(1, 0, n)[:, None]; return y
for k, i in enumerate(("1-62594-A-32", "2-109316-A-32", "2-118817-A-32")): save(f"typing{k + 1}", trim(esc(i)), peak=0.7)
for k, i in enumerate(("1-63679-A-24", "2-87412-A-24", "2-87794-A-24")): save(f"cough{k + 1}", trim(esc(i), 2.2), peak=0.7)
save("washer", loop(esc("1-32373-A-35"))); save("washer2", loop(esc("3-151269-A-35"))); save("drops", loop(esc("2-139748-A-15")), peak=0.7); save("flush", trim(esc("1-28005-A-18")), peak=0.7); save("train", trim(esc("3-159445-A-45")), peak=0.8)
save("clap", loop(esc("1-115920-A-22"))); save("rooster", trim(esc("1-27724-A-1"), 3.0), peak=0.8); save("alarmclock", trim(esc("1-13613-A-37"), 3.0), peak=0.7); save("pour", trim(esc("1-50625-A-17"), 4.0), peak=0.7); save("can", trim(esc("1-69165-A-34"), 2.5), peak=0.7); save("sneeze", trim(esc("2-119102-A-21"), 2.0), peak=0.7)
V = [read(p)[:, 0] for p in sorted(VOZ.glob("*.wav"))]
def walla(people, sec, lo, hi, lp, rt, wet, name):
    n = int((sec + 0.6) * SR); X = np.zeros((n, 2))
    for _ in range(people):
        pan = R.uniform(0.12, 0.88); t = R.uniform(0, 1.5); far = R.uniform(0.45, 1.0)
        while t < sec + 0.5:
            v = V[R.integers(len(V))]; d = R.uniform(0.9, 2.6); p = R.uniform(lo, hi); m = int(d * p * SR); i = R.integers(0, max(1, len(v) - m - 1)); q = v[i:i + m]; y = np.interp(np.linspace(0, len(q) - 1, int(d * SR)), np.arange(len(q)), q)
            y *= np.minimum(1, np.minimum(np.arange(len(y)), np.arange(len(y))[::-1]) / (0.06 * SR)) * far; a = int(t * SR); y = y[:max(0, n - a)]; X[a:a + len(y), 0] += y * (1 - pan); X[a:a + len(y), 1] += y * pan; t += d + R.exponential(0.7)
    save(name, loop(room(band(X, 160, lp), rt, wet)))
walla(9, 14, 0.74, 1.42, 2600, 0.7, 0.45, "walla"); walla(44, 14, 0.7, 1.5, 2100, 1.8, 0.6, "wallabig"); walla(14, 12, 1.5, 1.95, 3000, 0.9, 0.45, "wallakids"); walla(4, 14, 0.8, 1.35, 1500, 0.6, 0.5, "wallafar")
walla(10, 14, 0.76, 1.4, 3300, 0.3, 0.18, "wallabar")   # el bar: cerca y sin eco (con el de `walla`, Gemini oía un aeropuerto)
# segunda tanda (25-12-2026, noche): lo que faltaba para reconocer la calle, la casa, el gimnasio y la oficina
for name, i in dict(sparrows="sparrows-in-a-garden-hedge-loop", citysiren="slow-city-siren-loop", busidle="city-bus-engine-idle-loop", cruise="farm-diesel-pickup-arterial-road-cruise-loop").items(): save(name, read(lum(i)))
for name, i in dict(bus="city-bus-pullaway", pull="commuter-sedan-traffic-light-pullaway", away="commuter-sedan-driveaway-down-the-block", airbrake="diesel-truck-shift-and-air-release", beephorn="compact-car-horn",
                    moto="four-cylinder-sportbike-rider-approaching-roadside", scooter="two-stroke-step-through-scooter-rider-approaching-roadside", pass3="car-dirt-road-pass", chirp1="sparrow-chirps", chirp2="house-sparrow-contact-call",
                    chirp3="sparrows-quarrel-on-a-sill", crow="crow-scolds-from-a-rooftop", blinker="car-indicator-relay-loop", shoe="sneaker-pivot-squeak", weight="armor-plate-dropped-on-a-padded-mat", dribble="basketball-two-dribbles-and-a-catch",
                    mouse="desktop-mouse-double-click", phone1="desk-telephone-bell-ring", phone2="phone-ring-warm", ledger="ledger-opened-across-a-desk", printout="desktop-printer-paper-exits-tray", drawer="metal-desk-drawer-shut-with-paper-inside",
                    flex="indoor-floorboard-brief-flex", cupboard="cupboard-door-creak", timber="barn-timber-creak", kettle="putting-a-kettle-onto-a-trivet", potlid="kitchen-kettle-lid-set-into-rim", cup="ceramic-cup-catches-a-spoon",
                    jars="glass-jars-nudged-on-a-shelf", lock1="key-turn-in-lock", lock2="key-fumbled-against-a-lock", gate="station-gate-revolves-once", doorair="electric-metro-release-of-air-at-a-gate").items():
    save(name, read(lum(i))[:int(5 * SR)], peak=0.8)

# tercera tanda: CC0 de ESC-50 (perros, campanas, pájaros, bocinas, pasos, bebés…), elegidas después de que las escuchara Gemini
for name, i, top in (("dog1", "1-59513-A-0", 3), ("dog2", "1-30226-A-0", 3), ("dog3", "3-155312-A-0", 3), ("dog4", "4-207124-A-0", 3), ("dog5", "5-203128-A-0", 3), ("dog6", "2-118072-A-0", 3), ("bell1", "1-48298-A-46", 5), ("bell2", "2-57191-A-46", 5),
                     ("bell3", "3-87936-A-46", 5), ("bell4", "4-150364-A-46", 5), ("honk1", "1-17124-A-43", 3), ("honk2", "2-100648-A-43", 3), ("honk3", "4-175845-A-43", 3), ("honk4", "5-179860-A-43", 3), ("eng1", "3-128160-A-44", 5),
                     ("airpl1", "1-36929-A-47", 5), ("airpl2", "5-215445-A-47", 5), ("laugh1", "1-33658-A-26", 4), ("laugh2", "3-119459-A-26", 4), ("laugh3", "4-164243-A-26", 4), ("sip1", "1-37226-A-29", 3), ("sip2", "2-122763-A-29", 3),
                     ("door1", "2-91912-A-33", 3), ("door2", "4-107117-A-33", 3), ("door3", "5-191497-A-33", 3), ("feet1", "1-223162-A-25", 5), ("feet2", "4-117627-A-25", 5), ("feet3", "3-94342-A-25", 5), ("baby1", "1-187207-A-20", 4), ("baby2", "3-152007-A-20", 4),
                     ("crow1", "1-56233-A-9", 3), ("crow2", "3-117293-A-9", 3), ("sheep", "1-121951-A-8", 3), ("breath1", "3-166125-A-23", 4), ("breath2", "2-54961-A-23", 4)): save(name, trim(esc(i), top), peak=0.75)
for name, i in (("birds1", "4-187769-A-14"), ("birds2", "4-182795-A-14"), ("birds3", "3-181132-A-14"), ("birds4", "2-122616-A-14"), ("birds5", "4-223125-A-14"), ("vac", "2-141681-A-36")): save(name, loop(esc(i)))

# cuarta tanda: más CC0 de ESC-50 y los paquetes CC0 de Kenney (quinto argumento: carpeta con kenney_rpgaudio, kenney_impactsounds y kenney_casinoaudio)
for name, i, top in (("cow1", "1-202111-A-3", 4), ("cow2", "1-81269-A-3", 4), ("cow3", "2-104877-A-3", 4), ("hen1", "3-171281-A-6", 4), ("hen2", "3-187549-A-6", 4), ("hen3", "4-197103-A-6", 4), ("roost1", "1-34119-A-1", 4), ("roost2", "1-44831-A-1", 4),
                     ("pig1", "1-208757-A-2", 4), ("pig2", "1-260640-A-2", 4), ("sir1", "1-54084-A-42", 5), ("sir2", "2-70936-A-42", 5), ("sir3", "2-70939-A-42", 5), ("saw1", "1-9886-A-49", 4), ("saw2", "1-9887-A-49", 4), ("flush2", "1-51170-A-18", 5),
                     ("alarm2", "1-14262-A-37", 4), ("can2", "2-130245-A-34", 3), ("train2", "1-88409-A-45", 5), ("train3", "3-136451-A-45", 5), ("teeth", "1-45641-A-27", 4)): save(name, trim(esc(i), top), peak=0.75)
for name, i in (("sea1", "2-125966-A-11"), ("sea2", "2-133863-A-11"), ("sea3", "4-182613-A-11"), ("sea4", "4-204618-A-11"), ("windy1", "1-29532-A-16"), ("windy2", "3-117504-A-16"), ("crick1", "1-59102-A-13"), ("crick2", "3-129678-A-13"), ("crick3", "3-134802-A-13"),
                ("insect1", "1-46938-A-7"), ("insect2", "3-104761-A-7"), ("fire1", "1-17808-A-12"), ("fire2", "3-145774-A-12"), ("frog1", "5-187201-A-4")): save(name, loop(esc(i)))
for name, i in (("drip1", "1-50623-A-15"), ("drip2", "2-124564-A-15")): save(name, loop(esc(i)), peak=0.7)
KEN = Path(sys.argv[5]); ken = lambda f: read(next(KEN.rglob(f"{f}.ogg")))
for name, f in (("plate1", "impactPlate_light_000"), ("plate2", "impactPlate_light_001"), ("plate3", "impactPlate_light_003"), ("glass1", "impactGlass_light_000"), ("glass2", "impactGlass_light_001"), ("glass3", "impactGlass_light_002"), ("pot1", "metalPot1"), ("pot2", "metalPot2"),
                ("pot3", "metalPot3"), ("flip1", "bookFlip1"), ("flip2", "bookFlip2"), ("flip3", "bookFlip3"), ("bookshut", "bookClose"), ("bookput", "bookPlace1"), ("shut1", "doorClose_1"), ("shut2", "doorClose_4"), ("open1", "doorOpen_1"), ("latch", "metalLatch"), ("iron1", "impactMetal_heavy_000"),
                ("iron2", "impactMetal_heavy_002"), ("iron3", "impactMetal_medium_000"), ("tin1", "impactTin_medium_000"), ("chips1", "chipsHandle1"), ("chips2", "chipsStack1"), ("chips3", "chipsCollide1"), ("dice", "diceThrow1"), ("shuffle", "cardShuffle"), ("coins", "handleCoins"),
                ("woodk", "impactWood_light_000"), ("squeal1", "creak1"), ("squeal2", "creak3")): save(name, ken(f), peak=0.75)
def row(files, gap, name, lo=0.7):   # varios golpes seguidos: pasos que se acercan y se van, un cuchillo que pica
    xs = [ken(f)[:, 0] for f in files]; n = int((gap * len(xs) + 0.8) * SR); y = np.zeros(n)
    for k, x in enumerate(xs): i = int((k * gap + R.uniform(-.015, .015) + 0.02) * SR); m = min(len(x), n - i); y[i:i + m] += x[:m] * (lo + (1 - lo) * np.sin(np.pi * (k + 0.5) / len(xs))) * R.uniform(0.85, 1)
    save(name, y, peak=0.75)
row([f"footstep_concrete_00{k % 5}" for k in range(8)], 0.52, "walk1", 0.15); row([f"footstep_wood_00{k % 5}" for k in range(7)], 0.56, "walk2", 0.15); row([f"footstep_concrete_00{(k * 2) % 5}" for k in range(10)], 0.33, "run1", 0.15); row(["chop"] * 6, 0.21, "chop1", 0.6)

def ticks(x):   # el reloj da la vuelta en un número entero de tictacs
    e = np.sqrt(np.convolve(x[:, 0] ** 2, np.ones(480) / 480, "same"))[::48]; e = e - e.mean(); a = np.correlate(e, e, "full")[len(e) - 1:]; k = int(np.argmax(a[250:1400])) + 250; per = k * 48; n = (len(x) - 960) // per * per; y = x[:n].copy(); u = np.linspace(0, 1, 960)[:, None]; y[:960] = x[:960] * u + x[n:n + 960] * (1 - u); return y
save("clock1", ticks(esc("1-62849-A-38")), peak=0.8)
# Lo que `ambience.py` no usa se borra: Gemini no lo reconocía (casi todo lo pequeño de Lumina) o había otra toma mejor.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from cutaway.engine import ambience
used = ambience.used()
for f in OUT.glob("*.ogg"):
    if f.stem not in used: f.unlink()
