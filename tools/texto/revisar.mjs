#!/usr/bin/env node
/**
 * Revisor de texto, capa 1: controles automáticos sobre todo lo escrito, en los dos idiomas.
 * Adaptado del de La Cruzada Escarlata (pf2e) al sistema wod5e y al formato de este módulo.
 *
 *   node tools/texto/revisar.mjs                    todo, con LanguageTool
 *   node tools/texto/revisar.mjs --sin-lt           sin LanguageTool (segundos)
 *   node tools/texto/revisar.mjs --idioma es        sólo el castellano (o en)
 *   node tools/texto/revisar.mjs --etiqueta base    carpeta de salida revision/texto/base/
 *   node tools/texto/revisar.mjs content/salas/cripta.md   sólo esos archivos (castellano o content/en/…)
 *   node tools/texto/revisar.mjs --estricto         sale con 1 si hay errores (para usar como compuerta)
 *
 * Qué mira (reglas en tools/texto/config.json; la vara es docs/guia-de-estilo.md):
 *   - Lengua: LanguageTool local (es-AR para content/, en-US para content/en/ y lang/en.json) con el
 *     diccionario del proyecto (nombres propios del corpus + tools/texto/diccionario.txt).
 *   - Casa: «¿?» y «¡!» de apertura; tuteo o vosotros en el texto para el Narrador (los diálogos no cuentan);
 *     «el Narrador deberá»; comillas rectas; términos del libro en inglés dentro del castellano y en castellano
 *     dentro del inglés.
 *   - Plantilla: bloques de cada sala, manzana y lugar (Qué hay / Qué pasa / Para el Narrador…), extensión por
 *     tipo, :::leer de 40–120 palabras, en 2.ª del plural, sin decidir por los personajes y sin mecánica.
 *   - Mecánica: cada @tirada con ruta válida de wod5e, etiqueta con los nombres de la hoja en el orden de la
 *     ruta y la misma dificultad que el botón; cada ⚑ bien formada.
 *   - Referencias: @npc, @item, @vehiculo y las líneas tokens: contra pnjs.json, arsenal.json y
 *     vehiculos.json; {sala: …} contra las habitaciones del plano de la escena.
 *   - Canon: nombres propios que aparecen 1–2 veces escritos casi igual que uno frecuente.
 *   - Idiomas: lang/es.json y lang/en.json con las mismas claves, los mismos {marcadores} y nada sin traducir.
 *     La paridad de content/ con content/en/ la mira tools/verificar-traduccion.mjs (npm run texto corre los dos).
 *
 * Falsos positivos: una regla ruidosa en todo el corpus se baja de severidad o se desactiva en config.json (con
 * motivo); un hallazgo puntual revisado a mano va a tools/texto/excepciones.json; una palabra correcta que
 * LanguageTool no conoce, a tools/texto/diccionario.txt.
 *
 * Salida: revision/texto/<etiqueta>/hallazgos.json + informe.md, y una línea en revision/texto/historial.jsonl.
 * Severidad: error (se arregla), aviso (se mira), info (estilo; se decide).
 */
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn } from "node:child_process";
import { RAIZ, archivosMd, separarFrontmatter } from "../util.mjs";
import * as C from "../traduccion/campos.mjs";

const CFG = JSON.parse(fs.readFileSync(path.join(RAIZ, "tools/texto/config.json"), "utf8"));
const argv = process.argv.slice(2);
const tiene = f => argv.includes(f);
const valor = f => { const i = argv.indexOf(f); return i >= 0 ? argv[i + 1] : null; };
const ETIQUETA = valor("--etiqueta") ?? new Date().toISOString().slice(0, 10);
const IDIOMAS = valor("--idioma") ? [valor("--idioma")] : ["es", "en"];
const SALIDA = path.join(RAIZ, "revision/texto", ETIQUETA);
const conValor = new Set(["--etiqueta", "--idioma"]);
// Una lista de archivos que llega como un solo argumento con saltos de línea se parte acá; y un archivo pedido
// que no existe frena todo (si no, daría «0 páginas, 0 errores» como si estuviera bien).
const SOLO = argv.filter((a, i) => !a.startsWith("--") && !(i > 0 && conValor.has(argv[i - 1])))
  .flatMap(a => a.split(/\s*\n\s*/)).filter(Boolean).map(a => path.resolve(a));
for (const a of SOLO) if (!fs.existsSync(a)) { console.error(`No existe: ${a}`); process.exit(2); }

const hallazgos = [];
const anotar = (archivo, linea, regla, sev, texto, msg, sug = "") =>
  hallazgos.push({ archivo: path.relative(RAIZ, archivo), linea, regla, sev, texto: String(texto).slice(0, 160), msg, sug });

/* -------------------------------------------- */
/*  Datos                                        */
/* -------------------------------------------- */

