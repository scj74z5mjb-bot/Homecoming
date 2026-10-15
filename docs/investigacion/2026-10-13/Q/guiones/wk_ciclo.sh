#!/bin/bash
# Revisión 8 (6): abre la bienvenida en WebKit N veces (un proceso por apertura, con wk_abre.py) rotando tamaño y tema, y cuenta las caídas. Correrlo sin otras pruebas a la vez.
# Uso: wk_ciclo.sh <carpeta app> <N> <salida>
AQUI="$(cd "$(dirname "$0")" && pwd)"; APP=$1; N=$2; OUT=$3; : > "$OUT"
CASOS=("390 844 dark" "390 664 light" "320 568 dark" "375 667 dark" "390 844 light" "360 740 dark")
for i in $(seq 1 "$N"); do c=${CASOS[$(( (i-1) % ${#CASOS[@]} ))]}; r=$(timeout 90 python3 "$AQUI/wk_abre.py" "$APP" $c 6 2>&1 | grep -v agent-proxy | tail -1); echo "$i $c :: ${r:-SIN SALIDA (timeout)}" >> "$OUT"; done
echo "aperturas $(wc -l < "$OUT") · OK $(grep -c ' OK ' "$OUT") · caídas $(grep -c 'CAÍDA' "$OUT") · errores $(grep -c 'ERROR\|SIN SALIDA' "$OUT")"
