"""Escenarios de la familia TIERRA (2-12-2026): trenes, puentes, presas, minas, nuclear, supervivencia y guerra fría.
Uso: python tools/scen_land.py → src/scenarios/land.json"""
from scen_lib import I, P, HV, FF, MED, COP, Family

F = Family("land"); add = F.add
MIL = dict(shirt="#5a6a3a", pants="#5a6a3a")
AF = dict(shirt="#3a4a6a", pants="#3a4a6a")

add("traincab", "Cabina del maquinista", dict(t="room", floor="#3a3a3e", wall="#2a2e36", w=3.4, d=3, h=2.4, ceil=True, win=[0, 1.6, 2.6, 1.0], amb=0.5, fog=[4, 40]),
    [I("box", 0, 0, -1.1, w=3, h=1.0, d=0.6, c="#3a4a5a"), I("screen", -0.7, 0.7, -1.0, rx=-0.5, kind="chart", w=0.6, h=0.4, y=0.4), I("screen", 0.7, 0.7, -1.0, rx=-0.5, kind="alert", text="SPEED", w=0.6, h=0.4, y=0.4), I("chair", 0, 0, 0, 3.14)],
    [P(-0.5, -0.2, 3.14, seated=True, shirt="#2a3a5a")], [0.9, 1.7, 0.6, -0.3, 1.5, -1.5], [[0.4, 1.6, 0.4, 0, 1.6, -1.5], [-0.8, 1.5, -0.2, -0.7, 1.1, -1.0], [0.9, 1.8, 0.3, 0, 1.7, -0.2]], ["rail", "traincar", "signalbox"],
    bounds=dict(x=[-1.2, 1.2], y=[1, 2.1]), pull=1.0, fams=["land", "city"])
add("traincar", "Vagón de pasajeros volcado", dict(t="room", floor="#5a5a5e", wall="#c8c4b8", w=3.2, d=16, h=2.5, ceil=True, amb=0.5, fog=[6, 18], bg="#0a0a0c"),
    [I("chairs", -0.9, 0, -1, 1.57, n=8, c="#2a4a7a"), I("chairs", 0.9, 0, -1, -1.57, n=8, c="#2a4a7a"), I("suitcase", 0.2, 0, -3, 1.2, rz=1.5), I("debris", 0, 0, -4, n=14, w=2, d=6), I("lamp", 0, 2.3, -3, c="#ff4a30", i=4, blink=3)],
    [P(0.3, -5, 0.4, shirt="#7a2b2b"), P(-0.4, -2, 0.2, seated=True, shirt="#555555")], [0.3, 1.6, 3.5, 0, 1.2, -5], [[0.2, 1.4, -0.5, -0.4, 1.0, -2], [0.6, 1.8, -3, 0.3, 1.6, -5], [-0.6, 1.0, 0, 0.2, 0.3, -3]], ["rail", "traincab", "crisis"],
    bounds=dict(x=[-1.1, 1.1], y=[0.8, 2.1]), fams=["land", "city"])
add("levelcrossing", "Paso a nivel con un coche en la vía", dict(t="outdoor", ground="#5a6a3a"),
    [I("track", 0, 0, 0, 1.57, len=80), I("slab", 0, 0, 0, w=6, h=0.05, d=60, c="#2e3036"), I("car", 0.6, 0, 0, 1.57, c="#d9a21a"), I("barrier", -3.2, 0, 3, 1.57, w=3), I("barrier", 3.2, 0, -3, 1.57, w=3), I("beacon", -3.8, 1.6, 3, c="#ff2a1a"),
     I("train", -16, 0, 0, -1.57, n=3), I("pine", 0, 0, -20, n=20, w=60, d=10)],
    [], [6, 3, 9, -2, 1, 0], [[2, 1.2, 2, 0.6, 0.8, 0], [-10, 2, 4, -20, 2, 0], [-4, 2.4, 5, -3.8, 1.6, 3]], ["rail", "traincab", "hospital"])
