#!/bin/bash
# Cobertura, 2.ª pasada: medir otra vez «Compra a cuotas» con la fila de dos por filas (un medir a la vez), y ver fallar la prueba nueva (falla.css, 390, p1-foco y p1-cuotas-lleno).
cd "$(dirname "$0")/../.."
A=tanda1/arma-tu-plan
for g in 320,360,375 390,393,402 414,430,440; do ESTADOS=cuotas SOLO=$g node $A/medir.js > $A/datos/log-cob2-medir-${g//,/_}.txt 2>&1; done
FALLA=$PWD/$A/falla.css SALIDA=medir-falla-cob CONTRASTE=tmp-falla SOLO=390 TEMAS=light ESTADOS=p1-foco,p1-cuotas-lleno node $A/medir.js > $A/datos/log-cob2-falla.txt 2>&1
echo listo
