"""B10 (20-12-2026): en YouTube casi todos los vídeos sacan las mismas ~1.000 visitas; el informe tiene que decir qué franja de
índice es ruido para que nadie retire o repita una opción por un 0,9 o un 1,1."""
from cutaway.engine import experiments


def _fake(vals):
    return lambda eps, lane: ([], {f"v{i}": {experiments.TARGET[lane]: v} for i, v in enumerate(vals)})


def test_flat_metric_is_flagged(monkeypatch):
    monkeypatch.setattr(experiments, "_sample", _fake([305, 836, 1014, 1019, 1032, 1033, 1039, 1075, 1214]))
    sp = experiments.spread("main")
    assert sp["n"] == 9 and sp["median"] == 1032
    assert sp["flat"] and 0.9 < sp["lo"] < 1 <= sp["hi"] < 1.1   # la mitad central cabe en ±15 %: no distingue


def test_spread_metric_is_not_flagged(monkeypatch):
    monkeypatch.setattr(experiments, "_sample", _fake([200, 600, 1000, 1500, 2600, 4000]))
    sp = experiments.spread("main")
    assert not sp["flat"] and sp["lo"] < 0.7 and sp["hi"] > 1.5


def test_too_few_videos_say_nothing(monkeypatch):
    monkeypatch.setattr(experiments, "_sample", _fake([900, 1000, 1100]))
    assert experiments.spread("main") is None


def test_report_shows_the_noise_band(monkeypatch):
    monkeypatch.setattr(experiments, "spread", lambda lane, eps=None: {"n": 9, "median": 1032, "q1": 1014, "q3": 1039, "lo": 0.98, "hi": 1.01, "flat": True})
    txt = experiments.report()
    assert "un índice entre 0.98 y 1.01 es ruido" in txt and "CIFRA PLANA" in txt
