# Contrato: arreglar un capítulo de reglas después de los jueces

Lo escribió el agente principal; quien lo ejecuta no lo cambia. Un capítulo por agente.

## Qué es el trabajo

Dos jueces leyeron tu capítulo y no pasó (nota < 7). Su veredicto: `revision/juez-texto/base-2026-12-20/<UNIDAD>/`
(`veredicto.md`, `juez-j1.json`, `juez-j2.json`). Arreglá:

1. **Todos los A** y **todos los acordados**.
2. Los B de un solo juez que sean ciertos. Si uno es falso o choca con el canon, no lo arregles y decilo.
3. Los C, solo si es corto.

Las decisiones ya están tomadas en `historia/canon.md`, sección **«Las reglas caseras, tras los jueces»**. Aplicalas
tal cual. Si un defecto pide algo que esa sección no resuelve y cambia el diseño, no lo inventes: decilo.

## Leé antes

`docs/guia-de-estilo.md` (términos, tiradas, voz), `historia/canon.md`, la skill `~/.claude/skills/voz-del-modulo/SKILL.md`,
`TRADUCCION.md` y `tools/traduccion/glosario.json`. Los nombres de atributos y habilidades de la hoja están en
`tools/texto/config.json` (clave `habilidades`): solo esos existen.

## Reglas

- **No cambies los nombres de los poderes** (los encabezados `###` de cada Borde, Artefacto, Modificación o injerto):
  el build los cruza con `content/caminos.json`. Tampoco cambies el frontmatter salvo el texto.
- **No toques `content/caminos.json`.** Si tu arreglo cambia una regla de un poder (tirada, dificultad, costo,
  efecto), anotalo en el reporte, poder por poder: otro agente sincroniza el JSON después.
- Cada tirada: atributo + habilidad de la hoja, dificultad, qué da el éxito y qué da el fallo. Nada esencial depende
  de un crítico. Cuando hay botón, `@tirada{attributes.x+skills.y|dif|Etiqueta (dif. N)}` con la etiqueta en los
  nombres de la hoja.
- **Narrador**, nunca «cronista». Nada de inglés dentro del castellano.
- **Una línea de la crónica** donde sirva (no más): Elías como el Imbuido cuyos Bordes callaron, el cuaderno de Mara,
  la Dra. Salas y las Quimeras, la armería del Perchel, el utilitario de Elías y el Seat. Los capítulos los leen los
  jugadores: nada de spoilers (no nombres a Sor Anunciación, la cripta ni lo que hace Somnia).
- No infles: si agregás, recortá redundancia. Un párrafo por línea. Voz de la guía (rioplatense; reglas en segunda
  persona al jugador o impersonal, sin mezclar en el mismo capítulo).
- **Inglés:** al terminar el castellano, rehacé la traducción del capítulo en `content/en/reglas/` (misma estructura;
  no toques la línea `fuente:`; Storyteller por Narrador).

## Al terminar

```
N=~/.codegraph/versions/v1.1.0/node; export PATH=$(dirname $N):$PATH
node tools/texto/revisar.mjs --idioma es content/reglas/<archivo>.md
node tools/texto/revisar.mjs --idioma en content/en/reglas/<archivo>.md
```

Informe en `revision/texto/2026-12-20/informe.md`. Cero errores (incluidas las reglas nuevas `TERMINO_CASA` y
`TERMINO_INGLES`). Los avisos, corregilos o decí por qué quedan. No commitees.

## Reporte

Qué defecto arreglaste y cómo (una línea cada uno), cuáles no y por qué, **los cambios de reglas poder por poder para
`caminos.json`**, hechos nuevos para el canon, otros archivos que quedan contradiciendo tu capítulo (no los toques),
y la cuenta final de la capa 1.
