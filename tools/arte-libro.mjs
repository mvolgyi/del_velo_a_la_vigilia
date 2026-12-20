#!/usr/bin/env node
/**
 * Arte del libro PDF (tools/construir-libro.mjs), en local con ComfyUI, como el
 * libro de El Expediente Ward. Portada, aperturas y láminas: Z-Image Turbo
 * (Apache 2.0) a 1088×1408 → SeedVR2 3B (Apache 2.0) a 1632×2112 (carta a unos
 * 190 ppp). Los poderes de las reglas caseras (estilo `poder`): Z-Image a
 * 1344×768, sin escalar. Prompts, tamaños y semillas en tools/arte.libro.json.
 *
 * Lo que sale de acá es el CRUDO (assets/libro-crudo/<id>.webp); después
 * tools/duotono.mjs lo pasa a la paleta de la guía (assets/libro/<id>.webp),
 * así el libro y la guía se ven iguales. Este script lo corre solo al final.
 *
 * Uso:
 *   node tools/arte-libro.mjs --candidatas [--solo ID,ID] [--salida dir]
 *       una imagen por semilla de `candidatas`, sin escalar, en <salida>/<id>-s<semilla>.webp
 *       (por defecto cache/libro-candidatas/), para elegir a ojo y fijar `semilla`.
 *   node tools/arte-libro.mjs [--solo ID,ID] [--forzar]
 *       la `semilla` elegida, escalada, en assets/libro-crudo/ (sin --forzar, sólo lo que falta),
 *       y el duotono de lo nuevo.
 *
 * Requiere ComfyUI en COMFY_URL (por defecto http://127.0.0.1:8188) con
 * z_image_turbo_bf16, qwen_3_4b, z_image_ae, seedvr2_3b_fp16 y seedvr2_ema_vae_fp16.
 */
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { ejecutar, cargarWorkflow, guardar, liberar, registrarProcedencia } from "./comfy.mjs";

const RAIZ = path.resolve(import.meta.dirname, "..");
const CONFIG = JSON.parse(fs.readFileSync(path.join(RAIZ, "tools/arte.libro.json"), "utf8"));
const argv = process.argv.slice(2);
const valor = f => { const i = argv.indexOf(f); return i >= 0 ? argv[i + 1] : null; };
const solo = valor("--solo")?.split(",") ?? null;
const candidatas = argv.includes("--candidatas");
const forzar = argv.includes("--forzar");
const SALIDA = path.resolve(valor("--salida") ?? path.join(RAIZ, "cache/libro-candidatas"));
const CRUDO = path.join(RAIZ, "assets/libro-crudo");
/** Tamaño de generación y escalado final por estilo (por defecto, el vertical de carta). */
const tam = a => {
  const e = CONFIG.estilos[a.estilo];
  return { ancho: e.ancho ?? 1088, alto: e.alto ?? 1408, escalar: e.escalar === null ? null : (e.escalar ?? [1632, 2112]) };
};
const MODELOS = {
  t2i: ["z_image_turbo_bf16.safetensors", "qwen_3_4b.safetensors", "z_image_ae.safetensors"],
  escalar: ["seedvr2_3b_fp16.safetensors", "seedvr2_ema_vae_fp16.safetensors"]
};

const prompt = a => (CONFIG.estilos[a.estilo].prefijo ?? CONFIG.prefijo) + a.prompt + CONFIG.estilos[a.estilo].sufijo;
const assets = CONFIG.assets.filter(a => !solo || solo.includes(a.id));
if (!assets.length) { console.error("Nada que generar (¿--solo con un id que no existe?)"); process.exit(1); }

async function t2i(a, semilla) {
  const { ancho: ANCHO, alto: ALTO } = tam(a);
  const r = await ejecutar("t2i-zimage", { PROMPT: prompt(a), SEMILLA: semilla, ANCHO, ALTO, PREFIJO: `dvv/libro/${a.id}-s${semilla}` });
  return { png: r.salidas[0].buffer, segundos: r.segundos };
}