add("trainstation", "Andén de una estación de tren", dict(t="outdoor", ground="#5a5a56"),
    [I("slab", -3.4, 0, -6, w=4, h=1.0, d=40, c="#8a8680"), I("track", 0, 0, 6, len=60), I("train", 0, 0, -2, 0, n=3, c="#2a4a8a"), I("box", -3.4, 4, -6, w=4.4, h=0.2, d=30, c="#5a5e66"),
     I("pillar", -4.6, 1, -2, w=0.3, h=3), I("pillar", -4.6, 1, -8, w=0.3, h=3), I("sign", -3.4, 1, -3, 1.57, text="PLATFORM 2", w=2, h=0.4, y=2.4)],
    [P(-3, -1, 1.2, y=1, shirt="#7a2b2b"), P(-3.6, -3, 1.4, y=1, shirt="#555555"), P(-2.6, -5, 1.0, y=1, shirt="#3d5a3a")], [-1, 2.8, 8, -1.5, 1.6, -4], [[-2, 2.2, 0, -3, 2, -1], [0.5, 2, 3, 0, 2, -2], [-4, 3, -1, -3.4, 3.4, -3]], ["rail", "traincab", "traincar"], fams=["land", "city"])
add("signalbox", "Puesto de señales", dict(t="room", floor="#6a5a4a", wall="#c8c0a8", w=7, d=5, h=3, win=[0, 1.9, 6, 1.2], amb=0.6),
    [I("levers", 0, 0, -1.6, w=4.6, n=16), I("board", 0, 0, -2.35, w=5, h=0.6, y=1.15, bg="#1a2a1a", head="#5dff8a", lines=["UP MAIN   DOWN MAIN   LOOP"]), I("phone", 2.2, 1, -1.6)],
    [P(1.8, -1.0, 2.6, shirt="#2a3a5a")], [-0.6, 2.0, 2.4, 0.4, 1.4, -1.6], [[0.6, 1.6, -0.4, 0, 1.2, -1.6], [-1, 1.8, -0.8, 0, 1.6, -2.4], [1.6, 1.8, 0.4, 0.4, 1.6, -0.6]], ["rail", "traincab", "levelcrossing"], bounds=dict(x=[-2.8, 2.8], y=[1, 2.6]))
add("tunnelfire", "Túnel de carretera con humo", dict(t="room", floor="#2e3036", wall="#6a6c70", w=8, d=30, h=5, ceil=True, amb=0.35, bg="#0a0a0a", fog=[6, 24]),
    [I("truck", -1.5, 0, -10, 1.57, c="#e8e8e2"), I("car", 1.6, 0, -4, 0, c="#c8231b"), I("car", -1.6, 0, -2, 0, c="#3a3a3a"), I("fire", -1.5, 0.6, -12, s=2, n=12, i=14), I("smoke", -1.5, 1, -12, n=30, h=4, s=1, drift=6, grow=3),
     I("lamp", -3.6, 4.6, -2, c="#ffb040", i=6), I("lamp", 3.6, 4.6, -8, c="#ffb040", i=6), I("sign", 3.9, 0, -6, -1.57, text="EXIT 200m", w=1.4, h=0.4, y=2.8, bg="#2a7a3a")],
    [P(0.4, -1, 0.2, shirt="#555555"), P(1.4, -0.4, -0.3, shirt="#7a2b2b")], [0.5, 2, 5, 0, 1.6, -8], [[1.2, 1.6, 0.5, 0.4, 1.6, -1], [-1, 1.6, -6, -1.5, 1.2, -12], [3, 2.6, -4, 3.9, 2.8, -6]], ["crisis", "street", "hospital"],
    bounds=dict(x=[-3, 3], y=[1, 4]), fams=["land", "city"])
add("avalanchevillage", "Pueblo sepultado por la avalancha", dict(t="outdoor", ground="#f2f5f8", fog=[14, 80]),
    [I("house", -3, -0.8, -6, 0.2, c="#8a5a3a"), I("house", 3, -1.4, -8, -0.3, c="#7a4a2a"), I("dune", 0, 0, -6, r=6, c="#f4f7fb"), I("dune", 4, 0, -10, r=5, c="#f4f7fb"), I("peak", -8, 0, -40, h=30), I("peak", 14, 0, -45, h=34), I("pine", 0, 0, -16, n=20, w=40, d=8, snow=True)],
    [P(-0.5, -2.5, 0.4, shirt="#d62828", hardhat=True, cap="#222222"), P(0.8, -3, -0.2, shirt="#1f4fa8", hardhat=True, cap="#222222")], [5, 3, 7, 0, 1.4, -6], [[1.5, 1.6, -0.5, 0, 1.2, -3], [-4, 2.2, -2, -3, 1.2, -6], [0, 12, 4, 0, 6, -40]], ["mountain", "helo", "crisis"], weathers=["snow", "none", "snow", "fog"])
