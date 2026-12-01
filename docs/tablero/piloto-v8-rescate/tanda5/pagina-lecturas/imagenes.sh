#!/bin/bash
# Arma las imágenes l-N-*.png de las lecturas: «como está» arriba (banda oscura) y la opción abajo (banda índigo), con el rótulo dentro.
# Uso: bash imagenes.sh (desde cualquier carpeta; corré antes node ver-lecturas.js, que deja las capturas c-*.png aquí).
# Los recortes (y0,y1 en px de CSS) salen de las posiciones que imprime ver-lecturas.js (ver-lecturas.log).
# SEGUNDA VUELTA (14 nov, después de la revisión): primero las imágenes que van a voto; al final, las de antes, que ya no son finales.
D=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-lecturas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas; W=${HC_SCRATCH:-/tmp}/lecturas-img; mkdir -p $W
cd /home/user || exit 1
# uno NOMBRE "Rótulo" a|d captura y0,y1   → un panel con su banda (a = oscura, d = índigo)
uno(){ python3 $H/paneles.py "$W/$1.png" "$2|$3|$D/$4.png|$5" >/dev/null || echo "FALLA $1"; }
# entero NOMBRE "Rótulo" a|d imagen-ya-armada   → un panel con su banda, sin recortar
entero(){ python3 $H/paneles.py "$W/$1.png" "$2|$3|$4" >/dev/null || echo "FALLA $1"; }
# raya NOMBRE ALTO_DEL_RECORTE_EN_PX_DE_CSS   → mete una raya crema de 8 px entre la banda y la captura (para que la banda índigo no se funda con el azul de la franja)
raya(){ python3 - "$W/$1.png" "$2" <<'P'
import sys
from PIL import Image
f=sys.argv[1]; im=Image.open(f).convert('RGB'); B=im.height-int(float(sys.argv[2])*2)
c=Image.new('RGB',(im.width,im.height+8),(246,241,231)); c.paste(im.crop((0,0,im.width,B)),(0,0)); c.paste(im.crop((0,B,im.width,im.height)),(0,B+8)); c.save(f)
P
}
# compone SALIDA "captura|y0,y1" ...   → apila recortes de varias capturas (mismo ancho) con 12 px de crema entre uno y otro
compone(){ python3 - "$D" "$@" <<'P'
import sys
from PIL import Image
D=sys.argv[1]; out=sys.argv[2]; ims=[]
for a in sys.argv[3:]:
    n,y=a.split('|'); y0,y1=[int(float(v)*2) for v in y.split(',')]; im=Image.open(D+'/'+n+'.png').convert('RGB'); ims.append(im.crop((0,y0,im.width,min(y1,im.height))))
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+24*(len(ims)-1)),(246,241,231)); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+24
c.save(out)
P
}
apila(){ python3 - "$@" <<'P'
import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+16*(len(ims)-1)),(246,241,231)); y=0
for i in ims: c.paste(i,((c.width-i.width)//2,y)); y+=i.height+16   # el panel más angosto (375 px) va centrado
c.save(out); print(out,c.size)
P
}

# ============================== VAN A VOTO ==============================
# 1 · «Por día» junto a los días que faltan. TEXTO NUEVO (sin aprobar) para la línea chica. Otro ejemplo: día de pago el 5 (30 días de período, faltan 24).
#     El recorte incluye «Tu plata» y «Lo que te queda este mes.»; una raya crema separa la banda del azul de la franja.
for w in "" _390 _375; do s=${w/_/-}
  uno 1a$w "Como está: «Por día ₡1,300» junto a «24 días»" a c-n1$w-esta 62,472; raya 1a$w 410
  uno 1b$w "Texto nuevo 1: «repartido en todo el mes»" d c-n1$w-r 62,472; raya 1b$w 410
  uno 1c$w "Texto nuevo 2: «de un día de pago al otro»" d c-n1$w-p 62,472; raya 1c$w 410
  apila $D/l-1-por-dia$s.png $W/1a$w.png $W/1b$w.png $W/1c$w.png
done
# 2 · el término «lo de más» en sus tres lugares más visibles (Deudas › Tu plan, hoja «Cuánto pago al mes», hoja «Qué podés mover»). TEXTO NUEVO (sin aprobar), una imagen por candidato.
dos(){ # dos SUFIJO y1-de-Tu-plan y0,y1-de-la-hoja-del-pago y0,y1-de-la-hoja-de-mover
  local w=$1 s=${1/_/-}
  for v in esta A B; do compone $W/2$v$w-junto.png "c-n2p$w-$v|92,$2" "c-n2b$w-$v|$3" "c-n2m$w-$v|$4"; done
  entero 2esta$w "Como está: «lo de más» en tres lugares" a $W/2esta$w-junto.png
  entero 2A$w "Texto nuevo A: «lo que ponés de más»" d $W/2A$w-junto.png
  entero 2B$w "Texto nuevo B: «lo que agregás»" d $W/2B$w-junto.png
  apila $D/l-2-termino-A$s.png $W/2esta$w.png $W/2A$w.png
  apila $D/l-2-termino-B$s.png $W/2esta$w.png $W/2B$w.png
}
dos ""   458 456,771 589,912
dos _390 480 456,771 571,894
dos _375 480 460,771 575,894
# 3 · «pagado el 6» (hoja «Pagos de este mes»): recorte desde la barrita hacia abajo; el nombre a la altura del monto y la fila con el mismo alto
uno 3a "Como está: «pagado el 6», sin mes" a c-n3-esta 198,478; raya 3a 280   # la banda oscura no se funde con la hoja oscura
uno 3b "Otra opción: «Pagado ✓», sin día" d c-n3-pagado 198,478
apila $D/l-3-pagado-el.png $W/3a.png $W/3b.png
# 4 · hoja «Cuánto pago al mes»: las dos cajitas pasan a renglones; el campo, su rótulo y la pregunta, como hoy
cuatro(){ local w=$1 s=${1/_/-}
  uno 4a$w "Como está: dos cajitas y el campo en medio" a c-n4$w-esta $2,956; raya 4a$w $((956-$2))
  uno 4b$w "Otra opción: renglones, raya y total" d c-n4$w-suma $3,956
  apila $D/l-4-tus-pagos$s.png $W/4a$w.png $W/4b$w.png
}
cuatro "" 456 561; cuatro _390 456 561; cuatro _375 460 565; cuatro _320 468 565
# 6 · «Tus deudas» dos veces: la recomendada es dejar las dos filas (decisión de Wil, 6t.1). El recorte incluye el renglón del título con «% de lo que te llega».
uno 6h "Como está: dos filas, cada una con su porcentaje" a c-l6-esta 92,514
uno 6i "Otra opción: una fila, barrita de dos tonos" d c-l6-tonos 92,441
apila $D/l-6-dos-filas.png $W/6h.png $W/6i.png
# 6 · lo que cuesta la otra opción
uno 6j "Lo que cuesta: a 375 px la leyenda va en dos renglones" d c-l6_375-tonos 92,454
uno 6k "Lo que cuesta: en el ahorro la barrita no se ve partida" d c-l6a-tonos 261,440
apila $D/l-6-costo.png $W/6j.png $W/6k.png
# 6 · anexo de noche, con su «como está»
uno 6l "Como está, de noche" a c-l6n-esta 92,649; raya 6l 557   # la banda oscura no se funde con la pantalla de noche
uno 6m "Otra opción, de noche" d c-l6n-tonos 92,576
apila $D/l-6-noche.png $W/6l.png $W/6m.png

# ============================== LAS DE ANTES (ya no son finales; no se borran) ==============================
# 2 (primera vuelta) · la puerta «Cambiar mi pago»: NO va
uno 2c "Como está: «Bajar lo de más»" a c-l2h-esta 589,956
uno 2d "Propuesta: «Cambiar mi pago», como en Deudas" d c-l2h-cambiar 589,956
apila $D/l-2-hoja-mover.png $W/2c.png $W/2d.png
# 5 · la nota del ✓: se queda como está (10 A y «1 Sí» del 27 oct)
uno 5a "Como está: la nota del ✓ sin ningún ✓" a c-l5-esta 92,568
uno 5b "Propuesta: sin la nota" d c-l5-sin 92,512
apila $D/l-5-nota-check.png $W/5a.png $W/5b.png
# 6 (primera vuelta) · tres opciones, dos tonos solos, el ahorro
uno 6a "Como está: «Tus deudas» dos veces" a c-l6-esta 203,514
uno 6b "Propuesta: una fila, «Pagadas 1 de 3»" d c-l6-una 203,433
uno 6c "Idea arriesgada: una barrita de dos tonos" d c-l6-tonos 203,441
apila $D/l-6-tus-deudas.png $W/6a.png $W/6b.png $W/6c.png
uno 6d "Propuesta: una fila, una barrita de dos tonos" d c-l6-tonos 203,441
apila $D/l-6-dos-tonos.png $W/6a.png $W/6d.png
uno 6e "Como está: «Ahorro de emergencia» dos veces" a c-l6a-esta 261,514
uno 6f "Propuesta: una fila, una barrita de dos tonos" d c-l6a-tonos 261,440
apila $D/l-6-ahorro.png $W/6e.png $W/6f.png
# 7 · «Una parte cada mes»: se queda como está (23 A)
uno 7a "Como está: ¿₡28,708 al año o al mes?" a c-l7-esta 345,568
uno 7b "Propuesta: «Una parte cada mes» debajo" d c-l7-parte 345,588
apila $D/l-7-gastos-ano.png $W/7a.png $W/7b.png
# 8 · «Nada por ahora»: se queda como está
uno 8a "Como está: «Ahorro al mes ₡0»" a c-l8-esta 178,506
uno 8b "Propuesta: «Nada por ahora»" d c-l8-nada 178,506
apila $D/l-8-ahorro-cero.png $W/8a.png $W/8b.png
