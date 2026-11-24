// Renderiza varios fotogramas sueltos con un solo empaquetado (vista previa rápida de un episodio).
// Uso: node tools/stills.mjs <props.json> <dir_salida> <frame1,frame2,...>
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { readFileSync, mkdirSync } from "node:fs";
import path from "node:path";

const [propsPath, outDir, framesArg] = process.argv.slice(2);
const inputProps = JSON.parse(readFileSync(propsPath, "utf8"));
const frames = framesArg.split(",").map(Number);
mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE || null;
const composition = await selectComposition({ serveUrl, id: "Episode", inputProps, browserExecutable });
for (const f of frames) {
  await renderStill({ composition, serveUrl, output: path.join(outDir, `f${String(f).padStart(5, "0")}.jpg`), frame: f, inputProps, imageFormat: "jpeg", jpegQuality: 85, browserExecutable });
  process.stdout.write(`frame ${f}\n`);
}
