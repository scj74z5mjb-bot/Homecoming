#!/bin/bash
# Corrida completa de probar.js y todos sus sabotajes (49 al 14 nov 10:45Z), con la hora real. Uso (desde /home/user): bash /mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-revisar/tanda.sh
# Salida en esta carpeta: probar-salida.log (todo: 3 anchos, 6 estados, la primera vez y los estados raros) y probar-fallaN.log (cada sabotaje con todos los estados, a 440 y 320,
# solo con el bloque donde vive su regla; «node probar.js --bloques» dice cuál). SOLO_SAB=1 salta la corrida completa. DESDE=n empieza en el sabotaje n.
export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-revisar
cd /home/user || exit 1
hora() { date -u +%Y-%m-%dT%H:%M:%SZ; }
if [ -z "$SOLO_SAB" ]; then { echo "corrida completa · empieza $(hora)"; PAR=${PAR_TODO:-4} node $D/probar.js; echo "salida $?"; echo "termina $(hora)"; } > $D/probar-salida.log 2>&1; fi
node $D/probar.js --bloques | sort -n | while read n b; do [ "$n" -lt "${DESDE:-1}" ] && continue
  { echo "sabotaje $n · bloques $b · anchos 440 y 320 · empieza $(hora)"; FALLA=$n BLOQUES=$b ANCHOS=440,320 PAR=${PAR_SAB:-7} node $D/probar.js; echo "salida $?"; echo "termina $(hora)"; } > $D/probar-falla$n.log 2>&1
done
echo "tanda terminada $(hora)"
