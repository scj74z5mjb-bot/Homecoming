# Prueba del revisor · v7.65 · arma los 11 mutantes con que se vio fallar cada prueba. Solo lee la app; escribe copias.
# Uso: python3 hacer_mutantes.py /ruta/v765/app/index.html /ruta/salida
# Cada cambio busca un pedazo que aparece una sola vez en index.html (si no, para). m10 y m11 van en carpetas con el resto de app/
# (v759test.py sirve una carpeta entera); los demás, como mN.html.
import os, sys, shutil
F, OUT = sys.argv[1], sys.argv[2]
MUT = {
    'm1': [("k=Math.min(pr,d.balance),bad=", "k=pr,bad=")],                              # R1: cajitas sin el tope al saldo
    'm2': [("hrs(hoursAdd(k))", "hrs(k/hourly())")],                                       # R1: horas sin piso
    'm3': [("interest:cents(i+pr-k)", "interest:cents(i)")],                               # R1: lo guardado cambia
    'm4': [("dm>0?[[t('wi_sooner'),mo]]", "dm>=0?[[t('wi_sooner'),mo]]")],                 # R5: «Terminás antes 0 meses»
    'm5': [("!cuo&&Math.round(Math.abs(di))!==0", "!cuo")],                               # R5: cajita de intereses con ₡0
    'm6': [("t(X?'wi_more_int':'wi_int')", "t('wi_int')")],                               # R5: nunca «Más intereses»
    'm7': [("[t('wi_yours'),money(half)]", "[t('wi_yours'),money(amt)]")],                 # R5: «Para vos» con el monto entero
    'm8': [("[t('wi_left'),money(f-v)]", "[t('wi_left'),money(f)]")],                     # R5: «Te quedan» con el ahorro entero
    'm9': [("monthsText(S.fund.balance/need)", "monthsText(S.fund.balance/S.essentials)")],  # R5: sin trabajo, solo lo básico
    'm10': [("PI0.key&&PI0.key!=='pay_int_over'?payIntText(d,PI0):''", "PI0.key?payIntText(d,PI0):t('pay_hint')"),
            ("r.key&&r.key!=='pay_int_over'?payIntText(d,r):''", "r.key?payIntText(d,r):t('pay_hint')")],  # pruebas: #pHint como en la v7.64
    'm11': [("r&&r.key==='pay_int_over'?payIntText(d,r)", "r&&r.key==='nunca'?payIntText(d,r)")],  # pruebas: #pOver nunca dice «no alcanza»
}
src = open(F, encoding='utf-8').read(); os.makedirs(OUT, exist_ok=True)
for m, cambios in MUT.items():
    s = src
    for a, b in cambios:
        assert s.count(a) == 1, (m, a, s.count(a)); s = s.replace(a, b)
    if m in ('m10', 'm11'):
        d = os.path.join(OUT, m); app = os.path.dirname(os.path.abspath(F))
        if os.path.exists(d): shutil.rmtree(d)
        shutil.copytree(app, d); open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
    else:
        open(os.path.join(OUT, m + '.html'), 'w', encoding='utf-8').write(s)
    print(m, 'listo')
