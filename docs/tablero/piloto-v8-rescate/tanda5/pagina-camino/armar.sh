#!/bin/bash
# Arma la página «El camino: dos decisiones»: texto de camino.json, imágenes hechas con herramientas/paneles.py desde cap/ (las saca capturar.js).
# BORRADOR=1 deja pasar las líneas MEDIR y REVISION sin llenar. Uso: bash armar.sh (dentro de esta carpeta)
S=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-camino
cd $P/ && python3 $P/herramientas/pagina3.py $P/camino.json && python3 - <<'PY'
import os
p='/mnt/project-files/diseno/v8-piloto/tanda5/pagina-camino/el-camino-dos-decisiones.html'; s=open(p).read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
s=s.replace('<p></p>','')
assert '[[' not in s.split('<main>')[1], 'queda un marcador sin llenar'
assert os.environ.get('BORRADOR') or ('REVISION' not in s and 'MEDIR' not in s), 'falta la línea de la revisión o de la medición'
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w').write(s)
PY
node $S/arte/pag/ver3.js $P/el-camino-dos-decisiones.html | tr '\n' ' '; node $S/hsh/ver-pag.js $P/el-camino-dos-decisiones.html
