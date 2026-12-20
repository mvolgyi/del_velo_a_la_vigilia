#!/usr/bin/env node
/**
 * content/ → guia/index.html (castellano) y guia/narrator-guide.html (inglés):
 * la Guía del Narrador, una página local por idioma.
 *
 * Toda la crónica (actos, interludio, epílogo), los cuatro cazadores, los
 * PNJs con sus diálogos, las escenas sala por sala, Málaga con sus manzanas
 * y lugares, la pantalla y las reglas caseras, en un solo HTML que se abre
 * desde el disco (file://) sin internet: las fuentes van en guia/fonts y las
 * imágenes salen de ../assets. El seguimiento de la partida (escenas hechas,
 * Desesperación, Peligro, balizas, notas) lo guarda guia.js en el navegador.
 *
 * Estilo: propio, el expediente de Somnia y el corcho de Elías (ver guia/guia.css
 * y .taste-skill/notas.md); deliberadamente lejos del de Cazador 5ª y la web de WoD.
 *
 * El HTML es AUTOCONTENIDO: CSS, JS, fuentes e imágenes van embebidos (las
 * imágenes reducidas y en base64). Un navegador Flatpak abre el archivo por
 * el portal de documentos y no ve la carpeta de al lado; con todo adentro,
 * la guía se abre con doble clic en cualquier máquina.
 *
 * Idioma: el inglés sale de content/en/ fundido encima del castellano
 * (tools/idioma.mjs); lo que falta va en castellano. Los textos fijos de la
 * guía van con T(es, en). Las anclas y las claves del seguimiento salen siempre
 * del castellano, así las dos páginas comparten la partida guardada y el
 * enlace de idioma lleva al mismo punto de la otra.
 *
 * Aviso legal: el pie lleva el logo del Dark Pack y sus avisos (castellano e
 * inglés literal); ver assets/legal/LEEME.md.
 *
 * Uso: node tools/construir-guia.mjs [--idioma es|en] [--enlazado]
 *   --idioma   es (por defecto) o en; también con DVV_IDIOMA=en. `npm run guia` hace las dos.
 *   --enlazado sin embeber, para depurar
 */
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import crypto from "node:crypto";
import { marked } from "marked";
import { RAIZ, archivosMd, slug } from "./util.mjs";
import { CREDOS_ES, CREDOS_EN } from "./credos.mjs";

// idioma.mjs lee DVV_IDIOMA al importarse: se fija antes de cargarlo.
const iIdioma = process.argv.indexOf("--idioma");
if (iIdioma >= 0) {
  const pedido = process.argv[iIdioma + 1];
  if (!["es", "en"].includes(pedido)) { console.error("--idioma es|en"); process.exit(1); }
  process.env.DVV_IDIOMA = pedido;
}
const { EN, T, leerContenido, leerMd, resumenFaltantes, anotarEstructura } = await import("./idioma.mjs");

marked.use({ gfm: true });
const md2html = md => marked.parse(md, { async: false });
const ARCHIVO = { es: "index.html", en: "narrator-guide.html" };
const SALIDA = path.join(RAIZ, "guia", EN ? ARCHIVO.en : ARCHIVO.es);
/** La otra página: el enlace de idioma (están lado a lado en guia/). */
const OTRA = EN ? { href: ARCHIVO.es, lang: "es", texto: "Español", largo: "Leer esta guía en castellano" }
  : { href: ARCHIVO.en, lang: "en", texto: "English", largo: "Read this guide in English" };
const A = "../assets";
const ENLAZADO = process.argv.includes("--enlazado");
const CACHE = path.join(RAIZ, "cache/guia");
/** Ancho máximo al embeber, por carpeta: los mapas no necesitan 4000 px para leerse en la guía. */
const ANCHO = { legal: 300, "mapas/sectores": 1400, mapas: 1600, retratos: 480, portadas: 640, "tokens/vehiculos": 120, guia: 1400, "guia/pnj": 720, "guia/credos": 1400, "guia/escenas": 1400 };
const existe = rel => fs.existsSync(path.join(RAIZ, rel));
const trat = rel => (existe(`assets/guia/${rel}.webp`) ? `${A}/guia/${rel}.webp` : null);
const esc = s => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
/**
 * Partes de un cuerpo traducido cortadas con `re`, cada una con su gemela
 * castellana (`es`) para sacar de ahí ids y anclas. Si el inglés no tiene las
 * mismas partes, cada una hace de gemela de sí misma.
 */
function partir(cuerpo, cuerpoEs, re, quien) {
  const en = cuerpo.split(re), es = cuerpoEs.split(re);
  if (en.length !== es.length) anotarEstructura(`${quien}: ${en.length - 1} partes en inglés y ${es.length - 1} en castellano (anclas y casillas del inglés)`);
  return en.map((b, i) => ({ b, es: en.length === es.length ? es[i] : b }));
}
/** Sección `## <tituloEs>` de un .md, por su posición en el castellano. */
function seccion(doc, tituloEs) {
  const es = doc.es.cuerpo.split(/^## /m), tr = doc.cuerpo.split(/^## /m);
  const i = es.findIndex(b => b.split("\n")[0].trim() === tituloEs);
  if (i < 1) return "";
  if (tr.length !== es.length) anotarEstructura(`${path.relative(RAIZ, doc.f ?? "")}: «${tituloEs}» va en castellano (la estructura no coincide)`);
  const b = tr.length === es.length ? tr[i] : es[i];
  return b.replace(/^[^\n]*\n/, "").trim();
}
const porOrden = (a, b) => (Number(a.meta.orden ?? 0) - Number(b.meta.orden ?? 0));

/* ---------------------------------------------------------------- datos */
const PNJS = leerContenido("content/pnjs.json").pnjs;
const PJS = leerContenido("content/pjs.json").pjs;
const VEHS = existe("content/vehiculos.json") ? leerContenido("content/vehiculos.json").vehiculos : [];
const POIS = existe("content/malaga/pois.json") ? leerContenido("content/malaga/pois.json").pois : [];
const SECTORES = existe("content/sectores.json") ? leerContenido("content/sectores.json").sectores : [];
const PLANOS = fs.readdirSync(path.join(RAIZ, "content/planos")).filter(f => f.endsWith(".json")).sort()
  .flatMap(f => leerContenido(`content/planos/${f}`).planos ?? []);
const nombrePnj = Object.fromEntries(PNJS.map(p => [p.id, p.nombre]));
const nombreVeh = Object.fromEntries(VEHS.map(v => [v.id, v.nombre]));

/* ------------------------------------------------------------ marcadores */
const ETIQ = EN ? { fe: "Faith", metodo: "Method", carne: "Flesh" } : { fe: "Fe", metodo: "Método", carne: "Carne" };
function expandir(md) {
  md = md.replace(/^:::leer\s*\n([\s\S]*?)\n:::\s*$/gm, (_, inner) => `\n<blockquote class="leer">${md2html(inner.trim())}</blockquote>\n`);
  md = md.replace(/@tirada\{([^}|]+)\|([^}|]*)\|([^}]+)\}/g, (_, _p, dif, texto) =>
    `<span class="tirada" title="${T("Tirada", "Roll")}">${esc(texto.trim())}${Number(dif) ? "" : ""}</span>`);
  md = md.replace(/⚑\{(fe|metodo|carne)\|([+-]?\d+)\|([^}]+)\}/g, (_, b, d, motivo) => {
    const n = Number(d);
    return `<span class="baliza ${b}" title="${esc(motivo.trim())}">${n > 0 ? "+" : ""}${n} ${ETIQ[b]}</span>`;
  });
  md = md.replace(/@npc\{([^}|]+)(?:\|([^}]+))?\}/g, (_, id, et) => {
    id = id.trim();
    return nombrePnj[id] ? `<a class="pnj-ref" href="#pnj-${id}">${esc(et?.trim() || nombrePnj[id])}</a>` : esc(et?.trim() ?? id);
  });
  md = md.replace(/@vehiculo\{([^}|]+)(?:\|([^}]+))?\}/g, (_, id, et) => {
    id = id.trim();
    return nombreVeh[id] ? `<a class="pnj-ref" href="#veh-${id}">${esc(et?.trim() || nombreVeh[id])}</a>` : esc(et?.trim() ?? id);
  });
  return md;
}
/** Entidades que deja marked (el inglés trae apóstrofos: «What's here.»), para no escaparlas dos veces. */
const sinEntidades = s => s.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
/** Párrafos con etiqueta de arranque («Qué hay.», «Para el Narrador.») → nota al margen. */
function conNotas(html) {
  return html.replace(/<p><strong>([^<]{2,40}?)\.?<\/strong>\s*/g, (_, l) => `<p class="nota" data-label="${esc(sinEntidades(l).replace(/\.$/, ""))}">`);
}
const render = md => conNotas(md2html(expandir(sinEmoji(md))));
/** Quita el primer título h1 del markdown (ya lo pone la sección). */
const sinH1 = md => md.replace(/^\s*# [^\n]*\n/, "");
/** Emojis fuera: la guía usa palabras. */
const sinEmoji = md => md.replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{2690}\u{2692}-\u{27BF}]\uFE0F?\s?/gu, "");
/** Línea `tokens: a, b x2 @poi (oculto)` → chips. */
function tokensHtml(linea) {
  if (!linea) return "";
  const partes = linea.split(",").map(s => s.trim()).filter(Boolean).map(t => {
    const m = /^([a-z0-9-]+)(?:\s+x(\d+))?(?:\s+@([a-z0-9-]+))?(?:\s*\((oculto)\))?/.exec(t);
    if (!m) return esc(t);
    const [, id, n, , oculto] = m;
    const nombre = nombrePnj[id] ?? id;
    return `<a class="chip${oculto ? " oculto" : ""}" href="#pnj-${id}">${esc(nombre)}${n ? ` ×${n}` : ""}${oculto ? T(" · oculto", " · hidden") : ""}</a>`;
  });
  return `<p class="tokens"><span>${T("En la sala", "In the room")}</span>${partes.join("")}</p>`;
}

