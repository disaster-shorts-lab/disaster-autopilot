"""Revisión local de titulares y voz prevista por plano, sin render ni TTS."""
from copy import deepcopy

from cutaway.engine import reading


def _props():
    return {"fps": 24, "scenes": [{
        "start": 24, "frames": 60,
        "visual": {"kind": "info",
                   "beats": [{"head": "YOUR TOTAL", "hi": "$400"}, {"head": "FREE:", "hi": "Free!"}],
                   "shots": [{"at": 0, "beat": 0}, {"at": .5, "beat": 0, "extra": True}, {"at": 2, "beat": 1}]},
        "words": [{"w": w, "s": s, "e": s+2} for w, s in
                  [("Pay", 24), ("four", 44), ("hundred", 46), ("dollars.", 48), ("Free!", 72)]]
    }]}


def test_cortes_y_titular_continuo():
    props = _props()
    original = deepcopy(props)
    a, b, c = reading.analyse(props)
    assert props == original
    assert (a["start"], b["start"], c["start"], c["end"]) == (24, 36, 72, 84)
    assert (a["voice"], b["voice"], c["voice"]) == ("Pay", "four hundred dollars.", "Free!")
    assert len(a["tips"]) == 1 and "«$400» aparece 0.83 s" in a["tips"][0]
    assert b["held"] and b["tips"] == []
    assert any("iguales" in tip for tip in c["tips"])


def test_distingue_unidades_y_cifras_ya_dichas():
    props = _props()
    s = props["scenes"][0]
    s["visual"]["beats"][0]["hi"] = "400%"
    assert reading.analyse(props)[0]["tips"] == []
    s["words"][-2]["w"] = "percent"
    assert "400%" in reading.analyse(props)[0]["tips"][0]
    s["words"][0]["w"] = "400%"
    assert reading.analyse(props)[0]["tips"] == []


def test_sin_lista_de_planos_y_html_seguro(tmp_path):
    props = _props()
    s = props["scenes"][0]
    s["visual"] = {"kind": "info", "beats": [{"at": 0, "head": "<script>BAD</script>"},
                                              {"at": .25, "head": "FREE"}]}
    s["words"][0]["w"] = "<img>"
    path = reading.report(props, tmp_path)
    page = path.read_text(encoding="utf-8")
    assert path.name == "lectura.html"
    assert "1.00–1.25 s" in page and "Acorta el titular" in page
    assert "<script>" not in page and "<img>" not in page
    assert "&lt;script&gt;" in page and "&lt;img&gt;" in page
