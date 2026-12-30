"""Cupo de Shorts de YouTube en Buffer leído en vivo (22-12-2026: Papá Noel de Earl rebotó; norma de Luis: ningún vídeo sin subir)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mayday_publish as mp  # noqa: E402

YT = "yt1"


def posts(*times, chan=YT, status="sent"):
    return {str(i): {"id": str(i), "channelId": chan, "status": status, "sentAt": t} for i, t in enumerate(times)}


def test_with_api_any_buffer_post_goes_direct():
    assert mp.youtube_slot(YT, "k", "2026-12-22T17:57:00Z", True, posts("2026-12-22T00:20:00Z")) == ("direct", "2026-12-22T17:57:00Z")
    assert mp.youtube_slot(YT, "k", "2026-12-22T17:57:00Z", True, posts())[0] == "buffer"


def test_without_api_full_quota_moves_after_oldest_expires():
    p = posts("2026-12-21T19:30:00Z", "2026-12-21T22:00:00Z", "2026-12-22T17:13:00Z")
    via, due = mp.youtube_slot(YT, "k", "2026-12-22T19:28:00Z", False, p)
    assert via == "buffer" and due.startswith("2026-12-22T19:36")
    # con dos en la ventana, sale a su hora
    assert mp.youtube_slot(YT, "k", "2026-12-22T19:28:00Z", False, posts("2026-12-21T22:00:00Z", "2026-12-22T17:13:00Z")) == ("buffer", "2026-12-22T19:28:00Z")


def test_other_channels_and_errors_dont_count():
    p = {**posts("2026-12-22T10:00:00Z", chan="ig"), **{"e": {"channelId": YT, "status": "error", "dueAt": "2026-12-22T11:00:00Z"}}}
    assert mp.buffer_youtube_window(YT, "k", "2026-12-22T12:00:00Z", p) == []


def test_tests_never_go_to_youtube():
    nets = ["instagram", "tiktok", "youtube"]
    assert mp.allowed_nets({"prueba": True}, nets) == ["instagram", "tiktok"]
    assert mp.allowed_nets({}, nets) == nets
    # 30-12-2026: la que Luis pide subir, sí
    assert mp.allowed_nets({"prueba": True, "a_youtube": "Luis, 30-12-2026"}, nets) == nets


def test_two_videos_never_share_the_freed_slot():
    """24-12-2026: con el cupo lleno, el de las 18:00 y el de las 20:30 acababan los dos a las 20:36 y uno rebotaba."""
    p = posts("2026-12-24T19:30:00Z", "2026-12-24T22:00:00Z", "2026-12-24T22:45:00Z")
    out = []
    for i, due in enumerate(("2026-12-25T17:00:00Z", "2026-12-25T19:30:00Z", "2026-12-25T21:59:00Z")):
        _, when = mp.youtube_slot(YT, "k", due, False, p); out.append(when[:16])
        p[f"n{i}"] = {"channelId": YT, "status": "scheduled", "dueAt": when}
    assert out == ["2026-12-25T19:36", "2026-12-25T22:06", "2026-12-25T22:51"]


def test_a_late_upload_does_not_push_out_a_scheduled_one():
    p = {**posts("2026-12-24T10:00:00Z", "2026-12-24T12:00:00Z"), "s": {"channelId": YT, "status": "scheduled", "dueAt": "2026-12-24T20:00:00Z"}}
    _, when = mp.youtube_slot(YT, "k", "2026-12-24T19:00:00Z", False, p)
    assert when.startswith("2026-12-25T10:06")   # a las 19:00 cabía, pero tumbaba el de las 20:00
