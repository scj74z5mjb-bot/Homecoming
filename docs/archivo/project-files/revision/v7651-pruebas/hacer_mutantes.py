# Prueba del revisor · v7.65.1 · arma los mutantes con que se ve fallar r234.py. Solo lee la app; escribe copias.
# Uso: python3 hacer_mutantes.py /ruta/3c8adde/app/index.html /ruta/salida
import os, sys
F, OUT = sys.argv[1], sys.argv[2]
MUT = {
    'n1': [("(mp.filter(x=>x.paid).length)", "(mp.filter(x=>x.paid||x.part>0).length)")],                      # R2: el pago a medias cuenta como pagado
    'n2': [("t('mn_o_fund_to')", "t('mn_o_fund_done')")],                                                       # R2: el ahorro siempre «Apartado ✓»
    'n3': [("sub=t('sav_miss_when',{amount:money(miss)", "sub=t('sav_miss_when',{amount:money(miss+1)")],     # R3: {amount} con ₡1 de más
    'n4': [("month:t('date_my_short',{month:t('months_abbr').split(',')[d.getMonth()]", "month:t('date_my_short',{month:t('months_abbr').split(',')[(d.getMonth()+1)%12]")],  # R3: el mes que sigue
    'n5': [("const m=Math.ceil(pr[1]*e-S.fund.balance)", "const m=Math.round(pr[1]*e-S.fund.balance)")],       # R4: el ahorro redondeado
    'n6': [("(jn!=null&&a.id==='h'+jn)", "false")],                                                           # R4: línea también en la meta del tarrito
    'n7': [("(left=>t(left===1?'jar_left_one':'jar_left',{n:hrs(left)", "(left=>t(left===1?'jar_left_one':'jar_left',{n:hrs(left+1)")],  # R4: el tarrito con 1 h de más
    'n8': [("const m=Math.ceil(pr[1]-pr[0]);", "const m=Math.floor(pr[1]-pr[0]);")],                           # R4: hacia abajo
}
src = open(F, encoding='utf-8').read(); os.makedirs(OUT, exist_ok=True)
for m, cambios in MUT.items():
    s = src
    for a, b in cambios:
        assert s.count(a) == 1, (m, a, s.count(a)); s = s.replace(a, b)
    open(os.path.join(OUT, m + '.html'), 'w', encoding='utf-8').write(s); print(m, 'listo')
