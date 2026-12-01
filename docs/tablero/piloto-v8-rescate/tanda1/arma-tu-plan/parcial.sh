#!/bin/bash
# Vuelve a medir y capturar solo los estados de ESTADOS (se juntan con lo ya medido). Uso: ESTADOS=p4-cual HC_PUERTO=8122 bash ./con-servidor-p.sh bash tanda1/arma-tu-plan/parcial.sh
cd "$(dirname "$0")/../.."
A=tanda1/arma-tu-plan
SOLO=320,360,375 node $A/medir.js > $A/datos/log-p-1.txt 2>&1 &
SOLO=390,393,402 node $A/medir.js > $A/datos/log-p-2.txt 2>&1 &
SOLO=414,430,440 node $A/medir.js > $A/datos/log-p-3.txt 2>&1 &
node $A/armar.js > $A/datos/log-p-armar.txt 2>&1 &
wait; echo listo