add("mudslide", "Ladera desprendida sobre las casas", dict(t="outdoor", ground="#5a4a3a"),
    [I("dune", 0, 0, -18, r=8, c="#6a4a30"), I("house", -4, 0, -4, 0.4, rz=0.3, c="#e8e2d0"), I("house", 3, 0, -6, -0.6, rz=-0.4, c="#d8c8a0"), I("house", 7, 0, -2, 0.2), I("rubble", 0, 0, -4, n=14, w=8, d=4, c="#6a5040"), I("peak", 0, 0, -40, h=26, snow=False, c="#4a6a3a")],
    [P(-1, 0, 0.4, **HV), P(1, 0.6, -0.4, **HV)], [5, 3.6, 9, 0, 1.6, -5], [[1.5, 1.6, 1.5, 0, 1.2, 0], [-6, 2.4, 0, -4, 1.2, -4], [0, 10, 4, 0, 2, -12]], ["helo", "crisis", "hospital"], weathers=["rain", "rain", "fog", "none"])
add("floodvillage", "Pueblo inundado con gente en los tejados", dict(t="outdoor", ground="#5a4a3a"),
    [I("water", 0, 1.4, 0, w=200, d=200, c="#6a5a40", amp=0.06), I("house", -4, 0, -6, 0.2), I("house", 3, 0, -9, -0.2, c="#d8c8a0"), I("house", 8, 0, -4, 0.3), I("boat", 0, 1.3, -2, 0.8, 0.6, c="#d8661a", band="#f2f2f2"), I("pine", 0, 0, -20, n=12, w=40, d=8)],
    [P(-4, -6, 0.4, y=3.0, shirt="#7a2b2b"), P(-3.4, -6.2, 0.2, y=3.0, shirt="#555555"), P(0, -2, 0.8, y=1.8, shirt="#d8661a")], [5, 4, 7, -1, 2.4, -5], [[-2, 3.6, -2, -4, 3.6, -6], [2, 2.6, 1, 0, 2, -2], [0, 12, 5, 0, 2, -6]], ["helo", "crisis", "dam"], weathers=["rain", "rain", "none", "fog"], fams=["land", "city"])
add("tornado", "Barrio arrasado por el tornado", dict(t="outdoor", ground="#5a6a3a"),
    [I("rubble", -3, 0, -6, n=16, w=6, d=5, c="#c8b08a"), I("house", 4, 0, -7, 0.3, rz=0.2), I("rubble", 2, 0, -2, n=8, w=4, d=3, c="#8a6a4a"), I("car", -2, 0.3, -1, 1.2, rz=3.0, c="#1f4fa8"), I("pine", -6, 0.3, -2, 0, rz=1.4), I("pine", 6, 0.3, -12, 0, rz=1.3)],
    [P(0.5, -3, 0.2, shirt="#7a2b2b"), P(1.4, -3.4, -0.3, shirt="#555555")], [5, 3, 8, 0, 1.4, -4], [[1.6, 1.6, -1, 0.8, 1.4, -3], [-3, 1.4, 1, -2, 0.6, -1], [0, 8, 3, 0, 0, -6]], ["crisis", "hospital", "newsroom"], weathers=["none", "rain", "none", "dust"], fams=["land", "city"])
add("wildfire", "Frente del incendio forestal", dict(t="outdoor", ground="#3a3226", fog=[12, 60]),
    [I("pine", 0, 0, -14, n=40, w=40, d=12, c="#2a3a22"), I("fire", -4, 0, -10, s=3, n=16, w=6, i=20), I("fire", 4, 0, -12, s=3, n=16, w=6, i=20), I("smoke", 0, 3, -14, n=40, h=24, s=1.4, grow=5), I("firetruck", -2, 0, -2, 0.5)],
    [P(1, -2, 0.1, **FF), P(2, -3, -0.2, **FF)], [5, 2.6, 8, 0, 2, -8], [[2.4, 1.6, -0.5, 1, 1.6, -2], [-2, 2, -4, -4, 2, -10], [0, 10, 3, 0, 6, -14]], ["forest", "helo", "crisis"], weathers=["smoke", "none", "smoke", "none"], fams=["land", "city"])