const leerJson = rel => JSON.parse(fs.readFileSync(path.join(RAIZ, rel), "utf8"));
const PNJS = leerJson("content/pnjs.json").pnjs;
const PNJ_IDS = new Set(PNJS.map(p => p.id));
const VEHICULOS = (j => Array.isArray(j) ? j : j.vehiculos)(leerJson("content/vehiculos.json"));
const VEH_IDS = new Set(VEHICULOS.map(v => v.id));
const ARSENAL = leerJson("content/arsenal.json");
const ITEM_IDS = new Set([...ARSENAL.armas, ...ARSENAL.equipo].map(i => i.id));
const POI_IDS = new Set((j => Array.isArray(j) ? j : j.pois ?? Object.values(j).find(Array.isArray) ?? [])(leerJson("content/malaga/pois.json")).map(p => p.id));
const HABITACIONES = new Map();   // id de plano → nombres de habitación
for (const f of fs.readdirSync(path.join(RAIZ, "content/planos")).filter(f => f.endsWith(".json"))) {
  for (const p of leerJson(`content/planos/${f}`).planos ?? []) HABITACIONES.set(p.id, new Set((p.habitaciones ?? []).map(h => h.nombre)));
}
const HAB = CFG.habilidades;
const NOMBRE_PNJ = Object.fromEntries(PNJS.map(p => [p.id, p.nombre]));
/** Nombre de cada ítem y vehículo en cada idioma: @item{bengala} se lee «bengala» o «flare», no por su id. */
const NOMBRES = (() => {
  const enDe = rel => { const p = path.join(RAIZ, "content/en", rel); return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, "utf8")) : null; };
  const out = {};
  for (const idioma of ["es", "en"]) {
    const ars = idioma === "es" ? ARSENAL : C.fundir(ARSENAL, enDe("arsenal.json"));
    const vehJson = leerJson("content/vehiculos.json");
    const veh = (j => Array.isArray(j) ? j : j.vehiculos)(idioma === "es" ? vehJson : C.fundir(vehJson, enDe("vehiculos.json")));
    out[idioma] = { item: Object.fromEntries([...ars.armas, ...ars.equipo].map(i => [i.id, i.nombre])), vehiculo: Object.fromEntries(veh.map(v => [v.id, v.nombre])) };
  }
  return out;
})();

/* -------------------------------------------- */
/*  Corpus                                       */
/* -------------------------------------------- */

const baseDe = idioma => path.join(RAIZ, idioma === "es" ? "content" : "content/en");

function paginas(idioma) {
  const out = [];
  for (const carpeta of CFG.carpetas) {
    for (const archivo of archivosMd(path.join(baseDe(idioma), carpeta))) {
      if (SOLO.length && !SOLO.includes(archivo)) continue;
      const crudo = fs.readFileSync(archivo, "utf8");
      const { meta, cuerpo } = separarFrontmatter(crudo);
      const base = crudo.slice(0, crudo.length - cuerpo.length).split("\n").length - 1;
      const rel = path.relative(baseDe(idioma), archivo);
      out.push({ archivo, rel, carpeta, idioma, meta, cuerpo, base });
    }
  }
  return out;
}

