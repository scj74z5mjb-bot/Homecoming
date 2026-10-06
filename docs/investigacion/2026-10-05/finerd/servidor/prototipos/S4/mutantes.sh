#!/bin/bash
# Cada fallo puesto a propósito tiene que hacer fallar al menos una prueba. Uso: ./mutantes.sh
cd "$(dirname "$0")"
for m in sin-lista sin-token sin-tope temprano sin-gracia no-borra sin-aud jwt-nuevo; do
  out=$(MUT=$m node prueba-node.mjs 2>&1); n=$(echo "$out" | grep -c '^  MAL')
  if [ "$n" -gt 0 ]; then echo "mutante $m: notado ($n pruebas fallan)"; else echo "mutante $m: NO NOTADO"; fi
done
