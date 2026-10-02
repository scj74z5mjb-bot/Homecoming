#!/bin/bash
# Arma la carpeta para publicar el prototipo como artefacto.
# Uso: bash herramientas/prototipo/armar.sh [rama] [carpeta de salida]
#   Deja en la carpeta: index.html (entrada mínima que abre app.html en el mismo marco), app.html (la app sin service worker
#   ni manifiesto, con la barra «Prototipo» adentro), stk/ e icons/.
#   Después se publica index.html como artefacto con files = app.html, stk/*, icons/*. Probar antes con:
#   cd <carpeta> && python3 <repo>/herramientas/prototipo/probar.py
# v2 (2026-10-02): sin iframe. En el iPhone, la app dentro de un iframe dentro del visor de claude.ai pasaba el
#   desplazamiento al marco de afuera y la pantalla «se pasaba yendo para abajo». Ahora la app se abre sola en el marco del visor.
set -e
P="${2:-$HOME/prototipo-pub}"; mkdir -p "$P"
AQUI="$(cd "$(dirname "$0")" && pwd)"
REF=${1:-proto/union}
cd "$AQUI/../.."
git show $REF:app/index.html > $P/app.html
rm -rf $P/stk && mkdir -p $P/stk
for f in $(git ls-tree --name-only $REF app/stk/); do git show $REF:$f > $P/stk/$(basename $f); done
mkdir -p $P/icons; for n in icon-180 icon-192; do git show $REF:app/icons/$n.png > $P/icons/$n.png; done
python3 - "$P/app.html" "$AQUI/barra.html" <<'PY'
import sys
p,b=sys.argv[1],sys.argv[2];s=open(p,encoding='utf-8').read()
a='<link rel="manifest" href="manifest.webmanifest">'
assert s.count(a)==1;s=s.replace(a,'')
i=s.index("if('serviceWorker' in navigator&&location.protocol.startsWith('http')){navigator.serviceWorker.register('./sw.js')")
s=s[:i]+'if(false&&'+s[i+3:]
assert s.count('<body>')==1
s=s.replace('<body>','<body>'+open(b,encoding='utf-8').read(),1)
open(p,'w',encoding='utf-8').write(s)
print('app.html',len(s))
PY
cp "$AQUI/entrada.html" "$P/index.html"
echo "REF $(git rev-parse --short $REF)" > $P/REF
