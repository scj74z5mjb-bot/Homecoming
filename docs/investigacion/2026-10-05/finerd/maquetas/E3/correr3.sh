#!/bin/bash
# tercera tanda, solo E3, después de achicar la mesa de Tu plata
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
R=/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3
O=$R/pruebas-salida3; mkdir -p $O
for job in "tourtest:chica" "tourtest:sigue" "v734test:" "botonestest:" "invariantes:" "journey:"; do
  t=${job%%:*}; solo=${job#*:}; n=$t${solo:+-$solo}-e3
  ( cd $R/pruebas && SOLO=$solo timeout 900 python3 $t.py > $O/$n.txt 2>&1; echo "salida=$?" >> $O/$n.txt )
done
echo FIN > $O/FIN
