#!/usr/bin/env node
/**
 * content/ → libro/del-velo-a-la-vigilia.pdf (castellano) y
 * libro/from-veil-to-vigil.pdf (inglés): toda la crónica como un libro para
 * jugarla en la mesa, sin Foundry. Hermano del libro de El Expediente Ward
 * (seattle-by-night/tools/construir-libro.mjs): la misma maqueta y la misma
 * paleta, para que los dos libros se vean de la misma serie.
 *
 * Lee lo mismo que la guía (content/ y content/en/ por tools/idioma.mjs) y lo
 * ordena como un suplemento: introducción, los cazadores (Credos y hojas de
 * los cuatro arquetipos), la crónica acto por acto, dramatis personae, las
 * escenas sala por sala con su mapa y sus pines, Málaga manzana por manzana,
 * las reglas caseras y el apéndice (pantalla del Narrador y hoja de
 * seguimiento para imprimir). No toca la guía.
 *
 * Maqueta: libro/libro.css. Tamaño carta; cada capítulo abre con una página
 * oscura a sangre (arte vertical de assets/libro/, ver tools/arte-libro.mjs) y
 * sigue a dos columnas con cabecera y folio. Las imágenes van con el mismo
 * tratamiento que la guía (assets/guia/ y assets/libro/); los mapas, en color.
 *
 * Lo que en el módulo sólo sirve en Foundry (tokens, el HUD, las secciones
 * «Implementación en Foundry» de las reglas) se ajusta al armar el libro, sin
 * tocar content/ (lista MESA).
 *
 * El PDF lo imprime Chromium (playwright-core) en dos pasadas: la primera
 * averigua en qué página cae cada entrada del índice (una marca invisible en
 * cada título, leída con pdftotext); la segunda escribe los números y saca el
 * PDF final, con marcadores y enlaces internos.
 *
 * Uso: node tools/construir-libro.mjs [--idioma es|en] [--html]
 *   --idioma  es (por defecto) o en; también con DVV_IDIOMA=en. `npm run libro` hace los dos.
 *   --html    sólo el HTML (cache/libro/libro-<idioma>.html), sin PDF.
 */
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { execFileSync } from "node:child_process";
import { createRequire } from "node:module";
import { marked } from "marked";
import { RAIZ, archivosMd, slug } from "./util.mjs";
import { CREDOS_ES, CREDOS_EN } from "./credos.mjs";

// idioma.mjs lee DVV_IDIOMA al importarse: se fija antes de cargarlo.
const iIdioma = process.argv.indexOf("--idioma");
if (iIdioma >= 0) {
  const pedido = process.argv[iIdioma + 1];
  if (!["es", "en"].includes(pedido)) { console.error("Uso: node tools/construir-libro.mjs [--idioma es|en] [--html]"); process.exit(1); }
  process.env.DVV_IDIOMA = pedido;
}
const { EN, T, leerContenido, leerMd, resumenFaltantes, anotarEstructura } = await import("./idioma.mjs");

const SOLO_HTML = process.argv.includes("--html");
const existe = rel => fs.existsSync(path.join(RAIZ, rel));
const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const avisos = [];

const CACHE = path.join(RAIZ, "cache/libro");
const IMG = path.join(CACHE, "img");
const HTML_SALIDA = path.join(CACHE, `libro-${EN ? "en" : "es"}.html`);
export const PDF_SALIDA = path.join(RAIZ, "libro", EN ? "from-veil-to-vigil.pdf" : "del-velo-a-la-vigilia.pdf");
fs.mkdirSync(IMG, { recursive: true });

/* ---------------------------------------------------------------- datos */
const PNJS = leerContenido("content/pnjs.json").pnjs;
const PJS = leerContenido("content/pjs.json").pjs;
const VEHS = existe("content/vehiculos.json") ? leerContenido("content/vehiculos.json").vehiculos : [];
const POIS = existe("content/malaga/pois.json") ? leerContenido("content/malaga/pois.json").pois : [];
const SECTORES = existe("content/sectores.json") ? leerContenido("content/sectores.json").sectores : [];
const ARSENAL = leerContenido("content/arsenal.json");
const CAMINOS = leerContenido("content/caminos.json").caminos;
/** Planos en castellano y sin fundir: las coordenadas y los nombres de sala con los que se casan los pines. */
const PLANOS = fs.readdirSync(path.join(RAIZ, "content/planos")).filter(f => f.endsWith(".json")).sort()
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(RAIZ, "content/planos", f), "utf8")).planos ?? []);
const PLANOS_T = fs.readdirSync(path.join(RAIZ, "content/planos")).filter(f => f.endsWith(".json")).sort()
  .flatMap(f => leerContenido(`content/planos/${f}`).planos ?? []);
const NOMBRE_PNJ = Object.fromEntries(PNJS.map(p => [p.id, p.nombre]));
const NOMBRE_VEH = Object.fromEntries(VEHS.map(v => [v.id, v.nombre]));
const NOMBRE_ITEM = Object.fromEntries([...(ARSENAL.armas ?? []), ...(ARSENAL.equipo ?? [])].map(i => [i.id, i.nombre]));
const porOrden = (a, b) => Number(a.meta.orden ?? 0) - Number(b.meta.orden ?? 0);

/* --------------------------------------------------------------- imágenes */
/** Ancho en píxeles por uso (a unos 200 ppp en carta). */
const ANCHO = { pagina: 1700, ancho: 1500, columna: 720, chica: 420 };
/**
 * assets/<rel> → JPEG reducido en cache/libro/img (Chromium mete el JPEG tal
 * cual en el PDF; un WebP lo recomprimiría sin pérdida y pesaría mucho más).
 * Devuelve la ruta relativa al HTML, o null si no existe.
 */
function imagen(rel, uso = "columna", { png = false } = {}) {
  if (!rel || !existe(`assets/${rel}`)) return null;
  const abs = path.join(RAIZ, "assets", rel);
  const ancho = ANCHO[uso] ?? uso;
  const clave = crypto.createHash("md5").update(`${rel}:${ancho}:${fs.statSync(abs).mtimeMs}`).digest("hex").slice(0, 10);
  const nombre = `${rel.replace(/[/.]/g, "-")}-${clave}.${png ? "png" : "jpg"}`;
  const out = path.join(IMG, nombre);
  if (!fs.existsSync(out)) {
    // PNG para lo que tiene transparencia (el logo del Dark Pack): sin cambiarle nada más que el tamaño.
    execFileSync("magick", [abs, "-resize", `${ancho}x${ancho * 2}>`, "-strip",
      ...(png ? [] : ["-background", "#0b0d10", "-flatten", "-sampling-factor", "4:2:0", "-quality", "84", "-interlace", "none"]), out], { stdio: "pipe" });
  }
  return `img/${nombre}`;
}
const FALTA_ARTE = [];
/** Arte de una apertura o lámina: el vertical del libro (assets/libro/) o, mientras no esté, uno de la guía. */
function arte(id, respaldo) {
  if (existe(`assets/libro/${id}.webp`)) return imagen(`libro/${id}.webp`, "pagina");
  FALTA_ARTE.push(id);
  return respaldo ? imagen(respaldo, "pagina") : null;
}
const trat = rel => existe(`assets/guia/${rel}.webp`) ? `guia/${rel}.webp` : null;

/* ------------------------------------------------------------ mesa (sin Foundry) */
/*
 * El libro es para jugar en la mesa, sin Foundry: lo que sólo sirve en
 * Foundry se ajusta acá, sobre el markdown, sin tocar content/.
 * [castellano, inglés, [reemplazo es, reemplazo en]].
 */
