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
