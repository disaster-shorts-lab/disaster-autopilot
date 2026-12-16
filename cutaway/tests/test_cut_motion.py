"""Contrato entre el montaje, la cámara y el reloj de las palabras."""
from pathlib import Path
import subprocess

import pytest

RENDER = Path(__file__).parents[1] / "render"


def test_corte_y_barrido_sin_fotograma_vacio():
    if not (RENDER / "node_modules/esbuild").exists():
        pytest.skip("sin dependencias del render")
    subprocess.run(["node", "-e", """
const assert=require("node:assert/strict");
const {outputFiles}=require("esbuild").buildSync({entryPoints:["src/CutMotion.ts"],
  bundle:true,format:"cjs",platform:"node",write:false});
const {sweep,SWEEP,worldMix,onFrame}=
  new Function("module",outputFiles[0].text+"; return module.exports;")({});
for(const t of [0,1/30,.2,.4]){
  assert.equal(worldMix("toon_living","cut",false,t),1);
  assert.equal(worldMix("toon_living",undefined,true,t),1);
  assert.equal(worldMix("navy","fade",true,t),t/.4);
}
assert.equal(onFrame(1.266667,30),38/30);
assert.equal(onFrame(1.267,30),38/30);
assert.equal(sweep(0).blur,0);
assert.equal(sweep(SWEEP).angle,0);
assert.equal(sweep(SWEEP).blur,0);
for(let f=0;f<=30;f++){
  const t=f/30, {angle,blur}=sweep(t);
  assert(angle>=0 && angle<=.20 && sweep(t+1/30).angle<=angle);
  assert(blur>=0 && blur<=1.6);
}
"""], cwd=RENDER, check=True)