const MESA = [
  ["En Foundry cada vehículo es un token. Para subir, poné tu token al lado y usá el botón **Subir** en el HUD del token del vehículo; para bajar, **Bajar**. Los pasajeros viajan dentro: desaparecen del mapa y se mueven con el vehículo.",
    "In Foundry, each vehicle is a token. To get in, place your token next to it and use the **Get In** button on the vehicle token's HUD; to get out, **Get Out**. Passengers ride inside: they disappear from the map and move with the vehicle.",
    ["Subir o bajar de un vehículo detenido lleva una acción. Los pasajeros viajan dentro y se mueven con el vehículo.", "Getting in or out of a stopped vehicle takes an action. Passengers ride inside and move with the vehicle."]],
  ["El token de Marcos sale de aquí", "Marcos's token leaves here", ["Marcos sale de aquí", "Marcos leaves here"]],
  ["revelá el token de @npc{elias-roca|Elías}: patea", "reveal the token for @npc{elias-roca|Elías}: he kicks", ["aparece @npc{elias-roca|Elías}: patea", "@npc{elias-roca|Elías} appears: he kicks"]],
  ["(token oculto: a las once está fumando en la plaza; revelalo si vuelve)", "(hidden token: at 11 p.m. he's out smoking in the plaza; reveal him if he comes back)",
    ["(a las once está fumando en la plaza; aparece si vuelve)", "(at 11 p.m. he's out smoking in the plaza; he shows up if he comes back)"]],
  ["hace la ronda aquí (token oculto); revelalo si", "makes rounds here (hidden token); reveal him if", ["hace la ronda aquí; aparece si", "makes rounds here; he shows up if"]],
  ["En el Acto 1 el matón no está: dejá su token oculto.", "In Act 1 the thug isn't here: leave his token hidden.", ["En el Acto 1 el matón no está.", "In Act 1 the thug isn't here."]],
  ["detrás de la caldera (token oculto):", "behind the boiler (hidden token):", ["detrás de la caldera:", "behind the boiler:"]],
  ["está acá (token oculto): revelala cuando abran la puerta.", "she's here (hidden token): reveal her when they open the door.", ["está acá, escondida: aparece cuando abran la puerta.", "she's here, hidden: she shows up when they open the door."]],
  ["nadie pasa de la puerta (el token del ghoul queda oculto) y", "no one gets past the door (the ghoul's token stays hidden), and", ["nadie pasa de la puerta y", "no one gets past the door, and"]]
];
const usadosMesa = new Set();
function aMesa(md) {
  MESA.forEach(([es, en, [pe, pn]], i) => {
    const buscar = EN ? en : es;
    if (md.includes(buscar)) { usadosMesa.add(i); md = md.split(buscar).join(EN ? pn : pe); }
  });
  return md;
}
/** Secciones `## … Foundry …` (la implementación en wod5e): fuera enteras. */
const sinFoundry = md => md.split(/^(?=## )/m).filter(b => !/^## [^\n]*Foundry/.test(b)).join("");

/* ------------------------------------------------------------ marcadores */
marked.use({ gfm: true });
const md2html = md => marked.parse(md, { async: false });
const ETIQ = EN ? { fe: "Faith", metodo: "Method", carne: "Flesh" } : { fe: "Fe", metodo: "Método", carne: "Carne" };
const sinEmoji = s => String(s ?? "").replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{2690}\u{2692}-\u{27BF}]️?\s?/gu, "");
/** Marcadores en línea (también sobre el HTML de los JSON). */
function enLinea(s) {
  return String(s ?? "")
    .replace(/@tirada\{([^}|]+)\|([^}|]*)\|([^}]+)\}/g, (_, _p, _d, texto) => `<span class="tirada">${esc(texto.trim())}</span>`)
    .replace(/⚑\{(fe|metodo|carne)\|([+-]?\d+)\|([^}]+)\}/g, (_, b, d) => {
      const n = Number(d);
      return `<span class="baliza ${b}">${n > 0 ? "+" : n < 0 ? "−" : ""}${Math.abs(n)} ${ETIQ[b]}</span>`;
    })
    .replace(/@npc\{([^}|]+)(?:\|([^}]+))?\}/g, (_, id, et) => {
      id = id.trim();
      const texto = esc((et?.trim() || NOMBRE_PNJ[id] || id).replace(/^"|"$/g, ""));
      return NOMBRE_PNJ[id] ? `<a class="enlace" href="#pnj-${id}">${texto}</a>` : texto;
    })
    .replace(/@vehiculo\{([^}|]+)(?:\|([^}]+))?\}/g, (_, id, et) => {
      id = id.trim();
      const texto = esc(et?.trim() || NOMBRE_VEH[id] || id);
      return NOMBRE_VEH[id] ? `<a class="enlace" href="#veh-${id}">${texto}</a>` : texto;
    })
    .replace(/@item\{([^}|]+)(?:\|([^}]+))?\}/g, (_, id, et) => {
      id = id.trim();
      if (!NOMBRE_ITEM[id]) avisos.push(`@item{${id}} no está en content/arsenal.json`);
      return `<a class="item" href="#regla-el-arsenal-de-la-vigilia">${esc(et?.trim() || NOMBRE_ITEM[id] || id)}</a>`;
    });
}
/** Markdown de la crónica → HTML del libro. `bajar` corre los títulos (## → h3 con bajar 1). */
function render(md, { bajar = 1 } = {}) {
  md = aMesa(sinEmoji(md));
  md = md.replace(/^:::leer\s*\n([\s\S]*?)\n:::\s*$/gm, (_, inner) => `\n<blockquote class="leer">${md2html(inner.trim())}</blockquote>\n`);
  if (bajar) md = md.replace(/^(#{1,5}) /gm, (_, h) => `${"#".repeat(Math.min(6, h.length + bajar))} `);
  return enLinea(md2html(md))
    // Párrafos con etiqueta de arranque («Qué hay.», «Para el Narrador.»): rótulo en versalitas.
    .replace(/<p><strong>([^<]{2,48}?)<\/strong>/g, '<p class="rotulado"><strong class="rotulo">$1</strong>')
    // Tablas de cinco columnas o más: a todo el ancho de la página (en una columna no entran).
    .replace(/<table>([\s\S]*?)<\/table>/g, (t, dentro) => {
      const cols = ((dentro.match(/<tr>([\s\S]*?)<\/tr>/)?.[1] ?? "").match(/<t[hd]\b/g) ?? []).length;
      return cols >= 5 ? t.replace("<table>", '<table class="ancha">') : t;
    });
}
const sinH1 = md => md.replace(/^\s*# [^\n]*\n/, "");
/** Sección `## <tituloEs>` de un .md, por su posición en el castellano. */
function seccionMd(doc, tituloEs) {
  const es = doc.es.cuerpo.split(/^## /m), tr = doc.cuerpo.split(/^## /m);
  const i = es.findIndex(b => b.split("\n")[0].trim() === tituloEs);
  if (i < 1) return "";
  return (tr.length === es.length ? tr[i] : es[i]).replace(/^[^\n]*\n/, "").trim();
}
/** Partes de un cuerpo traducido cortadas con `re`, cada una con su gemela castellana. */
function partir(cuerpo, cuerpoEs, re, quien) {
  const en = cuerpo.split(re), es = cuerpoEs.split(re);
  if (en.length !== es.length) anotarEstructura(`${quien}: ${en.length - 1} partes en inglés y ${es.length - 1} en castellano`);
  return en.map((b, i) => ({ b, es: en.length === es.length ? es[i] : b }));
}
/** Línea `tokens: a, b x2 @poi (oculto)` → quién está en la sala. */
function quienes(linea) {
  if (!linea) return "";
  const partes = linea.split(",").map(s => s.trim()).filter(Boolean).map(t => {
    const m = /^([a-z0-9-]+)(?:\s+x(\d+))?(?:\s+@([a-z0-9-]+))?(?:\s*\((oculto)\))?/.exec(t);
    if (!m) return esc(t);
    const [, id, n, , oculto] = m;
    return `<a class="enlace" href="#pnj-${id}">${esc(NOMBRE_PNJ[id] ?? id)}</a>${n ? ` ×${n}` : ""}${oculto ? ` <i>(${T("oculto", "hidden")})</i>` : ""}`;
  });
  return `<p class="quienes"><span>${T("En la sala", "In the room")}</span>${partes.join(" · ")}</p>`;
}

/* ------------------------------------------------------------ índice y anclas */
const INDICE = [];
/** Título de entrada del índice: marca invisible para saber su página en la primera pasada. */
function entrada(id, texto, nivel) {
  INDICE.push({ id, texto, nivel });
  return `<span class="marca" aria-hidden="true">⟦M:${id}⟧</span>`;
}

/* --------------------------------------------------------------- capítulos */
const CAPITULOS = [];
/**
 * Un capítulo: la apertura a sangre (arte, número, título, entrada) y el
 * cuerpo a dos columnas con su cabecera. `cuerpo` es una lista de bloques
 * (las listas anidadas se aplanan): un string va a columnas, y si su primer
 * elemento lleva la clase `nueva` abre una sección propia en página nueva
 * (un salto forzado dentro de las columnas Chromium no siempre lo respeta); { una } va a una columna, en página nueva (las
 * hojas de los arquetipos, la hoja de seguimiento); { lamina } es una página
 * de arte entera.
 */
function capitulo({ clave, numero, titulo, entradilla, arte: src, cuerpo, unaColumna = false }) {
  const pag = `c-${clave}`;
  CAPITULOS.push({ pag, rotulo: numero ? `${numero} · ${titulo}` : titulo });
  const idCap = `cap-${clave}`;
  const apertura = `<section class="apertura" id="${idCap}">
    ${src ? `<img class="apertura-arte" src="${src}" alt="">` : ""}
    <div class="apertura-texto">
      ${numero ? `<p class="apertura-num">${esc(numero)}</p>` : ""}
      <h1>${esc(titulo)}${entrada(idCap, numero ? `${numero} · ${titulo}` : titulo, 1)}</h1>
      ${entradilla ? `<p class="apertura-entrada">${entradilla}</p>` : ""}
    </div>
  </section>`;
  const bloques = [];
  let tramo = [];
  const cerrar = () => { if (tramo.length) bloques.push(`<section class="cuerpo ${unaColumna ? "una" : "dos"}" style="page: ${pag}">${tramo.join("")}</section>`); tramo = []; };
  for (const b of cuerpo.flat(2).filter(Boolean)) {
    if (typeof b === "string") { if (/^\s*<\w+ [^>]*class="[^"]*\bnueva\b/.test(b)) cerrar(); tramo.push(b); }
    else if (b.una) { cerrar(); bloques.push(`<section class="cuerpo una" style="page: ${pag}">${b.una}</section>`); }
    else if (b.lamina) { cerrar(); bloques.push(lamina(b.lamina, b.pie)); }
  }
  cerrar();
  return apertura + bloques.join("");
}
function lamina(src, pie) {
  if (!src) return "";
  return `<section class="lamina"><img src="${src}" alt="">${pie ? `<p class="lamina-pie">${esc(pie)}</p>` : ""}</section>`;
}
const cap = n => T(`Capítulo ${n}`, `Chapter ${n}`);
/** Cabecera de sección: kicker, h2 con su entrada en el índice. */
const cabecera = (id, titulo, { kicker = "", nivel = 2, ancha = false } = {}) =>
  `<header class="seccion-cab${ancha ? " ancha" : ""}">${kicker ? `<p class="kicker">${esc(kicker)}</p>` : ""}<h2>${esc(titulo)}${nivel ? entrada(id, titulo, nivel) : ""}</h2></header>`;

/* 1. Introducción */
const vision = leerMd(path.join(RAIZ, "content/cronica/00-vision-general.md"));
const cap1 = capitulo({
  clave: "1", numero: cap(1), titulo: T("Introducción", "Introduction"),
  entradilla: T("De qué va la crónica, cómo se cuenta y qué hace falta para jugarla en la mesa.", "What the chronicle is about, how it unfolds and what you need to run it at the table."),
  arte: arte("LIB-CAP01", trat("malaga")),
  cuerpo: [
    `<section class="seccion" id="vision">${cabecera("vision", T("Somnia Biotech", "Somnia Biotech"), { kicker: T("La crónica", "The chronicle") })}
      <div class="intro">${render(seccionMd(vision, "Premisa"))}</div>
      <h3>${T("Cómo se cuenta", "How it unfolds")}</h3>${render(seccionMd(vision, "Estructura"))}
      <h3>${T("Las tres balizas", "The three beacons")}</h3>${render(seccionMd(vision, "Las tres balizas"))}
    </section>`,
    `<section class="seccion" id="como-usar">${cabecera("como-usar", T("Cómo usar este libro", "How to use this book"), { kicker: T("En la mesa", "At the table") })}
      ${T(`<p>Este libro tiene la crónica completa para jugarla sin Foundry: la historia acto por acto, los cuatro cazadores con su hoja, cada personaje con sus cifras y lo que dice, las siete escenas sala por sala con su mapa, Málaga manzana por manzana y las reglas caseras de los tres caminos.</p>
      <p><strong>Qué hace falta.</strong> El libro básico de <em>Cazador: La Venganza</em> 5.ª edición (la edición en castellano es de Nosolorol), dados de diez caras, una copia de la hoja de seguimiento del apéndice y, si se quiere, los mapas impresos o en una pantalla. Este libro no reproduce las reglas del básico: las nombra.</p>
      <p><strong>Antes de la primera sesión.</strong> Leé la crónica entera (capítulo 3) y los personajes (capítulo 4). Los jugadores eligen un arquetipo del capítulo 2 o arman su propio cazador a partir del puesto que tenía en la clínica.</p>
      <p><strong>En la mesa.</strong> Trabajá con el acto que toca y con las salas de la escena abierta: cada sala lleva el mismo código que su pin en el mapa (A1, B7…). Los cuadros <em>Leer en voz alta</em> son para los jugadores; los párrafos «Para el Narrador», sólo para vos. Las tiradas van en <span class="tirada">versalitas</span> y las marcas de baliza en recuadro: <span class="baliza fe">+1 Fe</span> <span class="baliza metodo">+1 Método</span> <span class="baliza carne">+1 Carne</span>. Anotalas en la hoja de seguimiento: en el Epílogo, la baliza dominante decide el camino de cada cazador.</p>
      <p><strong>Las reglas caseras.</strong> Los tres caminos del Epílogo (Fe, Método y Carne), los injertos, el Arsenal de la Vigilia y las persecuciones están en el capítulo 7; la pantalla del Narrador del apéndice los resume.</p>`,
      `<p>This book has the whole chronicle, ready to play without Foundry: the story act by act, the four hunters with their sheets, every character with their numbers and what they say, the seven scenes room by room with their maps, Málaga block by block and the house rules for the three paths.</p>
      <p><strong>What you need.</strong> The <em>Hunter: The Reckoning</em> 5th Edition core rulebook, ten-sided dice, a copy of the tracking sheet from the appendix and, if you like, the maps printed or on a screen. This book doesn’t reproduce the core rules: it refers to them.</p>
      <p><strong>Before the first session.</strong> Read the whole chronicle (chapter 3) and the characters (chapter 4). The players pick an archetype from chapter 2 or build their own hunter from the job they held at the clinic.</p>
      <p><strong>At the table.</strong> Work from the current act and the rooms of the open scene: each room has the same code as its pin on the map (A1, B7…). The <em>Read aloud</em> boxes are for the players; the “For the Storyteller” paragraphs, for you alone. Rolls are set in <span class="tirada">small caps</span> and beacon marks in a box: <span class="baliza fe">+1 Faith</span> <span class="baliza metodo">+1 Method</span> <span class="baliza carne">+1 Flesh</span>. Note them on the tracking sheet: in the Epilogue, each hunter’s dominant beacon decides their path.</p>
      <p><strong>The house rules.</strong> The three Epilogue paths (Faith, Method and Flesh), the grafts, the Vigil’s Arsenal and the chases are in chapter 7; the Storyteller screen in the appendix sums them up.</p>`)}
    </section>`
  ]
});

/* 2. Los cazadores */
const CREDOS = EN ? CREDOS_EN : CREDOS_ES;
const SETS = Object.fromEntries((ARSENAL.sets ?? []).map(s => [s.id, s]));
const SET_CREDO = Object.fromEntries((ARSENAL.sets ?? []).map(s => [s.credo, s]));
const CAMINO = { mortal: T("Cazador mortal, con el Arsenal", "Mortal hunter, with the Arsenal") };
for (const c of CAMINOS) if (ETIQ[c.baliza] && !CAMINO[c.baliza]) CAMINO[c.baliza] = `${c.nombre} (${ETIQ[c.baliza]})`;
const ATRIB = [
  ["strength", "dexterity", "stamina"], ["charisma", "manipulation", "composure"], ["intelligence", "wits", "resolve"]
];
const ATRIB_N = EN
  ? { strength: "Strength", dexterity: "Dexterity", stamina: "Stamina", charisma: "Charisma", manipulation: "Manipulation", composure: "Composure", intelligence: "Intelligence", wits: "Wits", resolve: "Resolve" }
  : { strength: "Fuerza", dexterity: "Destreza", stamina: "Resistencia", charisma: "Carisma", manipulation: "Manipulación", composure: "Compostura", intelligence: "Inteligencia", wits: "Astucia", resolve: "Resolución" };
const HAB_GRUPOS = [
  ["athletics", "brawl", "craft", "drive", "firearms", "larceny", "melee", "stealth", "survival"],
  ["animalken", "etiquette", "insight", "intimidation", "leadership", "performance", "persuasion", "streetwise", "subterfuge"],
  ["academics", "awareness", "finance", "investigation", "medicine", "occult", "politics", "science", "technology"]
];
const HAB = EN
  ? { athletics: "Athletics", brawl: "Brawl", craft: "Craft", drive: "Drive", firearms: "Firearms", larceny: "Larceny", melee: "Melee", stealth: "Stealth", survival: "Survival", animalken: "Animal Ken", etiquette: "Etiquette", insight: "Insight", intimidation: "Intimidation", leadership: "Leadership", performance: "Performance", persuasion: "Persuasion", streetwise: "Streetwise", subterfuge: "Subterfuge", academics: "Academics", awareness: "Awareness", finance: "Finance", investigation: "Investigation", medicine: "Medicine", occult: "Occult", politics: "Politics", science: "Science", technology: "Technology" }
  : { athletics: "Atletismo", brawl: "Pelea", craft: "Artesanía", drive: "Conducir", firearms: "Armas de fuego", larceny: "Latrocinio", melee: "Cuerpo a cuerpo", stealth: "Sigilo", survival: "Supervivencia", animalken: "Trato con animales", etiquette: "Etiqueta", insight: "Perspicacia", intimidation: "Intimidación", leadership: "Liderazgo", performance: "Interpretación", persuasion: "Persuasión", streetwise: "Callejeo", subterfuge: "Subterfugio", academics: "Academicismo", awareness: "Alerta", finance: "Finanzas", investigation: "Investigación", medicine: "Medicina", occult: "Ocultismo", politics: "Política", science: "Ciencia", technology: "Tecnología" };
const puntos = (n, max = 5) => `<span class="puntos">${"●".repeat(Math.max(0, Math.min(max, n)))}${"○".repeat(Math.max(0, max - Math.min(max, n)))}</span>`;
const casillas = n => `<span class="casillas">${"<i></i>".repeat(n)}</span>`;

const credos = CREDOS.map(c => {
  const set = SET_CREDO[c.id];
  const pj = PJS.find(p => p.credo === c.id);
  const img = trat(`credos/${c.id}`);
  return `<article class="credo" id="credo-${c.id}">
    ${img ? `<figure class="credo-foto"><img src="${imagen(img, "columna")}" alt=""><figcaption>${esc(c.titulo)}</figcaption></figure>` : ""}
    <h3>${esc(c.nombre)}</h3>
    <p class="credo-frase">${esc(c.frase)}</p>
    <p>${esc(c.texto)}</p>
    <dl class="datos">
      <div><dt>${T("Desesperación", "Desperation")}</dt><dd>${esc(c.desesperacion)}</dd></div>
      ${set ? `<div><dt>${T("Arsenal", "Arsenal")}</dt><dd>${esc(set.nombre)}${set.lema ? ` · <em>${esc(set.lema)}</em>` : ""}</dd></div>` : ""}
      <div><dt>${T("Arquetipo", "Archetype")}</dt><dd>${pj ? `<a class="enlace" href="#pj-${pj.id}">${esc(pj.nombre)}</a>` : T("Sin arquetipo propio en esta crónica.", "No archetype of its own in this chronicle.")}</dd></div>
    </dl>
  </article>`;
}).join("");

function hoja(pj) {
  const credo = CREDOS.find(c => c.id === pj.credo);
  const set = SETS[pj.setArsenal];
  const img = trat(`credos/${pj.credo}`);
  const id = `pj-${pj.id}`;
  return `<article class="hoja nueva" id="${id}">
    <p class="etiqueta">${T("Arquetipo", "Archetype")} · ${esc(credo?.titulo ?? pj.credoNombre ?? pj.credo)}</p>
    <h2>${esc(pj.nombre)}${entrada(id, pj.nombre, 3)}</h2>
    <p class="pnj-kicker">${esc(pj.concepto)}</p>
    <div class="hoja-rejilla">
      <section class="hoja-bloque atributos"><h4>${T("Atributos", "Attributes")}</h4>
        ${ATRIB.map(col => `<div>${col.map(a => `<p><span>${ATRIB_N[a]}</span>${puntos(pj.atributos?.[a] ?? 0)}</p>`).join("")}</div>`).join("")}
      </section>
      <section class="hoja-bloque habilidades"><h4>${T("Habilidades", "Skills")}</h4>
        ${HAB_GRUPOS.map(col => `<div>${col.map(h => `<p class="${pj.habilidades?.[h] ? "" : "cero"}"><span>${HAB[h]}</span>${puntos(pj.habilidades?.[h] ?? 0)}</p>`).join("")}</div>`).join("")}
      </section>
      <section class="hoja-bloque contadores">
        <p><span>${T("Salud", "Health")}</span>${casillas(pj.salud ?? 0)}</p>
        <p><span>${T("Voluntad", "Willpower")}</span>${casillas(pj.voluntad ?? 0)}</p>
        <p><span>${T("Desesperación", "Desperation")}</span>${esc(credo?.desesperacion ?? "")}</p>
      </section>
    </div>
    <div class="hoja-texto"><div>
      <dl class="datos">
        <div><dt>${T("Determinación", "Drive")}</dt><dd>${esc(pj.determinacion)}</dd></div>
        <div><dt>${T("Ambición", "Ambition")}</dt><dd>${esc(pj.ambicion)}</dd></div>
        <div><dt>${T("Deseo", "Desire")}</dt><dd>${esc(pj.deseo)}</dd></div>
        <div><dt>${T("Piedra de Toque", "Touchstone")}</dt><dd>${esc(pj.piedraDeToque)}</dd></div>
      </dl>
      ${pj.especialidades?.length ? `<h4>${T("Especialidades", "Specialties")}</h4><p>${pj.especialidades.map(esc).join(" · ")}</p>` : ""}
    </div><div>
      ${pj.ventajas?.length ? `<h4>${T("Ventajas y defectos", "Advantages and Flaws")}</h4><ul>${pj.ventajas.map(v => `<li>${esc(v)}</li>`).join("")}</ul>` : ""}
      ${set ? `<h4>${T("Equipo", "Gear")}</h4><p><a class="item" href="#regla-el-arsenal-de-la-vigilia">${esc(set.nombre)}</a>${set.lema ? `: <em>${esc(set.lema)}</em>` : ""}</p>` : ""}
    </div></div>
    <div class="hoja-dorso">
      ${img ? `<figure class="hoja-banda"><img src="${imagen(img, "ancho")}" alt=""><figcaption>${esc(pj.nombre)}</figcaption></figure>` : ""}
      <h3>${T("Historia", "Background")}</h3>
      <div class="hoja-historia">${enLinea(pj.historia ?? "")}</div>
      ${pj.caminoProbable ? `<p class="chica">${T("Camino probable en el Epílogo", "Likely path in the Epilogue")}: ${esc(CAMINO[pj.caminoProbable] ?? pj.caminoProbable)}.</p>` : ""}
    </div>
  </article>`;
}
const cap2 = capitulo({
  clave: "2", numero: cap(2), titulo: T("Los cazadores", "The hunters"),
  entradilla: T("Los cinco Credos y los cuatro empleados de Somnia Biotech que vieron lo que no debían: arquetipos sugeridos, con su hoja lista para jugar.",
    "The five Creeds and the four Somnia Biotech employees who saw what they shouldn’t have: suggested archetypes, with their sheets ready to play."),
  arte: arte("LIB-CAP02", trat("credos/martial")),
  cuerpo: [
    `<section class="seccion" id="credos">${cabecera("credos", T("Los Credos", "The Creeds"), { kicker: T("Cazador: La Venganza", "Hunter: The Reckoning") })}
      <div class="intro"><p>${T("El Credo es cómo un cazador encara a su presa: su método, sus herramientas y su manera de mirar el mundo. En esta crónica, cuatro empleados de Somnia Biotech encarnan cuatro de los cinco Credos. Son arquetipos sugeridos: el nombre, la ficha y la historia los construye cada jugador. Lo que importa es el puesto que tenían en la clínica, porque de ahí sale lo que cada uno sabe, a quién conoce y por qué Somnia puede apretarlo.",
        "A Creed is how a hunter faces their prey: their method, their tools and their way of seeing the world. In this chronicle, four Somnia Biotech employees embody four of the five Creeds. They are suggested archetypes: each player builds the name, the sheet and the story. What matters is the job they held at the clinic, because that is where what each one knows, who they know and why Somnia can squeeze them comes from.")}</p></div>
      ${credos}
    </section>`,
    { una: `<header class="grupo nueva" id="arquetipos"><p class="kicker">${T("Los cazadores", "The hunters")}</p><h2>${T("Los cuatro arquetipos", "The four archetypes")}${entrada("arquetipos", T("Los cuatro arquetipos", "The four archetypes"), 2)}</h2>
      <p class="grupo-entrada">${T("Cifras sugeridas para empezar a jugar en diez minutos. Cada jugador puede cambiar el nombre, la historia y los puntos: lo que no cambia es el puesto en la clínica.",
        "Suggested numbers to start playing in ten minutes. Each player may change the name, the story and the dots: what doesn’t change is the job at the clinic.")}</p></header>` + PJS.map(hoja).map((h, i) => i === 0 ? h.replace('class="hoja nueva"', 'class="hoja"') : h).join("") }
  ]
});

/* 3. La crónica */
const ACTOS = ["01-acto-1", "02-interludio", "03-interludio-monologo-de-elias", "04-acto-2", "05-acto-3", "06-epilogo"]
  .map(f => ({ f, ...leerMd(path.join(RAIZ, `content/cronica/${f}.md`)) }));
function acto(a, i) {
  const id = a.meta.id;
  const [corto, largo] = a.meta.nombre.replace(/^Handout — /, "").split(/\s[—-]\s/);
  const titulo = (largo ?? corto).replace(/@npc\{[^}|]+\|([^}]+)\}/, "$1");
  const kicker = largo ? corto : "";
  // El monólogo de Elías es un relato para leer: va sin columnas de reglas.
  const relato = id === "interludio-monologo-de-elias";
  const nombreH1 = sinH1(a.cuerpo).trim();
  return `<section class="seccion acto${i ? " nueva" : ""}${relato ? " relato" : ""}" id="${id}">
    ${cabecera(id, relato ? T("El monólogo de Elías", "Elías’s monologue") : titulo, { kicker: relato ? T("Para leer en voz alta", "To read aloud") : kicker })}
    ${render(nombreH1)}
  </section>`;
}
const cap3 = capitulo({
  clave: "3", numero: cap(3), titulo: T("La crónica", "The chronicle"),
  entradilla: T("Del apagón al amanecer: tres actos, un interludio y un epílogo. Escena por escena, con lo que se lee en voz alta, las tiradas y las balizas.",
    "From blackout to dawn: three acts, an interlude and an epilogue. Scene by scene, with what to read aloud, the rolls and the beacons."),
  arte: arte("LIB-CAP03", trat("escenas/somnia-planta-nueva")),
  cuerpo: [
    acto(ACTOS[0], 0),
    existe("assets/libro/LIB-L01.webp") ? { lamina: arte("LIB-L01"), pie: T("El muelle de carga", "The loading dock") } : null,
    acto(ACTOS[1], 0), acto(ACTOS[2], 1), acto(ACTOS[3], 1),
    existe("assets/libro/LIB-L02.webp") ? { lamina: arte("LIB-L02"), pie: T("El relicario", "The reliquary") } : null,
    acto(ACTOS[4], 0), acto(ACTOS[5], 1)
  ]
});

/* 4. Dramatis personae */
const dramatis = leerMd(path.join(RAIZ, "content/cronica/07-dramatis-personae.md"));
/** Diálogos por PNJ: bloques `## Nombre (...)` cuya `Ficha: @npc{id}` apunta al PNJ. */
const dialogos = {};
for (const bloque of dramatis.cuerpo.split(/^## /m).slice(1)) {
  const id = /@npc\{([a-z0-9-]+)\}/.exec(bloque)?.[1];
  if (!id) continue;
  const cuerpo = bloque.replace(/^[^\n]*\n/, "").replace(/^Ficha:[^\n]*\n/m, "").replace(/^Sheet:[^\n]*\n/m, "");
  dialogos[id] = render(cuerpo, { bajar: 2 });
}
const TIPO = EN ? { vampire: "Vampire", ghoul: "Ghoul", mortal: "Mortal" } : { vampire: "Vampiro", ghoul: "Ghoul", mortal: "Mortal" };
function reservas(p) {
  const out = [[T("Física", "Physical"), p.estandar?.physical], ["Social", p.estandar?.social], ["Mental", p.estandar?.mental]];
  for (const [k, v] of Object.entries(p.excepcionales ?? {})) out.push([HAB[k] ?? k, v]);
  out.push([T("Salud", "Health"), p.salud], [T("Voluntad", "Willpower"), p.voluntad]);
  if (p.dificultadGeneral) out.push([T("Dificultad", "Difficulty"), `${p.dificultadGeneral.normal ?? 0} / ${p.dificultadGeneral.fuerte ?? 0}`]);
  return `<dl class="reservas">${out.filter(([, v]) => v != null).map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>`;
}
/** Principales: los que hablan (tienen diálogos). El resto, ficha corta a dos columnas. */
const principal = p => !!dialogos[p.id];
function pnj(p) {
  const img = trat(`pnj/${p.id}`) ?? (existe(`assets/retratos/${p.id}.webp`) ? `retratos/${p.id}.webp` : null);
  const id = `pnj-${p.id}`;
  const kicker = `${TIPO[p.spcType] ?? esc(p.spcType)}`;
  if (principal(p)) {
    return `<article class="pnj nueva" id="${id}">
      ${img ? `<figure class="pnj-retrato"><img src="${imagen(img, "columna")}" alt="${esc(p.nombre)}"></figure>` : ""}
      <p class="etiqueta">${kicker}</p>
      <h2>${esc(p.nombre)}${entrada(id, p.nombre, 2)}</h2>
      <p class="pnj-kicker">${esc(p.concepto)}</p>
      ${reservas(p)}
      <div class="pnj-intro">${enLinea(p.descripcion ?? "")}</div>
      ${p.poderes ? `<h3>${T("Poderes", "Powers")}</h3>${enLinea(p.poderes)}` : ""}
      ${p.debilidades ? `<h3>${T("Debilidades", "Weaknesses")}</h3>${enLinea(p.debilidades)}` : ""}
      ${p.notas ? `<h3>${T("En la crónica", "In the chronicle")}</h3>${enLinea(p.notas)}` : ""}
      <h3>${T("Qué dice", "What they say")}</h3>${dialogos[p.id]}
    </article>`;
  }
  return `<article class="ficha" id="${id}">
    ${img ? `<img class="ficha-img" src="${imagen(img, "chica")}" alt="">` : ""}
    <p class="etiqueta">${kicker}</p>
    <h3>${esc(p.nombre)}${entrada(id, p.nombre, 3)}</h3>
    <p class="pnj-kicker">${esc(p.concepto)}</p>
    ${enLinea(p.descripcion ?? "")}
    ${p.poderes ? `<h4>${T("Poderes", "Powers")}</h4>${enLinea(p.poderes)}` : ""}
    ${p.debilidades ? `<h4>${T("Debilidades", "Weaknesses")}</h4>${enLinea(p.debilidades)}` : ""}
    ${p.notas ? `<h4>${T("En la crónica", "In the chronicle")}</h4>${enLinea(p.notas)}` : ""}
    ${reservas(p)}
  </article>`;
}
const PRINCIPALES = PNJS.filter(principal), SECUNDARIOS = PNJS.filter(p => !principal(p));
const cap4 = capitulo({
  clave: "4", numero: cap(4), titulo: "Dramatis personae",
  entradilla: T("Qué puede cada uno, qué le pesa y qué dice cuando habla. Las cifras son sugeridas, salvo las de Elías.",
    "What each of them can do, what weighs on them and what they say when they speak. The numbers are suggestions, except Elías’s."),
  arte: arte("LIB-CAP04", trat("landing")),
  cuerpo: [
    PRINCIPALES.map(pnj),
    `<header class="grupo nueva" id="pnj-menores"><p class="kicker">Dramatis personae</p><h2>${T("Los demás", "The others")}${entrada("pnj-menores", T("Los demás", "The others"), 2)}</h2></header><div class="fichas">${SECUNDARIOS.map(pnj).join("")}</div>`
  ]
});

/* 5. Las escenas */
/** Punto de una sala (pies) libre de muebles, el más cercano a su centro: donde Foundry pone el pin (construir-contenido.mjs). */
function puntoLibre(plano, hab) {
  const R = 1.6;
  const libre = (x, y) => !(plano.muebles ?? []).some(m => x + R > m.x && x - R < m.x + m.w && y + R > m.y && y - R < m.y + m.h);
  const cx = hab.x + hab.w / 2, cy = hab.y + hab.h / 2;
  if (libre(cx, cy)) return { x: cx, y: cy };
  let mejor = null;
  for (let y = hab.y + R + 0.5; y <= hab.y + hab.h - R - 0.5; y += 0.5) {
    for (let x = hab.x + R + 0.5; x <= hab.x + hab.w - R - 0.5; x += 0.5) {
      if (!libre(x, y)) continue;
      const d = Math.hypot(x - cx, y - cy);
      if (!mejor || d < mejor.d) mejor = { x, y, d };
    }
  }
  return mejor ?? { x: cx, y: cy };
}
const salasDocs = archivosMd(path.join(RAIZ, "content/salas")).map(f => ({ f, ...leerMd(f) }));
const ordenEscena = Object.fromEntries(PLANOS.map(p => [p.id, p.orden ?? 99]));
salasDocs.sort((a, b) => (ordenEscena[a.meta.escena] ?? 99) - (ordenEscena[b.meta.escena] ?? 99));
function escena(doc, i) {
  const idEsc = doc.meta.escena;
  const plano = PLANOS.find(p => p.id === idEsc), planoT = PLANOS_T.find(p => p.id === idEsc);
  const sinSala = l => l.replace(/\s*\{sala:[^}]*\}\s*$/, "").trim();
  const pines = [];
  const salas = partir(doc.cuerpo, doc.es.cuerpo, /^# /m, path.relative(RAIZ, doc.f)).slice(1).map(({ b: bloque, es }) => {
    const lineas = bloque.split("\n");
    const titulo = sinSala(lineas[0]);
    let tokens = "", k = 1;
    if (/^tokens:/.test(lineas[1] ?? "")) { tokens = lineas[1].replace(/^tokens:\s*/, ""); k = 2; }
    const lineaEs = es.split("\n")[0];
    const codigo = /^([A-Z]\d+)\./.exec(lineaEs)?.[1];
    const sala = /\{sala:\s*([^}]+)\}/.exec(lineaEs)?.[1]?.trim();
    const hab = plano?.habitaciones?.find(h => h.nombre === sala);
    if (hab && codigo) pines.push({ codigo, ...puntoLibre(plano, hab) });
    else avisos.push(`${path.relative(RAIZ, doc.f)}: «${lineaEs}» sin sala en el plano`);
    const id = `sala-${idEsc}-${slug(sinSala(lineaEs))}`;
    return `<section class="sala" id="${id}"><h3><b>${esc(codigo ?? "")}</b> ${esc(titulo.replace(/^[A-Z]\d+\.\s*/, ""))}</h3>${quienes(tokens)}${render(lineas.slice(k).join("\n"), { bajar: 3 })}</section>`;
  });
  const src = imagen(`mapas/${idEsc}.webp`, "ancho");
  const mapa = src && plano ? `<figure class="plano"><div class="plano-img"><img src="${src}" alt="">${pines.map(p =>
    `<span class="pin" style="left:${(p.x / plano.ancho * 100).toFixed(2)}%;top:${(p.y / plano.alto * 100).toFixed(2)}%">${p.codigo}</span>`).join("")}</div>
    <figcaption><b>${esc(doc.meta.nombre)}</b><span>${T("Cuadrícula de 5 pies (1,5 m)", "5-foot grid (1.5 m)")}</span></figcaption></figure>` : "";
  const id = `escena-${idEsc}`;
  return `<article class="escena nueva" id="${id}">
    ${cabecera(id, doc.meta.nombre, { kicker: `${T("Escena", "Scene")} ${doc.meta.prefijo ?? ""}`, ancha: true })}
    ${mapa}
    <p class="escena-intro">${esc(doc.meta.intro ?? "")}</p>
    ${planoT?.nota ? `<aside class="recuadro"><h4>${T("La escena", "The scene")}</h4><p>${esc(planoT.nota)}</p></aside>` : ""}
    ${salas.join("")}
  </article>`;
}
const cap5 = capitulo({
  clave: "5", numero: cap(5), titulo: T("Las escenas", "The scenes"),
  entradilla: T("Los siete lugares donde pasa la crónica, sala por sala, con su mapa. Cada sala lleva el código de su pin.",
    "The seven places where the chronicle happens, room by room, with their maps. Each room carries the code of its pin."),
  arte: arte("LIB-CAP05", trat("escenas/convento-planta")),
  cuerpo: salasDocs.map(escena)
});