add("volcano", "Volcán en erupción sobre el pueblo", dict(t="outdoor", ground="#4a4a3a", fog=[40, 200]),
    [I("volcano", 0, 0, -60, h=34, flow=True), I("smoke", 0, 34, -60, n=40, h=40, s=3, grow=6, drift=10), I("house", -4, 0, -4, 0.2), I("house", 2, 0, -6, -0.3, c="#d8c8a0"), I("house", 6, 0, -3, 0.4)],
    [P(0, -1, 3.0, shirt="#555555"), P(1, -1.6, 3.2, shirt="#7a2b2b")], [6, 3, 10, 0, 10, -40], [[1, 1.8, 2, 0.5, 1.6, -1], [-3, 2, -1, -4, 1.4, -4], [0, 30, -20, 0, 34, -60]], ["crisis", "helo", "newsroom"], weathers=["dust", "none", "dust", "none"])
add("desertwalk", "Superviviente caminando por el desierto", dict(t="outdoor", ground="#d8b878", fog=[30, 140]),
    [I("dune", -10, 0, -20, r=12), I("dune", 12, 0, -30, r=16), I("dune", 0, 0, -50, r=22), I("rock", 3, 0, -4, n=3, w=3, d=2, s=0.6, c="#8a6a4a")],
    [P(0, -2, 0.3, shirt="#c8b08a")], [3, 1.8, 5, 0, 1.4, -4], [[1, 1.8, 0, 0, 1.7, -2], [-2, 0.6, 1, 0, 0.2, -2], [0, 14, 6, 0, 0, -10]], ["trailhead", "deserthelo", "desertsearch"], weathers=["dust", "none", "dust", "none"])
add("canyonrim", "Desierto de roca con la grieta del cañón", dict(t="outdoor", ground="#c0875a", fog=[50, 220]),
    [I("box", 0, -6, -16, 0.12, w=3.0, h=12.1, d=44, c="#1a0c06"), I("rock", -6, 0, -16, n=8, w=5, d=14, s=1.1, c="#b8784a"), I("rock", 6.5, 0, -14, n=7, w=5, d=12, s=1.0, c="#a8683a"),
     I("box", -22, 0, -80, w=22, h=18, d=14, c="#a8683a"), I("box", 8, 0, -95, w=30, h=24, d=14, c="#b8784a"), I("box", 40, 0, -85, w=18, h=14, d=12, c="#9a5a30")],
    [], [1.8, 4.2, 8, 0, 0.5, -16], [[1.5, 2.2, 0, 0, 0, -8], [-4, 3, 0, -6, 1, -16], [0, 18, 6, 0, 0, -14]], ["canyon", "desertwalk", "deserthelo", "trailhead"], weathers=["none", "dust", "none", "none"], pull=1.0)
add("trailhead", "Camioneta sola al inicio de la ruta", dict(t="outdoor", ground="#c8a070", fog=[30, 140]),
    [I("truck", 0, 0, -3, 0.6, 0.8, c="#4a5a6a", c2="#4a5a6a"), I("rock", -4, 0, -6, n=6, w=8, d=4, s=0.8, c="#a8683a"), I("box", 0, 0, -30, w=40, h=10, d=6, c="#b8784a"), I("sign", 3, 0, -2, -0.4, text="TRAILHEAD", w=1.4, h=0.4, y=1.4, bg="#5a3a1a")],
    [], [4, 2, 6, 0, 1, -3], [[1.4, 1.2, -0.8, 0.3, 1.1, -2.6], [3.4, 1.6, 0, 3, 1.4, -2], [0, 6, 4, 0, 4, -30]], ["desertwalk", "canyonrim", "desertsearch"], weathers=["none", "dust", "none", "none"])
add("desertsearch", "Batida de búsqueda nocturna en el desierto", dict(t="outdoor", ground="#9a7050", fog=[14, 70]),
    [I("rock", 0, 0, -10, n=12, w=20, d=10, s=1.2, c="#8a5a3a"), I("police", -4, 0, -3, 0.6), I("spot", -1, 1.6, -1, i=24, tx=-1, ty=0, tz=-9, angle=0.3), I("spot", 1.4, 1.6, -1.6, i=24, tx=2.5, ty=0, tz=-9, angle=0.3)],
    [P(-1, -1, 0.1, shirt="#d9a21a"), P(1.4, -1.6, -0.2, shirt="#d9a21a"), P(0.2, -2.6, 0, **COP)], [2.5, 2.2, 5, 0, 1.3, -4], [[0.4, 1.6, 0.4, -1, 1.6, -1], [-3, 1.6, 0, -4, 1, -3], [0, 9, 2, 0, 0, -8]], ["desertwalk", "deserthelo", "crisis"])
