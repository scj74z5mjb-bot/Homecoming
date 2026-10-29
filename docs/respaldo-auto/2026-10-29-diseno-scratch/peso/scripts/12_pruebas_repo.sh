#!/bin/bash
# corre pruebas del repo contra un arbol (antes o despues). uso: 12_pruebas_repo.sh <arbol> <salida>
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
cd "$1/pruebas" || exit 1
mkdir -p "$2"
for t in v740test stktest achtest hoytest onbtest zoomtest v764test; do
  timeout 600 python3 $t.py > "$2/$t.log" 2>&1; echo "$t exit=$?" >> "$2/resumen.txt"
done