/* 6. Málaga */
const malagaDocs = archivosMd(path.join(RAIZ, "content/malaga")).map(f => ({ f, ...leerMd(f) })).sort(porOrden);
const malagaIntro = malagaDocs.find(d => d.meta.id === "malaga");
const lugares = malagaDocs.filter(d => d.meta.id !== "malaga");
const sectoresDocs = archivosMd(path.join(RAIZ, "content/sectores")).map(f => ({ f, ...leerMd(f) }));
const ordenSector = Object.fromEntries(SECTORES.map(s => [s.id, s.orden ?? 99]));
sectoresDocs.sort((a, b) => (ordenSector[a.meta.sector] ?? 99) - (ordenSector[b.meta.sector] ?? 99));
function sector(d, n) {
  const lineas = sinH1(d.cuerpo).split("\n");
  let tokens = "", i = 0;
  while (i < lineas.length && !lineas[i].trim()) i++;
  if (/^tokens:/.test(lineas[i] ?? "")) { tokens = lineas[i].replace(/^tokens:\s*/, ""); i++; }
  const veh = VEHS.filter(v => v.sector === d.meta.sector);
  const id = `sector-${d.meta.sector}`;
  const src = imagen(`mapas/sectores/${d.meta.sector}.webp`, "ancho");
  const nombre = d.meta.nombre.replace(/^Málaga · /, "");
  return `<article class="sector${n ? " nueva" : ""}" id="${id}">
    <header class="seccion-cab ancha"><p class="kicker">${T("Manzana", "Block")}</p><h2>${esc(nombre)}${entrada(id, nombre, 3)}</h2></header>
    ${src ? `<figure class="plano"><div class="plano-img"><img src="${src}" alt=""></div><figcaption><b>${esc(nombre)}</b><span>${T("Datos de calle © colaboradores de OpenStreetMap", "Street data © OpenStreetMap contributors")}</span></figcaption></figure>` : ""}
    <p class="escena-intro">${esc(d.meta.intro ?? "")}</p>
    ${quienes(tokens)}
    ${veh.length ? `<p class="quienes"><span>${T("Vehículos", "Vehicles")}</span>${veh.map(v => `<a class="enlace" href="#veh-${v.id}">${esc(v.nombre)}</a>${v.oculto ? ` <i>(${T("oculto", "hidden")})</i>` : ""}`).join(" · ")}</p>` : ""}
    ${render(lineas.slice(i).join("\n"), { bajar: 2 })}
  </article>`;
}
function lugar(d) {
  const poi = POIS.find(p => p.id === d.meta.id);
  return `<section class="lugar" id="lugar-${d.meta.id}"><h3>${esc(d.meta.nombre)}</h3>${poi?.direccion ? `<p class="direccion">${esc(poi.direccion)}${poi.ficticio ? T(" · ficticio", " · fictional") : ""}</p>` : ""}${render(d.cuerpo, { bajar: 2 })}</section>`;
}
const vehiculos = VEHS.map(v => `<article class="veh" id="veh-${v.id}">
  ${existe(`assets/tokens/vehiculos/${v.id}.webp`) ? `<img class="veh-img" src="${imagen(`tokens/vehiculos/${v.id}.webp`, "chica", { png: true })}" alt="">` : ""}
  <h3>${esc(v.nombre)}</h3>
  ${enLinea(v.descripcion ?? "")}
  <dl class="reservas veh-datos">
    <div><dt>${T("Plazas", "Seats")}</dt><dd>${esc(v.plazas)}</dd></div>
    <div><dt>${T("Estructura", "Structure")}</dt><dd>${esc(v.estructura)}</dd></div>
    <div><dt>${T("Maniobra", "Handling")}</dt><dd>${v.maniobra >= 0 ? "+" : "−"}${Math.abs(v.maniobra ?? 0)}</dd></div>
    <div><dt>${T("Blindaje", "Armor")}</dt><dd>${esc(v.blindaje ?? 0)}</dd></div>
    <div><dt>${T("Velocidad", "Speed")}</dt><dd>${esc(v.velocidad ?? "normal")}</dd></div>
    ${v.duenio ? `<div><dt>${T("De", "Owner")}</dt><dd>${esc(v.duenio)}</dd></div>` : ""}
  </dl>
  ${v.notas ? `<div class="chica">${enLinea(v.notas)}</div>` : ""}
</article>`).join("");
const mapaCiudad = existe("assets/mapas/malaga.webp") ? `<figure class="plano"><div class="plano-img"><img src="${imagen("mapas/malaga.webp", "ancho")}" alt=""></div><figcaption><b>Málaga</b><span>${T("Datos de calle © colaboradores de OpenStreetMap", "Street data © OpenStreetMap contributors")}</span></figcaption></figure>` : "";
const cap6 = capitulo({
  clave: "6", numero: cap(6), titulo: "Málaga",
  entradilla: T("El tablero de la Vigilia: cómo se mueve la célula, cómo opera Somnia, las doce manzanas con su mapa, los lugares y los vehículos.",
    "The board of the Vigil: how the cell gets around, how Somnia operates, the twelve blocks with their maps, the places and the vehicles."),
  arte: arte("LIB-CAP06", trat("malaga")),
  cuerpo: [
    `<section class="seccion" id="malaga">${cabecera("malaga", T("Málaga, hoy", "Málaga today"), { kicker: T("La ciudad", "The city"), ancha: true })}${mapaCiudad}${malagaIntro ? render(sinH1(malagaIntro.cuerpo)) : ""}</section>`,
    `<header class="grupo nueva" id="manzanas"><p class="kicker">Málaga</p><h2>${T("Manzana por manzana", "Block by block")}${entrada("manzanas", T("Manzana por manzana", "Block by block"), 2)}</h2></header>`,
    sectoresDocs.map(sector),
    `<header class="grupo nueva" id="lugares"><p class="kicker">Málaga</p><h2>${T("Lugares", "Places")}${entrada("lugares", T("Lugares", "Places"), 2)}</h2></header>${lugares.map(lugar).join("")}`,
    VEHS.length ? `<header class="grupo nueva" id="vehiculos"><p class="kicker">Málaga</p><h2>${T("Vehículos", "Vehicles")}${entrada("vehiculos", T("Vehículos", "Vehicles"), 2)}</h2></header><div class="fichas">${vehiculos}</div>` : ""
  ]
});