/** Una línea de markdown del proyecto → prosa para leer (y para LanguageTool). */
function limpiar(l, idioma = "es") {
  return l
    .replace(/@tirada\{[^}|]*\|[^}|]*\|([^}]*)\}/g, "$1")
    .replace(/⚑\{[^}]*\}/g, "")
    .replace(/@(npc|item|vehiculo)\{[^}|]+\|([^}]+)\}/g, "$2")
    .replace(/@npc\{([^}]+)\}/g, (_, id) => NOMBRE_PNJ[id.trim()] ?? id.replace(/-/g, " "))
    .replace(/@(item|vehiculo)\{([^}]+)\}/g, (_, t, id) => NOMBRES[idioma][t][id.trim()] ?? id.replace(/-/g, " "))
    .replace(/\{sala:[^}]*\}/g, "")
    .replace(/^#{1,6}\s+/, "").replace(/^\s*(?:[-*]|\d+\.)\s+/, "").replace(/^>\s?/, "")
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/\*\*|__/g, "").replace(/(^|[\s(«—“"])\*([^*\n]+)\*/g, "$1$2")
    .replace(/`[^`]*`/g, "")
    .replace(/<[^>]+>/g, " ")
    .replace(/\\\s*$/, "");
}

const palabras = t => (t.match(/[\p{L}\d][\p{L}\d'’-]*/gu) ?? []).length;
const normal = s => s.normalize("NFD").replace(/\p{M}/gu, "").replace(/[’‘]/g, "'").toLowerCase();

/**
 * Recorre una página línea por línea: número real, línea cruda, prosa limpia, la caja en la que está y la
 * sección (# en las salas y manzanas). Saltea marcas :::, separadores, filas de división y líneas tokens:.
 */
function lineas(p) {
  const out = [];
  let caja = null, codigo = false, seccion = null;
  p.cuerpo.split("\n").forEach((crudo, i) => {
    const n = p.base + i + 1;
    if (/^\s*```/.test(crudo)) { codigo = !codigo; return; }
    if (codigo) return;
    const abre = /^:::(\w+)\s*(.*)$/.exec(crudo);
    if (abre) { caja = abre[1]; return; }
    if (/^:::\s*$/.test(crudo)) { caja = null; return; }
    if (/^# /.test(crudo)) seccion = n;
    if (/^tokens:/.test(crudo)) return;
    if (/^\s*(---|\|?\s*:?-{3,}.*)\s*$/.test(crudo) || !crudo.trim()) return;
    if (crudo.trim().startsWith("|")) {
      crudo.split("|").map(c => c.trim()).filter(Boolean).forEach(c => out.push({ n, crudo, texto: limpiar(c, p.idioma), caja, seccion, tabla: true }));
      return;
    }
    out.push({ n, crudo, texto: limpiar(crudo, p.idioma), caja, seccion });
  });
  return out;
}

/* -------------------------------------------- */
/*  Reglas de la casa                            */
/* -------------------------------------------- */

const re = (lista, flags = "giu") => new RegExp(`(?<![\\p{L}])(${lista.join("|")})(?![\\p{L}])`, flags);
const RE_TUTEO = re(CFG.tuteo);
const RE_VOSOTROS = re(CFG.vosotros);
const RE_DIRECTOR = re(CFG.director);
const RE_PERSONA = re(CFG.persona_leer);
const RE_DECIDE = re(CFG.decide_por_pj);
const RE_VARA = CFG.vara.length ? re(CFG.vara, "gu") : null;
const RE_INGLES = re(CFG.terminos_ingles_en_es, "gu");
const RE_CASTELLANO = re(CFG.terminos_es_en_en, "gu");
const CASA = Object.fromEntries(Object.entries(CFG.terminos_casa ?? {}).map(([i, l]) => [i, l.map(t => ({ ...t, re: new RegExp(`(?<![\\p{L}])(${t.patron})(?![\\p{L}])`, "giu") }))]));

/** Saca los diálogos: lo que dice un PNJ puede ir en otro registro (docs/guia-de-estilo.md). */
const sinDialogo = t => t.replace(/«[^»]*»/g, " ").replace(/“[^”]*”/g, " ").replace(/"[^"]*"/g, " ")
  .replace(/—[^—]*(—|$)/g, " ");

/** «?» sin «¿» (y «!» sin «¡») en la misma oración. */
function signos(texto) {
  const malos = [];
  for (const [cierra, abre] of [["?", "¿"], ["!", "¡"]]) {
    let desde = 0;
    for (let i = 0; i < texto.length; i++) {
      const c = texto[i];
      if (".…\n".includes(c) || (c === "?" && cierra !== "?") || (c === "!" && cierra !== "!")) { desde = i + 1; continue; }
      if (c === cierra) {
        const tramo = texto.slice(desde, i);
        if (!tramo.includes(abre)) malos.push({ cierra, abre, tramo: tramo.trim().slice(-60) + cierra });
        desde = i + 1;
      }
    }
  }
  return malos;
}

/** Reglas de lengua de la casa sobre una lista de {n, texto, crudo, caja}; sirve para páginas y para JSON. */
function reglasTexto(archivo, rel, idioma, L) {
  const inglesPermitido = CFG.terminos_ingles_permitidos_en.includes(rel);
  for (const l of L) {
    if (idioma === "es") {
      for (const s of signos(l.texto)) anotar(archivo, l.n, "SIGNO_APERTURA", "error", s.tramo, `Falta «${s.abre}» de apertura.`, `${s.abre}…${s.cierra}`);
      const narrado = sinDialogo(l.texto);
      if (l.caja !== "leer") {
        for (const m of narrado.matchAll(RE_TUTEO)) anotar(archivo, l.n, "TUTEO", "error", m[0], "Forma de tú en el texto para el Narrador: el módulo usa voseo.", "voseo (tenés, podés, mostrale)");
        for (const m of narrado.matchAll(RE_VOSOTROS)) anotar(archivo, l.n, "VOSOTROS", "error", m[0], "Forma de vosotros fuera de un diálogo: al Narrador se le habla con voseo y a la mesa con «ustedes».", "ustedes / voseo");
      }
      for (const m of l.texto.matchAll(RE_DIRECTOR)) anotar(archivo, l.n, "DIRECTOR", "aviso", m[0], "Registro de reglamento: al Narrador se le habla directo («tirá», «mostrale»).");
      if (!inglesPermitido) {
        for (const m of l.texto.matchAll(RE_INGLES)) anotar(archivo, l.n, "TERMINO_INGLES", "error", m[0], "Término del libro en inglés dentro del castellano (CLAUDE.md: cada idioma, 100% en su idioma).", "ver la tabla de Términos de docs/guia-de-estilo.md");
      }
    } else {
      for (const m of l.texto.matchAll(RE_CASTELLANO)) anotar(archivo, l.n, "TERMINO_CASTELLANO", "error", m[0], "Término en castellano dentro del inglés (CLAUDE.md: cada idioma, 100% en su idioma).", "ver la tabla de Términos de docs/guia-de-estilo.md");
    }
    for (const t of CASA[idioma] ?? []) for (const m of sinDialogo(l.texto).matchAll(t.re)) anotar(archivo, l.n, "TERMINO_CASA", "error", m[0], t.msg, t.sug);
    if (RE_VARA) for (const m of l.crudo.matchAll(RE_VARA)) anotar(archivo, l.n, "CITA_VARA", "error", m[0], "La vara de calidad interna no se cita al lector.");
    // Fuera el marcado: sus comillas no son prosa.
    const sinSintaxis = (l.crudo ?? l.texto).replace(/@\w+\{[^}]*\}|⚑\{[^}]*\}|`[^`]*`|<[^>]+>/g, "");
    if (idioma === "es" && /"/.test(sinSintaxis)) anotar(archivo, l.n, "COMILLAS_RECTAS", "aviso", l.texto, "Comillas rectas: el módulo usa «latinas» y, adentro de ellas, “inglesas”.", "«…» / “…”");
  }
}

function reglasLeer(p, L) {
  if (p.idioma === "es") {
    for (const l of L) if (l.caja === "leer") {
      const narrado = sinDialogo(l.texto);
      for (const m of narrado.matchAll(RE_PERSONA)) anotar(p.archivo, l.n, "LEER_PERSONA", "aviso", m[0], "La lectura en voz alta va en 2.ª del plural («ven», «oyen»).");
      for (const m of narrado.matchAll(RE_DECIDE)) anotar(p.archivo, l.n, "LEER_DECIDE", "aviso", m[0], "La lectura en voz alta no decide por los personajes ni dice lo que sienten.");
    }
  }
  for (const l of L) if (l.caja === "leer" && /@tirada\{|⚑\{/.test(l.crudo)) {
    anotar(p.archivo, l.n, "LEER_MECANICA", "error", l.texto, "Mecánica dentro de la lectura en voz alta: las tiradas y las balizas van en el texto para el Narrador.");
  }
  if (CFG.leer_excluir.includes(p.rel)) return;
  const cajas = [];
  let actual = null;
  for (const l of L) {
    if (l.caja === "leer") {
      if (!actual) { actual = { n: l.n, palabras: 0 }; cajas.push(actual); }
      actual.palabras += palabras(l.texto);
    } else actual = null;
  }
  const [lmin, lmax] = CFG.leer;
  for (const c of cajas) {
    if (c.palabras < lmin * 0.75 || c.palabras > lmax * 1.25) {
      anotar(p.archivo, c.n, "LEER_EXTENSION", "aviso", `${c.palabras} palabras`, `La lectura en voz alta va de ${lmin} a ${lmax} palabras.`);
    }
  }
}

/* -------------------------------------------- */
/*  Plantilla y extensión                        */
/* -------------------------------------------- */

/** Las secciones de una página (# en salas y manzanas; la página entera en los lugares). */
function secciones(p, L) {
  if (p.carpeta === "salas" || p.carpeta === "sectores") {
    const grupos = new Map();
    for (const l of L) if (l.seccion != null) (grupos.get(l.seccion) ?? grupos.set(l.seccion, []).get(l.seccion)).push(l);
    return [...grupos].map(([n, ls]) => ({ n, L: ls, titulo: ls[0]?.texto ?? "" }));
  }
  if (p.carpeta === "malaga" && !/^00-/.test(path.basename(p.rel))) return [{ n: p.base + 1, L, titulo: p.rel }];
  return [];
}

function plantilla(p, L) {
  const P = CFG.plantilla[p.idioma];
  for (const s of secciones(p, L)) {
    const total = s.L.reduce((a, l) => a + palabras(l.texto), 0);
    // Etiquetas: **Qué hay.** al principio de línea (salas, manzanas) o ## Qué es (lugares).
    const etiquetas = p.carpeta === "malaga"
      ? s.L.filter(l => /^##\s/.test(l.crudo)).map(l => l.crudo.replace(/^##\s+/, "").trim())
      : s.L.map(l => /^\*\*([^*]+)\*\*/.exec(l.crudo)?.[1].trim()).filter(Boolean);
    let tipo = p.carpeta === "salas" ? "sala" : p.carpeta === "sectores" ? "sector" : "lugar";
    const tiene = e => etiquetas.some(x => normal(x) === normal(e));
    if (tipo === "sala" && !tiene(P.sala[1]) && !tiene(P.sala[2]) && total <= CFG.extension.sala_de_paso[1]) tipo = "sala_de_paso";
    for (const e of P[tipo]) if (!tiene(e)) anotar(p.archivo, s.n, "PLANTILLA_BLOQUE", "aviso", s.titulo, `Falta el bloque «${e}» (docs/guia-de-estilo.md §Plantillas).`);
    // La misma etiqueta escrita de otra forma («What's here.» / «What’s Here.»)
    for (const x of etiquetas) {
      const canon = Object.values(P).flat().find(e => normal(e) === normal(x));
      if (canon && canon !== x) anotar(p.archivo, s.n, "PLANTILLA_ETIQUETA", "aviso", x, `La etiqueta se escribe «${canon}».`, canon);
    }
    const [a, b] = CFG.extension[tipo];
    if (total < a || total > b) {
      const sev = total > b * 1.5 || total < a * 0.5 ? "error" : "aviso";
      anotar(p.archivo, s.n, "EXTENSION", sev, `${total} palabras`, `«${tipo.replace(/_/g, " ")}»: ${a}–${b} palabras (docs/guia-de-estilo.md §Extensión).`);
    }
  }
}

/* -------------------------------------------- */
/*  Mecánica y referencias                       */
/* -------------------------------------------- */

const RE_DIF_ETIQUETA = /\(?\s*(?:dif\.?|dificultad|diff\.?|difficulty)\s*(\d+)\s*\)?/i;

function tirada(archivo, n, idioma, ruta, dif, etiqueta) {
  const crudo = `@tirada{${ruta}|${dif}|${etiqueta}}`;
  const partes = ruta.split("+").map(s => s.trim());
  const malas = partes.filter(r => !HAB[r]);
  if (malas.length) { anotar(archivo, n, "TIRADA_RUTA", "error", crudo, `Ruta que no existe en wod5e: ${malas.join(", ")}.`); return; }
  // Etiqueta: sin la dificultad ni lo que esté entre paréntesis.
  const declarada = RE_DIF_ETIQUETA.exec(etiqueta)?.[1];
  const limpia = etiqueta.replace(/\([^)]*\)/g, "").replace(RE_DIF_ETIQUETA, "").trim();
  const nombres = limpia.split("+").map(s => s.trim()).filter(Boolean);
  const esperados = partes.map(r => HAB[r][idioma === "es" ? 0 : 1]);
  if (nombres.length !== partes.length || nombres.some((x, i) => normal(x) !== normal(esperados[i]))) {
    anotar(archivo, n, "TIRADA_ETIQUETA", "error", crudo, `La etiqueta tiene que nombrar lo que tira el botón, con los nombres de la hoja.`, esperados.join(" + "));
  }
  if (!/^\d+$/.test(dif)) { anotar(archivo, n, "TIRADA_DIF", "error", crudo, "La dificultad del botón tiene que ser un número (0 = sin dificultad fija)."); return; }
  const d = Number(dif);
  if (declarada != null && Number(declarada) !== d) anotar(archivo, n, "TIRADA_DIF", "error", crudo, `La etiqueta dice dificultad ${declarada} y el botón tira con ${d}.`);
  if (d < CFG.dif_rango[0] || d > CFG.dif_rango[1]) anotar(archivo, n, "TIRADA_DIF", "aviso", crudo, `Dificultad ${d} fuera de ${CFG.dif_rango.join("–")} (docs/guia-de-estilo.md §Tiradas).`);
}

function mecanica(archivo, idioma, L, escena) {
  for (const l of L) {
    for (const m of l.crudo.matchAll(/@tirada\{([^}]*)\}/g)) {
      const partes = m[1].split("|");
      if (partes.length !== 3) { anotar(archivo, l.n, "TIRADA_FORMATO", "error", m[0], "Una tirada es @tirada{ruta|dificultad|etiqueta}."); continue; }
      tirada(archivo, l.n, idioma, ...partes);
    }
    for (const m of l.crudo.matchAll(/⚑(\{[^}]*\})?/g)) {
      if (!/^⚑\{(fe|metodo|carne)\|[+-]?[12]\|[^}|]+\}$/.test(m[0])) anotar(archivo, l.n, "BALIZA_FORMATO", "error", m[0], "Una baliza es ⚑{fe|metodo|carne|±1 o ±2|motivo}: mal formada, el build la deja como texto.");
    }
    for (const m of l.crudo.matchAll(/@(npc|item|vehiculo)\{([^}|]+)/g)) {
      const [, tipo, id] = m, ids = { npc: PNJ_IDS, item: ITEM_IDS, vehiculo: VEH_IDS }[tipo];
      if (!ids.has(id.trim())) anotar(archivo, l.n, "REF_ROTA", "error", m[0] + "}", `@${tipo}{${id}} no existe (${{ npc: "pnjs.json", item: "arsenal.json", vehiculo: "vehiculos.json" }[tipo]}).`);
    }
    const sala = /\{sala:\s*([^}]+)\}/.exec(l.crudo)?.[1]?.trim();
    if (sala && idioma === "es" && escena && HABITACIONES.has(escena) && !HABITACIONES.get(escena).has(sala)) {
      anotar(archivo, l.n, "SALA_PLANO", "error", sala, `No hay una habitación «${sala}» en el plano ${escena}: el pin queda sin sala.`);
    }
  }
}

/** Las líneas tokens: de salas y manzanas (lineas() las saltea porque no son prosa). */
function tokens(p) {
  p.cuerpo.split("\n").forEach((crudo, i) => {
    const m = /^tokens:\s*(.+)$/.exec(crudo);
    if (!m) return;
    for (const t of m[1].split(",")) {
      const [id, ...resto] = t.trim().split(/\s+/);
      const lugar = resto.find(r => r.startsWith("@"))?.slice(1);
      if (!PNJ_IDS.has(id) && !VEH_IDS.has(id)) anotar(p.archivo, p.base + i + 1, "TOKEN_ROTO", "error", t.trim(), `Token «${id}» que no es un PNJ (pnjs.json) ni un vehículo.`);
      if (lugar && !POI_IDS.has(lugar)) anotar(p.archivo, p.base + i + 1, "TOKEN_ROTO", "error", t.trim(), `Lugar «@${lugar}» que no está en malaga/pois.json.`);
    }
  });
}

/* -------------------------------------------- */
/*  Canon: variantes de nombres propios          */
/* -------------------------------------------- */

function lev(a, b) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
  return d[a.length][b.length];
}

/** Nombres propios (mayúscula, no a principio de oración) con su frecuencia en todo el corpus. */
function nombresPropios(todas) {
  const frec = new Map(), donde = new Map(), comunes = new Set();
  for (const p of todas) for (const l of lineas(p)) {
    for (const m of l.texto.matchAll(/(?<![\p{L}])\p{Ll}[\p{L}\p{M}]{3,}/gu)) comunes.add(m[0]);
    for (const m of l.texto.matchAll(/(?<=[\p{Ll},;]\s)(\p{Lu}[\p{Ll}\p{M}]{3,})/gu)) {
      frec.set(m[1], (frec.get(m[1]) ?? 0) + 1);
      if (!donde.has(m[1])) donde.set(m[1], []);
      donde.get(m[1]).push([p.archivo, l.n]);
    }
  }
  return { frec, donde, comunes };
}

function canon(todas) {
  const { frec, donde, comunes } = nombresPropios(todas);
  const frecuentes = [...frec].filter(([, n]) => n >= 4).map(([w]) => w);
  for (const [w, n] of frec) {
    if (n > 2 || w.length < 5 || comunes.has(w.toLowerCase()) || CFG.variantes_ignorar.includes(w)) continue;
    for (const f of frecuentes) {
      if (f === w) continue;
      const mismo = normal(f) === normal(w);
      if (mismo || (lev(normal(f), normal(w)) === 1 && f.length >= 6 && !f.startsWith(w) && !w.startsWith(f))) {
        for (const [archivo, linea] of donde.get(w)) {
          anotar(archivo, linea, "NOMBRE_VARIANTE", mismo ? "error" : "aviso", w, `Aparece ${n} vez/veces; «${f}» aparece ${frec.get(f)}.`, f);
        }
        break;
      }
    }
  }
  return frec;
}

/* -------------------------------------------- */
/*  Textos de los JSON de content/               */
/* -------------------------------------------- */

/** {clave → texto} de los campos traducibles de un JSON (los mismos que mira la traducción). */
function textosJson(rel, idioma) {
  const es = leerJson(`content/${rel}`);
  const pEn = path.join(RAIZ, "content/en", rel);
  const json = idioma === "es" ? es : C.fundir(es, fs.existsSync(pEn) ? JSON.parse(fs.readFileSync(pEn, "utf8")) : null);
  const out = [];
  const recorrer = (v, clave) => {
    if (typeof v === "string") { if (/\p{L}/u.test(v)) out.push([clave, v]); }
    else if (Array.isArray(v)) v.forEach((x, i) => recorrer(x, `${clave}[${i}]`));
    else if (v && typeof v === "object") for (const [k, x] of Object.entries(v)) recorrer(x, `${clave}.${k}`);
  };
  for (const [k, v] of Object.entries(C.extraer(rel, json))) recorrer(v, k);
  return out;
}

/** Un texto de JSON (con HTML y marcadores) → líneas para las reglas y LanguageTool. */
function lineasJson(pares, idioma) {
  return pares.flatMap(([clave, v]) =>
    v.split(/<\/p>|<br\s*\/?>|<\/li>|\n/).map(t => t.trim()).filter(Boolean)
      .map(crudo => ({ n: 0, crudo, texto: limpiar(crudo, idioma).replace(/\s+/g, " ").trim(), caja: null, clave })));
}

/** Una cadena de lang/*.json → prosa: sin HTML y con los {marcadores} cambiados por un nombre conocido. */
const prosaLang = (v, idioma) => limpiar(v, idioma).replace(/\{\w+\}/g, "Marcos").replace(/\s+/g, " ").trim();

/* -------------------------------------------- */
/*  Idiomas: lang/*.json                         */
/* -------------------------------------------- */

function aplanar(o, pre = "") {
  return Object.entries(o).flatMap(([k, v]) => typeof v === "object" && v ? aplanar(v, `${pre}${k}.`) : [[`${pre}${k}`, String(v)]]);
}

function idiomas() {
  const ES = path.join(RAIZ, "lang/es.json"), EN = path.join(RAIZ, "lang/en.json");
  const es = new Map(aplanar(JSON.parse(fs.readFileSync(ES, "utf8"))));
  const en = new Map(aplanar(JSON.parse(fs.readFileSync(EN, "utf8"))));
  for (const [k] of es) if (!en.has(k)) anotar(EN, 0, "LANG_FALTA", "error", k, "Clave de es.json que no está en en.json.");
  for (const [k] of en) if (!es.has(k)) anotar(ES, 0, "LANG_FALTA", "error", k, "Clave de en.json que no está en es.json.");
  for (const [k, v] of es) {
    if (!en.has(k)) continue;
    const a = (v.match(/\{\w+\}/g) ?? []).sort().join(), b = (en.get(k).match(/\{\w+\}/g) ?? []).sort().join();
    if (a !== b) anotar(EN, 0, "LANG_MARCADORES", "error", k, `Marcadores distintos: es [${a}] / en [${b}].`);
  }
  // Cadenas que quedaron en castellano en en.json: igual a la de es.json con más de una palabra = error; una
  // sola palabra puede ser un nombre propio (aviso); dos o más palabras funcionales castellanas = aviso.
  const FUNCIONALES = /(?<![\p{L}])(de|del|la|las|los|el|que|una|y|con|por|para|sin|esa|ese|esta|este|se|su|sus|al)(?![\p{L}])/giu;
  for (const [k, v] of en) {
    const sinMarcas = v.replace(/\{\w+\}/g, "").replace(/<[^>]+>/g, "");
    if (!/\p{Ll}/u.test(sinMarcas)) continue;
    if (es.get(k) === v) {
      const varias = /\p{L}+[^\p{L}]+\p{L}+/u.test(sinMarcas);
      anotar(EN, 0, "LANG_SIN_TRADUCIR", varias ? "error" : "aviso", k, `Igual que en es.json: «${v.slice(0, 60)}».`);
    } else if ((sinMarcas.match(FUNCIONALES) ?? []).length >= 2) {
      anotar(EN, 0, "LANG_SIN_TRADUCIR", "aviso", k, `Parece castellano: «${v.slice(0, 60)}».`);
    }
  }
  const INGLES = /(?<![\p{L}])(the|and|of|to|with|is|you|your|this|from)(?![\p{L}])/giu;
  for (const [k, v] of es) {
    const sinTitulos = v.replace(/\{\w+\}/g, "").replace(/<(em|i)>.*?<\/\1>/g, "");
    if ((sinTitulos.match(INGLES) ?? []).length >= 2) anotar(ES, 0, "LANG_SIN_TRADUCIR", "aviso", k, `Parece inglés: «${v.slice(0, 60)}».`);
  }
  return { es, en };
}

/* -------------------------------------------- */
/*  LanguageTool                                 */
/* -------------------------------------------- */

async function ltVivo() {
  try { return (await fetch(`${CFG.lt.url}/v2/languages`)).ok; } catch { return false; }
}

async function ltArrancar() {
  if (await ltVivo()) return true;
  const jar = CFG.lt.jar.replace(/^~/, os.homedir());
  if (!fs.existsSync(jar)) return false;
  const java = fs.existsSync(CFG.lt.java.replace(/^~/, os.homedir())) ? CFG.lt.java.replace(/^~/, os.homedir()) : "java";
  const puerto = new URL(CFG.lt.url).port || "8081";
  spawn(java, ["-cp", jar, "org.languagetool.server.HTTPServer", "--port", puerto], { detached: true, stdio: "ignore" }).unref();
  for (let i = 0; i < 60; i++) { await new Promise(r => setTimeout(r, 1000)); if (await ltVivo()) return true; }
  return false;
}

async function ltRevisar(texto, idioma) {
  const cuerpo = new URLSearchParams({ text: texto, language: idioma, disabledRules: CFG.lt.desactivar.join(",") });
  const r = await fetch(`${CFG.lt.url}/v2/check`, { method: "POST", body: cuerpo });
  if (!r.ok) throw new Error(`LanguageTool ${r.status}: ${(await r.text()).slice(0, 200)}`);
  return (await r.json()).matches;
}

function diccionario(frec) {
  const d = new Set([...frec].filter(([, n]) => n >= 2).map(([w]) => normal(w)));
  for (const p of PNJS) for (const w of p.nombre.split(/\s+/)) d.add(normal(w.replace(/[^\p{L}]/gu, "")));
  const manual = path.join(RAIZ, "tools/texto/diccionario.txt");
  if (fs.existsSync(manual)) {
    for (const l of fs.readFileSync(manual, "utf8").split("\n")) if (l.trim() && !l.startsWith("#")) d.add(normal(l.trim()));
  }
  return d;
}

/** Revisa con LanguageTool una lista de {n, texto}; anota los hallazgos ya filtrados. */
async function ltLineas(archivo, L, idioma, dic) {
  // De a tandas de ~20 000 caracteres: los JSON grandes (caminos.json) pasan del límite de una sola consulta.
  const tandas = [];
  let texto = "", tramos = [];
  for (const l of L) {
    if (!l.texto.trim()) continue;
    if (texto.length > 20000) { tandas.push([texto, tramos]); texto = ""; tramos = []; }
    tramos.push([texto.length, texto.length + l.texto.length, l]);
    texto += l.texto + "\n\n";
  }
  if (texto.trim()) tandas.push([texto, tramos]);
  for (const [texto, tramos] of tandas) {
    for (const m of await ltRevisar(texto, idioma)) {
      const t = tramos.find(([a, b]) => m.offset >= a && m.offset < b);
      if (!t) continue;
      const frag = texto.slice(m.offset, m.offset + m.length);
      const cat = m.rule.category?.id ?? "MISC";
      const conocida = w => dic.has(normal(w.replace(/[^\p{L}\p{M}\d'-]/gu, ""))) || /^\d*d\d+$/.test(w);
      if (cat === "TYPOS" && frag.split(/\s+/).every(conocida)) continue;
      let sev = CFG.lt.reglas[m.rule.id] ?? CFG.lt.severidad[cat] ?? "aviso";
      let regla = `LT:${m.rule.id}`;
      // palabra con mayúscula que LT no conoce: casi siempre un nombre propio usado una vez
      if (cat === "TYPOS" && /^\p{Lu}/u.test(frag) && !frag.includes(" ")) { regla = "LT:NOMBRE_DESCONOCIDO"; sev = "info"; }
      const ctx = t[2].texto.slice(Math.max(0, m.offset - t[0] - 30), m.offset - t[0] + m.length + 30);
      anotar(archivo, t[2].n, regla, sev, (t[2].clave ? `[${t[2].clave}] ` : "") + ctx, m.message, (m.replacements ?? []).slice(0, 3).map(r => r.value).join(" | "));
      hallazgos.at(-1).frag = frag;
    }
  }
}

/* -------------------------------------------- */
/*  Informe                                      */
/* -------------------------------------------- */

function informe(resumen, conLt) {
  const porRegla = new Map();
  for (const h of hallazgos) {
    const r = porRegla.get(h.regla) ?? { error: 0, aviso: 0, info: 0 };
    r[h.sev]++;
    porRegla.set(h.regla, r);
  }
  const filas = [...porRegla].sort((a, b) => (b[1].error - a[1].error) || (b[1].aviso - a[1].aviso));
  let md = `# Revisión de texto — ${ETIQUETA}\n\n`;
  md += `${resumen.paginas} páginas (${IDIOMAS.join(" y ")}), ${resumen.palabras} palabras. LanguageTool: ${conLt ? "sí" : "no"}.\n\n`;
  md += `**${resumen.error} errores · ${resumen.aviso} avisos · ${resumen.info} info**\n\n`;
  md += "| regla | error | aviso | info |\n|---|---|---|---|\n";
  for (const [r, c] of filas) md += `| ${r} | ${c.error} | ${c.aviso} | ${c.info} |\n`;
  md += "\n## Por archivo (errores y avisos)\n";
  const porArchivo = new Map();
  for (const h of hallazgos) if (h.sev !== "info") (porArchivo.get(h.archivo) ?? porArchivo.set(h.archivo, []).get(h.archivo)).push(h);
  for (const [a, lista] of [...porArchivo].sort()) {
    md += `\n### ${a}\n\n`;
    for (const h of lista.sort((x, y) => x.linea - y.linea)) {
      md += `- L${h.linea} **${h.sev}** \`${h.regla}\` — ${h.msg} «${h.texto.replace(/\n/g, " ")}»${h.sug ? ` → ${h.sug}` : ""}\n`;
    }
  }
  return md;
}

