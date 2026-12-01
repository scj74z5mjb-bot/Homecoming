#!/bin/bash
# Arma las imágenes finales: «Como está» arriba (banda oscura) y «Propuesta» abajo (banda índigo), con el rótulo dentro.
# Uso: bash imagenes.sh (antes: node propuestas.js todo && node ajustes.js, que dejan capturas/*.png). Recortes en px de CSS.
D=/mnt/project-files/diseno/v8-piloto/tanda5/arreglos-persona-nueva; C=$D/capturas; H=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas
W=${HC_SCRATCH:-/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad}/pn-img; mkdir -p $W
cd /home/user || exit 1
fila(){ o=$1; shift; python3 $H/paneles.py "$W/$o.png" "$@" >/dev/null || echo "FALLA $o"; }
apila(){ python3 - "$@" <<'P'
import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
c=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+16*(len(ims)-1)),(246,241,231)); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+16
c.save(out); print(out,c.size)
P
}
# (a) A1 · ordenada
fila a1a "Como está: «el 15 de noviembre», un día que nadie dio|a|$C/c-a-es-hoy.png|0,700"
fila a1b "Propuesta ordenada: sin fecha ni recordatorio hasta armar el plan|d|$C/p-a1-es-hoy.png|0,700"
apila $D/a1-sin-fecha.png $W/a1a.png $W/a1b.png
# (a) A2 · arriesgada
fila a2a "Como está: un pago con fecha inventada, antes del plan|a|$C/c-a-es-hoy.png|0,956"
fila a2b "Propuesta arriesgada: primero tus horas y un solo botón|d|$C/p-a2-es-hoy.png|0,956"
apila $D/a2-primero-el-plan.png $W/a2a.png $W/a2b.png
# (b) B1 · ordenada
fila b1a "Como está: el campo no dice moneda|a|$C/c-b-en-plan-campo.png|396,940" "Y 3,200 dólares quedan como ₡3,200|a|$C/c-b-en-plan-guardado.png|0,544"
fila b1b "Propuesta ordenada: el símbolo dentro del campo|d|$C/p-b1-en-plan-campo.png|396,940" "Igual en la bienvenida, sin «(₡)» en el rótulo|d|$C/p-b1-en-bienvenida-q3.png|0,544"
apila $D/b1-simbolo-en-el-campo.png $W/b1a.png $W/b1b.png
# (b) B2 · arriesgada
fila b2a "Como está: la moneda va pequeña en el rótulo|a|$C/c-b-en-bienvenida-q1.png|0,956" "Y solo se cambia en Ajustes|a|$C/c-b-en-ajustes-moneda.png|0,956"
fila b2b "Propuesta arriesgada: la moneda es un botón en el primer monto|d|$C/p-b2-en-bienvenida-q1.png|0,956" "Tocarlo abre la hoja que ya existe|d|$C/p-b2-en-bienvenida-moneda.png|0,956"
apila $D/b2-moneda-en-el-primer-monto.png $W/b2a.png $W/b2b.png
# lo recomendado, además: de noche a 440, a 320 de día y en inglés (o en español, si la base ya es en inglés)
fila a2r "A2 de noche|d|$C/p-a2-es-hoy-noche.png|0,956" "A2 a 320 px|d|$C/p-a2-es-hoy-320.png|0,956" "A2 en inglés|d|$C/p-a2-en-hoy.png|0,956"; cp $W/a2r.png $D/a2-noche-320-ingles.png
fila a1r "A1 de noche|d|$C/p-a1-es-hoy-noche.png|0,700" "A1 a 320 px|d|$C/p-a1-es-hoy-320.png|0,700" "A1 en inglés|d|$C/p-a1-en-hoy.png|0,700"; cp $W/a1r.png $D/a1-noche-320-ingles.png
fila b1r "B1 de noche (inglés)|d|$C/p-b1-en-noche-plan-campo.png|396,940" "B1 a 320 px (español)|d|$C/p-b1-es-320-plan-campo.png|400,964" "B1 en español|d|$C/p-b1-es-plan-campo.png|396,940"; cp $W/b1r.png $D/b1-noche-320-espanol.png
fila b2r "B2 de noche (inglés)|d|$C/p-b2-en-noche-bienvenida-q1.png|0,620" "B2 a 320 px (español)|d|$C/p-b2-es-320-bienvenida-q1.png|0,620" "B2 en español|d|$C/p-b2-es-bienvenida-q1.png|0,620"; cp $W/b2r.png $D/b2-noche-320-espanol.png
ls -la $D/*.png
