# Copias del revisor para probar las pruebas de 6t.2 · 28 oct 2026. No es la construcción de App: cambia una sola línea de app/index.html.
# Uso: python3 -I hacer_copias6t.py <carpeta app de 275803e o 2ff39a4 (las dos son iguales)> <carpeta de salida>
# Deja <salida>/escrita (6t.2 tal como está escrita: yrDone(y) ? 0 : round(amount/12)) y cinco mutantes de esa línea, cada uno en su carpeta
# con los demás archivos de app/ al lado (sin ellos, la consola marca un archivo que falta).
import os, sys, shutil
APP, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(APP, 'index.html'), encoding='utf-8').read()
VIEJA = '(y.once&&y.paid?0:Math.round(y.amount/12))'
assert src.count(VIEJA) == 1, 'la línea de yearlyMonthly no está una sola vez'
COPIAS = {
    'escrita': '(yrDone(y)?0:Math.round(y.amount/12))',
    'm1_cualquier_pagado': '(y.paid?0:Math.round(y.amount/12))',                      # pagado una vez, deja de restar para siempre
    'm2_anio_calendario': "(y.paid&&(y.once||String(y.paid).slice(0,4)===localISO().slice(0,4))?0:Math.round(y.amount/12))",  # vuelve el 1 ene, sea cual sea su mes
    'm3_floor': '(yrDone(y)?0:Math.floor(y.amount/12))',                               # redondea para abajo
    'm4_ultimo_dia_incluido': '(y.paid&&(y.once||y.paid>=localISO(new Date(yrNextYear(y)-1,y.month,0)))?0:Math.round(y.amount/12))',  # pagado el último día del mes de cobro cuenta para el ciclo siguiente
    'm5_mes_de_cobro_resta': '(y.paid&&(y.once||y.paid>localISO(new Date((today().getMonth()+1<y.month?today().getFullYear():today().getFullYear()+1)-1,y.month,0)))?0:Math.round(y.amount/12))',  # en su mes de cobro vuelve a restar
}
for nombre, linea in COPIAS.items():
    d = os.path.join(OUT, nombre)
    shutil.rmtree(d, ignore_errors=True); shutil.copytree(APP, d)
    s = src.replace(VIEJA, linea); assert s.count(linea) == 1
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    print(nombre)
