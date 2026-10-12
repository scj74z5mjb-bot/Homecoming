#!/bin/bash
# Corre todas las medidas de las variantes, una tras otra (normal y --romper). Salidas en salidas/<medida>[-romper].txt
cd "$(dirname "$0")"
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
for m in ${@:-pf-montos pf-humo pf-igual pf-desbordes}; do
  for r in "" "--romper"; do
    timeout 3600 python3 guiones/$m.py $r 2>&1 | grep -v "agent-proxy\|^- \|^For det" > salidas/$m${r:+-romper}.txt
    echo "$m $r: $(tail -1 salidas/$m${r:+-romper}.txt)" >> salidas/resumen.txt
  done
done
