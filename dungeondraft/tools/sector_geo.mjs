#!/usr/bin/env node
/**
 * Saca la geometría de cada sector tal como la arma tools/sectores.mjs (OpenStreetMap proyectado a 50 px/m:
 * edificios, calles con su ancho, verde, playa, mar, puerto, vías, árboles) a dungeondraft/sectores/<id>.geo.json,
 * para que sectores_a_dd.py la dibuje en Dungeondraft. No modifica tools/sectores.mjs: carga una copia con las
 * funciones internas exportadas.
 *
 *   node dungeondraft/tools/sector_geo.mjs [id ...]
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const RAIZ = path.resolve(AQUI, "../..");
let src = fs.readFileSync(path.join(RAIZ, "tools/sectores.mjs"), "utf8");
src = src.replace(`from "./util.mjs"`, `from ${JSON.stringify(pathToFileURL(path.join(RAIZ, "tools/util.mjs")).href)}`);
src = src.replace("return { sombras, copas };", "return { sombras, copas, puntos: out };");
// Las mejoras (dungeondraft/sectores/mejoras.json) regeneran la geometría con construirSector, escribiendo en
// dungeondraft/sectores/geo/ y sin tocar los planos de content/.
src = src.replace(/const SALIDA_GEO = [^;]+;/, `const SALIDA_GEO = ${JSON.stringify(path.join(RAIZ, "dungeondraft/sectores/geo"))};`);
src = src.replace("function actualizarPlanos(sector, entradas, avisos) {", "function actualizarPlanos(sector, entradas, avisos) { return;");
src += `\nexport { cargarSector, mascaraMar, arboles, PXM };\n`;
const copia = path.join(AQUI, ".sectores-copia.mjs");
fs.writeFileSync(copia, src);
const S_ = await import(pathToFileURL(copia).href);
fs.unlinkSync(copia);

const config = JSON.parse(fs.readFileSync(path.join(RAIZ, "content/sectores.json"), "utf8"));
const fMejoras = path.join(RAIZ, "dungeondraft/sectores/mejoras.json");
const mejoras = fs.existsSync(fMejoras) ? JSON.parse(fs.readFileSync(fMejoras, "utf8")) : {};
fs.mkdirSync(path.join(RAIZ, "dungeondraft/sectores/geo"), { recursive: true });
const pedidos = process.argv.slice(2);
const salida = path.join(RAIZ, "dungeondraft/sectores");
fs.mkdirSync(salida, { recursive: true });
const tagsUtiles = t => Object.fromEntries(Object.entries(t ?? {}).filter(([k]) =>
  ["leisure", "landuse", "natural", "amenity", "building", "highway", "man_made", "barrier", "surface", "name"].includes(k)));
const pol = p => ({ id: p.id, tags: tagsUtiles(p.tags), ext: p.ext, inn: p.inn });

for (const sec0 of config.sectores) {
  if (pedidos.length && !pedidos.includes(sec0.id)) continue;
  const mej0 = mejoras[sec0.id] ?? {};
  const mej = Object.keys(mej0).some(k => !["dd", "_mejoras"].includes(k)) ? Object.fromEntries(Object.entries(mej0).filter(([k]) => !["dd", "_mejoras"].includes(k))) : null;
  const sec = mej ? { ...sec0, ...mej } : sec0;
  if (mej) S_.construirSector(sec, { imagen: false });
  const S = S_.cargarSector(sec);
  S.mar = S_.mascaraMar(S, 0.25 * S_.PXM);
  const arb = S_.arboles(S, () => 0.5);
  const geo = JSON.parse(fs.readFileSync(path.join(RAIZ, mej ? `dungeondraft/sectores/geo/${sec.id}.json` : `content/sectores/geo/${sec.id}.json`), "utf8"));
  const out = {
    id: sec.id, nombre: sec.nombre, W: S.W, H: S.H, pxPorMetro: S_.PXM, nota: sec.nota, exterior: sec.exterior,
    edificios: S.edificios.map(pol),
    calles: S.calles.map(c => ({ id: c.id, tipo: c.tipo, ancho: c.ancho, prio: c.prio, sup: c.sup, l: c.l,
      acera: ["motorway", "trunk", "primary", "secondary", "tertiary", "primary_link", "secondary_link", "tertiary_link",
        "residential", "unclassified", "road"].includes(c.tipo), puente: c.tags?.bridge === "yes" })),
    plazas: S.plazas.map(pol), verde: S.verde.map(pol), playa: S.playa.map(pol), puertoSuelo: S.puertoSuelo.map(pol),
    muelles: S.muelles.map(pol), espigones: S.espigones, aguas: S.aguas.map(pol), vias: S.vias, barreras: S.barreras,
    mar: S.mar ? { cols: S.mar.cols, filas: S.mar.filas, paso: S.mar.paso, m: Array.from(S.mar.m, v => v ? 1 : 0) } : null,
    arboles: arb.puntos.map(a => ({ x: a.p[0], y: a.p[1], radio: a.radio, cipres: a.cipres })),
    farolas: geo.luces, puntos: geo.puntos, muros: geo.muros, regiones: geo.regiones, aparcamientos: geo.aparcamientos,
  };
  fs.writeFileSync(path.join(salida, `${sec.id}.geo.json`), JSON.stringify(out));
  console.log(`${sec.id}: ${out.edificios.length} edificios, ${out.calles.length} calles, ${out.verde.length} verdes, mar ${!!out.mar}`);
}
