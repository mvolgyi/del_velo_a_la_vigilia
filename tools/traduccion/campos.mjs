/**
 * Campos traducibles de los JSON de content/ (TRADUCCION.md, «Formato de content/en/»).
 *
 * Es la tabla única que usan el build (fusión de content/en/ sobre el castellano,
 * tools/idioma.mjs), tools/traducir.mjs (qué se manda a traducir) y
 * tools/verificar-traduccion.mjs (qué tiene que estar traducido y con qué huella).
 * El motor es el de Seattle by Night, sin cambios; lo propio de este módulo es la tabla.
 *
 * ## Overlay
 *
 * `content/en/<misma ruta>.json` trae SÓLO los campos de texto, con la misma forma que
 * el castellano, y las entidades identificadas por su `id`:
 *
 * ```json
 * {
 *   "_fuente": { "marcos": "3f9a…", "escena": "…" },        // huella por entidad
 *   "pnjs":    { "marcos": { "concepto": "…", "notas": "…" } },
 *   "escena":  { "nombre": "Málaga" },                       // colección «unico»: los campos directos
 *   "distancias": "<p>…</p>"                                 // «unico» de un solo texto (arsenal.json)
 * }
 * ```
 *
 * - Una colección `lista` (array de objetos con `id`) va en el overlay como objeto
 *   `{ <id>: campos }`; `fundir` la empareja por `id`, nunca por posición.
 * - Los arrays de adentro de una entidad (ventajas[], reservas[], pistas[]…) van por
 *   posición, con el mismo largo: `null` en las posiciones sin texto.
 * - Una colección `unico` cuyo valor es un texto (arsenal.json → `distancias`) lleva
 *   `campos: ["."]`: la entidad entera es ese texto.
 *
 * Números, rutas de dados (`attributes.x`, `skills.y`), claves de wod5e, ids, nombres
 * de archivo, coordenadas, `carpeta` (va por content/en/carpetas.json) y las consignas
 * para generar arte o música nunca entran: no están en la tabla.
 *
 * ## Patrones de campo (relativos a la entidad)
 *
 * - `nombre`: una hoja de texto.
 * - `ventajas[]`: cada elemento del array.
 * - `reservas[].nombre`: un campo de cada elemento.
 * - `x.*`: `*` es cualquier clave. `x{}`: las CLAVES del objeto son texto visible.
 * - `.`: la entidad entera es un texto.
 *
 * ## Lo que NO se traduce aunque se vea, porque es clave o se parsea
 *
 * - `planos[].habitaciones[].nombre`: los `{sala: …}` de content/salas/*.md, las
 *   `entradas[].sala` de sectores.json y tools/sectores.mjs las buscan por nombre.
 * - `planos[].vanos[].nombre`: no llega a Foundry (los muros no tienen nombre).
 * - `planos[].muebles[].desc`: ya está en inglés (nombre del tile y consigna de arte).
 * - `planos[].exterior`, `sectores[].exterior`, `musica` `prompt`: consignas en inglés.
 * - `sectores[].entradas[].nombre` y `sectores[].luces[].nombre`: sólo los lee
 *   tools/sectores.mjs para generar content/sectores/geo/ (generado, no se traduce).
 * - `pois[].tipo`, `pjs[].caminoProbable`, `vehiculos[].tipo/velocidad`, `credo`,
 *   `spcType`, `baliza`, `rama`, `camino`: claves (el build las nombra con T()).
 *
 * Y lo que se traduce pero con forma fija:
 *
 * - `pjs[].determinacion`: el build la parte con /[:.—]\s*\/ en Impulso + redención,
 *   así que el inglés tiene que ser «<Drive>: <redención>» (validar.mjs lo controla).
 * - `caminos[].poderes[].nombre`: los encabezados de content/reglas/*.md se enlazan
 *   con el poder si lo contienen (enlazarPoderes): el inglés de los dos tiene que
 *   coincidir (traducir.mjs pasa los nombres ya fijados a cada unidad).
 * - `nombreOriginal` lleva a veces «≈ <poder>»: el build mira si empieza con «≈».
 */
import crypto from "node:crypto";

/* -------------------------------------------- */
/*  Tabla                                       */
/* -------------------------------------------- */

