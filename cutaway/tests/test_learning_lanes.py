"""Pruebas independientes del canal para los experimentos y sus mediciones."""
from cutaway.engine import experiments as X


def test_test_only_requires_the_test_lane_even_for_manual_scripts():
    exp = {d: next(iter(spec["options"])) for d, spec in X.bank().items()}
    test_only = {d: o for d, spec in X.bank().items() for o, v in spec["options"].items() if v.get("test_only")}
    ep = {"format": "humor", "exp": {**exp, **test_only, "cast": "solo"}}
    errors = X.check(ep)
    for d in test_only:
        assert any(e.startswith(f"exp.{d} ") and "pruebas" in e for e in errors)
    assert not X.check({**ep, "lane": "test"})


def test_closeups_cannot_be_consecutive_even_across_scenes():
    face = {"cam": "face"}
    ep = {"scenes": [{"visual": {"beats": [{}, {}, face]}}, {"visual": {"beats": [face, {}, {}]}}]}
    assert X._look_errors(ep, {"camera": "closeup"})
    ep["scenes"][1]["visual"]["beats"].reverse()
    assert not X._look_errors(ep, {"camera": "closeup"})