add("bigdrop", "Pared de 20 metros con un montañero bajando en rápel", dict(t="outdoor", ground="#a8683a", fog=[20, 120]),
    [I("box", 0, 0, -6, w=14, h=20, d=4, c="#b8784a"), I("box", -8, 0, -2, w=4, h=16, d=14, c="#a8683a"), I("cyl", 0.6, 4, -3.9, r=0.025, h=16, c="#d9a21a"), I("rock", 2, 0, -2, n=6, w=8, d=4, s=0.8, c="#8a5a3a")],
    [P(0.6, -3.6, 0, y=8, shirt="#d62828", hardhat=True, cap="#222222")], [5, 4, 8, 0.5, 7, -4], [[4, 9.4, 2.5, 0.6, 8.6, -3.6], [1.5, 2, 4, 0.6, 6, -4], [6, 14, 2, 0, 10, -4]], ["deserthelo", "desertwalk"])
add("deserthelo", "Helicóptero aterrizando en el desierto", dict(t="outdoor", ground="#c0875a", fog=[30, 150]),
    [I("helicopter", 0, 0, -6, 0.5, 1, c="#2a3a5a"), I("smoke", 0, 0, -6, c="#c8a070", n=24, h=2, s=0.6, drift=4, opacity=0.4), I("box", -12, 0, -26, w=14, h=10, d=8, c="#b8784a"), I("box", 12, 0, -34, w=16, h=14, d=10, c="#a8683a")],
    [P(-1.6, -2.4, 0.4, shirt="#d62828"), P(-0.6, -2.0, -0.3, shirt="#2a3a5a")], [5, 2.6, 7, -0.5, 1.4, -4.5], [[0.8, 1.7, -0.2, -1.6, 1.5, -2.4], [3, 3, -2, 0, 2, -6], [0, 9, 3, 0, 0, -6]], ["bigdrop", "desertwalk", "hospital", "press", "newsroom"])
add("crevasse", "Grieta en el glaciar", dict(t="outdoor", ground="#e8f0f4", fog=[14, 70]),
    [I("box", -2.2, -6, -4, w=2, h=12, d=12, c="#cfe4ee"), I("box", 2.2, -6, -4, w=2, h=12, d=12, c="#cfe4ee"), I("cyl", 0, -1, -3, r=0.02, h=4, c="#d62828"), I("peak", -10, 0, -40, h=30), I("peak", 10, 0, -50, h=34)],
    [P(0, -3, 0, y=-3.5, shirt="#d62828", hardhat=True, cap="#222222"), P(-2.4, 1, 0.4, shirt="#1f4fa8", hardhat=True, cap="#222222")], [0.3, 5, 4, 0, -2.5, -4], [[0.5, 0, -1, 0, -2, -3], [-1, 2, 0, -2.4, 1.6, -2], [0, 10, 0, 0, -4, -3]], ["mountain", "helo", "basecamp"], weathers=["snow", "none", "fog", "snow"], pull=1.0)
add("basecamp", "Campamento base de alta montaña", dict(t="outdoor", ground="#d8dce0", fog=[20, 120]),
    [I("tent", -2, 0, -3, c="#ff7a1a"), I("tent", 1, 0, -4, c="#d9c21a"), I("tent", 3.5, 0, -2, c="#d62828"), I("tent", -4, 0, -6, c="#1f4fa8"), I("rock", 0, 0, -6, n=12, w=16, d=6, s=0.8),
     I("flag", 0, 0, -2, c="#d62828", h=2), I("peak", 0, 0, -60, h=60)],
    [P(0.6, -1, 0.3, shirt="#d62828", hardhat=True, cap="#222222"), P(-0.8, -1.4, -0.2, shirt="#1f4fa8")], [4, 2.4, 6, 0, 3, -10], [[1.6, 1.7, 0.6, 0.6, 1.6, -1], [-2, 1.4, -0.5, -2, 0.8, -3], [0, 8, 0, 0, 30, -60]], ["mountain", "crevasse", "helo"], weathers=["snow", "none", "snow", "fog"])
