/**
 * Del Velo a la Vigilia — punto de entrada del módulo.
 *
 * Solo cablea: las constantes viven en constantes.mjs y cada mecánica en su
 * propio archivo. Ver README.md para la arquitectura.
 */

import { DVV } from "./constantes.mjs";
import { Caminos } from "./caminos.mjs";
import { TresPuertas } from "./tres-puertas.mjs";
import { Desesperacion } from "./desesperacion.mjs";
import { Balizas } from "./balizas.mjs";
import { Arsenal } from "./arsenal.mjs";
import { PanelCronica } from "./panel-cronica.mjs";
import { cazadorActual } from "./actores.mjs";
import { instalarParches } from "./compat.mjs";
import { Vehiculos } from "./vehiculos.mjs";
import { Vision } from "./vision.mjs";

export { DVV, Caminos, TresPuertas, Desesperacion, Balizas, Arsenal, PanelCronica, Vehiculos };

/* -------------------------------------------- */

Hooks.once("init", () => {
  console.log(`${DVV.ID} | Inicializando Del Velo a la Vigilia (From Veil to Vigil)`);
  Desesperacion.registrarSettings();
});

/* -------------------------------------------- */

Hooks.once("setup", () => {
  instalarParches();
});

Hooks.once("ready", async () => {
  // API pública, para macros y otros módulos. Se expone antes de cargar los
  // datos: cada método espera a Caminos.cargar() por su cuenta.
  game.modules.get(DVV.ID).api = {
    DVV, Caminos, TresPuertas, Desesperacion, Balizas, Arsenal, PanelCronica,
    abrirPanel: () => PanelCronica.abrir(),
    otorgarCamino: (actor, opciones) => TresPuertas.otorgar(actor, opciones),
    comprarPoder: (actor, opciones) => TresPuertas.comprar(actor, opciones),
    comprarMejora: actor => TresPuertas.comprarMejora(actor),
    quemar: (actor, opciones) => Desesperacion.quemar(actor, opciones),
    registrarPeligro: (actor, motivo) => Desesperacion.registrarPeligro(actor, motivo),
    ajustarBalizas: actor => Balizas.dialogo(actor),
    equiparSet: (actor, setId) => Arsenal.equiparSet(actor, setId),
    importarCronica: opciones => importarCronica(opciones),
    Vehiculos,
    subirAlVehiculo: (vehiculo, tokens) => Vehiculos.subir(vehiculo ?? canvas.tokens.controlled.map(t => t.document).find(t => Vehiculos.esVehiculo(t)), tokens),
    bajarDelVehiculo: vehiculo => Vehiculos.dialogoBajar(vehiculo ?? canvas.tokens.controlled.map(t => t.document).find(t => Vehiculos.esVehiculo(t))),
    linterna: (token, encender) => Vision.linterna(token ?? canvas.tokens.controlled[0]?.document, encender),
    lenteEspectral: (token, activar) => Vision.lente(token ?? canvas.tokens.controlled[0]?.document, activar),
    cazadorActual
  };

  await Caminos.cargar();
  await Arsenal.cargar().catch(err => console.warn(`${DVV.ID} | arsenal:`, err));

  console.log(`${DVV.ID} | Listo. Foundry ${game.version} · ${game.system.id} ${game.system.version} · ${Caminos.lista.length} caminos`);

  if (game.user.isGM) ofrecerImportacion().catch(err => console.warn(`${DVV.ID} | importación:`, err));
});

/* -------------------------------------------- */
/*  Importar la crónica al mundo                */
/* -------------------------------------------- */

/** La Aventura del compendio: escenas, actores, journals, macros y carpetas. */
async function aventura() {
  const pack = DVV.pack("aventura");
  if (!pack) return null;
  const indice = await pack.getIndex();
  const entrada = indice.contents[0];
  return entrada ? pack.getDocument(entrada._id) : null;
}

function cronicaImportada() {
  return game.scenes.some(s => s.getFlag(DVV.ID, "escena")) || game.journal.some(j => j.getFlag(DVV.ID, "archivo"));
}

