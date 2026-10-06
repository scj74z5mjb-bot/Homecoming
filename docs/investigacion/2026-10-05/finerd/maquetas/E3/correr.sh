#!/bin/bash
# corre las pruebas de la versión de la copia (commit e4defbd, v7.55) contra E3 o contra la base: correr.sh e3|base
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
R=/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3
lado=$1; if [ $lado = e3 ]; then d=$R/pruebas; else d=$R/base-ref/pruebas; fi
mkdir -p $R/pruebas-salida
for t in botonestest v727test v729test v734test hoytest v725test cuotastest etiquetadtest iniciotest qtest tourtest anillotest primerusotest invariantes journey achtest stktest v751test; do
  ( cd $d && timeout 900 python3 $t.py > $R/pruebas-salida/$t-$lado.txt 2>&1; echo "salida=$?" >> $R/pruebas-salida/$t-$lado.txt )
done
echo FIN > $R/pruebas-salida/FIN-$lado
