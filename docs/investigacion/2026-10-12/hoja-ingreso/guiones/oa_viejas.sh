#!/bin/bash
# Corre las medidas viejas de la O (O/pub/guiones y O/pub/probar_O.py), sin cambiarlas, sobre una raíz armada con enlaces:
#   o-raiz/  : maq-O -> la O cerrada (md5 cbee521a)     → «antes»
#   oa-raiz/ : maq-O -> la O con la hoja A (maq-OA)      → «después»
# Cada raíz tiene su copia de O/pub en maq-O-pub-guiones/ (los guiones derivan las rutas de su ubicación) y su navegable en maq-O-pub/.
# Uso: SP=…/scratchpad/oa bash oa_viejas.sh o-raiz|oa-raiz SALIDA [medida ...]   (sin medidas: todas). Una salida de texto por medida.
# Las capturas (o-imagenes, o2-, o3-, o4-capturas) no se corren: no son medidas y escriben en el repo.
R=${1:?raíz}; O=${2:?carpeta de salida}; shift 2
: ${SP:?define SP}; export CHROME=${CHROME:-/opt/pw-browsers/chromium-1194/chrome-linux/chrome}
G=$SP/$R/maq-O-pub-guiones; mkdir -p $O
TODAS="o-desbordes o-func o-gap o2-medidas o2-recorrido o3-duplicadas o3-subrayado o3-barra o3-medidas o4-medidas o4-pordia o4-etiqueta o4-panel probar_O"
for m in ${@:-$TODAS}; do
  t0=$(date +%s)
  if [ $m = probar_O ]; then (cd $G && python3 probar_O.py > $O/$m.txt 2>&1); s=$?
  elif [ $m = o-desbordes ]; then (cd $G/guiones && OUT=$O/o-desbordes.json python3 $m.py > $O/$m.txt 2>&1); s=$?
  elif [ $m = o4-medidas ]; then (cd $G/guiones && OUT=$O/o4-medidas.json python3 $m.py > $O/$m.txt 2>&1); s=$?
  else (cd $G/guiones && python3 $m.py > $O/$m.txt 2>&1); s=$?; fi
  echo "$m salida $s ($(( $(date +%s) - t0 )) s)" | tee -a $O/resumen.txt
done
