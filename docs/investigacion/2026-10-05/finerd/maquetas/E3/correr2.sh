#!/bin/bash
# segunda tanda: hoytest (ya con numpy) y partes de tourtest que tocan Hoy, Deudas y Tu plata; en serie, E3 y base
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
R=/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3
O=$R/pruebas-salida2; mkdir -p $O
for job in "hoytest:" "tourtest:tuplan" "tourtest:chica" "tourtest:sigue"; do
  t=${job%%:*}; solo=${job#*:}
  for lado in e3 base; do
    if [ $lado = e3 ]; then d=$R/pruebas; else d=$R/base-ref/pruebas; fi
    n=$t${solo:+-$solo}-$lado
    ( cd $d && SOLO=$solo timeout 900 python3 $t.py > $O/$n.txt 2>&1; echo "salida=$?" >> $O/$n.txt )
  done
done
echo FIN > $O/FIN
