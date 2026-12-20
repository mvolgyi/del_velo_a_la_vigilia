#!/usr/bin/env node
/**
 * Verifica content/en/ contra content/ (TRADUCCION.md). Portado de Seattle by Night.
 *
 * Errores (salida 1): lo que rompe la mesa o los _id.
 *   - .md: marcadores (@tirada, ⚑, @npc, @vehiculo, @item), bloques `:::leer`, cantidad
 *     de páginas `## `, secciones `# ` de las salas con su código y su `{sala: …}`,
 *     líneas `tokens:` y `# La calle` (tools/traduccion/validar.mjs, el mismo control
 *     que tools/traducir.mjs); frontmatter sin `nombre`, o sin `nota`/`intro` si el
 *     castellano las tiene; archivo en content/en/ sin su castellano.
 *   - .json: overlay ilegible, entidad que no existe en el castellano, forma de los
 *     campos distinta (campos.mjs#compararForma), marcadores de cada texto y la forma
 *     «<Drive>: …» de pjs[].determinacion.
 *   - carpetas.json: ilegible o con nombres vacíos.
 *   - packs-src/<pack>-en (si existen) contra packs-src/<pack>: los mismos documentos con
 *     los mismos _id a cualquier profundidad, páginas en el mismo orden y visibilidad.
 * Avisos (salida 0, salvo --estricto):
 *   - faltantes (unidades sin traducir: van en castellano) y desactualizadas (la huella
 *     `fuente`/`_fuente` no es la del castellano actual);
 *   - castellano suelto (heurística: palabras frecuentes, ¿¡, tildes y eñes fuera de los
 *     nombres propios);
 *   - términos del glosario (tools/traduccion/glosario.json) que el castellano usa y el
 *     inglés no;
 *   - filas de tabla distintas.
 *
 * Uso: node tools/verificar-traduccion.mjs [--estricto] [--detalle] [--solo <prefijo de ruta>]
 *   --estricto  faltantes y desactualizadas también son error
 *   --detalle   lista cada aviso (si no, los primeros de cada tipo)
 */
import fs from "node:fs";
import path from "node:path";
import { RAIZ, archivosMd, separarFrontmatter } from "./util.mjs";
import * as C from "./traduccion/campos.mjs";
import * as V from "./traduccion/validar.mjs";

const args = process.argv.slice(2);
const ESTRICTO = args.includes("--estricto");
const DETALLE = args.includes("--detalle");
const iSolo = args.indexOf("--solo");
const SOLO = iSolo >= 0 ? args[iSolo + 1] : null;

