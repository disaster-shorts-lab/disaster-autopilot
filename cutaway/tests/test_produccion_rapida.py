"""Producción más rápida sin tocar la calidad (Luis, 20-12-2026: «el render está tardando demasiado»)."""
from pathlib import Path

import pytest
import yaml

WF = Path(__file__).resolve().parents[2] / ".github" / "workflows"
pytestmark = pytest.mark.skipif(not (WF / "auto-produce.yml").exists(), reason="flujos de este canal (en ORYNAX el motor va en motor/)")


def _load(name):
    return yaml.safe_load((WF / name).read_text(encoding="utf-8"))


def test_tests_run_in_parallel_and_still_gate_the_publication():
    ap = _load("auto-produce.yml")
    jobs = ap["jobs"]
    assert jobs["render"]["with"]["tests"] is False                  # el render no espera a las pruebas…
    steps = [s.get("run", "") for s in jobs["pruebas"]["steps"]]
    assert any("pytest cutaway/tests" in r for r in steps)             # …que siguen corriendo enteras, en otra máquina
    assert set(jobs["gate"]["needs"]) == {"render", "pruebas"}         # y sin pruebas verdes no se publica
    rn = _load("cutaway-render.yml")
    step = next(s for s in rn["jobs"]["render"]["steps"] if s.get("name") == "Pruebas del motor")
    assert step["if"] == "inputs.tests != false"                       # a mano o desde las pruebas automáticas, como siempre


def test_publish_fetches_only_the_video_not_the_whole_renders_branch():
    pub = (WF / "mayday-publish.yml").read_text(encoding="utf-8")
    i = pub.index("name: Traer el render")
    block = pub[i:pub.index("- name:", i + 10)]
    assert 'contents/cutaway_out/$ID/$1?ref=renders' in block
    assert block.index("raw final.mp4") < block.index("git fetch origin renders")   # la rama entera solo si falla la API
