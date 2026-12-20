/**
 * Validación de una traducción contra su castellano: lo que no se puede tocar
 * tiene que seguir igual. La usan tools/traducir.mjs (después de cada respuesta)
 * y tools/verificar-traduccion.mjs. Los marcadores son los de
 * tools/construir-contenido.mjs (expandirMarcadores, cargarSalas, cargarSectoresMd).
 *
 * Errores (la traducción no sirve):
 *   - `@tirada{rutas|dif|etiqueta}`: rutas y dificultad iguales (la etiqueta se traduce);
 *   - `⚑{fe|+1|motivo}`: baliza y delta iguales (el motivo se traduce);
 *   - `@npc{id}`, `@npc{id|texto}`, `@vehiculo{id|…}`, `@item{id|…}`: el id igual;
 *     todos como multiconjunto (dentro de una frase el orden puede cambiar);
 *   - bloques `:::leer … :::` balanceados y en la misma secuencia;
 *   - páginas `## ` (fuera de bloques de código): misma cantidad (el build las
 *     empareja por posición y el _id de cada página sale de su posición);
 *   - secciones `# ` (las salas de content/salas/*.md): misma cantidad; en cada una,
 *     el código (`A1`) y el `{sala: …}` byte por byte (el build busca la sala del
 *     plano por ese nombre);
 *   - líneas `tokens: …` idénticas y en el mismo orden;
 *   - `# La calle` (content/sectores/*.md): el build la borra con /^# La calle\s*$/m;
 *   - `pjs[].determinacion` (validarDeterminacion): «<Drive>: <redención>».
 * Avisos (se escribe igual, pero se informa):
 *   - cantidad de filas de tabla distinta.
 */

const multiconjunto = lista => {
  const m = new Map();
  for (const x of lista) m.set(x, (m.get(x) ?? 0) + 1);
  return m;
};

/** Diferencias entre dos listas tomadas como multiconjuntos: «falta X», «sobra Y». */
function diferencias(nombre, es, en) {
  const a = multiconjunto(es), b = multiconjunto(en);
  const out = [];
  for (const [k, n] of a) if ((b.get(k) ?? 0) < n) out.push(`${nombre}: falta ${k}${n - (b.get(k) ?? 0) > 1 ? ` (×${n - (b.get(k) ?? 0)})` : ""}`);
  for (const [k, n] of b) if ((a.get(k) ?? 0) < n) out.push(`${nombre}: sobra ${k}`);
  return out;
}

/** Lo intocable de un texto (Markdown o un campo suelto). Mismas regex que el build. */
export function marcadores(texto) {
  const t = texto ?? "";
  const ref = tipo => [...t.matchAll(new RegExp(`@${tipo}\\{([^}|]+)(?:\\|([^}]+))?\\}`, "g"))].map(m => m[1].trim());
  return {
    tiradas: [...t.matchAll(/@tirada\{([^}|]+)\|([^}|]*)\|([^}]+)\}/g)].map(m => `${m[1].trim()}|${m[2].trim()}`),
    balizas: [...t.matchAll(/⚑\{(fe|metodo|carne)\|([+-]?\d+)\|([^}]+)\}/g)].map(m => `${m[1]}|${m[2]}`),
    // Cualquier ⚑: uno mal formado no lo expande el build y queda el símbolo suelto en el journal.
    banderas: (t.match(/⚑/g) ?? []).length,
    tiradasSueltas: (t.match(/@tirada\{/g) ?? []).length,
    npcs: ref("npc"),
    vehiculos: ref("vehiculo"),
    items: ref("item")
  };
}

/** Bloques `:::`: la secuencia de aperturas (palabra clave) y si cierran todos. */
function bloques(texto) {
  const aperturas = [];
  let abiertos = 0;
  const errores = [];
  for (const linea of (texto ?? "").split("\n")) {
    const m = /^:::(\S*)/.exec(linea.trim());
    if (!m) continue;
    if (m[1]) { aperturas.push(m[1]); abiertos++; }
    else if (abiertos > 0) abiertos--;
    else errores.push("`:::` de cierre sin apertura");
  }
  if (abiertos) errores.push(`${abiertos} bloque(s) \`:::\` sin cerrar`);
  return { aperturas, errores };
}