/** Un poder de un camino (pasiva o comprable), con el prefijo de su ruta. */
const PODER = p => [
  `${p}nombre`, `${p}nombreOriginal`, `${p}emula`, `${p}intro`, `${p}sistema`, `${p}precioPropio`, `${p}marca`,
  `${p}reservas[].nombre`, `${p}reservas[].nota`, `${p}mejoras[].nombre`, `${p}mejoras[].texto`
];

/**
 * Un camino entero es una entidad (la unidad de traducción de caminos.json se parte
 * por camino en tools/traducir.mjs). `reglasComunes`, `notas` y `foundry` no los
 * muestra el módulo hoy, pero son prosa de reglas del mismo archivo.
 */
const CAMINO = [
  "nombre", "subtitulo", "sustantivo", "sustantivoPlural",
  "origen.nombre", "origen.texto", "activacion.nombre", "activacion.texto", "gasto.nombre", "gasto.texto",
  "falloTotal.nombre", "falloTotal.texto", "defecto.nombre", "defecto.texto", "reglasComunes",
  "ramasNombre", "ramas[].nombre", "ramas[].texto", "notasRamas",
  ...PODER("pasiva."), ...PODER("poderes[]."),
  "notas", "foundry"
];

/** Un texto suelto en la raíz del archivo (arsenal.json). */
const TEXTO = { tipo: "unico", campos: ["."] };

/** Reglas por archivo (ruta relativa a content/). Gana la primera que coincide. */
export const REGLAS = [
  { archivo: "caminos.json", colecciones: { caminos: { tipo: "lista", campos: CAMINO } } },
  // `bonuses[].source` es la etiqueta visible del bono en la hoja de wod5e; `paths`, claves.
  { archivo: "estados.json", colecciones: { estados: { tipo: "lista", campos: ["nombre", "descripcion", "bonuses[].source"] } } },
  {
    archivo: "arsenal.json",
    colecciones: {
      // `dados`, `categoria`, `tipo`, `credo`, `items[]` (ids) y los números no.
      armas: { tipo: "lista", campos: ["nombre", "dificultad", "ocultamiento", "recursos", "notas"] },
      equipo: { tipo: "lista", campos: ["nombre", "uso", "dano", "regla", "recursos", "descripcion"] },
      sets: { tipo: "lista", campos: ["nombre", "credoNombre", "lema", "estilo", "lineas[]", "equipoLibre[]"] },
      distancias: TEXTO, reglasRapidas: TEXTO, notasCronista: TEXTO, comoLeer: TEXTO
    }
  },
  { archivo: "pnjs.json", colecciones: { pnjs: { tipo: "lista", campos: ["nombre", "concepto", "descripcion", "poderes", "debilidades", "notas"] } } },
  {
    archivo: "pjs.json",
    colecciones: {
      pjs: {
        tipo: "lista", campos: [
          "nombre", "concepto", "credoNombre", "determinacion", "ambicion", "deseo", "piedraDeToque",
          "especialidades[]", "ventajas[]", "historia"
        ]
      }
    }
  },
  { archivo: "vehiculos.json", colecciones: { vehiculos: { tipo: "lista", campos: ["nombre", "descripcion", "notas"] } } },
  // `entradas[]` y `luces[]` alimentan content/sectores/geo/ (generado); `qc._nota` es interna.
  { archivo: "sectores.json", colecciones: { sectores: { tipo: "lista", campos: ["nombre", "nota"] } } },
  { archivo: "escenas.json", colecciones: { escenas: { tipo: "lista", campos: ["nombre", "nota", "pines[].texto"] } } },
  // `prompt` es la consigna de Lyria; `escena`, `archivo` y `modo`, claves.
  { archivo: "musica.json", colecciones: { listas: { tipo: "lista", campos: ["nombre", "descripcion", "pistas[].nombre"] } } },
  {
    archivo: /^planos\/[^/]+\.json$/,
    colecciones: {
      // Ver arriba: ni habitaciones[].nombre (clave), ni vanos, ni muebles[].desc, ni exterior.
      planos: { tipo: "lista", campos: ["nombre", "nota", "luces[].nombre", "regiones[].nombre"] }
    }
  },
  {
    archivo: "malaga/pois.json",
    colecciones: {
      escena: { tipo: "unico", campos: ["nombre"] },
      // `tipo` es clave (y flag del pin).
      pois: { tipo: "lista", campos: ["nombre", "direccion", "nota"] }
    }
  }
];

/** JSON de content/ que NO se traducen: geometría generada desde OpenStreetMap. */
export const NO_SE_TRADUCE = ["malaga/geo.json"];

