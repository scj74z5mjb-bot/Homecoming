#!/bin/bash
# Arma la carpeta para publicar el prototipo como artefacto.
# Uso: bash herramientas/prototipo/armar.sh [rama] [carpeta de salida]
#   Deja en la carpeta: index.html (la app misma, sin service worker ni manifiesto, con la barra «Prototipo» adentro), stk/ e icons/.
#   Después se publica index.html como artefacto con files = stk/*, icons/*. Probar antes con:
#   cd <carpeta> && python3 <repo>/herramientas/prototipo/probar.py
# v2 (2026-10-02): sin iframe. En el iPhone, la app dentro de un iframe dentro del visor de claude.ai pasaba el
#   desplazamiento al marco de afuera y la pantalla «se pasaba yendo para abajo».
# v3 (2026-10-02): sin sus propios doctype/html/head/body, como pide el visor.
# la v2 usaba una entrada que saltaba a app.html con location.replace; el visor real mostró «Couldn't load
#   this Artifact» (probado solo en una imitación local). Ahora index.html ES la app: sin iframe y sin saltar de archivo.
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
# el visor de claude.ai envuelve la página en su propio esqueleto (doctype, html, head, body): se quitan los de la app
for t in ('<!doctype html>','<head>','</head>','</body>','</html>'):
    assert s.count(t)==1,t; s=s.replace(t,'',1)
assert s.count('<html lang="es-CR">')==1; s=s.replace('<html lang="es-CR">','<script>document.documentElement.lang="es-CR"</script>',1)
assert s.count('<body>')==1; s=s.replace('<body>','',1)
import re
assert len(re.findall(r'<title>[^<]*</title>',s))==1; s=re.sub(r'<title>[^<]*</title>','<title>Homecoming prototipo</title>',s,count=1)
open(p,'w',encoding='utf-8').write(s)
print('app.html',len(s))
PY
mv "$P/app.html" "$P/index.html"
echo "REF $(git rev-parse --short $REF)" > $P/REF
