"""Portada en Buffer (14-12-2026): thumbnailOffset en las tres redes, y si Buffer la rechaza el vídeo sale igual sin ella."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
import mayday_publish as mp  # noqa: E402
from buffer_preview import video_post_query  # noqa: E402

URL = "https://res.cloudinary.com/x/video/upload/v1/mayday/episodes/e/a.mp4"
REL = {p: {"text": "t", "title": "T"} for p in ("instagram", "tiktok", "youtube")}


def test_offset_on_every_network():
    for p in REL:
        q = video_post_query(p, REL[p], URL, "c", thumb_ms=2500)
        assert "thumbnailOffset: 2500" in q and "thumbnailUrl" not in q
    assert "thumbnailOffset" not in video_post_query("tiktok", REL["tiktok"], URL, "c")


def test_rejected_cover_still_publishes(monkeypatch):
    calls = []
    def fake(q, key):
        calls.append(q)
        if "thumbnailOffset" in q:
            raise RuntimeError("Invalid post: thumbnail")
        return "id1"
    monkeypatch.setattr(mp, "graphql", fake)
    a = SimpleNamespace(youtube_via="buffer", mode="later")
    r = mp.publish_one("tiktok", a, {**REL, "youtube": {"category": "23"}}, URL, {"tiktok": "c"}, "k", None, cover_s=2.5)
    assert r["ok"] and r["post_id"] == "id1" and "sin portada" in r["warning"] and len(calls) == 2