/* --------------------------------------------------------------- piezas */
const dots = n => "●".repeat(Math.max(0, Math.min(5, n))) + "○".repeat(Math.max(0, 5 - Math.min(5, n)));
/** Habilidades de wod5e; en inglés, el nombre del sistema. */
const HAB_EN = { athletics: "Athletics", brawl: "Brawl", craft: "Craft", drive: "Drive", firearms: "Firearms", larceny: "Larceny", melee: "Melee", stealth: "Stealth", survival: "Survival", animalken: "Animal Ken", etiquette: "Etiquette", insight: "Insight", intimidation: "Intimidation", leadership: "Leadership", performance: "Performance", persuasion: "Persuasion", streetwise: "Streetwise", subterfuge: "Subterfuge", academics: "Academics", awareness: "Awareness", finance: "Finance", investigation: "Investigation", medicine: "Medicine", occult: "Occult", politics: "Politics", science: "Science", technology: "Technology" };
const HAB_ES = { athletics: "Atletismo", brawl: "Pelea", craft: "Artesanía", drive: "Conducir", firearms: "Armas de fuego", larceny: "Latrocinio", melee: "Cuerpo a cuerpo", stealth: "Sigilo", survival: "Supervivencia", animalken: "Trato con animales", etiquette: "Etiqueta", insight: "Perspicacia", intimidation: "Intimidación", leadership: "Liderazgo", performance: "Interpretación", persuasion: "Persuasión", streetwise: "Callejeo", subterfuge: "Subterfugio", academics: "Academicismo", awareness: "Alerta", finance: "Finanzas", investigation: "Investigación", medicine: "Medicina", occult: "Ocultismo", politics: "Política", science: "Ciencia", technology: "Tecnología" };
const HAB = EN ? HAB_EN : HAB_ES;
const TIPO = EN ? { vampire: "Vampire", ghoul: "Ghoul", mortal: "Mortal" } : { vampire: "Vampiro", ghoul: "Ghoul", mortal: "Mortal" };

function hecho(id, etiqueta = T("Hecho", "Done")) {
  return `<label class="hecho"><input type="checkbox" data-hecho="${esc(id)}"><span>${esc(etiqueta)}</span></label>`;
}

/* ---------------------------------------------------------- 1. cabecera */
const vision = { f: path.join(RAIZ, "content/cronica/00-vision-general.md") };
Object.assign(vision, leerMd(vision.f));
const premisa = seccion(vision, "Premisa");
const estructura = seccion(vision, "Estructura");
const balizasTxt = seccion(vision, "Las tres balizas");

const cabecera = `
<header class="tablero" id="inicio">
  <div class="fila">
    <a class="t-logo" href="#inicio" aria-label="${T("Inicio", "Home")}">VV</a>
    <nav class="t-nav" aria-label="${T("Secciones", "Sections")}">
      ${T(`<a href="#cronica">Crónica</a><a href="#cazadores">Credos</a><a href="#dramatis">Dramatis</a><a href="#escenas">Escenas</a><a href="#malaga">Málaga</a><a href="#reglas">Reglas</a>`,
        `<a href="#cronica">Chronicle</a><a href="#cazadores">Creeds</a><a href="#dramatis">Dramatis</a><a href="#escenas">Scenes</a><a href="#malaga">Málaga</a><a href="#reglas">Rules</a>`)}
    </nav>
    <a class="t-idioma" href="${OTRA.href}" hreflang="${OTRA.lang}" lang="${OTRA.lang}" aria-label="${OTRA.texto}" data-idioma><span class="largo">${OTRA.texto}</span><span class="corto" aria-hidden="true">${OTRA.lang.toUpperCase()}</span></a>
    <button class="t-accion" type="button" data-abrir-mesa>${T("La mesa", "The table")}</button>
  </div>
  <div class="banda-hero">
    <figure class="hero-foto t-shutter"><img src="${trat("landing") ?? `${A}/mapas/landing.webp`}" width="1600" height="900" alt="${T("La pared de corcho de Elías: fotos, recortes y hilo rojo", "Elías’s corkboard wall: photos, clippings and red string")}" fetchpriority="high"><figcaption><span class="etiqueta">${T("Málaga · Somnia Biotech", "Málaga · Somnia Biotech")}</span>${T(`<span class="grande">Del Velo</span><span class="grande">a la Vigilia</span>`, `<span class="grande">From Veil</span><span class="grande">to Vigil</span>`)}</figcaption></figure>
    <div class="hero-texto">
      <p class="kicker">${T("Guía del Narrador", "Storyteller’s Guide")}</p>
      <h1>${T("Una crónica de cazadores en Málaga", "A chronicle of hunters in Málaga")}</h1>
      <p class="hero-fan">${T("Una crónica para Cazador: La Venganza (fan, no oficial)", "A Hunter: The Reckoning chronicle (fan, unofficial)")}</p>
      <p>${T("Somnia Biotech, una clínica de ensayos del sueño, alimenta en secreto a una vampira antigua con la sangre de sus pacientes. Cuatro empleados lo ven la noche de un apagón. Desde entonces, la clínica los caza a ellos y a los suyos.",
        "Somnia Biotech, a sleep-trial clinic, secretly feeds an ancient vampire with its patients’ blood. Four employees see it on the night of a blackout. Since then, the clinic has been hunting them and everyone close to them.")}</p>
      <p>${T("Esta guía tiene la crónica completa, los Credos y los arquetipos, cada PNJ con su historia y sus diálogos, las escenas sala por sala y Málaga manzana por manzana. Se abre desde el disco y guarda la partida en este navegador.",
        "This guide has the whole chronicle, the Creeds and their archetypes, every NPC with their story and dialogue, the scenes room by room and Málaga block by block. It opens straight from disk and saves your game in this browser.")}</p>
      <button class="cta" type="button" data-abrir-mesa>${T("Abrir la mesa", "Open the table")} <span aria-hidden="true">→</span></button>
    </div>
  </div>
</header>`;