/* -------------------------------------------- */

const corpus = Object.fromEntries(IDIOMAS.map(i => [i, paginas(i)]));
const frec = canon(corpus.es ?? paginas("es"));
let palabrasTotal = 0;
for (const [idioma, todas] of Object.entries(corpus)) {
  for (const p of todas) {
    const L = lineas(p);
    palabrasTotal += L.reduce((s, l) => s + palabras(l.texto), 0);
    reglasTexto(p.archivo, p.rel, idioma, L);
    reglasLeer(p, L);
    plantilla(p, L);
    mecanica(p.archivo, idioma, L, p.meta.escena);
    if (idioma === "es") tokens(p);
  }
}
const jsonTextos = SOLO.length ? {} : Object.fromEntries(IDIOMAS.map(i => [i, CFG.json_con_texto.map(rel => [rel, lineasJson(textosJson(rel, i), i)])]));
for (const [idioma, lista] of Object.entries(jsonTextos)) {
  for (const [rel, L] of lista) {
    const archivo = path.join(RAIZ, idioma === "es" ? "content" : "content/en", rel);
    reglasTexto(archivo, rel, idioma, L);
    mecanica(archivo, idioma, L, null);
  }
}
const lang = SOLO.length ? null : idiomas();

let conLt = false;
if (!tiene("--sin-lt")) {
  conLt = await ltArrancar();
  if (!conLt) console.error(`LanguageTool no responde en ${CFG.lt.url} ni se pudo arrancar desde ${CFG.lt.jar}: sigo sin él.`);
  else {
    const dic = diccionario(frec);
    for (const [idioma, todas] of Object.entries(corpus)) {
      const lt = idioma === "es" ? CFG.lt.idioma_es : CFG.lt.idioma_en;
      let i = 0;
      for (const p of todas) {
        await ltLineas(p.archivo, lineas(p), lt, dic);
        if (++i % 20 === 0) console.error(`· LanguageTool ${idioma} ${i}/${todas.length}`);
      }
      for (const [rel, L] of jsonTextos[idioma] ?? []) {
        await ltLineas(path.join(RAIZ, idioma === "es" ? "content" : "content/en", rel), L, lt, dic);
      }
    }
    if (lang) {
      if (IDIOMAS.includes("es")) await ltLineas(path.join(RAIZ, "lang/es.json"), [...lang.es].map(([k, v]) => ({ n: 0, texto: prosaLang(v, "es"), clave: k })), CFG.lt.idioma_es, dic);
      if (IDIOMAS.includes("en")) await ltLineas(path.join(RAIZ, "lang/en.json"), [...lang.en].map(([k, v]) => ({ n: 0, texto: prosaLang(v, "en"), clave: k })), CFG.lt.idioma_en, dic);
    }
  }
}

