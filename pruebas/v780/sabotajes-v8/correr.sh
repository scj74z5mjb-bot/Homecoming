#!/bin/bash
# K110 (16 nov): corre v780test con cada sabotaje de la v8 y resume qué falla; cada uno TIENE que fallar (c08 con la v7.114, en V7=carpeta de su app, tiene que pasar).
# s3 y s8 fallan con la excepción «la hoja «Lo básico» no tiene la fila de casa» de tocar_caja (falla, no pasa en vacío).
export CHROME=${CHROME:-/opt/pw-browsers/chromium-1243/chrome-linux64/chrome}
S=$(cd "$(dirname "$0")" && pwd)
cd "$S/../.."
O=${O:-/tmp/v780-sabotajes}
mkdir -p "$O"
correr () {   # nombre  casos  archivo-init  [N]
  V780_N=${4:-60} V780_INIT="$3" SOLO="$2" timeout 1800 python3 -u v780test.py 2>&1 | grep -v "WEBP=\|__V8_FLOTA_ARTE" > "$O/$1.txt"
  echo "== $1 ($2): $(grep -o '"_resultado": "[^"]*' "$O/$1.txt" | cut -c15-400 | tr '\n' '|')"
}
APP=${V7:-/tmp/w114/app} SOLO=c08 timeout 1800 python3 -u v780test.py 2>&1 | grep -v "WEBP=\|__V8_FLOTA_ARTE" > "$O/c08-114.txt"
echo "== c08 con la v7.114: $(grep -o '"_resultado": "[^"]*' "$O/c08-114.txt")"
correr s1-monto c02 $S/s1-monto.js
correr s2-barrita c02 $S/s2-barrita.js
correr s4-color-c02 c02 $S/s4-color.js
correr s3-camino c07,c11 $S/s3-camino.js
correr s8-sin-casa c11 $S/s8-sin-casa.js
correr s4-color-c11 c11 $S/s4-color.js
correr s5-columnas c08 $S/s5-columnas.js
correr s6-sexta c08 $S/s6-sexta.js
correr s7-posicion c08 $S/s7-posicion.js
echo listo
