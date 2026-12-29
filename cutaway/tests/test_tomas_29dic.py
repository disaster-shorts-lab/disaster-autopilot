"""TOMAS (29-12-2026, Luis: «no tener que volver a renderizar un vídeo entero solo por 5 segundos… aumentando incluso la calidad»): cada plano, dibujado una vez y guardado; al rehacer un vídeo, solo lo que cambia."""
import copy
import json
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from cutaway.engine import takes as T

ROOT = Path(__file__).resolve().parents[2]
WF = ROOT / ".github" / "workflows" if (ROOT / ".github").exists() else ROOT.parent / ".github" / "workflows"


def video(n=4, frames=150):
    """Cuatro escenas de cinco segundos con tres planos cada una (0, 1,5 y 3,6 s)."""
    S = [{"id": f"s{i + 1}", "start": i * frames, "frames": frames, "words": [{"w": "hey", "s": i * frames + 40, "e": i * frames + 50}], "visual": {"kind": "info", "bg": f"toon_a{i}", "transition": "cut", "beats": [{"at": 0, "bg": f"toon_a{i}"}, {"at": 1.5, "bg": f"toon_b{i}"}, {"at": 3.6, "bg": f"toon_c{i}"}]}} for i in range(n)]
    return {"fps": 30, "width": 1080, "height": 1920, "total_frames": n * frames, "scenes": S, "mouth": "." * (n * frames), "voiceLevel": [0.1] * (n * frames), "accents": [[i * frames / 30 + 1.0, 0.7] for i in range(n)], "narrator": "earl"}


def before(p, engine="E1", form=None):
    return {"props": copy.deepcopy(p), "takes": {"form": form or T.FORM, "engine": engine, "run": "1", "artifact": "tomas-x", "commit": "abc", "pieces": [{"key": q["key"], "spf": 4} for q in T.pieces(p)]}}


def how(P, h):
    return [q["key"] for q in P if q["how"] == h]


def longer(p, k, d):
    """La escena k dura `d` fotogramas más: lo de detrás se corre."""
    n = copy.deepcopy(p); e = n["scenes"][k]["start"] + n["scenes"][k]["frames"]; n["scenes"][k]["frames"] += d; n["total_frames"] += d
    for s in n["scenes"][k + 1:]:
        s["start"] += d
        for w in s["words"]:
            w["s"] += d; w["e"] += d
    n["mouth"] = p["mouth"][:e] + "." * d + p["mouth"][e:]; n["voiceLevel"] = p["voiceLevel"][:e] + [0.1] * d + p["voiceLevel"][e:]; n["accents"] = [[t + (d / 30 if t * 30 >= e else 0), v] for t, v in p["accents"]]; return n


def test_las_tomas_cubren_el_video_sin_huecos_y_son_cortas():
    p = video(); S, P = T.shots(p), T.pieces(p)
    assert [q["key"] for q in S[:4]] == ["s1.1", "s1.2", "s1.3", "s2.1"] and [q["a"] for q in S[:4]] == [0, 45, 108, 150]
    assert P[0]["a"] == 0 and P[-1]["b"] == p["total_frames"] - 1 and all(x["b"] + 1 == y["a"] for x, y in zip(P, P[1:])) and len({q["key"] for q in P}) == len(P)
    assert max(q["b"] - q["a"] + 1 for q in P) <= T.PIECE and [q["key"] for q in P if q["shot"] == "s1.2"] == ["s1.2-1", "s1.2-2"] and {q["seed"] for q in P if q["shot"] == "s1.2"} == {45}   # partida, pero sabe dónde empieza su plano
    q = copy.deepcopy(p); q["scenes"][0]["visual"]["beats"].insert(1, {"at": 0.2, "bg": "toon_z"}); assert [x["a"] for x in T.shots(q)[:3]] == [0, 45, 108]   # un plano de 6 fotogramas no es una toma