/* -------------------------------------------- */
/*  Utilidades                                  */
/* -------------------------------------------- */

/** Huella de una unidad fuente: sha256, primeros 16 hex (TRADUCCION.md). */
export const huella = texto => crypto.createHash("sha256").update(texto, "utf8").digest("hex").slice(0, 16);

/** JSON canónico (claves en el orden en que vienen; es determinista para el mismo archivo). */
export const canonico = valor => JSON.stringify(valor);

/** La regla de un archivo (`pnjs/camarilla.json`, con `/`), o null si no se traduce. */
export function reglaDe(archivoRel) {
  const rel = archivoRel.replace(/\\/g, "/").replace(/^content\//, "");
  if (NO_SE_TRADUCE.includes(rel)) return null;
  return REGLAS.find(r => (typeof r.archivo === "string" ? r.archivo === rel : r.archivo.test(rel))) ?? null;
}

const esObjeto = v => v !== null && typeof v === "object" && !Array.isArray(v);
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

/** «a.b[].c[1]» → [{clave:"a"},{clave:"b"},{todos:true},{clave:"c"},{indice:1}]. «x{}» → claves. */
function compilar(ruta) {
  if (ruta === ".") return [];
  const pasos = [];
  for (const seg of ruta.split(".")) {
    const m = /^([^[{]+)?((?:\[\d*\])*)(\{\})?$/.exec(seg);
    if (!m) throw new Error(`campos.mjs: patrón inválido «${ruta}»`);
    if (m[1]) pasos.push(m[1] === "*" ? { comodin: true } : { clave: m[1] });
    for (const [, n] of m[2].matchAll(/\[(\d*)\]/g)) pasos.push(n === "" ? { todos: true } : { indice: Number(n) });
    if (m[3]) pasos.push({ claves: true });
  }
  return pasos;
}

const CACHE = new Map();
function patron(def) {
  const d = typeof def === "string" ? { ruta: def } : def;
  if (!CACHE.has(d)) CACHE.set(d, { ...d, pasos: compilar(d.ruta) });
  return CACHE.get(d);
}

/**
 * Hojas de texto de `valor` que coinciden con el patrón: [{ ruta: [k|i…], texto }].
 * Para `{}`, la ruta termina en "_claves", <clave> y el texto es la clave.
 */
function hojas(valor, p) {
  const out = [];
  const ir = (v, i, ruta) => {
    if (i === p.pasos.length) {
      if (typeof v !== "string" || !v.trim()) return;
      if (p.excepto?.includes(v)) return;
      if (p.sinSlugs && SLUG.test(v)) return;
      out.push({ ruta, texto: v });
      return;
    }
    const paso = p.pasos[i];
    if (paso.clave !== undefined) { if (esObjeto(v) && paso.clave in v) ir(v[paso.clave], i + 1, [...ruta, paso.clave]); }
    else if (paso.comodin) { if (esObjeto(v)) for (const k of Object.keys(v)) ir(v[k], i + 1, [...ruta, k]); }
    else if (paso.todos) { if (Array.isArray(v)) v.forEach((x, k) => ir(x, i + 1, [...ruta, k])); }
    else if (paso.indice !== undefined) { if (Array.isArray(v) && paso.indice < v.length) ir(v[paso.indice], i + 1, [...ruta, paso.indice]); }
    else if (paso.claves) { if (esObjeto(v)) for (const k of Object.keys(v)) if (i + 1 === p.pasos.length) out.push({ ruta: [...ruta, "_claves", k], texto: k }); }
  };
  ir(valor, 0, []);
  return out;
}

/** Pone `texto` en la ruta, creando arrays para índices y objetos para claves. */
function poner(raiz, ruta, texto) {
  if (!ruta.length) return texto;
  let r = raiz ?? (typeof ruta[0] === "number" ? [] : {});
  let n = r;
  ruta.forEach((k, i) => {
    if (i === ruta.length - 1) { n[k] = texto; return; }
    if (n[k] == null) n[k] = typeof ruta[i + 1] === "number" ? [] : {};
    n = n[k];
  });
  return r;
}

/** Rellena los huecos de los arrays con null (JSON.stringify ya lo haría; así es explícito). */
function sinHuecos(v) {
  if (Array.isArray(v)) return Array.from(v, x => (x === undefined ? null : sinHuecos(x)));
  if (esObjeto(v)) return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, sinHuecos(x)]));
  return v;
}

