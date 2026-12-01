#!/bin/bash
# Arma la página «El camino con cuotas»: texto de cuotas.json, imágenes hechas con herramientas/paneles.py desde cap/ (las captura boceto/cap.js y boceto/hoja.js).
# BORRADOR=1 deja pasar la línea de la revisión sin llenar. Uso: bash armar.sh
S=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-cuotas
cd $P/ && python3 $P/herramientas/pagina3.py $P/cuotas.json && python3 - <<'PY'
import os
p='/mnt/project-files/diseno/v8-piloto/tanda5/pagina-cuotas/el-camino-con-cuotas.html'; s=open(p).read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
s=s.replace('<p></p>','')
assert '[[' not in s.split('<main>')[1], 'queda un marcador sin llenar'
assert os.environ.get('BORRADOR') or 'REVISION' not in s, 'falta la línea de la revisión'
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w').write(s)
PY
node $S/arte/pag/ver3.js $P/el-camino-con-cuotas.html | tr '\n' ' '; node $S/hsh/ver-pag.js $P/el-camino-con-cuotas.html
