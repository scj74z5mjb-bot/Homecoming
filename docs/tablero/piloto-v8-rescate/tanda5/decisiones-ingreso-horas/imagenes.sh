#!/bin/bash
# Arma las imágenes para las tarjetas: «Como está» arriba (banda oscura) y «Propuesta» abajo (banda índigo), con el rótulo dentro.
# Uso: bash imagenes.sh (antes: node capturas.js, que deja capturas/c-*.png y posiciones.json; los recortes de aquí salen de esas posiciones).
D=/mnt/project-files/diseno/v8-piloto/tanda5/decisiones-ingreso-horas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas
W=${HC_SCRATCH:-/tmp}/dih-img; mkdir -p $W; cd /home/user || exit 1
uno(){ python3 $H/paneles.py "$W/$1.png" "$2|$3|$D/capturas/c-$4.png|$5" >/dev/null || echo "FALLA $1"; }
apila(){ python3 - "$@" <<'P'
import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+16*(len(ims)-1)),(246,241,231)); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+16
c.save(out); print(out,c.size)
P
}
# ---- Decisión 1 (1B) ----
# Toda imagen que lleva texto nuevo lo dice en un rótulo: «texto nuevo, sin aprobar».
# (i) bienvenida, «Paso 3 de 4»
for v in "440-dia|0,524|0,564|Propuesta: semana, quincena o mes (texto nuevo, sin aprobar)" "320-dia|0,572|0,594|Propuesta (texto nuevo, sin aprobar)" "440-noche|0,524|0,564|Propuesta: semana, quincena o mes (texto nuevo, sin aprobar)"; do IFS='|' read k a b r <<<"$v"
  uno bi-a-$k "Como está: solo al mes, y un día del 1 al 31" a bv-ingreso-esta-$k $a
  uno bi-b-$k "$r" d bv-ingreso-prop-semana-$k $b
  apila $D/d1-bienvenida-ingreso-$k.png $W/bi-a-$k.png $W/bi-b-$k.png
done
python3 $H/paneles.py $D/d1-bienvenida-ingreso-tres-estados-440-dia.png "Por semana (texto nuevo, sin aprobar)|d|$D/capturas/c-bv-ingreso-prop-semana-440-dia.png|0,580" "Por quincena: el día de pago, sin decidir|d|$D/capturas/c-bv-ingreso-prop-quincena-440-dia.png|0,580" "Por mes: la nota cambia (texto nuevo)|d|$D/capturas/c-bv-ingreso-prop-mes-440-dia.png|0,580"
# (ii) formulario de deuda de Armá tu plan
uno fo-a-440-dia "Como está: pide cuota y día; no deja guardar" a form-esta-440-dia 396,1446
uno fo-m-440-dia "Propuesta: una casilla debajo de «Tipo» (texto nuevo, sin aprobar)" d form-prop-sin-marcar-440-dia 396,720
uno fo-b-440-dia "Propuesta: marcada, se van cuota, día y pólizas" d form-prop-440-dia 396,1196
apila $D/d1-formulario-deuda-440-dia.png $W/fo-a-440-dia.png $W/fo-m-440-dia.png $W/fo-b-440-dia.png
for v in "320-dia|400,1450|400,1200" "440-noche|396,1446|396,1196"; do IFS='|' read k a b <<<"$v"
  uno fo-a-$k "Como está: pide cuota y día; no deja guardar" a form-esta-$k $a
  uno fo-b-$k "Propuesta (texto nuevo, sin aprobar)" d form-prop-$k $b
  apila $D/d1-formulario-deuda-$k.png $W/fo-a-$k.png $W/fo-b-$k.png
done
# (iii) Deudas con «El camino a casa»
uno de-a "Como está: cuota y día inventados (₡10,000, el 30)" a deudas-rafa-hoy 380,816
uno de-b "Propuesta: los ₡10,000 son lo de más; el aro marca la deuda que lo recibe" d deudas-rafa-prop 380,760
uno de-c "Propuesta sin nada de más («sin cuota fija»: texto nuevo, sin aprobar)" d deudas-rafa-prop0 380,816
apila $D/d1-deudas-camino-440-dia.png $W/de-a.png $W/de-b.png $W/de-c.png
# (iii) Hoy, con la refri ya pagada este mes: como está y las dos formas, lado a lado
# Forma B: una deuda sin cuota nunca es «Tu próximo pago». Antes de pagar la refri, Hoy enseña la refri (capturas/c-hoy-formaB-refri-pendiente.png), igual que hoy.
python3 $H/paneles.py $D/d1-hoy-dos-formas-440-dia.png "Como está: «Toca pagar el 30», una fecha inventada|a|$D/capturas/c-hoy-rafa-hoy.png|0,438" "Forma A: «Sin fecha de pago.» (texto nuevo, sin aprobar)|d|$D/capturas/c-hoy-rafa-prop.png|0,438" "Forma B: el vecino no sale en Hoy; ya no queda nada con fecha|d|$D/capturas/c-hoy-formaB-refri-pagada.png|0,438"
rm -f $D/d1-hoy-440-dia.png
# ---- Decisión 2 (2B) ----
# (i) la bienvenida YA pregunta las horas: no cambia
for v in "440-dia|0,760" "320-dia|0,780" "440-noche|0,760"; do IFS='|' read k a <<<"$v"
  python3 $H/paneles.py $D/d2-bienvenida-horas-$k.png "Como está y propuesta: ya pregunta las horas; no cambia|a|$D/capturas/c-bv-horas-esta-$k.png|$a"
done
# (ii) «unos N meses de trabajo» (Hoy) y «una semana de trabajo» (Progreso), con 48 h a la semana
uno me-a "Como está: el mes vale 173 h. 1,741 ÷ 173 ≈ 10" a hoy-marce-esta 914,1106
uno me-b "Propuesta: su mes vale 208 h. 1,741 ÷ 208 ≈ 8" d hoy-marce-prop 914,1106
apila $D/d2-hoy-meses-de-trabajo-440-dia.png $W/me-a.png $W/me-b.png
uno se-a "Como está: la semana vale 40 h. 40 − 36 = 4" a progreso-marce-esta 0,376
uno se-b "Propuesta: su semana vale 48 h. 48 − 36 = 12" d progreso-marce-prop 0,370
apila $D/d2-progreso-semana-de-trabajo-440-dia.png $W/se-a.png $W/se-b.png
# (iii) el orden recomendado (Armá tu plan, paso 4): persona de ejemplo con 48 h; la más cara ahorra ₡203,652 = 45 h
uno or-a "Como está: 45 h son más que 40. Sugiere la más cara" a orden-esta 0,520
uno or-b "Propuesta: 45 h son menos que sus 48. Sugiere la más pequeña" d orden-prop 0,576
apila $D/d2-orden-recomendado-440-dia.png $W/or-a.png $W/or-b.png
