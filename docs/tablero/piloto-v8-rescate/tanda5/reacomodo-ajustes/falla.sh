#!/bin/bash
# falla.sh · ve fallar cada regla de medir.js con su sabotaje (a 440 px, de día, ejemplo «base») y guarda lo que imprimió en datos/falla-<regla>.log.
# Cada sabotaje tiene que hacer fallar SU regla y salir con 1. Al final, el sabotaje de toques.js (FALLA=1).
export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
cd /home/user
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-ajustes
for f in fuera espacio signo toque contraste perdido alto pantalla error fila22 abre; do
  FALLA=$f ANCHO=440 ESTADOS=base TEMAS=light node $D/medir.js > $D/datos/falla-$f.log 2>&1; echo "sabotaje $f: salida $?"
done
FALLA=1 node $D/toques.js > $D/datos/falla-toques.log 2>&1; echo "sabotaje toques: salida $?"
FALLA=1 node $D/guardar.js > $D/datos/falla-guardar.log 2>&1; echo "sabotaje guardar: salida $?"