def test_sin_cambios_no_se_dibuja_nada_y_con_otro_motor_se_mira():
    p = video(); old = before(p)
    assert len(how(T.plan(p, old, "E1"), "keep")) == len(T.pieces(p)) and len(how(T.plan(p, old, "E2"), "look")) == len(T.pieces(p))
    assert how(T.plan(p, None, "E1"), "draw") == how(T.plan(p, old, "E1", "todo"), "draw") == how(T.plan(p, before(p, form="otra"), "E1"), "draw") == [q["key"] for q in T.pieces(p)]   # la primera vez, si se pide o si se guardaron de otra forma


def test_cinco_segundos_son_cinco_segundos():
    """Se pide una escena, un plano o unos segundos: solo eso, aunque el motor sea otro."""
    p = video(); old = before(p); draw = lambda only: {q.split("-")[0] for q in how(T.plan(p, old, "E2", only), "draw")}
    assert draw("s3") == {"s3.1", "s3.2", "s3.3"} and draw("s3.2") == {"s3.2"} and draw("10-11.4") == {"s3.1"} and draw("s1.1, s4") == {"s1.1", "s4.1", "s4.2", "s4.3"}
    assert not how(T.plan(p, old, "E2", "s3"), "look")


def test_un_gesto_distinto_se_mira_solo_en_su_escena_y_las_de_al_lado():
    p = video(); n = copy.deepcopy(p); n["scenes"][0]["visual"]["beats"][1]["graphic"] = [{"type": "mascot", "mood": "angry"}]; P = T.plan(n, before(p), "E1")
    assert {q.split(".")[0] for q in how(P, "look")} == {"s1", "s2"} and not how(P, "draw") and {q.split(".")[0] for q in how(P, "keep")} == {"s3", "s4"}


def test_si_una_escena_se_alarga_las_de_detras_se_aprovechan_corridas():
    p = video(); P = T.plan(longer(p, 0, 10), before(p), "E1"); assert {q["shot"] for q in P if q["how"] == "draw"} == {"s1.3"}
    last = P[-1]; assert last["how"] == "keep" and last["was"] == last["a"] - 10 and last["from"] == last["key"]


def test_si_dice_otra_cosa_se_dibuja_sin_mirar():
    p = video(); n = copy.deepcopy(p); n["mouth"] = p["mouth"][:320] + "a" + p["mouth"][321:]; P = T.plan(n, before(p), "E1")
    assert how(P, "draw") == ["s3.1"]
    n = copy.deepcopy(p); n["scenes"][2]["words"][0]["w"] = "yo"; assert how(T.plan(n, before(p), "E2"), "draw") == ["s3.1", "s3.2-1"]   # la palabra está en pantalla durante los dos


def test_el_reparto_no_deja_a_una_maquina_con_todo_ni_enciende_de_mas():
    p = video(12); P = T.plan(p, None, "E"); G = T.share(P, 8); L = [sum(P_["b"] - P_["a"] + 1 for P_ in P if P_["key"] in g) for g in G]
    assert len(G) == 8 and sorted(k for g in G for k in g) == sorted(q["key"] for q in P) and max(L) < 1.25 * min(L)
    assert 2 <= len(T.share(T.plan(p, before(p), "E1", "s3"), 16)) <= 5 and T.share(T.plan(p, before(p), "E1"), 16) == []   # cinco segundos: unas pocas máquinas; nada: ninguna
    slow = {q["key"]: (12.0 if q["key"].startswith("s1.") else 2.0) for q in P}; G = T.share(P, 6, slow); assert max(sum(k.startswith("s1.") for k in g) for g in G) <= 2   # lo que la otra vez costó más se reparte
    assert T.share([{**q, "how": "look"} for q in P], 8)   # si al final no se puede mirar, se dibuja


