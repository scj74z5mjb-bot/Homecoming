#!/bin/bash
# fallas.sh · corre cada sabotaje, uno por uno (un navegador a la vez), y guarda lo que imprimió en datos/falla-*.log. Una prueba tiene que poder fallar:
# cada corrida tiene que salir con 1 (el sabotaje «encima» solo muerde a 320: no usar FANCHOS=440 con ese). Uso: bash fallas.sh   (desde /home/user; no hace cd a la carpeta de red)
export HC_SCRATCH=${HC_SCRATCH:-/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad}
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-hoy
cd /home/user || exit 2
mkdir -p $D/datos
for f in fuera encima espacio toque contraste perdido nuevo paradas linea albaricoque error; do
  FALLA=$f ANCHOS=${FANCHOS:-320,440} ESTADOS=base,uno-pagado node $D/medir.js > $D/datos/falla-medir-$f.log 2>&1; echo "medir $f · salida $?"
done
# «Todo el mes en un camino»: las reglas nuevas
for f in franja-eje franja-pegada franja-espacio franja-contraste; do
  FALLA=$f PROPS=camino-desde-arriba ANCHOS=440 ESTADOS=base,uno-pagado node $D/medir.js > $D/datos/falla-medir-$f.log 2>&1; echo "medir $f · salida $?"
done
for f in lento sin-freno dos-veces; do FALLA=$f PROP=camino-desde-arriba node $D/cuadros.js > $D/datos/falla-cuadros-arriba-$f.log 2>&1; echo "cuadros desde arriba $f · salida $?"; done
for f in lento sin-freno dos-veces; do FALLA=$f node $D/cuadros.js > $D/datos/falla-cuadros-$f.log 2>&1; echo "cuadros $f · salida $?"; done
for f in otra muda; do FALLA=$f SOLO=2,4 node $D/toques.js > $D/datos/falla-toques-$f.log 2>&1; echo "toques $f · salida $?"; done
FALLA=pegada node $D/vivo.js > $D/datos/falla-vivo-pegada.log 2>&1; echo "vivo pegada · salida $?"
