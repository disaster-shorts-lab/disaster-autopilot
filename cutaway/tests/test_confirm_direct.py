"""19-12-2026: la subida directa a YouTube no se pregunta a Buffer (antes salía «publish_failed» y no se guardaba el enlace)."""
from pathlib import Path

WF = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "auto-confirm.yml"


def test_direct_youtube_not_asked_to_buffer():
    s = WF.read_text(encoding="utf-8")
    assert 'direct = p.get("via") == "direct"' in s and "if p.get(\"post_id\") and not direct" in s
