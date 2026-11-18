#!/bin/sh
# Export de los sectores v2: Dungeondraft (abre y cierra solo) → sombra proyectada → acabado de la skill (perfil exterior).
#   dungeondraft/sectores-v2/exportar.sh [id ...]
set -e
AQUI=$(cd "$(dirname "$0")" && pwd)
DD=$(dirname "$AQUI")
SK=$HOME/.claude/skills/dungeondraft/scripts
PY=$HOME/ComfyUI/.venv/bin/python3
IDS=${*:-"somnia-carreteria convento-gaona martiricos-laboratorio huelin-plaza"}
for id in $IDS; do
  m="$DD/mapas-v2/sectores/$id"
  python3 "$SK/exportar.py" "$m.dungeondraft_map" --para-vtt --ppi 100 --calidad 90
  "$PY" "$AQUI/sombras.py" "$id" "$m.webp" "$m-sombra.webp"
  python3 "$SK/postproceso.py" "$m.dd2vtt" --salida "$m-post" --perfil exterior --imagen "$m-sombra.webp" --calidad 88 --calido 0 --saturacion 0
done
