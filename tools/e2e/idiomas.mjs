/**
 * Prueba end-to-end de los dos idiomas de la crónica (TRADUCCION.md).
 *
 * Requisitos: los de prueba.mjs (Foundry con el mundo dvv-test en el puerto 30099).
 *
 *   node tools/e2e/idiomas.mjs
 *
 * Qué prueba: que existan los 24 compendios; importar la crónica en inglés
 * (compendios -en, datos de data/en/, nombres en inglés); volver al castellano
 * reimportando, sin duplicar ningún documento; y que no haya errores de consola.
 */
import { chromium } from "playwright-core";
import os from "node:os";
import path from "node:path";
import fs from "node:fs";

const URL = process.env.DVV_FOUNDRY_URL ?? "http://localhost:30099";
const MOD = "del-velo-a-la-vigilia";

function buscarChrome() {
  const base = path.join(os.homedir(), ".cache/ms-playwright");
  const dirs = fs.existsSync(base) ? fs.readdirSync(base).filter(d => /^chromium-\d+$/.test(d)).sort() : [];
  for (const d of dirs.reverse()) {
    for (const rel of ["chrome-linux64/chrome", "chrome-linux/chrome"]) {
      const p = path.join(base, d, rel);
      if (fs.existsSync(p)) return p;
    }
  }
  throw new Error("No encontré Chromium de Playwright; definí DVV_CHROME.");
}

const browser = await chromium.launch({
  executablePath: process.env.DVV_CHROME ?? buscarChrome(),
  headless: true,
  args: ["--no-sandbox", "--use-gl=swiftshader", "--enable-unsafe-swiftshader"]
});
const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
const errores = [];
// El navegador headless no desbloquea el audio: ese error es de Foundry, no del módulo.
page.on("console", msg => { if (msg.type() === "error" && !/game audio is unlocked/.test(msg.text())) errores.push(msg.text().slice(0, 300)); });
page.on("pageerror", err => { if (!/game audio is unlocked/.test(err.message)) errores.push(err.message); });

await page.goto(`${URL}/join`, { waitUntil: "networkidle" });
await page.waitForSelector("select[name=userid]", { timeout: 60000 });
await page.selectOption("select[name=userid]", await page.$eval("select[name=userid] option:not([value=''])", o => o.value));
await page.click("button[name=join]");
await page.waitForFunction(() => globalThis.game?.ready === true, null, { timeout: 120000 });

/** Cuenta los documentos del módulo en el mundo y toma algunos nombres de muestra. */
const estado = () => page.evaluate(id => {
  const del = c => c.filter(d => d.flags?.[id]);
  const j = del(game.journal);
  return {
    idioma: game.settings.get(id, "idioma-cronica"),
    importado: game.settings.get(id, "idioma-importado"),
    journals: j.length, actores: del(game.actors).length, escenas: del(game.scenes).length,
    macros: del(game.macros).length, playlists: del(game.playlists).length,
    carpetas: game.folders.filter(f => f.flags?.[id]).length,
    nombresJournal: j.map(x => x.name).sort().slice(0, 6),
    reglas: j.find(x => x.flags[id].archivo === "content/reglas/01-la-marca-de-los-heraldos.md")?.name,
    pj: game.actors.find(a => a.flags?.[id]?.pj)?.name,
    carpetasMuestra: game.folders.filter(f => f.flags?.[id]).map(f => f.name).sort().slice(0, 8)
  };
}, MOD);

const r = {};
r.packs = await page.evaluate(id => game.packs.filter(p => p.metadata.packageName === id).map(p => p.metadata.name).sort(), MOD);
r.packEn = await page.evaluate(id => game.modules.get(id).api.DVV.pack("cronica", "en")?.collection, MOD);
r.packEs = await page.evaluate(id => game.modules.get(id).api.DVV.pack("cronica", "es")?.collection, MOD);

// Inglés.
await page.evaluate(id => game.modules.get(id).api.importarCronica({ idioma: "en", silencioso: true }), MOD);
await page.waitForTimeout(1500);
r.en = await estado();
r.en.caminos = await page.evaluate(async id => {
  const api = game.modules.get(id).api;
  await api.Caminos.cargar(); await api.Arsenal.cargar();
  return { camino: api.Caminos.lista.map(c => c.nombre), set: api.Arsenal.sets[0]?.nombre };
}, MOD);

// De vuelta al castellano: mismos conteos (sin duplicados).
await page.evaluate(id => game.modules.get(id).api.importarCronica({ idioma: "es", silencioso: true }), MOD);
await page.waitForTimeout(1500);
r.es = await estado();
r.es.caminos = await page.evaluate(async id => {
  const api = game.modules.get(id).api;
  await api.Caminos.cargar(); await api.Arsenal.cargar();
  return { camino: api.Caminos.lista.map(c => c.nombre), set: api.Arsenal.sets[0]?.nombre };
}, MOD);

const conteos = o => [o.journals, o.actores, o.escenas, o.macros, o.playlists, o.carpetas].join("/");
const fallos = [];
if (r.packs.length !== 24) fallos.push(`hay ${r.packs.length} compendios y no 24`);
if (!r.packEn?.endsWith("cronica-en") || !r.packEs?.endsWith(".cronica")) fallos.push("DVV.pack no elige el compendio del idioma");
if (conteos(r.en) !== conteos(r.es)) fallos.push(`los conteos cambian al cambiar de idioma: en ${conteos(r.en)} · es ${conteos(r.es)}`);
if (r.en.importado !== "en" || r.es.importado !== "es") fallos.push("idioma-importado no se actualiza");
if (JSON.stringify(r.en.caminos) === JSON.stringify(r.es.caminos)) fallos.push("los datos en vivo (caminos/arsenal) son iguales en los dos idiomas");

console.log(JSON.stringify(r, null, 2));
console.log(`\n${errores.length} error(es) de consola${errores.length ? `:\n  ${errores.join("\n  ")}` : ""}`);
console.log(fallos.length ? `✗ ${fallos.join("\n✗ ")}` : "✓ los dos idiomas funcionan");
await browser.close();
process.exit(fallos.length || errores.length ? 1 : 0);
