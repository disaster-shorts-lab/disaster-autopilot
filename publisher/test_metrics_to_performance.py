import json
from pathlib import Path

import metrics_to_performance as M


def test_merge_saves_buffer_metrics_with_retention(tmp_path: Path):
    d = tmp_path / "ep1"; d.mkdir()
    (d / "published.json").write_text(json.dumps({"posts": {"instagram": {"via": "buffer", "post_id": "x"}}, "due_at": "2026-12-14T18:00:00Z"}))
    (d / "manifest.json").write_text(json.dumps({"duration_s": 20}))
    perf = {"videos": []}
    n = M.merge(perf, {"ep1": {"instagram": {"link": "L", "metrics": {"views": 100, "reactions": 4, "averageTimeWatched": 5}}}}, tmp_path, "2026-12-15T18:00")
    v = perf["videos"][0]
    assert n == 1 and v["published_at"] == "2026-12-14T18:00"
    s = v["stats"]["instagram"]
    assert s["views"] == 100 and s["likes"] == 4 and s["avg_view_pct"] == 25.0 and s["measured_at"] == "2026-12-15T18:00"
    M.merge(perf, {"ep1": {"instagram": {"metrics": {"views": 300}}}}, tmp_path, "2026-12-16T18:00")
    assert [h["views"] for h in perf["videos"][0]["stats"]["instagram"]["history"]] == [100, 300]


def test_youtube_api_wins_over_stale_buffer_figures(tmp_path: Path, monkeypatch):
    """Un vídeo que sale por Buffer también se mide con la API de YouTube (Buffer deja en 0 los recién publicados)."""
    monkeypatch.setattr(M, "youtube_stats", lambda ids: {i: {"views": 900, "likes": 7, "comments": 1} for i in ids})
    perf = {"videos": []}
    link = "https://www.youtube.com/shorts/55DhN76zG4Y"
    M.merge(perf, {"ep1": {"youtube": {"link": link, "metrics": {"views": 0, "reactions": 0, "engagementRate": 1.5}}}}, tmp_path, "2026-12-15T06:00")
    v = perf["videos"][0]
    s = v["stats"]["youtube"]
    assert s["views"] == 900 and s["likes"] == 7 and s["source"] == "youtube_api" and s["engagement_rate"] == 1.5
    assert v["links"]["youtube"] == link and 0 not in [h.get("views") for h in s["history"]]


def test_youtube_is_measured_from_stored_link_when_buffer_fails(tmp_path: Path, monkeypatch):
    """Buffer responde 429 (14-12-2026): YouTube se mide igual con el enlace ya guardado."""
    monkeypatch.setattr(M, "youtube_stats", lambda ids: {i: {"views": 50, "likes": 1, "comments": 0} for i in ids})
    perf = {"videos": [{"id": "ep1", "published_at": "2026-12-13T23:01", "links": {"youtube": "https://www.youtube.com/shorts/55DhN76zG4Y"}, "stats": {}}]}
    assert M.merge(perf, {}, tmp_path, "2026-12-14T15:23") == 1
    assert perf["videos"][0]["stats"]["youtube"]["views"] == 50


def test_buffer_age_uses_the_time_of_the_data(tmp_path: Path):
    """Un dato de Buffer de hace horas no cuenta como si fuera de ahora (la puntuación exige 24 h de vida reales)."""
    from cutaway.engine import experiments as X
    perf = {"videos": [{"id": "ep1", "published_at": "2026-12-13T18:00", "links": {}, "stats": {}}]}
    M.merge(perf, {"ep1": {"tiktok": {"updated": "2026-12-13T19:52:09.583Z", "metrics": {"views": 67}}}}, tmp_path, "2026-12-15T06:00")
    v = perf["videos"][0]
    assert v["stats"]["tiktok"]["data_at"] == "2026-12-13T19:52" and X._age_h(v, v["stats"]["tiktok"]) < 2