def test_final_en_bucle_solo_ata_la_ultima_escena():
    p = {**video(), "loop": True}; P = T.plan(longer(p, 1, 10), before(p), "E1"); assert {q["shot"].split(".")[0] for q in how_(P, "keep")} >= {"s4"}
    n = copy.deepcopy(p); n["scenes"][0]["visual"]["beats"][0]["tag"] = "DAY 1"; P = T.plan(n, before(p), "E1"); assert {q["shot"].split(".")[0] for q in how_(P, "look")} == {"s1", "s2", "s4"}   # el final enseña el principio


def how_(P, h):
    return [q for q in P if q["how"] == h]


def test_se_nota_o_no_se_nota():
    np = pytest.importorskip("numpy"); cv2 = pytest.importorskip("cv2"); a = np.full((576, 324, 3), 180, np.uint8); cv2.circle(a, (160, 300), 60, (20, 20, 20), 3, cv2.LINE_AA); b = a.copy()
    assert T.changed(a, b) == 0
    b[:] = np.clip(a.astype(int) + 6, 0, 255); assert T.changed(a, b) == 0                      # un pelo más claro
    b = a.copy(); cv2.ellipse(b, (160, 380), (14, 8), 0, 0, 360, (0, 0, 220), -1); assert T.changed(a, b) > T.SEEN   # una boca abierta
    b = a.copy(); b[100, 100] = 0; assert T.changed(a, b) == 0                                   # un punto suelto


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="sin ffmpeg")
def test_unir_no_cambia_ni_un_fotograma(tmp_path):
    """Una toma nueva entre dos de antes: el vídeo es la suma de las tres, fotograma a fotograma, con todos los tiempos en su sitio."""
    np = pytest.importorskip("numpy"); cv2 = pytest.importorskip("cv2"); p = video(1, 60); p["scenes"][0]["visual"]["beats"] = [{"at": 0}, {"at": 0.7}, {"at": 1.4}]; P = T.plan(p, before(p), "E1", "s1.2"); assert [q["how"] for q in P] == ["keep", "draw", "keep"]
    (tmp_path / "plan.json").write_text(json.dumps({"engine": "E2", "pieces": P})); (tmp_path / "antes").mkdir(); (tmp_path / "parts").mkdir(); fotos = tmp_path / "f"; fotos.mkdir()
    for f in range(60):
        g = np.full((192, 108, 3), (30 + 3 * f, 90, 200 - 2 * f), np.uint8); cv2.circle(g, (10 + f, 90), 9, (0, 0, 0), -1); cv2.imwrite(str(fotos / f"{f:06d}.png"), g)
    for q in P:
        T.encode(fotos, q["a"], q["b"], tmp_path / ("antes" if q["how"] == "keep" else "parts") / f"{q['key']}.mp4")
    r = T.join(tmp_path, tmp_path / "v.mp4"); md5 = lambda f: [x.split(",")[-1].strip() for x in subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(f), "-f", "framemd5", "-"], capture_output=True, text=True).stdout.splitlines() if not x.startswith("#")]
    assert md5(tmp_path / "v.mp4") == [m for q in P for m in md5(tmp_path / ("antes" if q["how"] == "keep" else "parts") / f"{q['key']}.mp4")] and len(md5(tmp_path / "v.mp4")) == 60
    t = sorted(float(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time", "-of", "csv=p=0", str(tmp_path / "v.mp4")], capture_output=True, text=True).stdout.replace(",", "").split()); assert all(abs(x - i / 30) < 1e-3 for i, x in enumerate(t))
    assert r["tally"]["lost"] == [] and r["new"] == [[P[1]["a"], P[1]["b"]]] and sorted(f.stem for f in (tmp_path / "tomas").glob("*.mp4")) == sorted(q["key"] for q in P)   # y quedan las tres guardadas para la próxima


def test_lo_que_falte_se_dibuja_al_unir(tmp_path, monkeypatch):
    p = video(1, 60); P = T.plan(p, before(p), "E1", "s1.1"); (tmp_path / "plan.json").write_text(json.dumps({"engine": "E", "pieces": P})); (tmp_path / "antes").mkdir(); size, asked = {}, []
    monkeypatch.setattr(T, "frames_in", lambda f: sum(q["b"] - q["a"] + 1 for q in P) if f.name == "v.mp4" else size.get(f.name, 0) if f.exists() else 0)
    def draw(out, keys, log=None, bundle=None):
        asked.extend(keys)
        for q in P:
            if q["key"] in keys:
                (out / "parts").mkdir(exist_ok=True); (out / "parts" / f"{q['key']}.mp4").write_bytes(b"v"); size[f"{q['key']}.mp4"] = q["b"] - q["a"] + 1
    monkeypatch.setattr(T, "draw", draw); monkeypatch.setattr(T.subprocess, "run", lambda cmd, **k: Path(cmd[-1]).write_bytes(b"v"))
    r = T.join(tmp_path, tmp_path / "v.mp4"); assert sorted(asked) == sorted(q["key"] for q in P) == sorted(r["tally"]["lost"])   # ni llegaron las de antes ni la nueva: el vídeo sale igual


def test_una_sola_compresion_y_dibujado_mas_grande():
    toon, tool, run = ((ROOT / f).read_text(encoding="utf-8") for f in ("cutaway/render/src/Toon3D.tsx", "cutaway/render/tools/tomas.mjs", "cutaway/engine/run.py"))
    assert "const Qr = () => Q_ENV ||" in toon and "REMOTION_Q: process.env.TOMAS_Q" in tool and float(T.Q) >= 1.5
    assert '"-c:v", "copy"' in run and "copy=bool(made)" in run and 'process.env.TOMAS_FMT || "png"' in tool and T.ENC[T.ENC.index("-crf") + 1] == "15"


def test_si_las_tomas_fallan_el_video_sale_como_antes():
    run = (ROOT / "cutaway/engine/run.py").read_text(encoding="utf-8"); f = run[run.index("def finish("):]
    assert f.index("takes.join(out, silent, log)") < f.index('log.log("takes_failed"') < f.index("if made is None:\n            render(props_path, silent, log, frames)")


def test_el_flujo_mira_dibuja_solo_lo_que_cambia_y_no_cambia_lo_programado_sin_pedirlo():
    w = next(f for f in (WF / "cutaway-render.yml", WF / "motor-render.yml") if f.exists()); J = yaml.safe_load(w.read_text(encoding="utf-8"))["jobs"]
    assert J["look"]["if"] == "${{ needs.prep.outputs.look == 'si' }}" and J["look"]["continue-on-error"] is True and "needs.look.outputs.parts || needs.prep.outputs.parts" in J["part"]["strategy"]["matrix"]["part"]
    assert "inputs.programado == 'cambiar'" in J["cambiar"]["if"] and "needs.render.outputs.ok == 'si'" in J["cambiar"]["if"] and J["cambiar"]["uses"].endswith("cambiar-video.yml")
    up = [s["with"] for s in J["render"]["steps"] if str(s.get("uses", "")).startswith("actions/upload-artifact")]; assert up and up[0]["name"].startswith("tomas-") and up[0]["retention-days"] == T.KEEP_DAYS
    fin = next(s for s in J["render"]["steps"] if s.get("id") == "fin")["run"]; assert '"$D/antes"' in fin and '"$D/plan.json"' in fin   # lo de paso no acaba en la rama `renders`


def test_un_render_no_borra_lo_publicado():
    """29-12-2026: al volver a dibujar tres vídeos ya programados se perdieron sus ids de Buffer, y sin ellos no se confirma la salida ni se puede cambiar el vídeo."""
    s = (ROOT / "scripts/dev/push_renders.py").read_text(encoding="utf-8"); assert 'not t["path"].endswith("/published.json")' in s