add("canyon", "Garganta estrecha con el montañero atrapado por una roca", dict(t="outdoor", ground="#9a6040", fog=[10, 60]),
    [I("box", -1.9, 0, -5, w=2.0, h=14, d=22, c="#b8784a"), I("box", 1.9, 0, -5, w=2.0, h=14, d=22, c="#a8683a"), I("box", -1.5, 4, -9, 0.1, w=1.2, h=10, d=6, c="#c08050"),
     I("rock", -0.55, 1.45, -3.0, 0, 0.5, c="#8a5a3a"), I("rock", -0.4, 0, -4.5, n=4, w=1.2, d=2, s=0.4, c="#7a4a2a"), I("box", 0.6, 0, -2.6, w=0.3, h=0.4, d=0.2, c="#2a5a8a"),
     I("spot", 0.2, 13, -3, i=90, tx=0.2, ty=-13, tz=0, angle=0.35), I("lamp", 0, 3, 1, c="#ffb070", i=6, bulb=False)],
    [P(0.0, -3.1, 0.15, shirt="#d62828", hardhat=True, cap="#222222")], [0.25, 2.3, 1.2, -0.1, 1.4, -3.1],
    [[-0.3, 1.9, -0.9, -0.5, 1.5, -3.0], [0.4, 1.8, -0.4, 0.0, 1.5, -3.1], [0, 9, -1, 0, 14, -5]],
    ["trailhead", "desertwalk", "desertsearch"], bounds=dict(x=[-0.7, 0.7], y=[0.6, 10]), pull=1.5)
add("minehead", "Bocamina con las familias esperando", dict(t="outdoor", ground="#4a4a40"),
    [I("headframe", 0, 0, -10, h=14), I("fence", 0, 0, -3, w=14), I("candles", 0, 0, -2.4, n=12, w=3), I("floodlight", -6, 0, -4, 0.6), I("bigtent", 6, 0, -6, w=4, d=3, cross=True)],
    [P(-1.4, -1.4, 3.0, shirt="#555555"), P(-0.4, -1.2, 3.2, shirt="#7a2b2b"), P(0.8, -1.4, 3.0, shirt="#2b3a55"), P(1.8, -1.0, 3.1, shirt="#3d5a3a")], [3, 2.4, 5, 0, 3, -8],
    [[0.5, 1.6, 0.8, -0.4, 1.6, -1.2], [2, 2, -1, 0, 1.4, -2.4], [0, 8, -2, 0, 12, -10]], ["mine", "drillsite", "press"])
add("nuclearext", "Central nuclear por fuera", dict(t="outdoor", ground="#5a6a3a", fog=[40, 200]),
    [I("coolingtower", -10, 0, -30, h=22, r=8), I("coolingtower", 8, 0, -36, h=22, r=8), I("box", 0, 0, -18, w=12, h=10, d=10, c="#c8c4b8"), I("smokestack", 4, 0, -14, h=22), I("smoke", 0, 10, -18, n=30, h=20, s=1.4, grow=4, c="#3a3a3a"), I("fence", 0, 0, -6, w=30)],
    [], [10, 4, 12, 0, 8, -20], [[2, 6, -4, 0, 8, -18], [-6, 4, -8, -10, 12, -30], [6, 1.6, -3, 0, 1, -6]], ["plant", "reactorhall", "crisis"], weathers=["none", "none", "fog", "none"])
add("reactorhall", "Sala del reactor", dict(t="room", floor="#6a6e66", wall="#9a9e96", w=16, d=14, h=8, amb=0.5, fog=[14, 34]),
    [I("cyl", 0, 0, -3, r=4, h=0.3, c="#8a8a80"), I("crane", -6, 0, -6, 1.57, h=7, len=12), I("box", 5, 0, -5, w=2, h=3, d=2, c="#d9a21a"), I("smoke", 0, 0.3, -3, n=20, h=6, s=0.8, opacity=0.35, c="#9ab8c8")],
    [P(-2, 0, 0.3, shirt="#f2f2f2", pants="#f2f2f2"), P(-1, 0.6, -0.2, shirt="#f2f2f2", pants="#f2f2f2")], [4, 4, 8, 0, 0.6, -3], [[0, 2, 1, 0, 0.3, -3], [-2.5, 2, 2, -1.5, 1.6, 0.3], [4, 3, -1, 5, 1.5, -5]], ["plant", "nuclearext", "crisis"])