/* -------------------------------------------- */
/*  API                                         */
/* -------------------------------------------- */

/**
 * Entidades traducibles de un archivo:
 * [{ clave, coleccion, tipo, valor, campos }] en el orden del archivo.
 * `clave` es el id (o la clave del mapa, o el nombre de la colección `unico` sin id).
 */
export function entidades(archivoRel, json) {
  const regla = reglaDe(archivoRel);
  if (!regla) return [];
  const out = [];
  for (const [col, def] of Object.entries(regla.colecciones)) {
    const fuente = col === "." ? json : json?.[col];
    if (fuente == null) continue;
    if (def.tipo === "lista") {
      if (!Array.isArray(fuente)) throw new Error(`${archivoRel}: «${col}» no es una lista`);
      for (const e of fuente) {
        if (!e?.id) throw new Error(`${archivoRel}: un elemento de «${col}» no tiene id`);
        out.push({ clave: e.id, coleccion: col, tipo: def.tipo, valor: e, campos: def.campos });
      }
    } else if (def.tipo === "mapa") {
      for (const [k, v] of Object.entries(fuente)) {
        if (k.startsWith("_")) continue;
        out.push({ clave: k, coleccion: col, tipo: def.tipo, valor: v, campos: def.campos });
      }
    } else {
      out.push({ clave: fuente.id ?? col, coleccion: col, tipo: def.tipo, valor: fuente, campos: def.campos });
    }
  }
  const vistas = new Set();
  for (const e of out) {
    if (vistas.has(e.clave)) throw new Error(`${archivoRel}: la clave de entidad «${e.clave}» está repetida`);
    vistas.add(e.clave);
  }
  return out;
}

/** Sólo los campos de texto de una entidad, con su forma (o undefined si no tiene texto). */
export function camposDe(valor, campos) {
  let r;
  for (const def of campos) {
    for (const h of hojas(valor, patron(def))) r = poner(r, h.ruta, h.texto);
  }
  return r === undefined ? undefined : sinHuecos(r);
}

/**
 * `extraer(archivoRel, json)` → `{ <clave>: campos }`: lo que se manda a traducir.
 * Las entidades sin texto no aparecen.
 */
export function extraer(archivoRel, json) {
  const out = {};
  for (const e of entidades(archivoRel, json)) {
    const c = camposDe(e.valor, e.campos);
    if (c !== undefined) out[e.clave] = c;
  }
  return out;
}

/** Huella de cada entidad: la de sus campos de texto en castellano (cambiar un número no la toca). */
export function huellas(archivoRel, json) {
  return Object.fromEntries(Object.entries(extraer(archivoRel, json)).map(([k, c]) => [k, huella(canonico(c))]));
}

/**
 * Arma el archivo overlay con la forma del castellano a partir de las entidades
 * traducidas (`{ <clave>: campos en inglés }`) y sus huellas.
 */
export function armarOverlay(archivoRel, json, traducidas, fuentes) {
  const overlay = { _fuente: {} };
  for (const e of entidades(archivoRel, json)) {
    if (!(e.clave in traducidas)) continue;
    overlay._fuente[e.clave] = fuentes[e.clave];
    const t = traducidas[e.clave];
    if (e.coleccion === ".") overlay[e.clave] = t;
    else if (e.tipo === "unico") overlay[e.coleccion] = t;
    else (overlay[e.coleccion] ??= {})[e.clave] = t;
  }
  return overlay;
}

/**
 * Inverso de `armarOverlay`: `{ <clave>: campos }` de un overlay ya escrito.
 */
export function entidadesDelOverlay(archivoRel, json, overlay) {
  const out = {};
  for (const e of entidades(archivoRel, json)) {
    const v = e.coleccion === "." ? overlay?.[e.clave]
      : e.tipo === "unico" ? overlay?.[e.coleccion]
        : overlay?.[e.coleccion]?.[e.clave];
    if (v !== undefined) out[e.clave] = v;
  }
  return out;
}