/* ------------------------------------------------------ 2. statement */
const intro = `
<section class="bandas" id="vision">
  <article class="banda-foto invertido">
    <figure class="bf-foto"><img src="${trat("portada") ?? `${A}/portadas/portada.webp`}" width="900" height="1200" alt="" loading="lazy"><figcaption>${T("Comida<br>que camina", "Food<br>that walks")}</figcaption></figure>
    <div class="bf-texto">
      <p class="kicker">${T("La crónica", "The chronicle")}</p>
      <h2>Somnia Biotech</h2>
      ${render(premisa)}
    </div>
  </article>
  <article class="banda-foto" id="estructura">
    <figure class="bf-foto"><img src="${trat("malaga") ?? `${A}/mapas/malaga.webp`}" width="1600" height="900" alt="" loading="lazy"><figcaption>${T("Cinco<br>partes", "Five<br>parts")}</figcaption></figure>
    <div class="bf-texto">
      <p class="kicker">${T("Cómo se cuenta", "How it unfolds")}</p>
      <h2>${T("Del apagón al amanecer", "From blackout to dawn")}</h2>
      ${render(estructura)}
      <h3>${T("Las tres balizas", "The three beacons")}</h3>
      ${render(balizasTxt)}
      <h3>${T("Cómo usar esta guía", "How to use this guide")}</h3>
      <p>${T("Leela entera una vez antes de la primera sesión; después, en la mesa, trabajá con la pestaña del acto que toca y con las salas de la escena abierta en Foundry. Cada escena y cada sala tienen una casilla «Hecho»; <strong>La mesa</strong> lleva la Desesperación, el Peligro y las balizas de cada cazador. Todo queda guardado en este navegador y se puede exportar a un archivo.",
        "Read it all once before the first session; then, at the table, work from the tab of the current act and the rooms of the scene open in Foundry. Every scene and every room has a “Done” box; <strong>The table</strong> tracks Desperation, Danger and each hunter’s beacons. Everything is saved in this browser and can be exported to a file.")}</p>
    </div>
  </article>
</section>`;

/* ----------------------------------------------------- 3. credos y cazadores */
/** Los cinco Credos de Cazador 5ª: una banda por Credo, con el arquetipo de la crónica. */
const CREDOS = EN ? CREDOS_EN : CREDOS_ES;
const SETS_CREDO = Object.fromEntries((existe("content/arsenal.json") ? leerContenido("content/arsenal.json").sets ?? [] : []).map(x => [x.credo, x]));
const SETS = Object.fromEntries(Object.values(SETS_CREDO).map(x => [x.id, x.nombre]));
/** Camino probable de un arquetipo: el nombre sale de caminos.json (traducido) y la baliza entre paréntesis. */
const CAMINO = { mortal: T("Cazador mortal, con el Arsenal", "Mortal hunter, with the Arsenal") };
for (const c of leerContenido("content/caminos.json").caminos) if (ETIQ[c.baliza] && !CAMINO[c.baliza]) CAMINO[c.baliza] = `${c.nombre} (${ETIQ[c.baliza]})`;
const cazadores = `
<section class="credos" id="cazadores">
  <div class="credos-cab">
    <h2>${T("Los Credos y los cuatro cazadores", "The Creeds and the four hunters")}</h2>
    <p class="standfirst">${T("El Credo es cómo un cazador encara a su presa: su método, sus herramientas y su manera de mirar el mundo. En esta crónica, cuatro empleados de Somnia Biotech encarnan cuatro de los cinco Credos. Son arquetipos sugeridos: el nombre, la ficha y la historia los construye cada jugador. Lo que importa es el puesto que tenían en la clínica, porque de ahí sale lo que cada uno sabe, a quién conoce y por qué Somnia puede apretarlo.",
      "A Creed is how a hunter faces their prey: their method, their tools and their way of seeing the world. In this chronicle, four Somnia Biotech employees embody four of the five Creeds. They are suggested archetypes: each player builds the name, the sheet and the story. What matters is the job they held at the clinic, because that is where what each one knows, who they know and why Somnia can squeeze them comes from.")}</p>
  </div>
  ${CREDOS.map((c, i) => {
    const pj = PJS.find(p => p.credo === c.id);
    const set = SETS_CREDO[c.id];
    const img = trat(`credos/${c.id}`);
    return `
  <article class="credo${i % 2 ? " invertido" : ""}" id="credo-${c.id}">
    <figure class="credo-foto">${img ? `<img src="${img}" width="1600" height="900" alt="" loading="lazy">` : ""}<figcaption>${esc(c.titulo)}</figcaption></figure>
    <div class="credo-texto">
      <h3>${esc(c.nombre)}</h3>
      <p class="credo-frase">${esc(c.frase)}</p>
      <p>${esc(c.texto)}</p>
      <dl class="credo-datos">
        <dt>${T("Dados de Desesperación", "Desperation dice")}</dt><dd>${esc(c.desesperacion)}</dd>
        ${set ? `<dt>${T("Set del Arsenal", "Arsenal set")}</dt><dd><a href="#regla-el-arsenal-de-la-vigilia">${esc(set.nombre)}</a>${set.lema ? ` · <em>${esc(set.lema)}</em>` : ""}</dd>` : ""}
      </dl>
      ${pj ? `<div class="credo-pj" id="pj-${pj.id}"><span class="credo-pj-etiqueta">${T("En esta crónica", "In this chronicle")}</span><h4>${esc(pj.nombre)}</h4><p>${esc(pj.concepto)}.</p>${pj.caminoProbable ? `<p class="chica">${T("Camino probable", "Likely path")}: ${esc(CAMINO[pj.caminoProbable] ?? pj.caminoProbable)}.</p>` : ""}</div>` : `<div class="credo-pj vacio"><span class="credo-pj-etiqueta">${T("En esta crónica", "In this chronicle")}</span><p>${T(`Sin arquetipo propio. Si un jugador lo elige, el ${set ? esc(set.nombre) : "set"} está en el Arsenal y Somnia tiene una cuenta pendiente con cualquiera que mueva dinero.`,
        `No archetype of its own. If a player picks it, the ${set ? esc(set.nombre) : "set"} is in the Arsenal, and Somnia has a score to settle with anyone who moves money.`)}</p></div>`}
    </div>
  </article>`; }).join("")}
  <p class="credos-pie">${T("En el compendio de personajes del módulo hay una plantilla por arquetipo con cifras sugeridas, por si una mesa quiere empezar a jugar en diez minutos.",
    "The module’s character compendium has a template for each archetype with suggested numbers, in case a table wants to start playing in ten minutes.")}</p>
</section>`;