// Excepciones revisadas a mano (tools/texto/excepciones.json)
const EXC = JSON.parse(fs.readFileSync(path.join(RAIZ, "tools/texto/excepciones.json"), "utf8")).excepciones;
for (let i = hallazgos.length - 1; i >= 0; i--) {
  const h = hallazgos[i];
  if (EXC.some(e => e.regla === h.regla && (e.frag === h.frag || e.frag === h.texto) && (!e.archivo || e.archivo === h.archivo))) hallazgos.splice(i, 1);
}

const paginasTotal = Object.values(corpus).reduce((s, t) => s + t.length, 0);
const resumen = { etiqueta: ETIQUETA, fecha: new Date().toISOString(), idiomas: IDIOMAS, paginas: paginasTotal, palabras: palabrasTotal,
  error: hallazgos.filter(h => h.sev === "error").length, aviso: hallazgos.filter(h => h.sev === "aviso").length,
  info: hallazgos.filter(h => h.sev === "info").length, lt: conLt,
  reglas: Object.fromEntries([...new Set(hallazgos.map(h => h.regla))].map(r => [r, hallazgos.filter(h => h.regla === r).length])) };
fs.mkdirSync(SALIDA, { recursive: true });
fs.writeFileSync(path.join(SALIDA, "hallazgos.json"), JSON.stringify(hallazgos, null, 1) + "\n");
fs.writeFileSync(path.join(SALIDA, "informe.md"), informe(resumen, conLt));
if (!SOLO.length) fs.appendFileSync(path.join(RAIZ, "revision/texto/historial.jsonl"), JSON.stringify(resumen) + "\n");
console.log(`${resumen.error} errores · ${resumen.aviso} avisos · ${resumen.info} info → ${path.relative(RAIZ, SALIDA)}/informe.md`);
if (tiene("--estricto") && resumen.error) process.exit(1);
