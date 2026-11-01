#!/bin/bash
# mutantes.sh · hace una COPIA de la app con un error a propósito (un guion pegado antes de </body>, en la copia; la app del repo no se toca)
# y la deja en /tmp/claude-0/v789s/mut/<nombre>/app. Uso: mutantes.sh <nombre> '<js>'   (BASE=carpeta-app para partir de otra, por defecto ../../app)
# Después: CHROME=... python emoji.py /tmp/claude-0/v789s/mut/<nombre>/app. Los de LEEME.md están escritos ahí; ninguno lee el código de la v7.89:
# cambian lo que se ve (CSS), los atributos de #sheet o localStorage.
N=$1; JS=$2
BASE=${BASE:-$(cd "$(dirname "$0")/../../app" && pwd)}
D=/tmp/claude-0/v789s/mut/$N
rm -rf "$D"; mkdir -p "$D"; cp -r "$BASE" "$D/app"
python3 - "$D/app/index.html" "$JS" <<'PY'
import sys
p, js = sys.argv[1], sys.argv[2]
t = open(p, encoding='utf-8').read()
i = t.rfind('</body>')
open(p, 'w', encoding='utf-8').write(t[:i] + '<script>' + js + '</script>\n' + t[i:])
PY
echo "$D/app"
