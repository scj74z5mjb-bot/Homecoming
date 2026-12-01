#!/bin/bash
# Corre medir.js (3 grupos de anchos) y armar.js a la vez, contra un solo servidor (con-servidor-p.sh lo levanta). Uso: HC_PUERTO=8122 bash ./con-servidor-p.sh bash tanda1/arma-tu-plan/todo.sh
cd "$(dirname "$0")/../.."
A=tanda1/arma-tu-plan
SOLO=320,360,375 node $A/medir.js > $A/datos/log-medir-1.txt 2>&1 & 
SOLO=390,393,402 node $A/medir.js > $A/datos/log-medir-2.txt 2>&1 &
SOLO=414,430,440 node $A/medir.js > $A/datos/log-medir-3.txt 2>&1 &
node $A/armar.js > $A/datos/log-armar.txt 2>&1 &
wait
echo listo