/** Encabezados de un nivel fuera de bloques de código: [texto]. */
function encabezados(texto, nivel) {
  const out = [];
  let enCodigo = false;
  const re = new RegExp(`^${"#".repeat(nivel)} (.+)$`);
  for (const linea of (texto ?? "").split("\n")) {
    if (/^```/.test(linea)) enCodigo = !enCodigo;
    if (enCodigo) continue;
    const m = re.exec(linea);
    if (m) out.push(m[1]);
  }
  return out;
}

/** Secciones `# ` como las parte cargarSalas (sin mirar bloques de código, igual que el build). */
function secciones(texto) {
  return (texto ?? "").split(/^(?=# )/m).filter(p => p.trim() && /^# /.test(p)).map(p => {
    const titulo = p.split("\n")[0];
    const m = /^# (.+?)\s*\{sala:\s*([^}]+)\}\s*$/.exec(titulo);
    return { titulo, sala: m ? m[2] : null, codigo: m ? m[1].split(".")[0].trim() : null };
  });
}

/** Valida un texto suelto (campo de JSON, etiqueta…). → { errores, avisos } */
export function validarTexto(es, en, donde = "") {
  const pre = donde ? `${donde}: ` : "";
  const a = marcadores(es), b = marcadores(en);
  const errores = [
    ...diferencias(`${pre}@tirada`, a.tiradas, b.tiradas),
    ...diferencias(`${pre}⚑`, a.balizas, b.balizas),
    ...diferencias(`${pre}@npc`, a.npcs, b.npcs),
    ...diferencias(`${pre}@vehiculo`, a.vehiculos, b.vehiculos),
    ...diferencias(`${pre}@item`, a.items, b.items)
  ];
  if (a.banderas !== b.banderas) errores.push(`${pre}⚑: ${b.banderas} en vez de ${a.banderas} (alguno mal formado)`);
  if (a.tiradasSueltas !== b.tiradasSueltas) errores.push(`${pre}@tirada{: ${b.tiradasSueltas} en vez de ${a.tiradasSueltas} (alguno mal formado)`);
  const ba = bloques(es), bb = bloques(en);
  errores.push(...bb.errores.filter(e => !ba.errores.includes(e)).map(e => pre + e));
  if (ba.aperturas.join(",") !== bb.aperturas.join(",")) {
    errores.push(`${pre}bloques ::: distintos: ${ba.aperturas.join(",") || "-"} → ${bb.aperturas.join(",") || "-"}`);
  }
  if (typeof en !== "string" || (typeof es === "string" && es.trim() && !en.trim())) errores.push(`${pre}texto vacío`);
  return { errores, avisos: [] };
}

/** Valida un cuerpo Markdown entero: lo de `validarTexto` más páginas, salas, tokens y tablas. */
export function validarMarkdown(es, en) {
  const { errores, avisos } = validarTexto(es, en);

  const pa = encabezados(es, 2), pb = encabezados(en, 2);
  if (pa.length !== pb.length) errores.push(`páginas ##: ${pb.length} en vez de ${pa.length}`);

  const sa = secciones(es), sb = secciones(en);
  if (sa.length !== sb.length) errores.push(`secciones #: ${sb.length} en vez de ${sa.length}`);
  sa.forEach((s, i) => {
    const t = sb[i];
    if (!t || s.sala === null) return;
    if (t.sala !== s.sala) errores.push(`sección ${i + 1}: {sala: ${s.sala}} → {sala: ${t.sala ?? "-"}} (tiene que quedar igual)`);
    if (t.codigo !== s.codigo) errores.push(`sección ${i + 1}: código ${s.codigo} → ${t.codigo ?? "-"}`);
  });

  const tokens = t => (t ?? "").match(/^tokens:.*$/gm) ?? [];
  const ta = tokens(es), tb = tokens(en);
  if (ta.join("\n") !== tb.join("\n")) errores.push(`líneas tokens: distintas (${ta.length} → ${tb.length}; tienen que quedar byte por byte)`);

  const calle = t => /^# La calle\s*$/m.test(t ?? "");
  if (calle(es) && !calle(en)) errores.push("falta la línea «# La calle» (el build la busca tal cual)");

  const filas = t => (t.match(/^\|.*\|\s*$/gm) ?? []).length;
  if (filas(es) !== filas(en)) avisos.push(`filas de tabla: ${filas(en)} en vez de ${filas(es)}`);
  return { errores, avisos };
}

/** Los Impulsos (Drives) de H5 en inglés. */
export const DRIVES = ["Curiosity", "Vengeance", "Oath", "Greed", "Pride", "Envy", "Atonement"];

/**
 * `pjs[].determinacion`: el build hace `split(/[:.—]\s*\/)`; el primer tramo es el
 * nombre del Impulso y el resto la redención. → lista de errores.
 */
export function validarDeterminacion(es, en, donde = "") {
  const pre = donde ? `${donde}: ` : "";
  const [nombreEs, ...restoEs] = String(es ?? "").split(/[:.—]\s*/);
  const [nombreEn, ...restoEn] = String(en ?? "").split(/[:.—]\s*/);
  const errores = [];
  if (!DRIVES.includes(nombreEn.trim())) errores.push(`${pre}el Impulso «${nombreEn.trim()}» no es un Drive de H5 (${DRIVES.join(", ")}); tiene que ir primero, seguido de «:»`);
  if (restoEs.join("").trim() && !restoEn.join("").trim()) errores.push(`${pre}falta la redención después de «${nombreEn.trim()}:»`);
  if (nombreEs.trim() && !/^[^:.—]+:/.test(String(en ?? ""))) errores.push(`${pre}el primer separador tiene que ser «:» (como «${nombreEs.trim()}:»)`);
  return errores;
}
