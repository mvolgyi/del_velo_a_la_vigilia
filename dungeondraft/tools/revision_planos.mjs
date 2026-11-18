#!/usr/bin/env node
/**
 * Hoja de revisión de un plano rediseñado (dungeondraft/planos-v2/*.json): planta de arquitecto
 * con las salas rotuladas con su clave del texto (A1, B7…), los muros EXACTOS que recibe Foundry
 * (derivarMuros de tools/planos.mjs), puertas por tipo, muebles fijos y móviles, luces, regiones de
 * transición y los recorridos y notas de diseño del bloque `_revision`.
 *
 * Solo para revisar el diseño: lleva texto y nunca se usa como fondo de escena.
 *
 * Campos extra del plano que solo leen esta hoja y el vestido de DD (construir-contenido los ignora):
 *   _exterior: [{ tipo, x, y, w, h, nombre? }]   calle · vereda · callejon · vecino · patio · roca · tierra
 *   _revision: { rutas: [{ nombre, color?, puntos: [[x,y],…] }], notas: [{ x, y, texto }] }
 *   habitaciones[].nivel: texto corto («−1,2 m») para desniveles
 *
 * Uso: node dungeondraft/tools/revision_planos.mjs [--solo <id>] [--salida dir]
 */
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { derivarMuros, normalizar, esMovil } from "../../tools/planos.mjs";

const RAIZ = path.resolve(import.meta.dirname, "../..");
const ENTRADA = path.join(RAIZ, "dungeondraft/planos-v2");
const argv = process.argv.slice(2);
const opt = k => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null; };
const SALIDA = opt("--salida") ?? path.join(ENTRADA, "revision");
const SOLO = opt("--solo");

const E = 14;                 // px por pie en la hoja
const LEYENDA = 520;          // ancho del panel lateral
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

const PISO = {
  linoleo: "#d5dade", baldosa: "#e3e3dc", azulejo: "#e4ecee", terrazo: "#d6d0c2", moqueta: "#a9b1ba",
  tecnico: "#c9ced2", hormigon: "#c4c3bd", parquet: "#d9c39f", piedra: "#cfc8b8", iglesia: "#e1dbcd",
  "piedra-humeda": "#b7b8b0", tierra: "#c9b394", grava: "#d3cdbf"
};
const EXTERIOR = {
  calle: "#5d6166", vereda: "#9a9c98", callejon: "#74787c", vecino: "#3b3d40", patio: "#b8c4a8",
  roca: "#4a4744", tierra: "#8a7a62", jardin: "#9fb08c"
};
const PUERTA = { muro: "#111", puerta: "#d9731a", secreta: "#8b3fb8", "puerta-vidrio": "#1aa3c9", vidrio: "#7cc7e0" };

