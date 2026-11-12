#!/bin/bash
# correr-suite.sh RAIZ SALIDA [prueba...]: corre las pruebas de CLAUDE.md una tras otra, solo Chromium.
R=$1; O=$2; shift 2
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome MOTORES=chromium MOTOR=chromium PYTHONUNBUFFERED=1
cd "$R/pruebas" || exit 1
lista=("$@"); [ ${#lista[@]} -eq 0 ] && mapfile -t lista < <(grep -oE '^python [a-z0-9_]+\.py' "$R/CLAUDE.md" | awk '{print $2}')
for p in "${lista[@]}"; do
  t0=$(date +%s)
  timeout 2700 python3 "$p" > "$O/${p%.py}.txt" 2>&1; rc=$?
  printf '%s\t%s\t%s\n' "$p" "$rc" "$(( $(date +%s)-t0 ))" >> "$O/resumen.tsv"
done
echo FIN >> "$O/resumen.tsv"