add("silocontrol", "Centro de control de misiles", dict(t="room", floor="#4a4c48", wall="#6a6e66", w=6, d=6, h=2.8, ceil=True, amb=0.45),
    [I("keypanel", -1.2, 0, -2.4), I("keypanel", 1.2, 0, -2.4), I("screen", 0, 0, -2.85, kind="alert", text="LAUNCH", w=1.4, h=0.7, y=2.1), I("lamp", 0, 2.6, -1, c="#ff3020", i=6, blink=2)],
    [P(-1.2, -1.6, 3.14, seated=True, **AF), P(1.2, -1.6, 3.14, seated=True, **AF)], [0.6, 2.0, 2.6, 0, 1.5, -2.2], [[-0.6, 1.5, -0.8, -1.2, 1.1, -2.4], [0, 2.0, -0.8, 0, 2.1, -2.8], [1.6, 1.6, -0.4, 1.2, 1.4, -1.6]], ["missilesilo", "bigboard", "crisis"],
    bounds=dict(x=[-2.4, 2.4], y=[1, 2.4]), pull=1.6)
add("missilesilo", "Misil en el silo", dict(t="void", bg="#0a0c0e", amb=0.6, fog=[8, 40]),
    [I("cyl", 0, 0, 0, r=3.2, h=0.2, c="#3a3c3a"), I("missile", 0, 0, 0, h=12), I("lamp", 2, 3, 1, c="#ffd9a0", i=10), I("lamp", -2, 9, 1, c="#ffd9a0", i=10), I("railing", 0, 6, 2.4, w=4)],
    [P(1, 2.2, 0.4, y=6, **AF)], [8, 5, 13, 0, 6, 0], [[2, 7, 4, 1, 7, 2], [1, 13, 3, 0, 13, 0], [3, 1, 3, 0, 1, 0]], ["silocontrol", "bigboard", "airbase"])
add("bigboard", "Sala de mando con el mapa del mundo", dict(t="room", floor="#1a1c22", wall="#0e1016", w=16, d=12, h=6, amb=0.6),
    [I("screen", 0, 0, -5.85, kind="map", w=10, h=4, y=3.4), I("table", -3, 0, -1, w=4, d=1, c="#2a2e3a"), I("table", 3, 0, -1, w=4, d=1, c="#2a2e3a"), I("laptop", -3.5, 1, -1), I("laptop", 3, 1, -1)],
    [P(-3.5, -0.2, 3.14, seated=True, headset=True, **MIL), P(-2.3, -0.2, 3.14, seated=True, **MIL), P(3, -0.2, 3.14, seated=True, headset=True, **MIL), P(0, -3, 0.2, **MIL)], [2, 3, 7, 0, 2.6, -4],
    [[-2, 2, 1, -3.5, 1.6, -0.2], [0, 3.4, -2, 0, 3.4, -5.8], [1.2, 2, -1.4, 0, 1.6, -3]], ["silocontrol", "airbase", "radarsite"], fams=["land", "air"])
add("gasleak", "Nube tóxica sobre el pueblo de noche", dict(t="outdoor", ground="#3a3a30", fog=[10, 50]),
    [I("tank", -6, 0, -18, r=3, h=6), I("smokestack", -2, 0, -20, h=16), I("smoke", -4, 2, -16, n=40, h=6, s=1.6, grow=4, drift=10, c="#9aa88a", opacity=0.45), I("house", 2, 0, -5, 0.2), I("house", 6, 0, -7, -0.3, c="#d8c8a0"), I("house", -2, 0, -3, 0.1)],
    [P(0.5, -1, 0.4, shirt="#555555"), P(1.4, -0.6, 0.6, shirt="#7a2b2b")], [5, 2.6, 7, 0, 2, -8], [[1.6, 1.6, 1, 0.5, 1.5, -1], [-2, 3, -6, -4, 3, -16], [0, 10, 2, 0, 0, -10]], ["refinery", "hospital", "crisis"], fams=["land", "city"])
