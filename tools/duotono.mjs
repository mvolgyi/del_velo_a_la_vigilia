#!/usr/bin/env node
/**
 * Imágenes de la guía con el tratamiento propio de la crónica: la misma paleta
 * que El Expediente Ward, para que las dos guías se vean iguales. Foto en tintas
 * frías (azul de puerto → pizarra → hueso frío), con el rojo vivo conservado,
 * muy contrastada, con grano de película y viñeta, como una cámara de
 * seguridad de noche. Deliberadamente distinto del
 * naranja con barrido de líneas de Cazador 5ª y la web de World of Darkness
 * (el «trade dress» es de Paradox). El nombre NO va en la imagen: lo pone la
 * guía encima en CSS, así queda nítido.
 *
 *   assets/credos-crudo/credo-<id>.webp → assets/guia/credos/<id>.webp   (1600 × 900)
 *   assets/retratos/<id>.webp           → assets/guia/pnj/<id>.webp      (900 × 1200)
 *   assets/mapas/<id>.webp              → assets/guia/escenas/<id>.webp  (1600 × 1200, interiores)
 *   assets/mapas/landing.webp, portada  → assets/guia/<id>.webp
 *   assets/libro-crudo/LIB-*.webp       → assets/libro/<id>.webp     (1632 × 2112, el arte vertical del libro PDF)
 *   assets/libro-crudo/POD-*.webp       → assets/libro/<id>.webp     (1344 × 768, los poderes de las reglas caseras)
 *
 * Uso: node tools/duotono.mjs [--solo <id>] [--forzar]   (sin --forzar, solo rehace lo que falta o cambió)
 */
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

const RAIZ = path.resolve(import.meta.dirname, "..");
const argv = process.argv.slice(2);
const solo = (() => { const i = argv.indexOf("--solo"); return i >= 0 ? argv[i + 1] : null; })();
const forzar = argv.includes("--forzar");

const PLANOS = fs.readdirSync(path.join(RAIZ, "content/planos")).filter(f => f.endsWith(".json")).sort()
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(RAIZ, "content/planos", f), "utf8")).planos ?? []).map(p => p.id);

/** Trabajos: [origen, destino, ancho, alto, id]. */
const trabajos = [];
const lista = (dir, re, destDir, W, H, idDe = f => f.replace(/\.webp$/, "")) => {
  const d = path.join(RAIZ, dir);
  if (!fs.existsSync(d)) return;
  for (const f of fs.readdirSync(d).filter(f => re.test(f))) trabajos.push([path.join(d, f), path.join(RAIZ, destDir, `${idDe(f)}.webp`), W, H, idDe(f)]);
};
lista("assets/credos-crudo", /^credo-.*\.webp$/, "assets/guia/credos", 1600, 900, f => f.replace(/^credo-/, "").replace(/\.webp$/, ""));
lista("assets/retratos", /\.webp$/, "assets/guia/pnj", 900, 1200);
lista("assets/mapas", new RegExp(`^(${PLANOS.join("|")})\\.webp$`), "assets/guia/escenas", 1600, 1200);
lista("assets/mapas", /^(landing|malaga)\.webp$/, "assets/guia", 1600, 900);
lista("assets/portadas", /^portada\.webp$/, "assets/guia", 900, 1200);
lista("assets/libro-crudo", /^LIB-.*\.webp$/, "assets/libro", 1632, 2112);
lista("assets/libro-crudo", /^POD-.*\.webp$/, "assets/libro", 1344, 768);

/** La tabla de color de El Expediente Ward (seattle-by-night/tools/duotono.mjs): las dos guías se ven iguales. */
const CLUT = [
  ["#05080b", "#1f3a4d", 64],
  ["#1f3a4d", "#5b7889", 100],
  ["#5b7889", "#dfe6ea", 80],
  ["#dfe6ea", "#eef2f4", 12]
];
/** Máscara del rojo que se conserva: tono cerca de 0, saturado, en las luces medias. */
const ROJO = "tt=u.hue; ss=u.saturation; ll=u.lightness; dd=min(tt,1-tt); (dd<0.035)*clamp((ss-0.45)*2.5)*clamp((ll-0.12)*4)";

let n = 0;
for (const [origen, destino, W, H, id] of trabajos) {
  if (solo && id !== solo) continue;
  if (!solo && !forzar && fs.existsSync(destino) && fs.statSync(destino).mtimeMs > fs.statSync(origen).mtimeMs) continue;
  fs.mkdirSync(path.dirname(destino), { recursive: true });
  execFileSync("magick", [
    origen,
    "-resize", `${W}x${H}^`, "-gravity", H > W ? "north" : "center", "-extent", `${W}x${H}`,
    "-write", "mpr:original",
    // 1. blanco y negro duro, abierto en las luces
    "-colorspace", "Gray", "-normalize", "-sigmoidal-contrast", "9x35%", "-gamma", "1.6", "-set", "colorspace", "sRGB",
    // 2. tintas por tabla: la paleta de El Expediente Ward (azul de puerto → pizarra → hueso frío)
    "(", ...CLUT.flatMap(([a, b, n]) => ["-size", `1x${n}`, `gradient:${a}-${b}`]), "-append", ")", "-clut",
    // 2b. el rojo vivo sobrevive (la sangre, una luz de emergencia), como en El Expediente Ward
    "mpr:original", "(", "mpr:original", "-fx", ROJO, "-blur", "0x1.2", ")", "-compose", "Over", "-composite",
    // 3. grano de película (ruido gris en Overlay, fijo por semilla: la misma foto sale igual)
    "-seed", "7", "(", "-size", `${W}x${H}`, "xc:gray50", "+noise", "Gaussian", "-attenuate", "0.6", "-colorspace", "Gray", ")",
    "-compose", "Overlay", "-define", "compose:args=35", "-composite",
    // 4. viñeta: los bordes caen a negro, como una cámara de pasillo
    "(", "-size", `${W}x${H}`, "radial-gradient:#ffffff-#5a5a5a", ")",
    "-compose", "Multiply", "-composite",
    "-define", "webp:method=5", "-quality", "82",
    destino
  ], { stdio: "pipe" });
  console.log(`✓ ${path.relative(RAIZ, destino).padEnd(40)} ${Math.round(fs.statSync(destino).size / 1024)} KB`);
  n++;
}
console.log(n ? `${n} imagen(es)` : "Nada que tratar.");