/* ----------------------------------------------------- 4. dramatis */
const dramatis = leerMd(path.join(RAIZ, "content/cronica/07-dramatis-personae.md"));
/** Diálogos por PNJ: bloques `## Nombre (...)` cuya `Ficha: @npc{id}` apunta al PNJ. */
const dialogos = {};
for (const bloque of dramatis.cuerpo.split(/^## /m).slice(1)) {
  const id = /@npc\{([a-z0-9-]+)\}/.exec(bloque)?.[1];
  if (!id) continue;
  const cuerpo = bloque.replace(/^[^\n]*\n/, "").replace(/^Ficha:[^\n]*\n/m, "").replace(/^### /gm, "#### ");
  dialogos[id] = render(cuerpo);
}
const pnjCard = (p, i) => {
  const retrato = trat(`pnj/${p.id}`) ?? (existe(`assets/retratos/${p.id}.webp`) ? `${A}/retratos/${p.id}.webp` : null);
  const desc = p.descripcion ?? "";
  return `
  <article class="banda-foto pnj${i % 2 ? " invertido" : ""}" id="pnj-${p.id}">
    <figure class="bf-foto alta">${retrato ? `<img src="${retrato}" width="900" height="1200" alt="" loading="lazy">` : ""}<figcaption>${esc(p.nombre)}</figcaption></figure>
    <div class="bf-texto">
      <p class="kicker">${TIPO[p.spcType] ?? esc(p.spcType)} · ${T("Salud", "Health")} ${p.salud ?? "–"} · ${T("Voluntad", "Willpower")} ${p.voluntad ?? "–"} · ${T("Dificultad", "Difficulty")} ${p.dificultadGeneral?.normal ?? 0} / ${p.dificultadGeneral?.fuerte ?? 0}</p>
      <h2>${esc(p.nombre)}</h2>
      <p class="frase">${esc(p.concepto)}.</p>
      ${desc}
      ${p.poderes ? `<h3>${T("Poderes", "Powers")}</h3>${p.poderes}` : ""}
      ${p.debilidades ? `<h3>${T("Debilidades", "Weaknesses")}</h3>${p.debilidades}` : ""}
      ${p.notas ? `<h3>${T("En la crónica", "In the chronicle")}</h3>${p.notas}` : ""}
      ${dialogos[p.id] ? `<h3>${T("Qué dice", "What they say")}</h3>${dialogos[p.id]}` : ""}
      <div class="reservas"><span>${T("Físico", "Physical")} ${p.estandar?.physical ?? "–"}</span><span>Social ${p.estandar?.social ?? "–"}</span><span>Mental ${p.estandar?.mental ?? "–"}</span>${Object.entries(p.excepcionales ?? {}).map(([k, v]) => `<span>${HAB[k] ?? k} ${v}</span>`).join("")}</div>
    </div>
  </article>`;
};
const dramatisHtml = `
<section class="bandas" id="dramatis">
  <div class="seccion-cab">
    <p class="kicker">${T("Dramatis personae", "Dramatis Personae")}</p>
    <h2>${T("Quién es cada uno", "Who is who")}</h2>
    <p class="standfirst">${T("Qué puede, qué le pesa y qué dice cuando habla. Las fichas de wod5e están en el compendio; las cifras de todos salvo Elías son sugeridas.",
      "What they can do, what weighs on them and what they say when they speak. The wod5e sheets are in the compendium; everyone’s numbers except Elías’s are suggestions.")}</p>
    <nav class="indice" aria-label="${T("Personajes", "Characters")}">${PNJS.map(p => `<a href="#pnj-${p.id}">${esc(p.nombre)}</a>`).join("")}</nav>
  </div>
  ${PNJS.map(pnjCard).join("")}
</section>`;

/* ------------------------------------------------------- 5. crónica */
const ACTOS = ["01-acto-1", "02-interludio", "03-interludio-monologo-de-elias", "04-acto-2", "05-acto-3", "06-epilogo"]
  .map(f => ({ f, ...leerMd(path.join(RAIZ, `content/cronica/${f}.md`)) }));
const pestanas = ACTOS.map((a, i) => {
  const corto = a.meta.nombre.replace(/\s[—-]\s.*$/, "").replace("El monólogo", "Monólogo");
  const largo = a.meta.nombre.replace(/^[^—-]*[—-]\s*/, "");
  return `<button type="button" class="tab${i === 0 ? " activa" : ""}" data-tab="${a.meta.id}"><span>${esc(corto)}</span><small>${esc(largo === a.meta.nombre ? "" : largo)}</small></button>`;
}).join("");
const IMAGEN_ACTO = { "acto-1": "escenas/somnia-planta-nueva", interludio: "escenas/piso-de-elias", "interludio-monologo-de-elias": "pnj/elias-roca", "acto-2": "escenas/convento-planta", "acto-3": "escenas/cripta", epilogo: "malaga" };
const paneles = ACTOS.map((a, i) => {
  const partes = partir(sinH1(a.cuerpo), sinH1(a.es.cuerpo), /^## /m, `cronica/${a.f}.md`);
  const intro = partes[0].b.trim();
  const escenas = partes.slice(1).map(({ b: bloque, es }) => {
    const titulo = bloque.split("\n")[0].trim();
    const clave = slug(es.split("\n")[0].trim());
    const id = `${a.meta.id}:${clave}`;
    return `<div class="banda" id="escena-${a.meta.id}-${clave}"><div class="banda-cab"><h3>${esc(titulo)}</h3>${hecho(id)}</div><div class="banda-cuerpo">${render(bloque.replace(/^[^\n]*\n/, ""))}</div></div>`;
  });
  const imgActo = trat(IMAGEN_ACTO[a.meta.id] ?? "");
  const [corto, largo] = a.meta.nombre.split(/\s[—-]\s/);
  return `<div class="panel${i === 0 ? " activa" : ""}" data-panel="${a.meta.id}" id="${a.meta.id}">
    <article class="banda-foto acto">
      <figure class="bf-foto">${imgActo ? `<img src="${imgActo}" width="1600" height="1200" alt="" loading="lazy">` : ""}<figcaption>${esc(corto)}</figcaption></figure>
      <div class="bf-texto"><p class="kicker">${esc(corto)}</p><h3 class="panel-titulo">${esc(largo ?? corto)}</h3>${intro ? render(intro) : ""}</div>
    </article>
    ${escenas.length ? escenas.join("") : `<div class="banda"><div class="banda-cab"><h3>${esc(a.meta.nombre)}</h3>${hecho(a.meta.id)}</div></div>`}
  </div>`;
}).join("");
const cronica = `
<section class="agenda" id="cronica">
  <div class="agenda-cab"><div><p class="kicker">${T("La crónica", "The chronicle")}</p><h2>${T("Acto por acto", "Act by act")}</h2><p class="standfirst">${T("Escena por escena. Marcá cada una cuando pase.", "Scene by scene. Check each one off as it happens.")}</p></div><p class="progreso" data-progreso="cronica" aria-live="polite"></p></div>
  <div class="agenda-grid"><div class="tabs" role="tablist">${pestanas}</div><div class="paneles">${paneles}</div></div>
</section>`;

/* --------------------------------------------------------- 6. salas */
const salasDocs = archivosMd(path.join(RAIZ, "content/salas")).map(f => ({ f, ...leerMd(f) }));
const ordenEscena = Object.fromEntries(PLANOS.map(p => [p.id, p.orden ?? 99]));
salasDocs.sort((a, b) => (ordenEscena[a.meta.escena] ?? 99) - (ordenEscena[b.meta.escena] ?? 99));
const escenasHtml = salasDocs.map(doc => {
  const esc_ = doc.meta.escena;
  const plano = PLANOS.find(p => p.id === esc_);
  const mapa = existe(`assets/mapas/${esc_}.webp`) ? `${A}/mapas/${esc_}.webp` : null;
  const sinSala = l => l.replace(/\s*\{sala:[^}]*\}\s*$/, "").trim();
  const salas = partir(doc.cuerpo, doc.es.cuerpo, /^# /m, path.relative(RAIZ, doc.f)).slice(1).map(({ b: bloque, es }) => {
    const lineas = bloque.split("\n");
    const titulo = sinSala(lineas[0]);
    let tokens = "";
    let i = 1;
    if (/^tokens:/.test(lineas[1] ?? "")) { tokens = lineas[1].replace(/^tokens:\s*/, ""); i = 2; }
    const clave = slug(sinSala(es.split("\n")[0]));
    const id = `${esc_}:${clave}`;
    return `<div class="banda sala" id="sala-${esc_}-${clave}"><div class="banda-cab"><h4>${esc(titulo)}</h4>${hecho(id)}</div><div class="banda-cuerpo">${tokensHtml(tokens)}${render(lineas.slice(i).join("\n"))}</div></div>`;
  });
  const tratado = trat(`escenas/${esc_}`);
  return `
  <article class="escena" id="escena-${esc_}">
    <div class="banda-foto${salasDocs.indexOf(doc) % 2 ? " invertido" : ""}">
      <figure class="bf-foto">${tratado ? `<img src="${tratado}" width="1600" height="1200" alt="" loading="lazy">` : ""}<figcaption><b>${esc(doc.meta.prefijo ?? "")}</b>${esc(doc.meta.nombre.replace(/^Málaga · /, ""))}</figcaption></figure>
      <div class="bf-texto">
        <p class="kicker">${T("Escena", "Scene")} ${esc(doc.meta.prefijo ?? "")}</p>
        <h3>${esc(doc.meta.nombre)}</h3>
        <p class="frase">${esc(doc.meta.intro ?? "")}</p>
        ${plano?.nota ? `<p class="nota" data-label="${T("La escena", "The scene")}">${esc(plano.nota)}</p>` : ""}
        ${mapa ? `<button type="button" class="cta" data-ampliar="${esc(doc.meta.nombre)}"><img class="oculta" src="${mapa}" width="${(plano?.ancho ?? 80) * 30}" height="${(plano?.alto ?? 60) * 30}" alt="${T("Mapa", "Map")}: ${esc(doc.meta.nombre)}" loading="lazy" hidden>${T("Ver el mapa", "See the map")} <span aria-hidden="true">→</span></button>` : ""}
      </div>
    </div>
    ${salas.join("")}
  </article>`;
}).join("");
const escenas = `
<section class="bandas" id="escenas">
  <div class="seccion-cab">
    <p class="kicker">${T("Las escenas", "The scenes")}</p>
    <h2>${T("Sala por sala", "Room by room")}</h2>
    <p class="standfirst">${T("Cada escena de Foundry, con sus salas numeradas como los pines del mapa. «Qué hay» es lo que se ve; «Qué pasa» lo que puede ocurrir; «Para el Narrador», lo que solo vos sabés. Los tokens listados son los que la escena trae colocados.",
      "Every Foundry scene, with its rooms numbered like the map pins. “What’s here” is what can be seen; “What happens”, what may occur; “For the Storyteller”, what only you know. The tokens listed are the ones the scene comes with.")}</p>
  <nav class="indice" aria-label="${T("Escenas", "Scenes")}">${salasDocs.map(d => `<a href="#escena-${d.meta.escena}"><b>${esc(d.meta.prefijo ?? "")}</b>${esc(d.meta.nombre)}</a>`).join("")}</nav>
  </div>
  ${escenasHtml}
</section>`;

/* --------------------------------------------------------- 7. Málaga */
const malagaDocs = archivosMd(path.join(RAIZ, "content/malaga")).map(f => ({ f, ...leerMd(f) })).sort(porOrden);
const malagaIntro = malagaDocs.find(d => d.meta.id === "malaga");
const lugares = malagaDocs.filter(d => d.meta.id !== "malaga");
const sectoresDocs = archivosMd(path.join(RAIZ, "content/sectores")).map(f => ({ f, ...leerMd(f) }));
const ordenSector = Object.fromEntries(SECTORES.map(s => [s.id, s.orden ?? 99]));
sectoresDocs.sort((a, b) => (ordenSector[a.meta.sector] ?? 99) - (ordenSector[b.meta.sector] ?? 99));
const conMapa = sectoresDocs.filter(d => existe(`assets/mapas/sectores/${d.meta.sector}.webp`));
const carrusel = `
<div class="carrusel" data-carrusel>
  <div class="carrusel-pista" tabindex="0" aria-label="${T("Mapas de las manzanas; usá las flechas del teclado", "Block maps; use the arrow keys")}">
    ${conMapa.map((d, i) => `<figure class="diapo" data-i="${i}"><button type="button" class="ampliar" data-ampliar="${esc(d.meta.nombre)}"><img src="${A}/mapas/sectores/${d.meta.sector}.webp" width="4000" height="3000" alt="${esc(d.meta.nombre)}" loading="lazy"><span class="lupa">${T("Ampliar", "Enlarge")}</span></button><figcaption><a href="#sector-${d.meta.sector}">${esc(d.meta.nombre)}</a><span>${esc(d.meta.intro ?? "")}</span></figcaption></figure>`).join("")}
  </div>
  <div class="carrusel-mandos">
    <button type="button" data-anterior aria-label="${T("Mapa anterior", "Previous map")}">◀</button>
    <span class="carrusel-pos" aria-live="polite">1 / ${conMapa.length}</span>
    <button type="button" data-siguiente aria-label="${T("Mapa siguiente", "Next map")}">▶</button>
  </div>
  <div class="carrusel-miniaturas" role="tablist" aria-label="${T("Elegir mapa", "Choose a map")}">
    ${conMapa.map((d, i) => `<button type="button" role="tab" data-ir="${i}" aria-label="${esc(d.meta.nombre)}"${i === 0 ? ' aria-selected="true"' : ""}><img src="${A}/mapas/sectores/${d.meta.sector}.webp" width="4000" height="3000" alt="" loading="lazy"></button>`).join("")}
  </div>
</div>`;
const sectoresHtml = sectoresDocs.map(d => {
  const lineas = sinH1(d.cuerpo).split("\n");
  let tokens = "", i = 0;
  while (i < lineas.length && !lineas[i].trim()) i++;
  if (/^tokens:/.test(lineas[i] ?? "")) { tokens = lineas[i].replace(/^tokens:\s*/, ""); i++; }
  const veh = VEHS.filter(v => v.sector === d.meta.sector);
  const id = `sector:${d.meta.sector}`;
  return `<div class="banda sala" id="sector-${d.meta.sector}"><div class="banda-cab"><h4>${esc(d.meta.nombre)}</h4>${hecho(id, T("Visitada", "Visited"))}</div>
    <div class="banda-cuerpo"><p class="intro-escena">${esc(d.meta.intro ?? "")}</p>${tokensHtml(tokens)}
    ${veh.length ? `<p class="tokens"><span>${T("Vehículos", "Vehicles")}</span>${veh.map(v => `<a class="chip" href="#veh-${v.id}">${esc(v.nombre)}${v.oculto ? T(" · oculto", " · hidden") : ""}</a>`).join("")}</p>` : ""}
    ${render(lineas.slice(i).join("\n"))}</div></div>`;
}).join("");
const lugaresHtml = lugares.map(d => {
  const poi = POIS.find(p => p.id === d.meta.id);
  return `<div class="banda sala" id="lugar-${d.meta.id}"><div class="banda-cab"><h4>${esc(d.meta.nombre)}</h4>${poi?.direccion ? `<span class="direccion">${esc(poi.direccion)}${poi.ficticio ? T(" · ficticio", " · fictional") : ""}</span>` : ""}</div><div class="banda-cuerpo">${render(d.cuerpo.replace(/^## /gm, "##### "))}</div></div>`;
}).join("");
const vehiculosHtml = VEHS.length ? `<h3>${T("Vehículos", "Vehicles")}</h3><div class="vehiculos">${VEHS.map(v => `<div class="veh" id="veh-${v.id}">${existe(`assets/tokens/vehiculos/${v.id}.webp`) ? `<img src="${A}/tokens/vehiculos/${v.id}.webp" width="400" height="800" alt="" loading="lazy">` : ""}<div><h4>${esc(v.nombre)}</h4>${v.descripcion ?? ""}<p class="chica">${T("Plazas", "Seats")} ${v.plazas} · ${T("Estructura", "Structure")} ${v.estructura} · ${T("Maniobra", "Handling")} ${v.maniobra >= 0 ? "+" : ""}${v.maniobra ?? 0} · ${T("Blindaje", "Armor")} ${v.blindaje ?? 0} · ${esc(v.velocidad ?? "normal")}${v.duenio ? ` · ${esc(v.duenio)}` : ""}</p>${v.notas ? `<div class="chica">${v.notas}</div>` : ""}</div></div>`).join("")}</div>` : "";
const malaga = `
<section class="pagina ancha" id="malaga">
  <p class="kicker">Málaga</p>
  <h2>${T("El tablero de la Vigilia", "The board of the Vigil")}</h2>
  <div class="cuerpo">${malagaIntro ? render(sinH1(malagaIntro.cuerpo).replace(/^## /gm, "### ")) : ""}</div>
  <h3>${T("Las manzanas", "The blocks")}</h3>
  ${carrusel}
  <h3>${T("Manzana por manzana", "Block by block")}</h3>
  <nav class="indice" aria-label="${T("Manzanas", "Blocks")}">${sectoresDocs.map(d => `<a href="#sector-${d.meta.sector}">${esc(d.meta.nombre.replace(/^Málaga · /, ""))}</a>`).join("")}</nav>
  ${sectoresHtml}
  <h3>${T("Lugares", "Places")}</h3>
  <nav class="indice" aria-label="${T("Lugares", "Places")}">${lugares.map(d => `<a href="#lugar-${d.meta.id}">${esc(d.meta.nombre)}</a>`).join("")}</nav>
  ${lugaresHtml}
  ${vehiculosHtml}
</section>`;

/* ------------------------------------------- 8. pantalla y reglas */
const pantalla = leerMd(path.join(RAIZ, "content/cronica/08-pantalla-del-narrador.md"));
const pantallaHtml = `
<section class="pagina" id="pantalla">
  <p class="kicker">${T("En la mesa", "At the table")}</p>
  <h2>${T("Pantalla del Narrador", "Storyteller Screen")}</h2>
  <div class="cuerpo">${render(sinH1(pantalla.cuerpo).replace(/^## /gm, "### ").replace(/^### (.*)$/gm, (m, t) => `### ${t}`))}</div>
</section>`;
const reglasDocs = archivosMd(path.join(RAIZ, "content/reglas")).map(f => ({ f, ...leerMd(f) })).sort(porOrden);
const reglasHtml = `
<section class="pagina" id="reglas">
  <p class="kicker">${T("Apéndice", "Appendix")}</p>
  <h2>${T("Reglas caseras", "House rules")}</h2>
  <div class="cuerpo"><p>${T("Los tres caminos, los injertos, el Arsenal y las persecuciones, tal como están en los journals del módulo. Lo que el jugador puede leer está marcado en Foundry; acá está todo.",
    "The three paths, the grafts, the Arsenal and the chases, just as they appear in the module’s journals. What players may read is marked in Foundry; here is everything.")}</p></div>
  ${reglasDocs.map(d => `<details class="regla" id="regla-${d.meta.id}"><summary><h3>${esc(d.meta.nombre)}</h3></summary><div class="cuerpo">${render(sinH1(d.cuerpo).replace(/^## /gm, "### ").replace(/^### (.*)$/gm, "### $1"))}</div></details>`).join("")}
</section>`;

/* --------------------------------------------------------- 9. mesa */
const MASMENOS = `<button type="button" data-menos aria-label="${T("Bajar", "Down")}">−</button><b>0</b><button type="button" data-mas aria-label="${T("Subir", "Up")}">+</button>`;
const mesa = `
<aside class="mesa" id="mesa" role="dialog" aria-labelledby="mesa-titulo" hidden>
  <div class="mesa-cab"><h2 id="mesa-titulo">${T("La mesa", "The table")}</h2><button type="button" data-cerrar-mesa aria-label="${T("Cerrar", "Close")}">${T("Cerrar", "Close")}</button></div>
  <div class="mesa-cuerpo">
    <div class="contador" data-contador="desesperacion"><span>${T("Desesperación", "Desperation")}</span>${MASMENOS}</div>
    <div class="contador" data-contador="peligro"><span>${T("Peligro", "Danger")}</span>${MASMENOS}</div>
    <h3>${T("Balizas", "Beacons")}</h3>
    ${PJS.map(pj => `<div class="balizas-pj"><span class="quien">${esc(pj.nombre)}</span>${["fe", "metodo", "carne"].map(b => `<div class="contador chico ${b}" data-contador="baliza:${pj.id}:${b}"><span>${ETIQ[b]}</span>${MASMENOS}</div>`).join("")}</div>`).join("")}
    <h3>${T("Avance", "Progress")}</h3>
    <p class="progreso" data-progreso="todo" aria-live="polite"></p>
    <h3>${T("Notas de la sesión", "Session notes")}</h3>
    <label class="etiqueta-notas" for="notas-sesion">${T("Lo que pasó, lo pendiente, a quién vieron", "What happened, what’s pending, who they saw")}</label><textarea id="notas-sesion" name="notas-sesion" data-notas="sesion" rows="8" autocomplete="off" placeholder="${T("Ej.: la célula se llevó los cuadernos; Marcos vio al Guardia…", "E.g.: the cell took the notebooks; Marcos saw the Guard…")}"></textarea>
    <div class="mesa-acciones"><button type="button" data-exportar>${T("Exportar", "Export")}</button><label class="boton">${T("Importar", "Import")}<input type="file" accept="application/json" data-importar hidden></label><button type="button" data-reiniciar>${T("Reiniciar", "Reset")}</button></div>
  </div>
</aside>`;

/* --------------------------------------------------------- 10. pie legal */
/** El logo del Dark Pack lo exige el acuerdo (procedencia en assets/legal/LEEME.md). */
const DARK_PACK = "https://www.paradoxinteractive.com/games/world-of-darkness/community/dark-pack-agreement";
if (!existe("assets/legal/dark-pack-logo.webp")) { console.error("✗ falta assets/legal/dark-pack-logo.webp (el acuerdo del Dark Pack lo exige)"); process.exit(1); }
const LOGO_DARK_PACK = `<a class="pie-logo" href="${DARK_PACK}"><img src="${A}/legal/dark-pack-logo.webp" alt="Dark Pack" width="595" height="600"></a>`;
const LEGAL = T("Del Velo a la Vigilia es material fan y no oficial de World of Darkness, publicado bajo el Dark Pack. Partes de estos materiales son copyright y marcas registradas de Paradox Interactive AB, y se usan con permiso. Todos los derechos reservados. Más información en worldofdarkness.com.",
  "From Veil to Vigil is fan-made, unofficial World of Darkness material, published under the Dark Pack.");
/** El texto en inglés, literal, como lo pide el acuerdo del Dark Pack: va siempre, también en castellano. */
const LEGAL_EN = ["Portions of the materials are the copyrights and trademarks of Paradox Interactive AB, and are used with permission. All rights reserved. For more information please visit worldofdarkness.com.",
  "This is not official World of Darkness material."];
const CREDITOS = T("Es gratuito: un módulo para Foundry VTT sobre el sistema wod5e. Todo el arte (retratos, mapas, tokens, tiles, fotos de los Credos, portada) se generó con IA, con el modelo de imágenes Gemini de Google, y la música, con Lyria (Google); no hay arte de Paradox ni de White Wolf, y el único logo oficial es el del Dark Pack, como lo pide el acuerdo. Mapas de calle con datos de OpenStreetMap (© colaboradores de OpenStreetMap, ODbL). La edición en castellano de Cazador: La Venganza es de Nosolorol. Fuentes Fraunces, IBM Plex Sans e IBM Plex Mono (OFL).",
  "It is free: a module for Foundry VTT on the wod5e system. All the art (portraits, maps, tokens, tiles, Creed photos, cover) was generated with AI, using Google’s Gemini image model, and the music with Lyria (Google); there is no Paradox or White Wolf art, and the only official logo is the Dark Pack one, as the agreement requires. Street maps use OpenStreetMap data (© OpenStreetMap contributors, ODbL). Fonts: Fraunces, IBM Plex Sans and IBM Plex Mono (OFL).");
const pie = `<footer class="pie">${LOGO_DARK_PACK}<div class="pie-texto"><p>${esc(LEGAL)}</p>${LEGAL_EN.map(t => `<p${EN ? "" : ' lang="en"'}>${esc(t)}</p>`).join("")}<p>${esc(CREDITOS)}</p><p><a href="${OTRA.href}" hreflang="${OTRA.lang}" lang="${OTRA.lang}" data-idioma>${OTRA.largo}</a></p></div></footer>`;

/* --------------------------------------------------------------- HTML */
const html = `<!doctype html>
<html lang="${EN ? "en" : "es"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${T("Del Velo a la Vigilia — Guía del Narrador", "From Veil to Vigil — Storyteller’s Guide")}</title>
<meta name="description" content="${T("La crónica Somnia Biotech para Cazador: La Venganza 5ª edición, completa y con seguimiento de la partida. Material fan, no oficial.", "The Somnia Biotech chronicle for Hunter: The Reckoning 5th edition, complete and with game tracking. Fan-made, unofficial.")}">
<meta name="theme-color" content="#070707">
<link rel="alternate" hreflang="${OTRA.lang}" href="${OTRA.href}">
<!-- Sin preload de fuentes: con crossorigin falla desde file://, y sin él el navegador las carga dos veces. -->
<link rel="stylesheet" href="guia.css">
</head>
<body>
<a class="saltar" href="#vision">${T("Saltar al contenido", "Skip to content")}</a>
${cabecera}
<nav class="barra" aria-label="${T("Navegación fija", "Sticky navigation")}" data-barra>
  <a class="barra-logo" href="#inicio" aria-label="${T("Volver a la portada", "Back to the cover")}">VV</a>
  <div class="barra-links">${T(`<a href="#cronica">Crónica</a><a href="#cazadores">Credos</a><a href="#dramatis">Dramatis</a><a href="#escenas">Escenas</a><a href="#malaga">Málaga</a><a href="#pantalla">Pantalla</a><a href="#reglas">Reglas</a>`,
    `<a href="#cronica">Chronicle</a><a href="#cazadores">Creeds</a><a href="#dramatis">Dramatis</a><a href="#escenas">Scenes</a><a href="#malaga">Málaga</a><a href="#pantalla">Screen</a><a href="#reglas">Rules</a>`)}</div>
  <form class="buscar" role="search" data-buscar><label for="buscar" class="visualmente-oculto">${T("Ir a una sala, un personaje o un lugar", "Go to a room, a character or a place")}</label><input id="buscar" name="buscar" type="search" list="destinos" placeholder="${T("Ir a… (sala, PNJ, lugar)", "Go to… (room, NPC, place)")}" autocomplete="off" spellcheck="false"><datalist id="destinos"></datalist></form>
  <button class="t-accion" type="button" data-abrir-mesa>${T("La mesa", "The table")}</button>
</nav>
<main id="contenido">
${intro}
${cazadores}
${dramatisHtml}
${cronica}
${escenas}
${malaga}
${pantallaHtml}
${reglasHtml}
</main>
${pie}
${mesa}
<button type="button" class="arriba" data-arriba hidden aria-label="${T("Volver arriba", "Back to top")}">▲</button>
<dialog class="visor" data-visor><div class="visor-cab"><span data-visor-titulo></span><button type="button" data-visor-cerrar>${T("Cerrar", "Close")}</button></div><div class="visor-cuerpo"><img src="" alt=""></div></dialog>
<script src="guia.js"></script>
</body>
</html>
`;
/** Reduce la imagen (magick, cacheado por hash) y la devuelve como data URI. */
function dataUri(rel) {
  const abs = path.join(RAIZ, rel);
  const carpeta = Object.keys(ANCHO).sort((a, b) => b.length - a.length).find(k => rel.startsWith(`assets/${k}/`));
  const ancho = carpeta ? ANCHO[carpeta] : 1200;
  fs.mkdirSync(CACHE, { recursive: true });
  const clave = crypto.createHash("md5").update(`${rel}:${ancho}:${fs.statSync(abs).mtimeMs}`).digest("hex").slice(0, 12);
  const out = path.join(CACHE, `${path.basename(rel, path.extname(rel))}-${clave}.webp`);
  if (!fs.existsSync(out)) execFileSync("magick", [abs, "-resize", `${ancho}x${ancho}>`, "-quality", "78", "-define", "webp:method=4", out], { stdio: "pipe" });
  return `data:image/webp;base64,${fs.readFileSync(out).toString("base64")}`;
}
function embeber(html) {
  let css = fs.readFileSync(path.join(RAIZ, "guia/guia.css"), "utf8");
  css = css.replace(/url\(fonts\/([^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${fs.readFileSync(path.join(RAIZ, "guia/fonts", f)).toString("base64")})`);
  const js = fs.readFileSync(path.join(RAIZ, "guia/guia.js"), "utf8");
  html = html.replace('<link rel="stylesheet" href="guia.css">', `<style>\n${css}\n</style>`);
  html = html.replace('<script src="guia.js"></script>', `<script>\n${js.replace(/<\/script/g, "<\\/script")}\n</script>`);
  const vistas = new Map();
  html = html.replace(/src="\.\.\/(assets\/[^"]+)"/g, (_, rel) => {
    if (!vistas.has(rel)) vistas.set(rel, dataUri(rel));
    return `src="${vistas.get(rel)}"`;
  });
  return html;
}
/**
 * Los dos idiomas en cada archivo. Cada pasada deja su página sola en cache/guia/solo-<idioma>.html;
 * cuando están las dos, guia/index.html (castellano) y guia/narrator-guide.html (inglés) llevan su
 * idioma a la vista y el otro en un <template>, que el arranque cambia con ?idioma=. Así el botón de
 * idioma funciona aunque se abra un solo archivo (un navegador aislado sólo ve el archivo abierto).
 * Cada imagen va una sola vez: la primera con su src y data-k; las demás, y las del <template>,
 * sólo con data-k, y el arranque les copia el src.
 */
