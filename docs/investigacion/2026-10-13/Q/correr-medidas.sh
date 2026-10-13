#!/bin/bash
# Corre medidas de la Q, cada una normal y con --romper (el sabotaje tiene que hacerla fallar). Salidas en salidas/<medida>[-romper].txt y un renglón por corrida en salidas/resumen.txt
# Uso: ./correr-medidas.sh q-func q-igual ...   (la carpeta de trabajo es la de este archivo)
cd "$(dirname "$0")"
export CHROME=${CHROME:-/opt/pw-browsers/chromium-1194/chrome-linux/chrome}
mkdir -p salidas
for m in "$@"; do
  for r in "" "--romper"; do
    timeout 7000 python3 -u guiones/$m.py $r 2>&1 | grep -v "agent-proxy\|^- \|^For det" > salidas/$m${r:+-romper}.txt
    echo "$m $r: $(tail -1 salidas/$m${r:+-romper}.txt)" >> salidas/resumen.txt
  done
done