/* 7. Reglas caseras */
const reglasDocs = archivosMd(path.join(RAIZ, "content/reglas")).map(f => ({ f, ...leerMd(f) })).sort(porOrden);
/** Las imágenes de los poderes (tools/arte.libro.json, estilo `poder`): cada una sabe su regla y el comienzo de su título en castellano. */
const PODERES = JSON.parse(fs.readFileSync(path.join(RAIZ, "tools/arte.libro.json"), "utf8")).assets.filter(a => a.estilo === "poder");
const PODERES_PUESTOS = new Set();
/** Pone la imagen de cada poder bajo su título. Los títulos se casan por posición con el castellano. */
function conPoderes(md, mdEs, regla) {
  const lista = PODERES.filter(p => p.regla === regla && existe(`assets/libro/${p.id}.webp`));
  if (!lista.length) return md;
  const titulos = t => [...t.matchAll(/^#{3,4} .+$/gm)].map(m => m[0]);
  const es = titulos(mdEs), tr = titulos(md);
  if (es.length !== tr.length) { avisos.push(`${regla}: los títulos del inglés no coinciden con el castellano (los poderes van sin imagen)`); return md; }
  es.forEach((h, k) => {
    const p = lista.find(p => h.replace(/^#+ /, "").startsWith(p.poder));
    if (!p) return;
    PODERES_PUESTOS.add(p.id);
    md = md.replace(tr[k], `${tr[k]}\n\n<figure class="poder"><img src="${imagen(`libro/${p.id}.webp`, "columna")}" alt=""></figure>\n`);
  });
  return md;
}
function regla(d, i) {
  const id = `regla-${d.meta.id}`;
  let md = conPoderes(sinFoundry(sinH1(d.cuerpo)), sinFoundry(sinH1(d.es.cuerpo)), path.basename(d.f, ".md"));
  // El subtítulo del documento («Bordes Imbuidos para Hunter: The Reckoning 5ª Edición»): va de kicker.
  let kicker = T("Regla casera", "House rule");
  md = md.replace(/^\s*## ([^\n]*(?:Hunter|Cazador)[^\n]*)\n/, (_, t) => { kicker = t.replace(/\s*(?:para|for|—|-)\s*(?:Hunter|Cazador)[^\n]*$/i, "").trim() || kicker; return ""; });
  return `<section class="seccion regla${i ? " nueva" : ""}" id="${id}">${cabecera(id, d.meta.nombre, { kicker })}${render(md)}</section>`;
}
const cap7 = capitulo({
  clave: "7", numero: cap(7), titulo: T("Reglas caseras", "House rules"),
  entradilla: T("Los tres caminos del Epílogo (la Marca de los Heraldos, la Ciencia del Umbral y la Carne Templada), los injertos, el Arsenal de la Vigilia y las persecuciones.",
    "The three Epilogue paths (the Mark of the Heralds, the Science of the Threshold and Tempered Flesh), the grafts, the Vigil’s Arsenal and the chases."),
  arte: arte("LIB-CAP07", trat("escenas/laboratorio-satelite")),
  cuerpo: reglasDocs.map(regla)
});

/* Apéndice */
const pantalla = leerMd(path.join(RAIZ, "content/cronica/08-pantalla-del-narrador.md"));
const escenasLista = ACTOS.filter(a => a.meta.id !== "interludio-monologo-de-elias").map(a => {
  const partes = partir(sinH1(a.cuerpo), sinH1(a.es.cuerpo), /^## /m, `cronica/${a.f}.md`).slice(1);
  const [corto] = a.meta.nombre.split(/\s[—-]\s/);
  return `<div class="lista-acto"><h4>${esc(corto)}</h4><ul>${partes.map(({ b }) => `<li>${casillas(1)} ${enLinea(esc(sinEmoji(b.split("\n")[0].trim())))}</li>`).join("")}</ul></div>`;
}).join("");
const seguimiento = `<section class="seguimiento nueva" id="seguimiento">
  ${cabecera("seguimiento", T("Hoja de seguimiento", "Tracking sheet"), { kicker: T("Para imprimir", "To print"), ancha: true })}
  <p class="chica">${T("Una copia por partida. Lleva la Desesperación y el Peligro de la célula, las balizas de cada cazador (Fe, Método y Carne: una casilla por marca) y las escenas que ya pasaron.",
    "One copy per game. It tracks the cell’s Desperation and Danger, each hunter’s beacons (Faith, Method and Flesh: one box per mark) and the scenes already played.")}</p>
  <div class="seg-contadores">
    <div><h4>${T("Desesperación", "Desperation")}</h4><p class="escala">${[1, 2, 3, 4, 5].map(n => `<span>${n}</span>`).join("")}</p></div>
    <div><h4>${T("Peligro", "Danger")}</h4><p class="escala">${[0, 1, 2, 3, 4, 5].map(n => `<span>${n}</span>`).join("")}</p></div>
  </div>
  <table class="seg-balizas"><thead><tr><th>${T("Cazador", "Hunter")}</th><th>${ETIQ.fe}</th><th>${ETIQ.metodo}</th><th>${ETIQ.carne}</th></tr></thead>
    <tbody>${PJS.map(pj => `<tr><td><b>${esc(pj.nombre)}</b><span class="linea"></span></td>${["fe", "metodo", "carne"].map(() => `<td>${casillas(8)}</td>`).join("")}</tr>`).join("")}</tbody></table>
  <div class="seg-escenas"><h4>${T("Escenas", "Scenes")}</h4>${escenasLista}</div>
  <div class="seg-notas"><h4>${T("Notas", "Notes")}</h4>${'<span class="linea"></span>'.repeat(4)}</div>
</section>`;
const capA = capitulo({
  clave: "a", numero: "", titulo: T("Apéndice", "Appendix"),
  entradilla: T("La pantalla del Narrador y la hoja de seguimiento, para imprimir y tener a mano.", "The Storyteller screen and the tracking sheet, to print and keep at hand."),
  arte: arte("LIB-APENDICE", trat("escenas/cripta")),
  cuerpo: [
    `<section class="seccion" id="pantalla">${cabecera("pantalla", T("Pantalla del Narrador", "Storyteller screen"), { kicker: T("En la mesa", "At the table") })}${render(sinH1(pantalla.cuerpo))}</section>`,
    { una: seguimiento }
  ]
});

/* --------------------------------------------------------------- portada, créditos, índice */
const LEGAL = T("Del Velo a la Vigilia es material fan y no oficial de World of Darkness, publicado bajo el Dark Pack. Partes de estos materiales son copyright y marcas registradas de Paradox Interactive AB, y se usan con permiso. Todos los derechos reservados. Más información en worldofdarkness.com.",
  "From Veil to Vigil is fan-made, unofficial World of Darkness material, published under the Dark Pack.");
/** El texto en inglés, literal, como lo pide el acuerdo del Dark Pack: va siempre, también en castellano. */
const LEGAL_EN = ["Portions of the materials are the copyrights and trademarks of Paradox Interactive AB, and are used with permission. All rights reserved. For more information please visit worldofdarkness.com.",
  "This is not official World of Darkness material."];
const manifiesto = JSON.parse(fs.readFileSync(path.join(RAIZ, "module.json"), "utf8"));
if (!existe("assets/legal/dark-pack-logo.webp")) { console.error("✗ falta assets/legal/dark-pack-logo.webp (el acuerdo del Dark Pack lo exige)"); process.exit(1); }
const logo = imagen("legal/dark-pack-logo.webp", "chica", { png: true });
const TITULO = T("Del Velo a la Vigilia", "From Veil to Vigil");
const portadaSrc = arte("LIB-PORTADA", trat("portada"));
const portada = `<section class="portada">
  ${portadaSrc ? `<img class="apertura-arte" src="${portadaSrc}" alt="">` : ""}
  <div class="portada-texto">
    <p class="portada-sobre">${T("Málaga · Somnia Biotech", "Málaga · Somnia Biotech")}</p>
    <h1 class="portada-titulo">${T("Del Velo<br>a la Vigilia", "From Veil<br>to Vigil")}</h1>
    <p class="portada-sub">${T("Una crónica para Cazador: La Venganza 5.ª edición", "A chronicle for Hunter: The Reckoning 5th Edition")}</p>
  </div>
  <div class="portada-pie">
    <img class="logo" src="${logo}" alt="Dark Pack">
    <p>${T("Material fan, no oficial<br>de World of Darkness · gratuito", "Fan-made, unofficial<br>World of Darkness material · free")}</p>
  </div>
</section>`;
const creditos = `<section class="creditos">
  <div class="creditos-cuerpo">
    <p class="kicker">${esc(TITULO)} · ${T("versión", "version")} ${esc(manifiesto.version)}</p>
    <p>${T("Una crónica para una célula de cuatro cazadores y un Narrador, de cuatro a seis sesiones. Este libro tiene todo lo necesario para jugarla en la mesa: hacen falta el libro básico de Cazador: La Venganza 5.ª edición (la edición en castellano es de Nosolorol), dados de diez caras y la hoja de seguimiento del apéndice. La misma crónica existe como módulo para Foundry VTT, con una guía del Narrador en HTML.",
      "A chronicle for a cell of four hunters and a Storyteller, over four to six sessions. This book has everything you need to run it at the table: you’ll need the Hunter: The Reckoning 5th Edition core rulebook, ten-sided dice and the tracking sheet in the appendix. The same chronicle also exists as a Foundry VTT module, with a Storyteller’s guide in HTML.")}</p>
    <p>${T("Es gratuito. Todo el arte es original y está generado con IA: los retratos, los mapas y las fotos de los Credos, con el modelo de imágenes Gemini de Google; la portada, las aperturas, las láminas y los poderes de este libro, en local con Z-Image Turbo y SeedVR2 (Apache 2.0). No hay arte de Paradox ni de White Wolf, y el único logo oficial es el del Dark Pack, como lo pide el acuerdo. Los mapas de calle usan datos de OpenStreetMap (© colaboradores de OpenStreetMap, ODbL).",
      "It’s free. All the art is original and AI-generated: the portraits, maps and Creed photos with Google’s Gemini image model; this book’s cover, chapter openers, plates and powers locally with Z-Image Turbo and SeedVR2 (Apache 2.0). There is no Paradox or White Wolf art, and the only official logo is the Dark Pack one, as the agreement requires. Street maps use OpenStreetMap data (© OpenStreetMap contributors, ODbL).")}</p>
    ${EN ? `<p>The English text is an AI translation (Claude) from the Spanish, with a glossary of official H5 terms.</p>` : ""}
    <p>${T("Fuentes: Source Serif 4, Amiri, IBM Plex Sans e IBM Plex Mono (SIL Open Font License).", "Fonts: Source Serif 4, Amiri, IBM Plex Sans and IBM Plex Mono (SIL Open Font License).")}</p>
    <p>github.com/mvolgyi/del_velo_a_la_vigilia</p>
  </div>
  <div class="legal">
    <img class="logo" src="${logo}" alt="Dark Pack">
    <div><p>${esc(LEGAL)}</p>${LEGAL_EN.map(t => `<p lang="en">${esc(t)}</p>`).join("")}</div>
  </div>
</section>`;
const contraArte = arte("LIB-L03", trat("escenas/piso-de-elias"));
const contraportada = `<section class="contraportada">
  ${contraArte ? `<img class="contra-arte" src="${contraArte}" alt="">` : ""}
  <div class="contra-cuerpo">
    <p class="kicker">${esc(TITULO)}</p>
    <p class="contra-texto">${T("Somnia Biotech, una clínica de ensayos del sueño, alimenta en secreto a una vampira antigua con la sangre de sus pacientes. Cuatro empleados lo ven la noche de un apagón. Desde entonces, la clínica los caza a ellos y a los suyos.",
      "Somnia Biotech, a sleep-trial clinic, secretly feeds an ancient vampire with its patients’ blood. Four employees see it on the night of a blackout. Since then, the clinic has been hunting them and everyone close to them.")}</p>
    <ul class="contra-datos">
      <li>${T("Para una célula de cuatro cazadores y un Narrador", "For a cell of four hunters and a Storyteller")}</li>
      <li>${T("Tres actos, un interludio y un epílogo con tres caminos", "Three acts, an interlude and an epilogue with three paths")}</li>
      <li>${T("Cuatro arquetipos listos para jugar, doce personajes, siete escenas con mapa y Málaga manzana por manzana", "Four ready-to-play archetypes, twelve characters, seven mapped scenes and Málaga block by block")}</li>
      <li>${T("Requiere el libro básico de Cazador: La Venganza 5.ª edición", "Requires the Hunter: The Reckoning 5th Edition core rulebook")}</li>
    </ul>
  </div>
  <div class="contra-legal">
    <img class="logo" src="${logo}" alt="Dark Pack">
    <div>
      <p>${T("Material fan y no oficial de World of Darkness, publicado bajo el Dark Pack. Gratuito: prohibida su venta.", "Fan-made, unofficial World of Darkness material, published under the Dark Pack. Free: not for sale.")}</p>
      ${LEGAL_EN.map(t => `<p lang="en">${esc(t)}</p>`).join("")}
    </div>
  </div>
</section>`;

const cuerpoLibro = [cap1, cap2, cap3, cap4, cap5, cap6, cap7, capA].join("\n");
// El índice en el orden del libro (las entradas se registran al armar, no en orden de lectura).
const orden = new Map([...cuerpoLibro.matchAll(/⟦M:([^⟧]+)⟧/g)].map((m, i) => [m[1], i]));
INDICE.sort((a, b) => (orden.get(a.id) ?? 1e9) - (orden.get(b.id) ?? 1e9));
const indice = `<section class="indice">
  <h1 class="indice-titulo">${T("Índice", "Contents")}</h1>
  <ol class="indice-lista">${INDICE.map(e => `<li class="n${e.nivel}"><a href="#${e.id}"><span class="t">${esc(e.texto)}</span><span class="r"></span><span class="pag" data-pag="${e.id}">000</span></a></li>`).join("")}</ol>
</section>`;

/* --------------------------------------------------------------- HTML */
// Enlaces a lo que no se maquetó: texto.
const ids = new Set([...cuerpoLibro.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]));
const rotos = new Set();
const cuerpoFinal = cuerpoLibro.replace(/<a class="(enlace|item)" href="#([^"]+)">([\s\S]*?)<\/a>/g, (todo, clase, id, texto) => {
  if (ids.has(id)) return todo;
  rotos.add(id);
  return `<span class="${clase}">${texto}</span>`;
});
if (rotos.size) avisos.push(`enlaces sin destino (van como texto): ${[...rotos].join(", ")}`);
const paginasCss = CAPITULOS.map(c => `@page ${c.pag}:left { @top-left { content: "${esc(TITULO).toUpperCase()}"; } }
@page ${c.pag}:right { @top-right { content: "${c.rotulo.replace(/"/g, "\\\"")}"; } }`).join("\n");
const html = `<!doctype html>
<html lang="${EN ? "en" : "es"}">
<head>
<meta charset="utf-8">
<title>${esc(TITULO)} — ${T("una crónica en Málaga", "a chronicle in Málaga")}</title>
<meta name="author" content="Matias Volgyi">
<meta name="description" content="${T("Crónica fan y no oficial para Cazador: La Venganza 5.ª edición", "Fan-made, unofficial chronicle for Hunter: The Reckoning 5th Edition")}">
<link rel="stylesheet" href="../../libro/libro.css">
<style>
${paginasCss}
</style>
</head>
<body>
${portada}
${creditos}
${indice}
${cuerpoFinal}
${contraportada}
</body>
</html>
`;
fs.writeFileSync(HTML_SALIDA, html);
const crudos = [...new Set(html.match(/@(?:npc|tirada|item|vehiculo)\{[^\s<]{0,40}|⚑\{[^\s<]{0,30}|:::leer|\{sala:/g) ?? [])];
if (crudos.length) avisos.push(`marcadores sin expandir: ${crudos.join(", ")}`);
const sinUsar = MESA.map((m, i) => i).filter(i => !usadosMesa.has(i));
if (sinUsar.length) avisos.push(`MESA: ${sinUsar.length} reemplazo(s) que ya no encuentran su texto (¿cambió content/?): ${sinUsar.map(i => `«${MESA[i][EN ? 1 : 0].slice(0, 40)}…»`).join(", ")}`);
const restos = [...new Set(html.replace(/<[^>]+>/g, " ").match(/[^.]{0,40}\b(Foundry|token|HUD|wod5e|journal|compendi\w*)\b[^.]{0,40}/gi) ?? [])]
  .filter(s => !/módulo para Foundry VTT|Foundry VTT module|sin Foundry|without Foundry/.test(s));
if (restos.length) avisos.push(`texto que todavía habla de Foundry: ${restos.slice(0, 8).map(s => `«${s.trim()}»`).join(" · ")}`);
console.log(`✓ ${path.relative(RAIZ, HTML_SALIDA)}: ${CAPITULOS.length} capítulos, ${INDICE.length} entradas de índice`);

/* --------------------------------------------------------------- PDF */
if (!SOLO_HTML) {
  const require = createRequire(path.join(RAIZ, "package.json"));
  const { chromium } = require("playwright-core");
  const base = path.join(os.homedir(), ".cache/ms-playwright");
  const dir = fs.existsSync(base) ? fs.readdirSync(base).filter(d => /^chromium-\d+$/.test(d)).sort().reverse()[0] : null;
  const exe = process.env.DVV_CHROME ?? (dir ? ["chrome-linux64/chrome", "chrome-linux/chrome"].map(r => path.join(base, dir, r)).find(fs.existsSync) : null);
  if (!exe) { console.error("✗ falta Chromium: npx playwright-core install chromium (o DVV_CHROME=<ruta>)"); process.exit(1); }
  const navegador = await chromium.launch({ executablePath: exe, headless: true, args: ["--no-sandbox"] });
  const pagina = await navegador.newPage();
  await pagina.goto(`file://${HTML_SALIDA}`, { waitUntil: "load", timeout: 300000 });
  await pagina.evaluate(() => document.fonts.ready);
  // Algo más ancho que la página hace que Chromium achique TODO el libro (las aperturas dejan de ir a sangre).
  await pagina.emulateMedia({ media: "print" });
  const anchos = await pagina.evaluate(() => {
    const W = document.documentElement.clientWidth, out = [];
    for (const el of document.querySelectorAll("body *")) {
      if (el.closest(".portada, .apertura, .lamina, .contraportada")) continue;
      const r = el.getBoundingClientRect();
      if (r.right > W + 1 && ![...el.children].some(h => h.getBoundingClientRect().right > W + 1)) out.push(`${el.tagName.toLowerCase()}.${el.className}: «${el.textContent.trim().slice(0, 50)}»`);
    }
    return out;
  });
  if (anchos.length) avisos.push(`más ancho que la página (achica todo el PDF): ${anchos.slice(0, 6).join(" · ")}`);
  const opciones = { preferCSSPageSize: true, printBackground: true, timeout: 0 };
  // 1.ª pasada: en qué página cae cada marca.
  const prueba = path.join(CACHE, `pasada-${EN ? "en" : "es"}.pdf`);
  await pagina.pdf({ ...opciones, path: prueba });
  const texto = execFileSync("pdftotext", ["-enc", "UTF-8", prueba, "-"], { maxBuffer: 1 << 28 }).toString("utf8").split("\f");
  const enPagina = {};
  texto.forEach((t, i) => { for (const m of t.matchAll(/⟦M:([^⟧]+)⟧/g)) enPagina[m[1]] ??= i + 1; });
  const sinPagina = INDICE.filter(e => !enPagina[e.id]).map(e => e.id);
  if (sinPagina.length) avisos.push(`entradas del índice sin página: ${sinPagina.join(", ")}`);
  // 2.ª pasada: números en el índice, sin marcas (van en posición absoluta: no mueven nada).
  await pagina.evaluate(pags => {
    for (const s of document.querySelectorAll("[data-pag]")) s.textContent = pags[s.dataset.pag] ?? "";
    for (const m of document.querySelectorAll(".marca")) m.remove();
  }, enPagina);
  fs.mkdirSync(path.dirname(PDF_SALIDA), { recursive: true });
  await pagina.pdf({ ...opciones, path: PDF_SALIDA, outline: true, tagged: true });
  await navegador.close();
  fs.rmSync(prueba, { force: true });
  const total = texto.length - (texto.at(-1).trim() ? 0 : 1);
  console.log(`✓ ${path.relative(RAIZ, PDF_SALIDA)} · ${total} páginas · ${(fs.statSync(PDF_SALIDA).size / 1024 / 1024).toFixed(1)} MB`);
}
{
  const sinPoner = PODERES.filter(p => existe(`assets/libro/${p.id}.webp`) && !PODERES_PUESTOS.has(p.id)).map(p => p.id);
  if (sinPoner.length) avisos.push(`imágenes de poderes que no encontraron su título: ${sinPoner.join(", ")}`);
}
if (FALTA_ARTE.length) console.log(`  arte del libro que falta (va el de la guía): ${[...new Set(FALTA_ARTE)].join(", ")}`);
const falta = resumenFaltantes();
if (falta?.md.length || falta?.json.length) avisos.push(`van en castellano por falta de traducción: ${[...falta.md, ...falta.json].join(", ")}`);
for (const m of falta?.estructura ?? []) avisos.push(m);
if (avisos.length) { console.warn(`\n${avisos.length} aviso(s):`); for (const a of [...new Set(avisos)]) console.warn(`  ${a}`); }
