#!/bin/bash
# viejas.sh · spec 6ac.3, última viñeta: las pruebas viejas que miran «Cuánto va a cada grupo», la hoja de color, Tu plata y la hoja del grupo.
# Uso (desde cualquier lado): CHROME=... pruebas/v789/viejas.sh [carpeta-de-la-app]   (por defecto ../../app). Con LETRA=angosta, también
# botonestest y margenestest con la letra angosta. Imprime una línea por prueba: PASA o FALLA (el detalle queda en /tmp/claude-0/v789-viejas/).
cd "$(dirname "$0")/.." || exit 1
APPD=${1:-$(cd ../app && pwd)}
OUT=/tmp/claude-0/v789-viejas; mkdir -p "$OUT"
correr() { n=$(echo "$*" | tr ' /' '__'); if timeout 3600 "$@" "$APPD" > "$OUT/$n.txt" 2>&1; then echo "PASA  $*"; else echo "FALLA $*  ($OUT/$n.txt)"; fi; }
correr python v780test.py
correr python v770test.py
correr python v787/gratis.py
correr python botonestest.py   # botonestest y margenestest miran siempre ../app (la del árbol), no la carpeta
correr python margenestest.py
if [ "$LETRA" = angosta ]; then
  export FONTCONFIG_FILE=$PWD/letra-angosta.conf
  correr python botonestest.py
  correr python margenestest.py
fi
