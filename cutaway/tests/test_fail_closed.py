import json
import pytest
from cutaway.engine import testlane as t
from cutaway.tests.refdata import mayday_only


@pytest.mark.parametrize("ok,errors", [("false", []), (1, []), (True, ["texto cortado"]), (True, None)])
def test_visual_review_needs_clear_approval(monkeypatch, tmp_path, ok, errors):
    from cutaway.engine import free_ai
    monkeypatch.setattr(t, "EP_DIR", tmp_path)
    f = tmp_path / "test.json"
    f.write_text("{}")
    monkeypatch.setattr(free_ai, "preguntar", lambda *a, **k: (json.dumps({"ok": ok, "problems": errors}), "modelo", {}))
    if type(ok) is bool and errors:
        assert not t.review("test", f)[0]
    else:
        with pytest.raises(ValueError):
            t.review("test", f)


@pytest.mark.parametrize("orgs", [[], [{"id": 1}]])
def test_incomplete_buffer_response_is_not_an_empty_queue(monkeypatch, orgs):
    monkeypatch.setattr(t, "_buffer", lambda *a: {"account": {"organizations": orgs}})
    with pytest.raises(ValueError):
        t.buffer_scheduled("")


@mayday_only
def test_workflows_stop_after_last_failed_push():
    for name in ("auto-produce", "pruebas-auto"):
        src = (t.ROOT / ".github/workflows" / (name + ".yml")).read_text()
        loops = src.split("git push -q origin HEAD:main && break")[1:]
        assert loops
        for loop in loops:
            guard = loop.split("sleep")[0]
            assert 'if [ "$i" = 5 ]' in guard and "::error::" in guard and "exit 1" in guard
