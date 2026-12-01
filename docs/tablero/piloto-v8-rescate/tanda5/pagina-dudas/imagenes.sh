#!/bin/bash
# Arma las cinco imágenes de la página: cada una apila «como está» y la variante, con su rótulo dentro.
D=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas; W=${HC_SCRATCH:-/tmp}/dudas-img; mkdir -p $W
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
uno a1 "Como está: el % sin rótulo" a d-de-que-voto 300,551
uno a2 "Con rótulo: «% de lo que te llega»" d d-de-que-rotulo 300,551
apila $D/q-de-que.png $W/a1.png $W/a2.png
uno b1 "Como está: la fila sin monto dice «0 %»" a d-sin-monto-cero 549,694
uno b2 "Sin monto: sin barrita y sin porcentaje" d d-sin-monto-nada 549,694
apila $D/q-sin-monto.png $W/b1.png $W/b2.png
uno n1 "Como está: el número y debajo «No alcanza por»" a d-negativo-voto 0,362
# banda oscura en las dos: la pantalla es índigo y la banda índigo se confunde con ella
uno n2 "Propuesta: «No alcanza por» en vez de «Lo que te queda este mes.»" a d-negativo-arriba 0,330
apila $D/q-negativo.png $W/n1.png $W/n2.png
uno e1 "En inglés, con espacio: «36 %»" a d-ingles-con 300,694
uno e2 "En inglés, sin espacio (lo usual en inglés): «36%»" d d-ingles-sin 300,694
apila $D/q-ingles.png $W/e1.png $W/e2.png
# Informativa (no es pregunta): una fila partida en dos partes
uno c0 "Antes de anotar un pago: «Tus deudas» dice 36 %" a d-entera-voto 468,551
uno c1 "Con ₡210,000 pagados: cada parte con su monto, 14 % y 21 %" a d-partida-solo 387,551
apila $D/q-partida.png $W/c0.png $W/c1.png
