#!/bin/bash
# Corre medir.js por tandas (un ancho cada una, una sola página a la vez); una tanda hecha no se repite. Al final, el resumen (sale con 1 si algo falla).
export PATH=/usr/local/bin:/usr/bin:/bin:$PATH
cd "$(dirname "$0")"
for w in 320 360 375 390 393 402 414 430 440; do
  [ -f datos/tandas/medir-$w.json ] && continue
  ANCHO=$w timeout 400 node medir.js >> datos/medir-tandas.log 2>&1 || echo "tanda $w murió ($?)" >> datos/medir-tandas.log
done
node medir.js --resumen