function fusionar() {
  const solo = l => path.join(CACHE, `solo-${l}.html`);
  if (!fs.existsSync(solo("es")) || !fs.existsSync(solo("en"))) return false;
  const partes = l => {
    const h = fs.readFileSync(solo(l), "utf8");
    const i = h.indexOf("<body>\n") + 7, j = h.lastIndexOf("<script>\n"), k = h.lastIndexOf("</body>");
    const titulo = h.match(/<title>([^<]*)<\/title>/)[1], desc = h.match(/<meta name="description" content="([^"]*)">/)[1];
    return { cabeza: h.slice(0, i), cuerpo: h.slice(i, j), script: h.slice(j, k), cola: h.slice(k), titulo, desc };
  };
  const p = { es: partes("es"), en: partes("en") };
  for (const [l, otro] of [["es", "en"], ["en", "es"]]) {
    const claves = new Map(), vistas = new Set();
    const clave = uri => { if (!claves.has(uri)) claves.set(uri, String(claves.size)); return claves.get(uri); };
    const cuerpo = p[l].cuerpo.replace(/src="(data:[^"]+)"/g, (_, uri) => {
      const k = clave(uri);
      if (vistas.has(k)) return `data-k="${k}"`;
      vistas.add(k); return `src="${uri}" data-k="${k}"`;
    });
    const plantilla = p[otro].cuerpo.replace(/src="(data:[^"]+)"/g, (_, uri) => `data-k="${clave(uri)}"`);
    const arranque = `<script>
/* Arranque: ?idioma= pone el otro idioma (el <template>) en lugar de éste, antes de guia.js; y completa las imágenes repetidas. */
(() => {
  const mapa = new Map([...document.querySelectorAll("img[data-k][src]")].map(i => [i.dataset.k, i.getAttribute("src")]));
  const llenar = raiz => { for (const img of raiz.querySelectorAll("img[data-k]:not([src])")) { const u = mapa.get(img.dataset.k); if (u) img.src = u; } };
  const otro = document.getElementById("dvv-otro");
  if (new URLSearchParams(location.search).get("idioma") === otro.dataset.lang) {
    const frag = otro.content; llenar(frag);
    for (const n of [...document.body.childNodes]) if (n !== otro && n.nodeName !== "SCRIPT") n.remove();
    document.body.insertBefore(frag, otro);
    document.documentElement.lang = otro.dataset.lang;
    document.title = otro.dataset.titulo;
    document.querySelector('meta[name="description"]')?.setAttribute("content", otro.dataset.desc);
  } else llenar(document);
  otro.remove();
})();
</script>
`;
    const cabeza = p[l].cabeza.replace(/^<html lang="(\w+)">/m, '<html lang="$1" data-bilingue>');
    const html = `${cabeza}${cuerpo}<template id="dvv-otro" data-lang="${otro}" data-titulo="${p[otro].titulo.replace(/"/g, "&quot;")}" data-desc="${p[otro].desc}">\n${plantilla}</template>\n${arranque}${p[l].script}${p[l].cola}`;
    const destino = path.join(RAIZ, "guia", ARCHIVO[l]);
    fs.writeFileSync(destino, html);
    console.log(`✓ ${path.relative(RAIZ, destino)} (${Math.round(fs.statSync(destino).size / 1024)} KB, autocontenido, los dos idiomas): ${claves.size} imágenes únicas`);
  }
  return true;
}

