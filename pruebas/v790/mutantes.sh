#!/bin/bash
# mutantes.sh · prueba la prueba: un error a propósito por caso (mutantes.js), cada uno en una COPIA de la app en una carpeta de mktemp
# (la app del repo no se toca). Cada mutante tiene que hacer FALLAR su caso (y solo se corre ese caso, SOLO=<caso>).
#
#   pruebas/v790/mutantes.sh [carpeta-app]              # sobre la v7.90 cuando exista (por defecto ../../app)
#   MAQUETA=1 pruebas/v790/mutantes.sh [carpeta-app]    # sobre la v7.89 + maqueta.js (una v7.90 de mentira): primero sin mutante
#                                                       # (todo tiene que pasar) y después un mutante por caso
#   CASOS="b1 d3" ...                                   # solo esos
#
# El guion se pega justo después de <head>, así corre antes que la app. MUT=/tmp/claude-0 si existe (si no, TMPDIR) para las copias;
# cada copia se borra al terminar su corrida.
set -u
AQUI=$(cd "$(dirname "$0")" && pwd)
BASE=$(cd "${1:-$AQUI/../../app}" && pwd) || exit 1
MUT=${MUT:-$( [ -d /tmp/claude-0 ] && echo /tmp/claude-0 || echo "${TMPDIR:-/tmp}" )}
CASOS=${CASOS:-"b1 b2 b3 b4 b5 d1 d2 d3 d4 d5"}
export CHROME=${CHROME:-/opt/pw-browsers/chromium-1243/chrome-linux64/chrome}

copia() {   # copia <nombre-del-mutante o ''> → imprime la carpeta app de la copia
  local n=$1 d
  d=$(mktemp -d "$MUT/v790-mut-${n:-ninguno}-XXXXXX") || exit 1
  cp -r "$BASE" "$d/app"
  python3 - "$d/app/index.html" "$n" "$AQUI/mutantes.js" "${MAQUETA:+$AQUI/maqueta.js}" <<'PY'
import sys
p, n, mut, maq = sys.argv[1], sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else '')
t = open(p, encoding='utf-8').read()
i = t.index('<head>') + len('<head>')
js = '<script>window.__MUT=%r;</script>' % n
if n:
    js += '<script>' + open(mut, encoding='utf-8').read() + '</script>'
if maq:
    js += '<script>' + open(maq, encoding='utf-8').read() + '</script>'
open(p, 'w', encoding='utf-8').write(t[:i] + js + t[i:])
PY
  echo "$d/app"
}

correr() {  # correr <carpeta> <SOLO> → código de salida de arreglos.py; deja la última línea (resumen) en $RES
  local salida
  salida=$(cd "$AQUI/.." && SOLO=$2 python3 v790/arreglos.py "$1" 2>&1); local c=$?
  RES=$(printf '%s\n' "$salida" | grep '"resumen"' | tail -1)
  return $c
}

malos=0
if [ -n "${MAQUETA:-}" ]; then
  D=$(copia '')
  if correr "$D" "$(echo $CASOS | tr ' ' ',')"; then echo "sin mutante (maqueta): PASA, como debe"; else echo "sin mutante (maqueta): FALLA (la maqueta o la prueba están mal): $RES"; malos=$((malos+1)); fi
  rm -rf "$(dirname "$D")"
fi
for c in $CASOS; do
  D=$(copia "$c")
  if correr "$D" "$c"; then echo "mutante $c: el caso $c PASA — la prueba NO lo agarra"; malos=$((malos+1)); else echo "mutante $c: el caso $c falla, como debe · $RES"; fi
  rm -rf "$(dirname "$D")"
done
echo "mutantes que la prueba no agarra (o maqueta que no pasa): $malos"
[ "$malos" -eq 0 ]
