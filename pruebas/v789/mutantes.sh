#!/bin/bash
# mutantes.sh · hace una COPIA de la app con un error a propósito (un guion pegado antes de </body>, en la copia; la app del repo no se toca)
# y la deja en una carpeta nueva por corrida (mktemp: <MUT>/v789-mut-<nombre>-XXXXXX/app, MUT=/tmp/claude-0 si existe, si no el TMPDIR); imprime
# esa ruta. Uso: mutantes.sh <nombre> '<js>'   (BASE=carpeta-app para partir de otra, por defecto ../../app). Dos corridas a la vez no se pisan.
# Después: CHROME=... python emoji.py <la ruta que imprimió>. Los de LEEME.md están escritos ahí; ninguno lee el código de la v7.89:
# cambian lo que se ve (CSS), los atributos de #sheet o localStorage.
N=$1; JS=$2
BASE=${BASE:-$(cd "$(dirname "$0")/../../app" && pwd)}
case "$N" in */*|''|.*) echo "nombre raro: $N" >&2; exit 1;; esac
MUT=${MUT:-$( [ -d /tmp/claude-0 ] && echo /tmp/claude-0 || echo "${TMPDIR:-/tmp}" )}
D=$(mktemp -d "$MUT/v789-mut-$N-XXXXXX") || exit 1
cp -r "$BASE" "$D/app"
python3 - "$D/app/index.html" "$JS" <<'PY'
import sys
p, js = sys.argv[1], sys.argv[2]
t = open(p, encoding='utf-8').read()
i = t.rfind('</body>')
open(p, 'w', encoding='utf-8').write(t[:i] + '<script>' + js + '</script>\n' + t[i:])
PY
echo "$D/app"