const CONTENT = path.join(RAIZ, "content");
const EN = process.env.DVV_CONTENT_EN ? path.resolve(process.env.DVV_CONTENT_EN) : path.join(CONTENT, "en");
const rel = abs => path.relative(CONTENT, abs).split(path.sep).join("/");
const pasa = r => !SOLO || r.startsWith(SOLO.replace(/^content\//, ""));
const leerJson = abs => JSON.parse(fs.readFileSync(abs, "utf8"));

const GLOSARIO = leerJson(path.join(RAIZ, "tools/traduccion/glosario.json")).terminos ?? [];
/** Campos del frontmatter que se traducen (tools/idioma.mjs → META_TRADUCIBLE). */
const META = ["nombre", "nota", "intro"];

/* -------------------------------------------- */
/*  Registro de resultados                      */
/* -------------------------------------------- */

const errores = [];
/** tipo → [mensaje] */
const avisos = new Map();
const aviso = (tipo, msg) => { if (!avisos.has(tipo)) avisos.set(tipo, []); avisos.get(tipo).push(msg); };
const cuenta = { md: 0, mdTraducidos: 0, json: 0, entidades: 0, entidadesTraducidas: 0 };

/* -------------------------------------------- */
/*  Castellano suelto                           */
/* -------------------------------------------- */

/** Palabras muy frecuentes en castellano que en inglés casi no aparecen. */
const PALABRAS_ES = new Set(["el", "los", "las", "que", "para", "con", "una", "del", "por", "pero", "está", "están",
  "también", "porque", "cuando", "entre", "sobre", "muy", "sus", "como", "más", "este", "esta", "eso", "esto",
  "hasta", "desde", "donde", "dónde", "qué", "quién", "nada", "todo", "todos", "ya", "le", "les", "lo", "se", "su", "y", "o", "en", "de", "la", "un", "es"]);
/** Las cortas que también son inglés (o sílabas de nombres) sólo cuentan acompañadas. */
const CORTAS = new Set(["y", "o", "en", "de", "la", "un", "es", "le", "lo", "se", "su", "ya"]);

/** Palabras con tilde que valen en inglés o son nombres propios de la crónica. */
const EXCEPCIONES = new Set(["café", "cafés", "cliché", "déjà", "naïve", "résumé", "façade", "fiancé", "fiancée", "née", "protégé", "protégée",
  "señor", "señora", "Málaga", "malagueño", "malagueña", "Andalucía", "España", "Gálvez", "Elías", "Anunciación", "Velázquez", "Policía",
  "Comisaría", "Clínico", "Huelín"]);
const palabrasPropias = s => String(s ?? "").match(/\p{Lu}[\p{L}’'-]+/gu) ?? [];
// Los términos del glosario que quedan en inglés y los nombres propios que no se traducen.
for (const t of GLOSARIO) for (const w of String(t.en ?? "").match(/[\p{L}’'-]+/gu) ?? []) EXCEPCIONES.add(w);
const fuenteJson = r => (fs.existsSync(path.join(CONTENT, r)) ? leerJson(path.join(CONTENT, r)) : {});
for (const p of fuenteJson("pnjs.json").pnjs ?? []) for (const w of palabrasPropias(p.nombre)) EXCEPCIONES.add(w);
for (const p of fuenteJson("malaga/pois.json").pois ?? []) for (const w of [...palabrasPropias(p.nombre), ...palabrasPropias(p.direccion)]) EXCEPCIONES.add(w);
for (const s of fuenteJson("sectores.json").sectores ?? []) for (const w of palabrasPropias(s.nombre)) EXCEPCIONES.add(w);

/** Texto sin marcadores, enlaces ni código: lo que se lee. */
const legible = t => String(t ?? "")
  .replace(/@\w+\{[^}]*\}/g, " ")
  .replace(/⚑\{[^}]*\}/g, " ")
  .replace(/\{sala:[^}]*\}/g, " ")
  .replace(/^tokens:.*$/gm, " ")
  .replace(/^# La calle\s*$/gm, " ")
  .replace(/<[^>]+>/g, " ")
  .replace(/`[^`]*`/g, " ")
  .replace(/https?:\/\/\S+/g, " ")
  .replace(/^:::\S*.*$/gm, " ");

/**
 * ¿Suena a castellano? → motivo o null. `fuente`: el castellano de la misma
 * unidad; una palabra con tilde y mayúscula que está igual en la fuente es un
 * nombre propio que no se traduce (Gálvez, Elías).
 */
function castellano(texto, fuente = "") {
  const t = legible(texto);
  const frases = t.split(/(?<=[.!?:;])\s+|\n+/).map(s => s.trim()).filter(s => s.length > 12);
  const malas = [];
  for (const f of frases) {
    if (/[¿¡]/.test(f)) { malas.push(f); continue; }
    const palabras = f.toLowerCase().match(/[\p{L}]+/gu) ?? [];
    if (palabras.length < 4) continue;
    const hits = palabras.filter(w => PALABRAS_ES.has(w));
    const largas = hits.filter(w => !CORTAS.has(w));
    if (largas.length >= 2 && hits.length / palabras.length > 0.18) malas.push(f);
  }
  const propio = w => /^\p{Lu}/u.test(w) && new RegExp(`(?<!\\p{L})${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?!\\p{L})`, "u").test(fuente);
  const tildes = [...new Set((t.match(/[\p{L}’'-]*[áéíóúñÁÉÍÓÚÑ][\p{L}’'-]*/gu) ?? []).map(w => w.replace(/[’']s$/, "")).filter(w => !EXCEPCIONES.has(w) && !propio(w)))];
  if (!malas.length && !tildes.length) return null;
  return [
    malas.length ? `${malas.length} frase(s) como «${malas[0].slice(0, 70)}${malas[0].length > 70 ? "…" : ""}»` : "",
    tildes.length ? `tildes/eñes: ${tildes.slice(0, 6).join(", ")}${tildes.length > 6 ? "…" : ""}` : ""
  ].filter(Boolean).join("; ");
}

/* -------------------------------------------- */
/*  Glosario                                    */
/* -------------------------------------------- */

const limpiarTermino = s => s.replace(/\([^)]*\)/g, "").replace(/[«»“”"]/g, "").trim();
const escRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
/** Términos que se pueden controlar: nombres propios, caminos, poderes, personajes, lugares y objetos. */
const TERMINOS = GLOSARIO.flatMap(t => {
  const es = String(t.es ?? ""), en = String(t.en ?? "");
  if (t.dudoso || /sin cambios|Nombre oficial/i.test(en) || /[:…,]/.test(es)) return [];
  const propio = /^\p{Lu}/u.test(es) || ["caminos", "personajes", "lugares", "objetos"].includes(t.categoria);
  if (!propio) return [];
  // Con un calificador entre paréntesis («reserva (de dados)»), la palabra suelta es ambigua: no se controla.
  if (/\(/.test(es)) return [];
  const formasEs = es.split(" / ").map(limpiarTermino).filter(s => s.length >= 4);
  const formasEn = en.split(" / ").map(s => limpiarTermino(s).replace(/^the\s+/i, "")).filter(Boolean);
  if (!formasEs.length || !formasEn.length) return [];
  // Si el término no cambia, no hay nada que controlar.
  if (formasEs.every(f => formasEn.some(g => g.toLowerCase() === f.toLowerCase()))) return [];
  return [{
    es: formasEs[0], en: formasEn[0],
    re: new RegExp(`(?<!\\p{L})(?:${formasEs.map(escRe).join("|")})(?!\\p{L})`, /^\p{Lu}/u.test(es) ? "u" : "iu"),
    enRe: formasEn.map(f => new RegExp(`(?<!\\p{L})${escRe(f)}`, "iu"))
  }];
});

function glosario(donde, es, en) {
  for (const t of TERMINOS) {
    if (!t.re.test(es)) continue;
    if (t.enRe.some(re => re.test(en))) continue;
    aviso("glosario", `${donde}: «${t.es}» → «${t.en}» no aparece en el inglés`);
  }
}

/* -------------------------------------------- */
/*  1. Markdown                                 */
/* -------------------------------------------- */

const mdEs = archivosMd(CONTENT).filter(p => !p.startsWith(EN + path.sep));
const relsEs = new Set(mdEs.map(rel));
for (const abs of mdEs) {
  const r = rel(abs);
  if (!pasa(r)) continue;
  cuenta.md++;
  const enAbs = path.join(EN, r);
  if (!fs.existsSync(enAbs)) { aviso("faltante", r); continue; }
  cuenta.mdTraducidos++;
  const textoEs = fs.readFileSync(abs, "utf8");
  const es = separarFrontmatter(textoEs);
  const en = separarFrontmatter(fs.readFileSync(enAbs, "utf8"));
  if (!en.meta.nombre) errores.push(`${r}: el frontmatter en inglés no tiene «nombre»`);
  for (const k of ["nota", "intro"]) if (es.meta[k] && !en.meta[k]) errores.push(`${r}: el castellano tiene «${k}» y el inglés no`);
  const sobran = Object.keys(en.meta).filter(k => ![...META, "fuente"].includes(k));
  if (sobran.length) aviso("frontmatter", `${r}: el inglés repite ${sobran.join(", ")} (se hereda del castellano y se ignora)`);
  if (!en.meta.fuente) aviso("desactualizado", `${r}: sin «fuente» (huella)`);
  else if (en.meta.fuente !== C.huella(textoEs)) aviso("desactualizado", `${r}: el castellano cambió desde la traducción`);

  const v = V.validarMarkdown(es.cuerpo, en.cuerpo);
  for (const e of v.errores) errores.push(`${r}: ${e}`);
  for (const a of v.avisos) aviso("marcadores", `${r}: ${a}`);
  for (const campo of [...META, "cuerpo"]) {
    const t = campo === "cuerpo" ? en.cuerpo : en.meta[campo];
    const f = campo === "cuerpo" ? es.cuerpo : es.meta[campo];
    if (!t) continue;
    const m = castellano(t, f ?? "");
    if (m) aviso("castellano", `${r} (${campo}): ${m}`);
    if (campo !== "cuerpo" && f) for (const e of V.validarTexto(f, t, campo).errores) errores.push(`${r}: ${e}`);
  }
  glosario(r, [...META.map(k => es.meta[k]), es.cuerpo].join("\n"), [...META.map(k => en.meta[k]), en.cuerpo].join("\n"));
}
// content/en/*.md sin castellano: nadie los lee (y seguramente es un error de ruta).
for (const abs of archivosMd(EN)) {
  const r = path.relative(EN, abs).split(path.sep).join("/");
  if (!relsEs.has(r) && pasa(r)) errores.push(`content/en/${r}: no hay content/${r} (no lo lee nadie)`);
}

/* -------------------------------------------- */
/*  2. JSON                                     */
/* -------------------------------------------- */

function jsonEs(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (p !== EN) jsonEs(p, out); } else if (e.name.endsWith(".json")) out.push(p);
  }
  return out.sort();
}

for (const abs of jsonEs(CONTENT)) {
  const r = rel(abs);
  if (!pasa(r) || !C.reglaDe(r)) continue;
  cuenta.json++;
  const json = leerJson(abs);
  const campos = C.extraer(r, json);
  const huellas = C.huellas(r, json);
  cuenta.entidades += Object.keys(campos).length;
  const enAbs = path.join(EN, r);
  if (!fs.existsSync(enAbs)) {
    if (Object.keys(campos).length) aviso("faltante", `${r} (${Object.keys(campos).length} entidades)`);
    continue;
  }
  let overlay;
  try { overlay = leerJson(enAbs); } catch (err) { errores.push(`content/en/${r}: JSON inválido (${err.message})`); continue; }
  const traducidas = C.entidadesDelOverlay(r, json, overlay);
  // Entidades del overlay que no existen en el castellano.
  const claves = new Set(C.entidades(r, json).map(e => e.clave));
  const regla = C.reglaDe(r).colecciones;
  for (const [col, v] of Object.entries(overlay)) {
    if (col.startsWith("_")) continue;
    if (regla["."]) { if (!claves.has(col)) errores.push(`content/en/${r}: «${col}» no está en el castellano`); continue; }
    if (!regla[col]) { errores.push(`content/en/${r}: la colección «${col}» no se traduce (campos.mjs)`); continue; }
    if (regla[col].tipo !== "unico") for (const k of Object.keys(v ?? {})) if (!claves.has(k)) errores.push(`content/en/${r}: ${col}.${k} no está en el castellano`);
  }
  const faltan = [];
  for (const [k, es] of Object.entries(campos)) {
    const en = traducidas[k];
    if (en === undefined) { faltan.push(k); continue; }
    cuenta.entidadesTraducidas++;
    const donde = `${r}#${k}`;
    if (overlay._fuente?.[k] !== huellas[k]) aviso("desactualizado", `${donde}: ${overlay._fuente?.[k] ? "el castellano cambió desde la traducción" : "sin huella en _fuente"}`);
    for (const e of C.compararForma(es, en)) errores.push(`${donde}: forma: ${e}`);
    const hojasEn = new Map(C.textos(en).map(t => [t.ruta, t.texto]));
    for (const t of C.textos(es)) {
      const tEn = hojasEn.get(t.ruta);
      if (typeof tEn !== "string") continue;
      const v = V.validarTexto(t.texto, tEn, `${donde}${t.ruta}`);
      for (const e of v.errores) errores.push(e);
      for (const a of v.avisos) aviso("marcadores", a);
      if (r === "pjs.json" && t.ruta === ".determinacion") for (const e of V.validarDeterminacion(t.texto, tEn, `${donde}${t.ruta}`)) errores.push(e);
      const m = castellano(tEn, t.texto);
      if (m) aviso("castellano", `${donde}${t.ruta}: ${m}`);
    }
    glosario(donde, C.textos(es).map(t => t.texto).join("\n"), [...hojasEn.values()].join("\n"));
  }
  if (faltan.length) aviso("faltante", `${r}: ${faltan.length} de ${Object.keys(campos).length} entidades (${faltan.slice(0, 5).join(", ")}${faltan.length > 5 ? "…" : ""})`);
}

/* -------------------------------------------- */
/*  3. Carpetas                                 */
/* -------------------------------------------- */

const carpetasAbs = path.join(EN, "carpetas.json");
if (!fs.existsSync(carpetasAbs)) aviso("faltante", "carpetas.json (nombres de carpetas: el build usa los castellanos)");
else if (pasa("carpetas.json")) {
  try {
    const c = leerJson(carpetasAbs);
    if (!c._fuente) aviso("desactualizado", "carpetas.json: sin «_fuente»");
    for (const [es, en] of Object.entries(c.carpetas ?? {})) {
      if (typeof en !== "string" || !en.trim()) errores.push(`content/en/carpetas.json: «${es}» sin nombre en inglés`);
      else { const m = castellano(en, es); if (m) aviso("castellano", `carpetas.json#${es}: ${m}`); }
    }
  } catch (err) { errores.push(`content/en/carpetas.json: JSON inválido (${err.message})`); }
}

/* -------------------------------------------- */
/*  4. Packs: mismos _id (si ya se construyó el inglés)  */
/* -------------------------------------------- */

/** Todos los _id de un documento con su ruta. */
function huellaIds(doc) {
  const ids = [];
  const ir = (v, ruta) => {
    if (Array.isArray(v)) { v.forEach(x => ir(x, `${ruta}[]`)); return; }
    if (v && typeof v === "object") {
      for (const [k, x] of Object.entries(v)) {
        if (k === "_id" && typeof x === "string") ids.push(`${ruta}:${x}`);
        else if (k !== "_stats") ir(x, ruta ? `${ruta}.${k}` : k);
      }
    }
  };
  ir(doc, "");
  return ids.sort();
}
const paginasDe = d => (d.pages ?? []).map(p => `${p._id}:${p.sort}:${p.ownership?.default}:${p.title?.show}`).join("|");

let packsComparados = 0;
const PACKS_SRC = path.join(RAIZ, "packs-src");
const packs = fs.existsSync(PACKS_SRC) ? fs.readdirSync(PACKS_SRC).filter(d => !d.endsWith("-en") && fs.statSync(path.join(PACKS_SRC, d)).isDirectory()) : [];
if (!SOLO && packs.some(p => fs.existsSync(path.join(PACKS_SRC, `${p}-en`)))) {
  for (const pack of packs) {
    const dirEs = path.join(PACKS_SRC, pack), dirEn = path.join(PACKS_SRC, `${pack}-en`);
    if (!fs.existsSync(dirEn)) { aviso("packs", `packs-src/${pack}-en no existe (npm run contenido)`); continue; }
    const leer = dir => new Map(fs.readdirSync(dir).filter(f => f.endsWith(".json"))
      .map(f => leerJson(path.join(dir, f))).map(d => [d._key, d]));
    const es = leer(dirEs), en = leer(dirEn);
    for (const k of es.keys()) if (!en.has(k)) errores.push(`packs-src/${pack}-en: falta ${k} (${es.get(k).name})`);
    for (const k of en.keys()) if (!es.has(k)) errores.push(`packs-src/${pack}-en: sobra ${k} (${en.get(k).name})`);
    for (const [k, d] of es) {
      const e = en.get(k);
      if (!e) continue;
      const a = huellaIds(d), b = huellaIds(e);
      if (a.join() !== b.join()) {
        const sa = new Set(a), sb = new Set(b);
        const solo = [...a.filter(x => !sb.has(x)).map(x => `-${x}`), ...b.filter(x => !sa.has(x)).map(x => `+${x}`)];
        errores.push(`packs-src/${pack}-en: «${d.name}» (${k}): _id distintos: ${solo.slice(0, 4).join(" ")}${solo.length > 4 ? "…" : ""}`);
      }
      if (paginasDe(d) !== paginasDe(e)) errores.push(`packs-src/${pack}-en: «${d.name}»: páginas en otro orden o con otra visibilidad`);
      if (d.type !== e.type || d.folder !== e.folder) errores.push(`packs-src/${pack}-en: «${d.name}»: otro tipo o carpeta`);
    }
    packsComparados++;
  }
}

/* -------------------------------------------- */
/*  Resumen                                     */
/* -------------------------------------------- */

const n = t => avisos.get(t)?.length ?? 0;
console.log(`Traducción: ${cuenta.mdTraducidos} de ${cuenta.md} .md y ${cuenta.entidadesTraducidas} de ${cuenta.entidades} entidades de ${cuenta.json} .json en content/en/` +
  `${SOLO ? ` (--solo ${SOLO})` : ""}; ${packsComparados} packs comparados con su -en.`);
const TITULOS = {
  faltante: "faltantes (van en castellano)", desactualizado: "desactualizadas", castellano: "castellano suelto (heurística)",
  glosario: "glosario", marcadores: "tablas", frontmatter: "frontmatter", packs: "packs en inglés"
};
for (const [tipo, lista] of avisos) {
  console.log(`\n⚠ ${TITULOS[tipo] ?? tipo}: ${lista.length}`);
  for (const a of lista.slice(0, DETALLE ? Infinity : 8)) console.log(`  ${a}`);
  if (!DETALLE && lista.length > 8) console.log(`  … (--detalle para verlos todos)`);
}
const duros = [...errores, ...(ESTRICTO ? [...(avisos.get("faltante") ?? []), ...(avisos.get("desactualizado") ?? [])].map(a => `(--estricto) ${a}`) : [])];
if (duros.length) {
  console.error(`\n✗ ${duros.length} error(es):`);
  for (const e of duros.slice(0, DETALLE ? Infinity : 40)) console.error(`  ${e}`);
  if (!DETALLE && duros.length > 40) console.error(`  … (--detalle para verlos todos)`);
  process.exit(1);
}
console.log(`\n✓ sin errores de formato · faltantes ${n("faltante")} · desactualizadas ${n("desactualizado")} · castellano suelto ${n("castellano")} · glosario ${n("glosario")}`);
