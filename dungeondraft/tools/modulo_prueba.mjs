#!/usr/bin/env node
/**
 * Arma el módulo de PRUEBA `dvv-mapas-dd`: las escenas de la crónica con los mapas de Dungeondraft, sin tocar el
 * módulo principal ni content/.
 *
 * 1. Copia aislada del repo (en /tmp o $DVV_TMP) donde assets/mapas apunta a los mapas de dungeondraft/mapas y los
 *    planos/sectores mejorados (dungeondraft/planos, dungeondraft/sectores) reemplazan a los de content/.
 * 2. Corre ahí el tools/construir-contenido.mjs de siempre: muros, puertas, vidrios, luces, regiones, pines, tokens y
 *    tiles salen igual que en el módulo principal.
 * 3. Toma las escenas de los 18 mapas (y la de Málaga, para probar la navegación), les da _id nuevos (las regiones
 *    de teletransporte se reenlazan entre ellas), el prefijo «[DD]», el fondo del módulo de prueba y una carpeta.
 * 4. Escribe dungeondraft/modulo-prueba/ (module.json, assets/mapas, packs-src/escenas-dd) y compila el compendio.
 *
 *   node dungeondraft/tools/modulo_prueba.mjs [--instalar]   (--instalar: enlace en Data/modules de Foundry)
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const DD = path.resolve(AQUI, "..");
const RAIZ = path.resolve(DD, "..");
const ID = "dvv-mapas-dd";
const PRINCIPAL = "del-velo-a-la-vigilia";
const SALIDA = path.join(DD, "modulo-prueba");
const TMP = fs.mkdtempSync(path.join(process.env.DVV_TMP ?? os.tmpdir(), "dvv-dd-"));
const leer = f => JSON.parse(fs.readFileSync(f, "utf8"));
const escribir = (f, d) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, JSON.stringify(d, null, 2) + "\n"); };

// ---------- 1. copia aislada ----------
for (const d of ["tools", "content", "lang", "data", "packs-src"]) fs.cpSync(path.join(RAIZ, d), path.join(TMP, d), { recursive: true });
for (const f of ["module.json", "package.json"]) fs.copyFileSync(path.join(RAIZ, f), path.join(TMP, f));
fs.symlinkSync(path.join(RAIZ, "node_modules"), path.join(TMP, "node_modules"));
fs.mkdirSync(path.join(TMP, "assets"));
for (const d of fs.readdirSync(path.join(RAIZ, "assets"))) {
  if (d !== "mapas") fs.symlinkSync(path.join(RAIZ, "assets", d), path.join(TMP, "assets", d));
}
fs.mkdirSync(path.join(TMP, "assets/mapas/sectores"), { recursive: true });
for (const f of ["malaga.webp", "landing.webp"]) fs.symlinkSync(path.join(RAIZ, "assets/mapas", f), path.join(TMP, "assets/mapas", f));
const interiores = fs.readdirSync(path.join(DD, "mapas")).filter(f => f.endsWith(".webp")).map(f => f.slice(0, -5));
const sectores = fs.readdirSync(path.join(DD, "mapas/sectores")).filter(f => f.endsWith(".webp")).map(f => f.slice(0, -5));
for (const id of interiores) fs.symlinkSync(path.join(DD, "mapas", id + ".webp"), path.join(TMP, "assets/mapas", id + ".webp"));
// Sectores v2 (dungeondraft/sectores-v2): mapa compuesto con su propia geometría; reemplazan a los de la v1.
const v2Sec = id => {
  const img = path.join(DD, "mapas-v2/sectores", id + "-post.webp"), geo = path.join(DD, "sectores-v2/geo", id + ".json");
  return fs.existsSync(img) && fs.existsSync(geo) ? { img, geo } : null;
};
const fuenteSector = id => v2Sec(id)?.img ?? path.join(DD, "mapas/sectores", id + ".webp");
for (const id of sectores) fs.symlinkSync(fuenteSector(id), path.join(TMP, "assets/mapas/sectores", id + ".webp"));

// planos mejorados
const mejorasPlanos = {};
for (const f of fs.existsSync(path.join(DD, "planos")) ? fs.readdirSync(path.join(DD, "planos")) : []) {
  const p = leer(path.join(DD, "planos", f));
  mejorasPlanos[p.id] = p;
}
for (const f of fs.readdirSync(path.join(TMP, "content/planos"))) {
  const ruta = path.join(TMP, "content/planos", f);
  const d = leer(ruta);
  let cambio = false;
  d.planos = d.planos.map(p => { if (mejorasPlanos[p.id]) { cambio = true; return mejorasPlanos[p.id]; } return p; });
  if (cambio) escribir(ruta, d);
}
// sectores mejorados (centro, ubicaciones) y su geometría regenerada
const fMej = path.join(DD, "sectores/mejoras.json");
const mejorasSec = fs.existsSync(fMej) ? leer(fMej) : {};
const cfg = leer(path.join(TMP, "content/sectores.json"));
for (const s of cfg.sectores) {
  for (const [k, v] of Object.entries(mejorasSec[s.id] ?? {})) if (!["dd", "_mejoras"].includes(k)) s[k] = v;
  const g = path.join(DD, "sectores/geo", s.id + ".json");
  if (fs.existsSync(g)) fs.copyFileSync(g, path.join(TMP, "content/sectores/geo", s.id + ".json"));
}
escribir(path.join(TMP, "content/sectores.json"), cfg);
// geometría de los sectores v2; se descartan las entradas que apuntan a una región que los interiores de este build no
// tienen (p. ej. la puerta de visitas del convento, que solo existe en los planos v2)
const regionesInterior = {};
for (const f of fs.readdirSync(path.join(TMP, "content/planos"))) {
  let d; try { d = leer(path.join(TMP, "content/planos", f)); } catch { continue; }
  for (const p of d.planos ?? []) regionesInterior[p.id] = new Set((p.regiones ?? []).map(r => r.id));
}
const sectoresV2 = [];
for (const s of cfg.sectores) {
  const v2 = v2Sec(s.id);
  if (!v2) continue;
  const g = leer(v2.geo);
  const fuera = new Set(g.regiones.filter(r => r.destino?.region && regionesInterior[r.destino.escena] && !regionesInterior[r.destino.escena].has(r.destino.region)).map(r => r.id));
  g.regiones = g.regiones.filter(r => !fuera.has(r.id));
  g.puertas = g.puertas.filter(p => !fuera.has(`entrada-${p.entrada}`));
  if (fuera.size) console.log(`· ${s.id}: sin ${[...fuera].join(", ")} (los interiores de este build no tienen esa región)`);
  escribir(path.join(TMP, "content/sectores/geo", s.id + ".json"), g);
  sectoresV2.push(s.id);
}

// ---------- 2. build de siempre ----------
console.log(`build aislado en ${TMP}`);
const log = execFileSync(process.execPath, ["tools/construir-contenido.mjs"], { cwd: TMP, encoding: "utf8" });
const avisos = log.split("\n").filter(l => /avis|!|ESQUEMA|provisional/i.test(l));
if (avisos.length) console.log(avisos.slice(0, 30).join("\n"));

// ---------- 3. escenas ----------
const dirEsc = path.join(TMP, "packs-src/escenas");
const elegidas = [];
for (const f of fs.readdirSync(dirEsc)) {
  if (!f.endsWith(".json")) continue;
  let d;
  try { d = leer(path.join(dirEsc, f)); } catch { console.log("no se pudo leer", f); continue; }
  if (!d._key?.startsWith("!scenes!")) continue;
  const esc = d.flags?.[PRINCIPAL]?.escena;
  const plano = d.flags?.[PRINCIPAL]?.plano;
  const sector = d.flags?.[PRINCIPAL]?.sector;
  if ((plano && interiores.includes(plano)) || (sector && sectores.includes(sector)) || esc === "malaga") elegidas.push(d);
}
const nuevoId = viejo => crypto.createHash("sha1").update(`dd:${viejo}`).digest("base64").replace(/[^A-Za-z0-9]/g, "").slice(0, 16);
const mapa = Object.fromEntries(elegidas.map(d => [d._id, nuevoId(d._id)]));
const carpeta = { _id: nuevoId("carpeta"), name: "Mapas Dungeondraft (prueba)", type: "Scene", folder: null, sorting: "m", sort: 0,
  color: "#2f5f6c", flags: {}, _key: `!folders!${nuevoId("carpeta")}` };
const out = path.join(SALIDA, "packs-src/escenas-dd");
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
escribir(path.join(out, "_carpeta.json"), carpeta);
const usados = new Set();
for (const d of elegidas) {
  let txt = JSON.stringify(d);
  for (const [a, b] of Object.entries(mapa)) txt = txt.split(a).join(b);   // _id, _key, Scene.<id>.Region.<id>
  const n = JSON.parse(txt);
  const plano = n.flags?.[PRINCIPAL]?.plano, sector = n.flags?.[PRINCIPAL]?.sector;
  const rel = plano ? `assets/mapas/${plano}.webp` : sector ? `assets/mapas/sectores/${sector}.webp` : null;
  for (const lv of n.levels ?? []) {
    if (rel) lv.background.src = `modules/${ID}/${rel}`;
    if (rel) usados.add(rel);
  }
  if (n.background && rel) n.background.src = `modules/${ID}/${rel}`;
  n.name = `[DD] ${n.name}`;
  if (n.navName) n.navName = `[DD] ${n.navName}`;
  n.folder = carpeta._id;
  n.navigation = false;
  n.thumb = null;
  n.flags[ID] = { origen: rel ? "dungeondraft" : "original", mejoras: (plano && mejorasPlanos[plano]?._mejoras) || (sector && mejorasSec[sector]?._mejoras) || null,
    version: sector && sectoresV2.includes(sector) ? "sectores-v2" : "v1" };
  escribir(path.join(out, `${n.name.replace(/[^\p{L}\p{N}]+/gu, "_")}_${n._id}.json`), n);
}
// ---------- 4. módulo ----------
fs.rmSync(path.join(SALIDA, "assets"), { recursive: true, force: true });
for (const rel of usados) {
  const src = rel.startsWith("assets/mapas/sectores/") ? fuenteSector(path.basename(rel, ".webp")) : path.join(DD, "mapas", path.basename(rel));
  fs.mkdirSync(path.dirname(path.join(SALIDA, rel)), { recursive: true });
  fs.copyFileSync(src, path.join(SALIDA, rel));
}
const principal = leer(path.join(RAIZ, "module.json"));
escribir(path.join(SALIDA, "module.json"), {
  id: ID,
  title: "Del Velo a la Vigilia — mapas Dungeondraft (prueba)",
  description: "Módulo de prueba: las escenas de la crónica Somnia Biotech con los mapas rehechos en Dungeondraft (interiores y sectores de Málaga). Requiere el módulo principal y la crónica importada en el mundo (journals, actores y tiles). No reemplaza nada: agrega un compendio de escenas «[DD] …».",
  version: "0.1.0",
  authors: principal.authors,
  compatibility: principal.compatibility,
  relationships: { requires: [{ id: PRINCIPAL, type: "module", compatibility: { minimum: principal.version } }], systems: principal.relationships?.systems ?? [] },
  packs: [{ name: "escenas-dd", label: "Escenas — mapas Dungeondraft (prueba)", path: "packs/escenas-dd", type: "Scene", ownership: { PLAYER: "OBSERVER", ASSISTANT: "OWNER" } }],
  packFolders: [{ name: "Del Velo a la Vigilia — prueba DD", sorting: "a", color: "#2f5f6c", packs: ["escenas-dd"] }],
});
fs.rmSync(path.join(SALIDA, "packs"), { recursive: true, force: true });
execFileSync(path.join(RAIZ, "node_modules/.bin/fvtt"), ["package", "pack", "escenas-dd", "--id", ID, "--type", "Module",
  "--in", path.join(SALIDA, "packs-src/escenas-dd"), "--out", path.join(SALIDA, "packs")], { stdio: "inherit", cwd: RAIZ });
console.log(`✓ ${elegidas.length} escenas → ${path.relative(RAIZ, SALIDA)} (${usados.size} mapas)`);

if (process.argv.includes("--instalar")) {
  const destino = path.join(os.homedir(), ".local/share/FoundryVTT/Data/modules", ID);
  if (fs.existsSync(destino) && !fs.lstatSync(destino).isSymbolicLink()) throw new Error(`${destino} existe y no es un enlace`);
  fs.rmSync(destino, { force: true });
  fs.symlinkSync(SALIDA, destino);
  console.log(`enlazado en ${destino}`);
}
fs.rmSync(TMP, { recursive: true, force: true });
