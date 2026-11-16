# Revisión de la cuenta v7.80 · ¿la copia de la prueba con las lecturas de 80-Q (parche_80q.py) todavía ve los errores?
# Arma copias de la app de proto/v780-wip @ 83a5c65c con UN cambio cada una. La prueba con el parche tiene que fallar con cada copia.
# Cada cambio reemplaza un texto que aparece una sola vez en index.html; si no, para.
# Uso: python mutantes_app.py <carpeta app> <carpeta de copias>
import os, shutil, sys

APP, OUT = sys.argv[1], sys.argv[2]
MUT = {
    # «Lo que te queda» (Tu plata, Hoy, «Por día») sin restar G (B7)
    'queda_sin_G': ("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}"),
    # el total de «Tu mes» como antes de 80-Q1: el monto sin signo
    'total_sin_signo': ("${free>=0?pfSigned(LN):money(-LN)}", "${money(Math.abs(LN))}"),
    # la cajita que se pasó vuelve a decir «de {a_i}» (antes de 80-Q8)
    'cajita_con_de': ("g.a>0?(g.r<0?`<b>${t('bg_over')}</b>`:t('bg_de',{amount:money(g.a)})):g.s>0?t('bg_none'):''",
                      "g.a>0?(g.r<0?`<b>${t('bg_over')}</b> `+t('bg_de',{amount:money(g.a)}):t('bg_de',{amount:money(g.a)})):g.s>0?t('bg_none'):''"),
    # la barrita de un grupo sin monto y sin gastos sale llena
    'barrita_a0_llena': ("sub+bgB(g.c,g.a>0?bgPct(g.s,g.a):g.s>0?100:0)", "sub+bgB(g.c,g.a>0?bgPct(g.s,g.a):100)"),
}
malos = 0
for nombre, (viejo, nuevo) in MUT.items():
    d = os.path.join(OUT, nombre)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(APP, d)
    p = os.path.join(d, 'index.html')
    s = open(p, encoding='utf-8').read()
    n = s.count(viejo)
    if n != 1:
        print(f'PARA {nombre}: aparece {n} veces')
        malos += 1
        continue
    open(p, 'w', encoding='utf-8').write(s.replace(viejo, nuevo))
    print('ok', nombre)
sys.exit(1 if malos else 0)
