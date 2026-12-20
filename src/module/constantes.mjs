/**
 * Constantes del módulo.
 *
 * Este archivo no importa nada a propósito: es la hoja del grafo de módulos.
 * El id se repite en flags, settings, rutas de plantillas y clases CSS, y un
 * typo en el scope de un setFlag produce «Invalid scope for flag» sin otro
 * síntoma. Se define una sola vez acá.
 */
export class DVV {
  static ID = "del-velo-a-la-vigilia";

  /** Prefijo de los ids de Facultad que este módulo registra en wod5e. */
  static PREFIJO_EDGE = "dvv-";

  static FLAGS = {
    /** { fe, metodo, carne, historial[] } en el actor. */
    BALIZAS: "balizas",
    /** { imbuido: { fecha, rama }, ... } en el actor: qué caminos le otorgó la cronista. */
    CAMINOS: "caminos",
    /** id de poder / ítem / estado dentro de los documentos de compendio. */
    ORIGEN: "origen",
    /** id del poder (`dvv-imb-hendir`) en reservas y mejoras. */
    PODER: "poder"
  };

  static SETTINGS = {
    /** Registro de Peligro de la sesión: [{ fecha, actor, motivo, aplicado }]. */
    REGISTRO_PELIGRO: "registro-peligro",
    /** Si al registrar +1 de Peligro también sube el Danger de la Célula. */
    SUBIR_DANGER: "subir-danger-automatico",
    /** Si tras un «1» en dados de Desesperación se publica el recordatorio. */
    RECORDATORIOS: "recordatorios-desesperacion",
    /** Si ya se le ofreció al Narrador importar la crónica en este mundo. */
    IMPORTACION_OFRECIDA: "importacion-ofrecida",
    /** Última versión del módulo para la que se ofreció actualizar la crónica importada. */
    VERSION_OFRECIDA: "version-ofrecida",
    /** Idioma de la crónica en este mundo: "es" o "en". Elige compendios y datos. */
    IDIOMA_CRONICA: "idioma-cronica",
    /** Idioma con el que se importó la crónica por última vez ("" si nunca). */
    IDIOMA_IMPORTADO: "idioma-importado"
  };

  /** Idiomas de la crónica. Cada uno tiene sus compendios (`<pack>` y `<pack>-en`). */
  static IDIOMAS = { es: "Español", en: "English" };

  static BALIZAS = ["fe", "metodo", "carne"];

  /** Compendios del módulo, por nombre corto. */
  static PACKS = {
    RESERVAS: "reservas",
    MEJORAS: "mejoras",
    ESTADOS: "estados",
    RASGOS: "rasgos",
    ARSENAL: "arsenal",
    REGLAS: "reglas",
    CRONICA: "cronica",
    PERSONAJES: "personajes",
    ESCENAS: "escenas",
    MACROS: "macros"
  };

  /** Idioma de la crónica de este mundo (antes de registrar el setting, el de Foundry). */
  static idioma() {
    try {
      return game.settings.get(this.ID, this.SETTINGS.IDIOMA_CRONICA);
    } catch {
      return game.i18n?.lang === "en" ? "en" : "es";
    }
  }

  /**
   * Compendio del módulo por nombre corto, en el idioma de la crónica: en
   * inglés, `<nombre>-en` (si no estuviera, el castellano).
   */
  static pack(nombre, idioma = this.idioma()) {
    const base = `${this.ID}.${nombre}`;
    return (idioma === "en" && game.packs.get(`${base}-en`)) || game.packs.get(base);
  }

  /** Datos que el módulo lee en vivo (caminos, arsenal), en el idioma de la crónica. */
  static rutaDatos(archivo, idioma = this.idioma()) {
    return this.ruta(idioma === "en" ? `data/en/${archivo}` : `content/${archivo}`);
  }

  static ruta(rel) {
    return `modules/${this.ID}/${rel}`;
  }

  static log(...args) {
    if (CONFIG.debug?.[this.ID]) console.log(this.ID, "|", ...args);
  }
}