/** Importa (o actualiza) todo el contenido de la crónica en el mundo. */
async function importarCronica({ silencioso = false, idioma = null } = {}) {
  if (!game.user.isGM) return ui.notifications.warn(game.i18n.localize("DVV.soloNarrador"));
  if (idioma && idioma !== DVV.idioma()) await game.settings.set(DVV.ID, DVV.SETTINGS.IDIOMA_CRONICA, idioma);
  const doc = await aventura();
  if (!doc) return ui.notifications.error(game.i18n.localize("DVV.importar.sinAventura"));
  // Los _id son los mismos en los dos idiomas: importar en el otro idioma
  // actualiza los documentos que ya están (PJs, tokens y notas del mundo aparte).
  const resultado = await doc.import({ dialog: false });
  await game.settings.set(DVV.ID, DVV.SETTINGS.IMPORTACION_OFRECIDA, true);
  await game.settings.set(DVV.ID, DVV.SETTINGS.IDIOMA_IMPORTADO, DVV.idioma());
  // La portada queda como escena activa la primera vez (después el Narrador manda).
  const landing = game.scenes.find(s => s.getFlag(DVV.ID, "landing"));
  if (landing && !game.scenes.active?.getFlag(DVV.ID, "escena")) await landing.activate();
  if (!silencioso) ui.notifications.info(game.i18n.format("DVV.importar.hecho", { n: Object.values(resultado?.created ?? {}).reduce((a, b) => a + (b?.length ?? 0), 0) }));
  return resultado;
}

/** Versión del módulo con la que se importó la crónica por última vez (la anota Foundry). */
function versionImportada(doc) {
  return game.settings.get("core", "adventureImports")?.[doc.uuid]?.moduleVersion ?? "";
}

/**
 * Al entrar por primera vez a un mundo sin la crónica, se ofrece importarla.
 * Si ya está importada pero con una versión anterior del módulo, se ofrece
 * actualizarla (escenas, actores, journals…), una vez por versión.
 */
async function ofrecerImportacion() {
  const doc = await aventura();
  if (!doc) return;
  const version = game.modules.get(DVV.ID).version;

  // La crónica está en otro idioma que el elegido en los ajustes: ofrecer cambiarla.
  const idiomaImportado = game.settings.get(DVV.ID, DVV.SETTINGS.IDIOMA_IMPORTADO);
  if (cronicaImportada() && idiomaImportado && idiomaImportado !== DVV.idioma()) return ofrecerCambioDeIdioma();

  if (cronicaImportada()) {
    const importada = versionImportada(doc);
    const ofrecida = game.settings.get(DVV.ID, DVV.SETTINGS.VERSION_OFRECIDA);
    if (!importada || importada === version || ofrecida === version) return;
    const si = await foundry.applications.api.DialogV2.confirm({
      window: { title: game.i18n.localize("DVV.importar.actualizarTitulo") },
      classes: ["dvv-dialogo"],
      content: `<p>${game.i18n.format("DVV.importar.actualizarPregunta", { importada, version })}</p>`,
      yes: { label: game.i18n.localize("DVV.importar.actualizarSi"), default: true },
      no: { label: game.i18n.localize("DVV.importar.no") }
    });
    await game.settings.set(DVV.ID, DVV.SETTINGS.VERSION_OFRECIDA, version);
    if (si) await importarCronica();
    return;
  }

  if (game.settings.get(DVV.ID, DVV.SETTINGS.IMPORTACION_OFRECIDA)) return;
  // Primera vez: se elige el idioma de la crónica (por defecto, el de Foundry).
  const opciones = Object.entries(DVV.IDIOMAS)
    .map(([k, nombre]) => `<option value="${k}"${k === DVV.idioma() ? " selected" : ""}>${nombre}</option>`).join("");
  const idioma = await foundry.applications.api.DialogV2.wait({
    window: { title: game.i18n.localize("DVV.importar.titulo") },
    classes: ["dvv-dialogo"],
    content: `<p>${game.i18n.localize("DVV.importar.pregunta")}</p>
      <div class="form-group"><label>${game.i18n.localize("DVV.importar.idioma")}</label><select name="idioma">${opciones}</select></div>
      ${doc.description}`,
    buttons: [
      { action: "si", label: game.i18n.localize("DVV.importar.si"), default: true, callback: (_event, boton) => boton.form.elements.idioma.value },
      { action: "no", label: game.i18n.localize("DVV.importar.no") }
    ],
    rejectClose: false
  });
  await game.settings.set(DVV.ID, DVV.SETTINGS.IMPORTACION_OFRECIDA, true);
  if (idioma && idioma in DVV.IDIOMAS) await importarCronica({ idioma });
}

/** Se cambió el idioma de la crónica en los ajustes: ofrecer reimportarla en ese idioma. */
async function ofrecerCambioDeIdioma() {
  if (!game.user.isGM || !cronicaImportada()) return;
  const idioma = DVV.idioma();
  if (game.settings.get(DVV.ID, DVV.SETTINGS.IDIOMA_IMPORTADO) === idioma) return;
  const si = await foundry.applications.api.DialogV2.confirm({
    window: { title: game.i18n.localize("DVV.importar.idiomaTitulo") },
    classes: ["dvv-dialogo"],
    content: `<p>${game.i18n.format("DVV.importar.idiomaPregunta", { idioma: DVV.IDIOMAS[idioma] })}</p>`,
    yes: { label: game.i18n.localize("DVV.importar.actualizarSi"), default: true },
    no: { label: game.i18n.localize("DVV.importar.no") }
  });
  if (si) await importarCronica({ idioma });
}

