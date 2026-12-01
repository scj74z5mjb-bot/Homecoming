#!/bin/bash
# Arma la página de las dudas de las barritas. Uso: bash armar.sh (desde cualquier carpeta)
D=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas
cd /home/user && python3 $H/pagina3.py $D/dudas.json && python3 - <<'P'
p='/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas/dudas-de-las-barritas.html'
s=open(p,encoding='utf8').read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
s=s.replace('<p></p>','').replace('<div class="par"></div>','')
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w',encoding='utf8').write(s); print(len(s))
P