add("riverrescue", "Rescate en el río bajo el puente caído", dict(t="outdoor", ground="#4a5a3a"),
    [I("water", 0, 0.1, -6, w=200, d=14, c="#3a5a5a", amp=0.06), I("box", -6, 2, -6, 0.1, w=10, h=0.6, d=4, rz=-0.3, c="#8a8a86"), I("box", 6, 2, -6, -0.1, w=10, h=0.6, d=4, rz=0.3, c="#8a8a86"), I("car", -2, 0.6, -5, 0.3, rz=0.4, c="#c8231b"),
     I("boat", 3, 0, -3, 0.3, 0.6, c="#d8661a", band="#f2f2f2"), I("boat", -4, 0, -2, -0.4, 0.6, c="#c8231b", band="#f2f2f2")],
    [P(3, -2.8, 0.5, y=0.6, shirt="#111418", hardhat=True, cap="#d62828")], [6, 3, 8, 0, 1.4, -5], [[2.5, 1.4, 0, 3, 0.8, -3], [-3, 2, -1, -2, 1, -5], [0, 10, 4, 0, 2, -6]], ["roadbridge", "helo", "hospital"], fams=["land", "city"])
add("fieldhospital", "Hospital de campaña", dict(t="outdoor", ground="#6a6a4a"),
    [I("bigtent", 0, 0, -6, w=6, d=5, cross=True), I("stretcher", -1.2, 0, -2, 0.2), I("stretcher", 1.2, 0, -1.6, -0.2), I("ambulance", 5, 0, -3, -0.6), I("generator", -4, 0, -4)],
    [P(-0.2, -2.4, 0.4, **MED), P(2.2, -1, -0.6, **MED)], [3, 2.4, 5, 0, 1.4, -3], [[0.6, 1.6, 0, -1.2, 1, -2], [2.6, 1.8, 0.6, 2.2, 1.6, -1], [0, 2.4, -2, 0, 1.8, -6]], ["hospital", "crisis", "helo"], fams=["land", "city"])
add("searchparty", "Batida de búsqueda en el bosque de noche", dict(t="outdoor", ground="#2a3a22", fog=[10, 50]),
    [I("pine", 0, 0, -14, n=40, w=40, d=16), I("spot", -1, 1.6, -1, i=20, tx=-1, ty=0, tz=-8, angle=0.3), I("spot", 1.4, 1.6, -1.6, i=20, tx=2, ty=0, tz=-8, angle=0.3)],
    [P(-1, -1, 0.1, shirt="#d9a21a"), P(1.4, -1.6, -0.2, shirt="#d9a21a"), P(0.2, -2.6, 0, shirt="#d62828")], [2, 2, 4, 0, 1.4, -4], [[0.4, 1.6, 0.4, -1, 1.6, -1], [-2, 1.2, -2, -1, 0.3, -6], [0, 8, 2, 0, 0, -6]], ["forest", "helo", "crisis"])
add("collapsedmine", "Galería de la mina derrumbada", dict(t="room", floor="#3a3228", wall="#4a4038", w=4, d=12, h=2.6, ceil=True, amb=0.45, bg="#030303", fog=[5, 14]),
    [I("rubble", 0, 0, -5, n=12, w=3.5, d=2, h=2, c="#5a5048"), I("box", -1.6, 0, -2, w=0.2, h=2.6, d=0.2, c="#6a4a2a"), I("box", 1.6, 0, -2, w=0.2, h=2.6, d=0.2, c="#6a4a2a"), I("box", 0, 2.4, -2, w=3.4, h=0.2, d=0.2, c="#6a4a2a"),
     I("track", 0, 0, 4, len=12), I("spot", 0.4, 1.9, -1, i=40, tx=0, ty=0.5, tz=-6, angle=0.5), I("lamp", 0, 2.3, 0.5, c="#ffd9a0", i=5)],
    [P(0.4, -1.4, 0.2, hardhat=True, cap="#ffc21a", shirt="#2a2a2a"), P(-0.6, -2.4, -0.3, hardhat=True, cap="#ffc21a", shirt="#2a2a2a", seated=True)], [0.4, 1.6, 2.5, 0, 1.2, -3],
    [[0.6, 1.4, 0, 0.4, 1.6, -1.4], [-0.2, 1.2, -0.6, -0.6, 0.9, -2.4], [0, 1.4, -2, 0, 1, -5]], ["mine", "drillsite", "minehead"], bounds=dict(x=[-1.2, 1.2], y=[0.8, 2.2]), pull=1.6)

if __name__ == "__main__":
    F.save()
