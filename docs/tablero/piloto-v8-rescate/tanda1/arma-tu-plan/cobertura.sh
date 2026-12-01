#!/bin/bash
# Ronda de cobertura: los 6 estados nuevos. N=2: un medir.js a la vez (los 3 grupos de anchos en fila) y armar.js al lado.
cd "$(dirname "$0")/../.."
A=tanda1/arma-tu-plan; export ESTADOS=cuotas,no-la-se,donde,otro-camino
( for g in 320,360,375 390,393,402 414,430,440; do SOLO=$g node $A/medir.js > $A/datos/log-cob-medir-${g//,/_}.txt 2>&1; done ) &
node $A/armar.js > $A/datos/log-cob-armar.txt 2>&1 &
wait; echo listo