if (candidatas) {
  fs.mkdirSync(SALIDA, { recursive: true });
  for (const a of assets) for (const s of a.candidatas ?? [a.semilla]) {
    const destino = path.join(SALIDA, `${a.id}-s${s}.webp`);
    if (fs.existsSync(destino) && !forzar) { console.log(`· ${path.relative(RAIZ, destino)} (ya está)`); continue; }
    const { png, segundos } = await t2i(a, s);
    guardar(png, destino, 88);
    console.log(`✓ ${path.relative(RAIZ, destino)} · ${segundos.toFixed(1)} s`);
  }
  process.exit(0);
}

// Final: la semilla elegida → crudo → SeedVR2. Primero todas las t2i, después
// todos los escalados (así ComfyUI carga cada modelo una sola vez).
const tmp = path.join(RAIZ, "cache/libro-arte");
fs.mkdirSync(tmp, { recursive: true });
fs.mkdirSync(CRUDO, { recursive: true });
const pendientes = [];
let nuevos = 0;
for (const a of assets) {
  const destino = path.join(CRUDO, `${a.id}.webp`);
  if (fs.existsSync(destino) && !forzar) { console.log(`· ${path.relative(RAIZ, destino)} (ya está; --forzar para rehacer)`); continue; }
  const { png, segundos } = await t2i(a, a.semilla);
  if (!tam(a).escalar) {
    // Sin escalado (los poderes): la t2i ya tiene el tamaño final. Si Z-Image
    // pintó un lienzo sobre fondo blanco (esquina clara), se recorta el margen
    // y se vuelve al tamaño pedido.
    const { ancho, alto } = tam(a);
    const crudo = path.join(tmp, `${a.id}-s${a.semilla}.png`);
    fs.writeFileSync(crudo, png);
    const esquina = Number(execFileSync("magick", [crudo, "-format", "%[fx:p{2,2}.intensity]", "info:"]).toString());
    execFileSync("magick", [crudo, ...(esquina > 0.75 ? ["-fuzz", "12%", "-trim", "+repage", "-shave", "6x6"] : []),
      "-resize", `${ancho}x${alto}^`, "-gravity", "center", "-extent", `${ancho}x${alto}`, "-quality", "90", destino]);
    if (esquina > 0.75) console.log(`  ${a.id}: margen blanco recortado`);
    registrarProcedencia(destino, { id: a.id, modelos: MODELOS.t2i, licencia: "Apache 2.0", workflow: "tools/workflows/t2i-zimage.json",
      semilla: a.semilla, parametros: { ancho: tam(a).ancho, alto: tam(a).alto }, segundos: Math.round(segundos * 10) / 10, prompt: prompt(a) });
    nuevos++;
    console.log(`✓ ${path.relative(RAIZ, destino)} · ${segundos.toFixed(1)} s`);
    continue;
  }
  const crudo = path.join(tmp, `${a.id}-s${a.semilla}.png`);
  fs.writeFileSync(crudo, png);
  pendientes.push({ a, crudo, destino, segundos });
  console.log(`✓ t2i ${a.id} s${a.semilla} · ${segundos.toFixed(1)} s`);
}
if (pendientes.length) await liberar(true);
for (const p of pendientes) {
  const { ancho: ANCHO, alto: ALTO, escalar: [ANCHO_F, ALTO_F] } = tam(p.a);
  const r = await ejecutar(cargarWorkflow("escalar-seedvr2"), { IMAGEN: p.crudo, ANCHO: ANCHO_F, ALTO: ALTO_F, SEMILLA: p.a.semilla, PREFIJO: `dvv/libro/escalado-${p.a.id}` });
  guardar(r.salidas[0].buffer, p.destino, 90);
  registrarProcedencia(p.destino, {
    id: p.a.id, modelos: [...MODELOS.t2i, ...MODELOS.escalar], licencia: "Apache 2.0",
    workflow: "tools/workflows/t2i-zimage.json + tools/workflows/escalar-seedvr2.json",
    semilla: p.a.semilla, parametros: { ancho: ANCHO, alto: ALTO, escalado: [ANCHO_F, ALTO_F] },
    segundos: Math.round((p.segundos + r.segundos) * 10) / 10, prompt: prompt(p.a)
  });
  console.log(`✓ ${path.relative(RAIZ, p.destino)} · escalado en ${r.segundos.toFixed(1)} s`);
}
if (pendientes.length || nuevos) {
  await liberar(true);
  execFileSync(process.execPath, [path.join(RAIZ, "tools/duotono.mjs")], { stdio: "inherit" });
}
