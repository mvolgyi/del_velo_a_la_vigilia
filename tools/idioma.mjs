/**
 * Idioma del build: content/ (castellano, la fuente) o content/en/ fundido
 * encima (inglés). Ver TRADUCCION.md.
 *
 * El build corre una vez por idioma: tools/construir-contenido.mjs relanza el
 * inglés como un proceso aparte con DVV_IDIOMA=en. Así los constructores leen
 * content/ como siempre y no hay que reescribirlos para dos pasadas. En
 * castellano todo lo de acá es la identidad: mismos archivos, mismos objetos,
 * mismas cadenas, y packs-src/<pack> queda igual que antes.
 *
 * En inglés:
 *   - los packs van a packs-src/<pack>-en (lo resuelve util.mjs con SUFIJO);
 *   - un .md toma nombre/nota del frontmatter y el cuerpo de content/en/<ruta>;
 *     el resto del frontmatter (id, carpeta, orden, jugadores…) sale del castellano;
 *   - un .json se funde con su overlay (fundir de tools/traduccion/campos.mjs):
 *     sólo cambian cadenas, nunca números, ids ni rutas;
 *   - lo que falta cae al castellano y se cuenta (aviso, no error).
 *
 * Los _id NUNCA salen de un texto traducido: salen de ids del contenido o de
 * claves castellanas (carpetas: ver nombreCarpeta), así cambiar de idioma con
 * la partida empezada es reimportar la crónica, sin duplicados.
 */
import fs from "node:fs";
import path from "node:path";
import { RAIZ, separarFrontmatter } from "./util.mjs";

export const IDIOMA = process.env.DVV_IDIOMA === "en" ? "en" : "es";
export const EN = IDIOMA === "en";

/** Texto fijo del build en el idioma de la pasada: T("Sistema", "System"). */
export const T = (es, en) => (EN ? en : es);

/** content/en/ (con DVV_CONTENT_EN se prueba con otra carpeta sin tocar la del repo). */
export const DIR_EN = process.env.DVV_CONTENT_EN ? path.resolve(process.env.DVV_CONTENT_EN) : path.join(RAIZ, "content/en");

/** «content/pnjs.json» → ruta absoluta del overlay en content/en/. */
export const rutaEn = rel => path.join(DIR_EN, rel.replace(/^content\//, ""));

/* -------------------------------------------- */
/*  Faltantes                                   */
/* -------------------------------------------- */

const faltan = { md: new Set(), json: new Set(), entidades: new Set(), estructura: new Set() };
const vistos = { md: new Set(), json: new Set() };

/** Resumen para el aviso del build (null en castellano). */
export function resumenFaltantes() {
  if (!EN) return null;
  return {
    md: [...faltan.md], json: [...faltan.json], entidades: [...faltan.entidades], estructura: [...faltan.estructura],
    totales: { md: vistos.md.size, json: vistos.json.size }
  };
}

export const anotarEstructura = msg => faltan.estructura.add(msg);

/* -------------------------------------------- */
/*  JSON                                        */
/* -------------------------------------------- */

const ruta = path.join(RAIZ, "tools/traduccion/campos.mjs");
// Top-level await: los constructores leen content/ al importarse.
const C = EN && fs.existsSync(ruta) ? await import(ruta) : null;
if (EN && !C) console.warn("aviso: falta tools/traduccion/campos.mjs; el inglés sale sin los JSON traducidos");

const cacheJson = new Map();

/**
 * content/<rel>.json, fundido con content/en/<rel>.json en inglés. Mismo
 * objeto en cada llamada (lo usan varios constructores).
 */
export function leerContenido(rel) {
  if (cacheJson.has(rel)) return cacheJson.get(rel);
  const original = JSON.parse(fs.readFileSync(path.join(RAIZ, rel), "utf8"));
  let out = original;
  if (EN && C?.reglaDe(rel)) {
    vistos.json.add(rel);
    const over = rutaEn(rel);
    if (!fs.existsSync(over)) faltan.json.add(rel);
    else {
      const overlay = JSON.parse(fs.readFileSync(over, "utf8"));
      out = C.fundir(original, overlay);
      const conHuella = overlay._fuente ?? {};
      for (const clave of Object.keys(C.extraer(rel, original))) if (!(clave in conHuella)) faltan.entidades.add(`${rel}#${clave}`);
    }
  }
  cacheJson.set(rel, out);
  return out;
}

/* -------------------------------------------- */
/*  Markdown                                    */
/* -------------------------------------------- */

/** Campos del frontmatter que se traducen; el resto se hereda del castellano. */
export const META_TRADUCIBLE = ["nombre", "nota", "intro"];

/**
 * Un .md de content/ → { meta, cuerpo, es }. En inglés, `meta` es el del
 * castellano con los campos traducibles del inglés, y `cuerpo` el del inglés.
 * `es` trae siempre el castellano entero (para emparejar estructura).
 */
export function leerMd(abs) {
  const original = separarFrontmatter(fs.readFileSync(abs, "utf8"));
  if (!EN) return { ...original, es: original };
  const rel = path.relative(RAIZ, abs);
  vistos.md.add(rel);
  const over = rutaEn(rel);
  if (!fs.existsSync(over)) { faltan.md.add(rel); return { ...original, es: original }; }
  const t = separarFrontmatter(fs.readFileSync(over, "utf8"));
  const meta = { ...original.meta };
  for (const k of META_TRADUCIBLE) if (t.meta[k]) meta[k] = t.meta[k];
  return { meta, cuerpo: t.cuerpo, es: original, traducido: true };
}

/** Lo mismo que leerMd pero cayendo al castellano entero si `valido(en, es)` es falso. */
export function leerMdValidado(abs, valido) {
  const d = leerMd(abs);
  if (!d.traducido || valido(d.cuerpo, d.es.cuerpo)) return d;
  faltan.estructura.add(`${path.relative(RAIZ, abs)}: la estructura del inglés no coincide con el castellano (va en castellano)`);
  faltan.md.add(path.relative(RAIZ, abs));
  return { ...d.es, es: d.es };
}

/* -------------------------------------------- */
/*  Carpetas                                    */
/* -------------------------------------------- */

let CARPETAS = null;
/**
 * Nombre visible de una carpeta. El build nombra las carpetas en castellano
 * (de ese nombre sale su _id); en inglés el nombre visible sale de
 * content/en/carpetas.json, { carpetas: { "<castellano>": "<inglés>" } }.
 */
export function nombreCarpeta(nombre) {
  if (!EN) return nombre;
  CARPETAS ??= fs.existsSync(path.join(DIR_EN, "carpetas.json"))
    ? JSON.parse(fs.readFileSync(path.join(DIR_EN, "carpetas.json"), "utf8")).carpetas ?? {} : {};
  if (!(nombre in CARPETAS)) faltan.entidades.add(`carpetas.json#${nombre}`);
  return CARPETAS[nombre] ?? nombre;
}
