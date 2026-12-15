import json
from pathlib import Path
import pytest
from cutaway.engine import lookbook


def sample():
    return {"fps": 30, "total_frames": 300, "upgrades": ["rim_light", "clay_depth"],
            "scenes": [{"start": i * 60, "frames": 60, "visual": {"bg": "toon_" + place, "beats": [{"at": 0}]}}
                       for i, place in enumerate(["office", "office", "coffee", "clubhall", "streamer"])]}


def test_selects_unique_places_and_validates_frames():
    assert lookbook.frames_for(sample(), None) == [0, 129, 189, 249]
    assert lookbook.frames_for(sample(), "0,0,29") == [0, 29]
    for request in ("-1", "300", "0,b", ",".join(map(str, range(13)))):
        with pytest.raises(ValueError):
            lookbook.frames_for(sample(), request)


def test_changes_only_the_chosen_option_and_exports_no_script(tmp_path, monkeypatch):
    file = tmp_path / "props.json"
    file.write_text(json.dumps({**sample(), "header": "NO EXPORTAR"}))
    calls = []

    def stills(cmd, **kwargs):
        calls.append(json.loads(Path(cmd[2]).read_text()))
        for frame in cmd[4].split(","):
            (Path(cmd[3]) / f"f{int(frame):05}.jpg").write_bytes(b"test")

    monkeypatch.setattr(lookbook.subprocess, "run", stills)
    report = tmp_path / "hoja.html"
    assert lookbook.main([str(file), "--frames", "0,29", "--out", str(report)]) == 0
    assert calls[0]["upgrades"] == ["rim_light"]
    assert calls[1] == json.loads(file.read_text())
    assert calls[0] == {**calls[1], "upgrades": ["rim_light"]}
    assert "NO EXPORTAR" not in report.read_text()
    assert report.read_text().count("data:image/jpeg;base64") == 4
