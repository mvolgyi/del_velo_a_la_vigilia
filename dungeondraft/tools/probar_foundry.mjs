#!/usr/bin/env node
/**
 * Prepara un mundo de prueba (dvv-mapas-dd o dvv-test) para mirar los mapas de Dungeondraft: activa el módulo principal y dvv-mapas-dd,
 * importa la crónica del módulo principal (journals, actores) y las escenas «[DD] …» del compendio de prueba
 * conservando sus _id (así las regiones de teletransporte siguen enlazadas). Después:
 *   node tools/e2e/capturas-escenas.mjs --solo "[DD]" --sin-importar
 *
 *   node dungeondraft/tools/probar_foundry.mjs     (Foundry en http://localhost:30099 con --world=dvv-mapas-dd)
 */
import { chromium } from "playwright-core";
import os from "node:os";
import path from "node:path";
import fs from "node:fs";

const URL = process.env.DVV_FOUNDRY_URL ?? "http://localhost:30099";
const ID = "dvv-mapas-dd";

function buscarChrome() {
  const base = path.join(os.homedir(), ".cache/ms-playwright");
  const dirs = fs.existsSync(base) ? fs.readdirSync(base).filter(d => /^chromium-\d+$/.test(d)).sort() : [];
  for (const d of dirs.reverse()) for (const rel of ["chrome-linux64/chrome", "chrome-linux/chrome"]) {
    const p = path.join(base, d, rel);
    if (fs.existsSync(p)) return p;
  }
  throw new Error("No encontré Chromium de Playwright");
}

const browser = await chromium.launch({ executablePath: process.env.DVV_CHROME ?? buscarChrome(), headless: true,
  args: ["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"] });
const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
const entrar = async () => {
  await page.goto(`${URL}/join`, { waitUntil: "networkidle" });
  await page.waitForSelector("select[name=userid]", { timeout: 60000 });
  const id = await page.$eval("select[name=userid] option:not([value=''])", o => o.value);
  await page.selectOption("select[name=userid]", id);
  await page.click("button[name=join]");
  await page.waitForFunction(() => globalThis.game?.ready === true, null, { timeout: 120000 });
};
await entrar();
const MODULOS = ["del-velo-a-la-vigilia", ID];
const activo = await page.evaluate(ms => ms.every(m => game.modules.get(m)?.active), MODULOS);
if (!activo) {
  await page.evaluate(async ms => {
    const conf = foundry.utils.deepClone(game.settings.get("core", "moduleConfiguration"));
    for (const m of ms) conf[m] = true;
    await game.settings.set("core", "moduleConfiguration", conf);
  }, MODULOS);
  console.log("· módulo activado; recargo");
  await page.waitForTimeout(1500);
  await entrar();
}
const r = await page.evaluate(async ID => {
  await game.modules.get("del-velo-a-la-vigilia").api.importarCronica({ silencioso: true });
  const pack = game.packs.get(`${ID}.escenas-dd`);
  const docs = await pack.getDocuments();
  const nombre = "Mapas Dungeondraft (prueba)";
  const carpeta = game.folders.find(f => f.type === "Scene" && f.name === nombre) ?? await Folder.create({ name: nombre, type: "Scene" });
  let n = 0;
  for (const d of docs) {
    const datos = game.scenes.fromCompendium(d, { keepId: true });
    datos.folder = carpeta.id;
    const prev = game.scenes.get(d.id);
    if (prev) await prev.delete();
    await Scene.create(datos, { keepId: true });
    n++;
  }
  return { n, version: game.modules.get(ID).version };
}, ID);
console.log(`· ${r.n} escenas [DD] importadas (módulo ${r.version})`);
await browser.close();
