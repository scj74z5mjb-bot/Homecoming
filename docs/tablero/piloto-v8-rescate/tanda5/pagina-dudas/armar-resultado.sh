#!/bin/bash
# Arma la página con el resultado de los cuatro votos de Tu plata. Uso: bash armar-resultado.sh (desde cualquier carpeta)
D=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas
grep -c 'PRUEBA1\|PRUEBA2\|"REVISION"' $D/resultado.json | grep -qx 0 || { echo "faltan PRUEBA1, PRUEBA2 o REVISION en resultado.json"; exit 1; }
cd /home/user && python3 $H/pagina3.py $D/resultado.json && python3 - <<'P'
p='/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas/votos-en-la-maqueta.html'
s=open(p,encoding='utf8').read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
s=s.replace('<p></p>','').replace('<div class="par"></div>','')
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w',encoding='utf8').write(s); print(len(s))
P
