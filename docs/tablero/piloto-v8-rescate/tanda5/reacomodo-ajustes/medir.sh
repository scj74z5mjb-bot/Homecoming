#!/bin/bash
# medir.sh · la prueba completa: una tanda por ancho (un navegador a la vez) y el resumen con el contraste. Sale con 1 si algo falla.
export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
cd /home/user
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-ajustes
rm -f $D/datos/tandas/medir-*.json
rm -rf $HC_SCRATCH/reac-ajustes/contraste   # las fotos del contraste de corridas anteriores (carpeta propia)
for w in 440 320 390 360 375 393 402 414 430; do ANCHO=$w node $D/medir.js || exit 1; done
node $D/medir.js --resumen