/** Claves de sala desde content/salas/<id>.md: «# A1. Nombre {sala: Nombre}». */
function claves(id) {
  const f = path.join(RAIZ, "content/salas", `${id}.md`);
  const out = {};
  if (!fs.existsSync(f)) return out;
  for (const l of fs.readFileSync(f, "utf8").split("\n")) {
    const m = l.match(/^#\s+([A-Z]\d+)\.\s.*\{sala:\s*([^}]+)\}/);
    if (m) out[m[2].trim()] = m[1];
  }
  return out;
}

function hoja(planoCrudo) {
  const plano = normalizar(planoCrudo);
  const W = plano.ancho * E, H = plano.alto * E;
  const k = claves(plano.id);
  const o = [];
  const t = (x, y, s, { size = 13, fill = "#111", anchor = "middle", weight = 400, halo = true } = {}) =>
    o.push(`<text x="${x}" y="${y}" font-size="${size}" font-family="DejaVu Sans, sans-serif" text-anchor="${anchor}" font-weight="${weight}" fill="${fill}"` +
      (halo ? ` stroke="#fff" stroke-width="3" paint-order="stroke"` : "") + `>${esc(s)}</text>`);

  o.push(`<rect width="${W + LEYENDA}" height="${Math.max(H, 400)}" fill="#f4f2ed"/>`);
  o.push(`<rect width="${W}" height="${H}" fill="#e9e6df"/>`);
  for (const z of plano._exterior ?? []) {
    o.push(`<rect x="${z.x * E}" y="${z.y * E}" width="${z.w * E}" height="${z.h * E}" fill="${EXTERIOR[z.tipo] ?? "#888"}"/>`);
  }
  for (const h of plano.habitaciones) {
    o.push(`<rect x="${h.x * E}" y="${h.y * E}" width="${h.w * E}" height="${h.h * E}" fill="${PISO[h.piso] ?? "#ddd"}"/>`);
  }
  // grid de 5 pies
  for (let x = 0; x <= plano.ancho; x += 5) o.push(`<line x1="${x * E}" y1="0" x2="${x * E}" y2="${H}" stroke="#000" stroke-opacity="${x % 10 ? 0.06 : 0.12}"/>`);
  for (let y = 0; y <= plano.alto; y += 5) o.push(`<line x1="0" y1="${y * E}" x2="${W}" y2="${y * E}" stroke="#000" stroke-opacity="${y % 10 ? 0.06 : 0.12}"/>`);
  for (const z of plano._exterior ?? []) if (z.nombre) t((z.x + z.w / 2) * E, (z.y + z.h / 2) * E + 4, z.nombre, { size: 12, fill: "#fff", halo: false });

  // muebles
  for (const m of plano.muebles ?? []) {
    const movil = esMovil(m);
    o.push(`<rect x="${m.x * E}" y="${m.y * E}" width="${m.w * E}" height="${m.h * E}" fill="${movil ? "none" : "#8d8a83"}" fill-opacity="0.55" stroke="#333" stroke-width="1.2"${movil ? ` stroke-dasharray="5 3"` : ""}/>`);
    if (m.tipo === "escalera" && m.hacia) {
      const cx = (m.x + m.w / 2) * E, cy = (m.y + m.h / 2) * E, d = { n: [0, -1], s: [0, 1], e: [1, 0], o: [-1, 0] }[m.hacia];
      o.push(`<line x1="${cx - d[0] * 18}" y1="${cy - d[1] * 18}" x2="${cx + d[0] * 18}" y2="${cy + d[1] * 18}" stroke="#222" stroke-width="2" marker-end="url(#flecha)"/>`);
    }
    const etiqueta = m.etiqueta ?? (m.w * m.h >= 6 ? m.tipo : "");
    if (etiqueta) t((m.x + m.w / 2) * E, (m.y + m.h / 2) * E + 4, etiqueta, { size: 10, fill: "#222" });
  }

  // muros reales
  for (const mu of derivarMuros(planoCrudo)) {
    const [x1, y1, x2, y2] = mu.c.map(v => v / 30 * E);
    const tipo = mu._tipo;
    const ancho = tipo === "muro" ? 5 : 6;
    o.push(`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${PUERTA[tipo]}" stroke-width="${ancho}" stroke-linecap="${tipo === "muro" ? "square" : "butt"}"${tipo === "secreta" ? ` stroke-dasharray="6 4"` : ""}/>`);
    if (mu.door && mu.ds === 2) { o.push(`<circle cx="${(x1 + x2) / 2}" cy="${(y1 + y2) / 2}" r="6" fill="#b91c1c" stroke="#fff" stroke-width="1.5"/>`); }
  }

  // regiones
  for (const r of plano.regiones ?? []) {
    o.push(`<rect x="${r.x * E}" y="${r.y * E}" width="${r.w * E}" height="${r.h * E}" fill="${r.color ?? "#2f7f8c"}" fill-opacity="0.28" stroke="${r.color ?? "#2f7f8c"}" stroke-width="2"/>`);
    t((r.x + r.w / 2) * E, (r.y + r.h / 2) * E + 4, r.llegada ? "↘" : "⇢", { size: 16, fill: r.color ?? "#2f7f8c" });
  }
  // luces
  for (const l of plano.luces ?? []) {
    o.push(`<circle cx="${l.x * E}" cy="${l.y * E}" r="7" fill="#ffd42a" stroke="#7a5d00" stroke-width="1.5"/>`);
  }
  // rutas
  for (const ruta of plano._revision?.rutas ?? []) {
    const pts = ruta.puntos.map(([x, y]) => `${x * E},${y * E}`).join(" ");
    o.push(`<polyline points="${pts}" fill="none" stroke="${ruta.color ?? "#c4122f"}" stroke-width="3.5" stroke-opacity="0.8" stroke-dasharray="10 5" marker-end="url(#flecha-${(ruta.color ?? "#c4122f").slice(1)})"/>`);
  }
  // salas: clave + nombre (+ nivel)
  for (const h of plano.habitaciones) {
    if (h.sinRotulo) continue;
    const cx = (h.x + h.w / 2) * E, cy = (h.y + h.h / 2) * E;
    const clave = k[h.nombre] ? `${k[h.nombre]} ` : "";
    t(cx, cy - 2, `${clave}${h.nombre}`, { size: h.w < 10 ? 10 : 13, weight: 700 });
    if (h.nivel) t(cx, cy + 14, h.nivel, { size: 11, fill: "#7a1a1a" });
  }
  // notas numeradas
  const notas = plano._revision?.notas ?? [];
  notas.forEach((n, i) => {
    o.push(`<circle cx="${n.x * E}" cy="${n.y * E}" r="10" fill="#1d4ed8" stroke="#fff" stroke-width="2"/>`);
    t(n.x * E, n.y * E + 4, String(i + 1), { size: 11, fill: "#fff", weight: 700, halo: false });
  });

  // panel lateral
  let y = 28;
  const L = W + 20;
  const linea = (s, opts = {}) => { t(L, y, s, { anchor: "start", halo: false, ...opts }); y += (opts.size ?? 13) + 7; };
  const envolver = (s, n = 62) => { const out = []; let cur = ""; for (const w of s.split(" ")) { if ((cur + " " + w).trim().length > n) { out.push(cur); cur = w; } else cur = (cur + " " + w).trim(); } if (cur) out.push(cur); return out; };
  linea(`${plano.id}  ·  ${plano.ancho}×${plano.alto} pies`, { size: 16, weight: 700 });
  linea(plano.nombre ?? "", { size: 12, fill: "#555" });
  y += 6;
  for (const [c, n] of [["#111", "muro"], [PUERTA.puerta, "puerta (punto rojo: trabada)"], [PUERTA["puerta-vidrio"], "puerta de vidrio"], [PUERTA.vidrio, "vidrio fijo"], [PUERTA.secreta, "puerta secreta"]]) {
    o.push(`<line x1="${L}" y1="${y - 4}" x2="${L + 28}" y2="${y - 4}" stroke="${c}" stroke-width="6"/>`); t(L + 36, y, n, { anchor: "start", halo: false, size: 12 }); y += 18;
  }
  o.push(`<rect x="${L}" y="${y - 12}" width="28" height="12" fill="#8d8a83" fill-opacity="0.55" stroke="#333"/>`); t(L + 36, y, "mueble fijo (pintado)", { anchor: "start", halo: false, size: 12 }); y += 18;
  o.push(`<rect x="${L}" y="${y - 12}" width="28" height="12" fill="none" stroke="#333" stroke-dasharray="5 3"/>`); t(L + 36, y, "móvil (tile de Foundry)", { anchor: "start", halo: false, size: 12 }); y += 18;
  o.push(`<circle cx="${L + 14}" cy="${y - 5}" r="6" fill="#ffd42a" stroke="#7a5d00"/>`); t(L + 36, y, "luz de Foundry", { anchor: "start", halo: false, size: 12 }); y += 18;
  o.push(`<rect x="${L}" y="${y - 12}" width="28" height="12" fill="#2f7f8c" fill-opacity="0.3" stroke="#2f7f8c"/>`); t(L + 36, y, "región de transición", { anchor: "start", halo: false, size: 12 }); y += 24;
  for (const ruta of plano._revision?.rutas ?? []) {
    o.push(`<line x1="${L}" y1="${y - 4}" x2="${L + 28}" y2="${y - 4}" stroke="${ruta.color ?? "#c4122f"}" stroke-width="3.5" stroke-dasharray="10 5"/>`);
    for (const [i, s] of envolver(ruta.nombre, 56).entries()) { t(L + 36, y, s, { anchor: "start", halo: false, size: 12, weight: i ? 400 : 600 }); y += 16; }
    y += 2;
  }
  y += 6;
  notas.forEach((n, i) => {
    for (const [j, s] of envolver(`${i + 1}. ${n.texto}`).entries()) { t(L + (j ? 18 : 0), y, s, { anchor: "start", halo: false, size: 12 }); y += 16; }
    y += 3;
  });
  for (const r of plano.regiones ?? []) {
    for (const s of envolver(`${r.llegada ? "↘" : "⇢"} ${r.nombre} → ${r.destino}`)) { t(L, y, s, { anchor: "start", halo: false, size: 11, fill: "#2f5f6c" }); y += 15; }
  }

  const alto = Math.max(H, y + 20);
  const defs = `<defs>${["#c4122f", "#1d4ed8", "#0a7d3b", "#b45309", "#7c3aed", "#222"].map(c =>
    `<marker id="flecha-${c.slice(1)}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="${c}"/></marker>`).join("")}` +
    `<marker id="flecha" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#222"/></marker></defs>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W + LEYENDA}" height="${alto}">${defs}${o.join("")}</svg>`;
}

const planos = fs.readdirSync(ENTRADA).filter(f => f.endsWith(".json")).sort()
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(ENTRADA, f), "utf8")).planos ?? [])
  .filter(p => !SOLO || p.id === SOLO);
fs.mkdirSync(SALIDA, { recursive: true });
for (const p of planos) {
  const svg = path.join(SALIDA, `${p.id}.svg`), png = path.join(SALIDA, `${p.id}.png`);
  fs.writeFileSync(svg, hoja(p));
  execFileSync("magick", ["-density", "96", svg, png]);
  fs.rmSync(svg);
  console.log(png);
}