fs.mkdirSync(path.dirname(SALIDA), { recursive: true });
if (ENLAZADO) fs.writeFileSync(SALIDA, html);
else {
  fs.mkdirSync(CACHE, { recursive: true });
  const solo = path.join(CACHE, `solo-${EN ? "en" : "es"}.html`);
  fs.writeFileSync(solo, embeber(html));
  // Hasta que esté la otra pasada, la página sola (sin cambio de idioma dentro del archivo).
  if (!fusionar()) fs.copyFileSync(solo, SALIDA);
}
const kb = Math.round(fs.statSync(SALIDA).size / 1024);
console.log(`✓ ${path.relative(RAIZ, SALIDA)} (${kb} KB${ENLAZADO ? ", enlazado" : ", autocontenido"}): ${PJS.length} cazadores, ${PNJS.length} PNJs, ${ACTOS.length} partes, ${salasDocs.length} escenas, ${sectoresDocs.length} manzanas, ${lugares.length} lugares, ${reglasDocs.length} reglas`);
const falta = resumenFaltantes();
if (falta) {
  const partes = [];
  if (falta.md.length) partes.push(`${falta.md.length} de ${falta.totales.md} .md`);
  if (falta.json.length) partes.push(`${falta.json.length} de ${falta.totales.json} .json`);
  if (falta.entidades.length) partes.push(`${falta.entidades.length} entidades`);
  if (partes.length) console.warn(`aviso: van en castellano por falta de traducción: ${partes.join(", ")} (content/en/)`);
  for (const m of falta.estructura) console.warn(`aviso: ${m}`);
}
