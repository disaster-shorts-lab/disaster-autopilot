import json
import re
from pathlib import Path

from video_engine import channel

ROOT = Path(__file__).resolve().parents[2]


def test_channel_identity_loads():
    assert channel.brand() == "MAYDAY ATLAS"
    assert channel.label("EVIDENCE") == "MAYDAY ATLAS / INCIDENT EVIDENCE"
    assert set(channel.handles()) == {"youtube", "tiktok", "instagram"}


def test_brand_ts_matches_channel_json():
    data = json.loads((ROOT / "channel.json").read_text())
    ts = (ROOT / "video_engine/render3d/src/brand.ts").read_text()
    assert f'BRAND = "{data["brand"]}"' in ts
    assert f'LABEL_KIND = "{data["label_kind"]}"' in ts


def test_no_old_brand_in_visible_render_text():
    src = ROOT / "video_engine/render3d/src"
    for f in src.glob("*.tsx"):
        for line in f.read_text().splitlines():
            code = line.split("//")[0]
            if code.strip().startswith(("*", "/*")):
                continue
            assert not re.search(r">[^<{]*ORYNAX", code), f"{f.name}: {line.strip()}"
