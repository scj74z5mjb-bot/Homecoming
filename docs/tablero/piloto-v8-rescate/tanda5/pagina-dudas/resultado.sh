#!/bin/bash
# Imágenes de «antes y después» de los cuatro votos de Wil (14 nov 09:05Z a 09:08Z). «Antes» = captura de antes del voto; «después» = la capa real (ver-dudas.js con VARS=capa).
D=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas; W=${HC_SCRATCH:-/tmp}/dudas-res; mkdir -p $W
uno(){ python3 $H/paneles.py "$W/$1.png" "$2|$3|$D/$4.png|$5" >/dev/null; }
apila(){ python3 - "$@" <<'P'
import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+16*(len(ims)-1)),(246,241,231)); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+16
c.save(out); print(out,c.size)
P
}
uno a1 "Antes: el % sin rótulo" a antes-de-que-voto 300,551
uno a2 "Después: «% de lo que te llega»" d d-de-que-capa 300,551
apila $D/r-de-que.png $W/a1.png $W/a2.png
uno b1 "Antes: la fila sin monto decía «0 %»" a antes-sin-monto-cero 549,694
uno b2 "Después: sin barrita y sin porcentaje" d d-sin-monto-capa 563,694
apila $D/r-sin-monto.png $W/b1.png $W/b2.png
uno n1 "Antes: el número y debajo «No alcanza por»" a antes-negativo-voto 0,362
uno n2 "Después: «No alcanza por» antes del número" a d-negativo-capa 0,330
apila $D/r-negativo.png $W/n1.png $W/n2.png
uno e1 "Antes, en inglés: «36 %» con espacio" a antes-ingles-con 300,694
uno e2 "Después, en inglés: «36%» sin espacio" d d-ingles-capa 300,694
apila $D/r-ingles.png $W/e1.png $W/e2.png
