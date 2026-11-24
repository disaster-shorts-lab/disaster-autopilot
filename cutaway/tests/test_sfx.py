import json
from pathlib import Path

import numpy as np

from cutaway.engine import sfx
from cutaway.engine.validate import load_and_validate

EPISODES = sorted(p for p in Path("episodes").glob("*.json") if not p.name.startswith("_"))


def test_sfx_builds_for_every_episode():
    for p in EPISODES:
        ep = load_and_validate(p)
        scenes = [{"start": i * 150, "frames": 150, "visual": s["visual"]} for i, s in enumerate(ep["scenes"])]
        dur = len(scenes) * 5.0
        x = sfx.build(scenes, 30, dur)
        assert x.shape == (int(dur * sfx.SR), 2)
        assert np.isfinite(x).all()
        assert np.abs(x).max() <= 0.5 + 1e-6


def test_layers_follow_visuals():
    assert ("rain", 0.30) in sfx.scene_layers({"kind": "world", "fx": [{"type": "rain"}]})["beds"]
    under = sfx.scene_layers({"kind": "world", "tunnels": [{"points": [[0, 0.5], [1, 0.5]]}], "water": {"y": 0.3, "inTunnelsOnly": True},
                              "actors": [{"character": "d", "pose": "dive"}]})["beds"]
    assert any(b[0] == "underwater" for b in under) and not any(b[0] == "cave" for b in under)
    assert sfx.lightning_onsets(10.0), "una escena de 10 s con tormenta debe tener relámpagos"
