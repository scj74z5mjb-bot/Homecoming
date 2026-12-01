#!/bin/bash
# falla-vista.sh · sabotajes de la variante data-reac-pref="vista" y el de «atras-vuelve-a-ajustes» (también en la propuesta sin variante).
# Cada uno tiene que hacer fallar SU regla y salir con 1. Lo que imprimió queda en datos/falla-vista-<sabotaje>.log (y datos/falla-atras.log).
export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
cd /home/user
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-ajustes
FALLA=atras PROPS=numeros-a-la-vista ANCHO=440 ESTADOS=base TEMAS=light node $D/medir.js > $D/datos/falla-atras.log 2>&1; echo "sabotaje atras (sin variante): salida $?"
for f in atras pref prefalto dosatras perdido; do
  FALLA=$f PROPS=numeros-a-la-vista@vista ANCHO=440 ESTADOS=base TEMAS=light node $D/medir.js > $D/datos/falla-vista-$f.log 2>&1; echo "sabotaje $f (variante): salida $?"
done
FALLA=forma PROPS=numeros-a-la-vista@vista ANCHO=320 ESTADOS=base TEMAS=light node $D/medir.js > $D/datos/falla-vista-forma.log 2>&1; echo "sabotaje forma (variante, 320): salida $?"
FALLA=pantalla PROPS=numeros-a-la-vista@vista ANCHO=390 ESTADOS=base TEMAS=light node $D/medir.js > $D/datos/falla-vista-pantalla.log 2>&1; echo "sabotaje pantalla (variante, 390): salida $?"
FALLA=1 node $D/toques-vista.js > $D/datos/falla-vista-toques.log 2>&1; echo "sabotaje toques (variante): salida $?"