/** Funde `ov` sobre `dst` (ya clonado). Devuelve el valor nuevo. */
function fundirValor(dst, ov) {
  if (ov === null || ov === undefined) return dst;
  if (typeof ov === "string") return typeof dst === "string" ? ov : dst;
  if (Array.isArray(dst) && esObjeto(ov)) {
    // Colección por id.
    for (const [id, sub] of Object.entries(ov)) {
      const i = dst.findIndex(x => x?.id === id);
      if (i >= 0) dst[i] = fundirValor(dst[i], sub);
    }
    return dst;
  }
  if (Array.isArray(dst) && Array.isArray(ov)) {
    ov.forEach((x, i) => { if (i < dst.length) dst[i] = fundirValor(dst[i], x); });
    return dst;
  }
  if (esObjeto(dst) && esObjeto(ov)) {
    for (const [k, x] of Object.entries(ov)) {
      if (k === "_fuente") continue;
      if (k === "_claves") continue;
      if (k in dst) dst[k] = fundirValor(dst[k], x);
    }
    if (esObjeto(ov._claves)) {
      const nuevo = {};
      for (const [k, v] of Object.entries(dst)) nuevo[typeof ov._claves[k] === "string" ? ov._claves[k] : k] = v;
      return nuevo;
    }
    return dst;
  }
  return dst;
}

/**
 * Planos: `escenas[].sala` y `salaLugar` nombran una habitación por su `nombre`.
 * Si el overlay tradujo las habitaciones, las referencias siguen al nombre nuevo.
 */
function remapearSalas(original, fundido) {
  const ir = (a, b) => {
    if (Array.isArray(a)) { a.forEach((x, i) => ir(x, b?.[i])); return; }
    if (!esObjeto(a) || !esObjeto(b)) return;
    if (Array.isArray(a.habitaciones) && Array.isArray(b.habitaciones)) {
      const mapa = new Map(a.habitaciones.map((h, i) => [h?.nombre, b.habitaciones[i]?.nombre]));
      if (typeof b.salaLugar === "string" && mapa.has(a.salaLugar)) b.salaLugar = mapa.get(a.salaLugar);
      (b.escenas ?? []).forEach((e, i) => {
        const s = a.escenas?.[i]?.sala;
        if (esObjeto(e) && mapa.has(s)) e.sala = mapa.get(s);
      });
    }
    for (const k of Object.keys(a)) if (typeof a[k] === "object") ir(a[k], b[k]);
  };
  ir(original, fundido);
}

/**
 * `fundir(json, overlay)` → copia del castellano con los textos del inglés encima.
 * Sólo reemplaza strings por strings: un overlay viejo o con basura no puede
 * pisar números, rutas ni ids. Lo que el overlay no trae queda en castellano.
 */
export function fundir(json, overlay) {
  const copia = structuredClone(json);
  if (!overlay) return copia;
  const fundido = fundirValor(copia, overlay);
  remapearSalas(json, fundido);
  return fundido;
}

/**
 * Compara la forma de los campos traducidos con la del castellano: mismas claves,
 * mismos largos de array, null en los mismos lugares y strings donde había strings.
 * Devuelve la lista de diferencias (vacía si coinciden).
 */
export function compararForma(es, en, ruta = "") {
  const errores = [];
  const ir = (a, b, r) => {
    if (typeof a === "string") { if (typeof b !== "string") errores.push(`${r || "."}: falta el texto`); return; }
    if (a === null) { if (b !== null && b !== undefined) errores.push(`${r}: tenía que ser null`); return; }
    if (Array.isArray(a)) {
      if (!Array.isArray(b)) { errores.push(`${r}: tenía que ser un array`); return; }
      if (a.length !== b.length) errores.push(`${r}: ${b.length} elementos en vez de ${a.length}`);
      a.forEach((x, i) => ir(x, b[i], `${r}[${i}]`));
      return;
    }
    if (!esObjeto(b)) { errores.push(`${r}: tenía que ser un objeto`); return; }
    for (const k of Object.keys(a)) if (!(k in b)) errores.push(`${r}.${k}: falta`);
    for (const k of Object.keys(b)) if (!(k in a)) errores.push(`${r}.${k}: sobra`);
    for (const k of Object.keys(a)) if (k in b) ir(a[k], b[k], `${r}.${k}`);
  };
  ir(es, en, ruta);
  return errores;
}

/** Todas las hojas de texto de unos campos, con su ruta («.pnjs.convicciones[0]»), para validar marcadores. */
export function textos(v, r = "") {
  if (typeof v === "string") return [{ ruta: r || ".", texto: v }];
  if (Array.isArray(v)) return v.flatMap((x, i) => textos(x, `${r}[${i}]`));
  if (esObjeto(v)) return Object.entries(v).flatMap(([k, x]) => textos(x, `${r}.${k}`));
  return [];
}