/** Al cambiar el idioma: los datos en vivo se recargan y el Narrador decide si reimporta. */
Hooks.on("dvvIdioma", () => {
  Caminos.cargar().catch(err => console.warn(`${DVV.ID} | caminos:`, err));
  Arsenal.cargar().catch(err => console.warn(`${DVV.ID} | arsenal:`, err));
  if (game.user.isGM) ofrecerCambioDeIdioma().catch(err => console.warn(`${DVV.ID} | idioma:`, err));
});

/* -------------------------------------------- */
/*  Hooks del sistema                           */
/* -------------------------------------------- */

/** Un «1» en los dados de Desesperación. */
Hooks.on("wod5e.handleFailure", (actor, system, failures, diceResults, rollMode) => {
  Desesperacion.onHandleFailure(actor, system, failures, diceResults, rollMode)
    .catch(err => console.warn(`${DVV.ID} | recordatorio:`, err));
});

/** Vehículos: botones en el HUD y tamaño según la escena. */
Hooks.on("renderTokenHUD", (hud, html) => Vehiculos.onRenderTokenHUD(hud, html));
Hooks.on("preCreateToken", (doc, data) => Vehiculos.onPreCreateToken(doc, data));

/** Visión: penumbra de los cazadores, linterna y Lente Espectral desde el HUD. */
Hooks.on("renderTokenHUD", (hud, html) => Vision.onRenderTokenHUD(hud, html));
Hooks.on("preCreateToken", (doc, data) => Vision.onPreCreateToken(doc, data));

/** Reserva o mejora `dvv-*` arrastrada a una hoja: completar la Facultad. */
Hooks.on("createItem", (item, _options, userId) => {
  if (userId !== game.user.id) return;
  TresPuertas.onCreateItem(item).catch(err => console.warn(`${DVV.ID} | createItem:`, err));
});

/** El panel se entera cuando algo se mueve desde una macro, un journal o el chat. */
for (const hook of ["dvvBalizas", "dvvPeligro", "dvvDesesperacion", "dvvCaminos"]) {
  Hooks.on(hook, () => PanelCronica.refrescar());
}
Hooks.on("updateActor", actor => {
  if (actor.type === "group" || actor.type === "hunter") PanelCronica.refrescar();
});

/* -------------------------------------------- */
/*  Botones embebidos en journals y chat        */
/* -------------------------------------------- */

/**
 * Listener delegado en el documento: los journals se renderizan en muchos
 * contextos distintos (hoja, popout, «mostrar a jugadores») y engancharse a
 * cada uno sería frágil. Lo mismo para los botones de los mensajes de chat.
 */
Hooks.once("ready", () => {
  document.addEventListener("click", async event => {
    const tirada = event.target.closest("[data-dvv-tirada]");
    if (tirada) {
      event.preventDefault();
      return lanzarTirada(tirada.dataset);
    }

    const baliza = event.target.closest("[data-dvv-baliza]");
    if (baliza) {
      event.preventDefault();
      baliza.disabled = true;
      try {
        await Balizas.desdeBoton({ baliza: baliza.dataset.dvvBaliza, delta: baliza.dataset.delta, motivo: baliza.dataset.motivo });
        baliza.classList.add("usado");
      } finally {
        baliza.disabled = false;
      }
      return;
    }

    const accion = event.target.closest("[data-dvv-accion]");
    if (accion) {
      event.preventDefault();
      return Desesperacion.accionRecordatorio(accion.dataset.dvvAccion, {
        actorId: accion.dataset.actor, unos: accion.dataset.unos, estado: accion.dataset.estado
      });
    }
  });
});

/** Botón @tirada de un journal: reserva por paths de wod5e, con dificultad. */
async function lanzarTirada({ dvvTirada, dificultad, label }) {
  const actor = await cazadorActual({ soloCazadores: false });
  if (!actor) return;
  const paths = dvvTirada.split(/\s+/).filter(Boolean);
  const selectors = paths.flatMap(p => [p, ...p.split(".")]);
  await WOD5E.api.RollFromDataset({
    dataset: {
      label,
      valuePaths: paths.map(p => `${p}.value`).join(" "),
      selectors: [...new Set(selectors)].join(" "),
      difficulty: Number(dificultad) || 0
    },
    actor
  });
}
