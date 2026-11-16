# Arma copias de la app con la propuesta 6t.7, para comparar. No es código para subir: solo para la revisión.
#  v0: la app tal cual (f296a9af, v7.70.2).
#  v1: «solo la suma»: monthParts resta el resto de las deudas en ₡0 con pagos del mes; las filas de monthPayments no cambian.
#  v2: «en la fila»: la fila pagada de una deuda en ₡0 con menos de su parte lleva all:true y rest (como la marca), y monthParts la cuenta.
#  v3: como v2, con el umbral de liveName (8e.7): saldo < ₡1 en lugar de ≤ 0,005.
import os, shutil, sys
SRC, OUT = sys.argv[1], sys.argv[2]
html = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()

PEND = "pend=d.balance<=.005&&reg[i].length?0:Math.max(0,plan-paidR[i]);"
FILA = "if(reg[i].length&&pend<=0)return{d,amount:paidR[i],paid:reg[i][0],paidTotal:paidR[i],part:0,target:false,clears:false,plan};"
GUARD = "rest=live&&!('budget' in o)&&S.payments.some(p=>p.all===1&&!p.extra&&p.date.startsWith(ym))?monthPayments().reduce((a,x)=>a+(x.all?x.rest:0),0):0;"
for s in (PEND, FILA, GUARD):
    assert html.count(s) == 1, ('no es único', s[:60], html.count(s))

def con(cambios):
    h = html
    for a, b in cambios:
        assert h.count(a) == 1
        h = h.replace(a, b)
    return h

CERO = "S.debts.some(d=>d.balance<=.005&&monthRegular(d,ym).length)"
CERO1 = "S.debts.some(d=>d.balance<1&&monthRegular(d,ym).length)"
v1_guard = ("rest=live&&!('budget' in o)&&(S.payments.some(p=>p.all===1&&!p.extra&&p.date.startsWith(ym))||" + CERO + ")?monthPayments().reduce((a,x)=>a+(x.all?x.rest:"
            "(x.paid&&!x.d.gone&&x.d.balance<=.005?Math.max(0,Math.round((x.plan||0)-(x.paidTotal||0))):0)),0):0;")
v2_fila = ("if(reg[i].length&&pend<=0)return{d,amount:paidR[i],paid:reg[i][0],paidTotal:paidR[i],part:0,target:false,clears:false,plan,"
           "...(d.balance<=.005&&Math.round(plan-paidR[i])>=1?{all:true,rest:Math.round(plan-paidR[i])}:{})};")
v2_guard = "rest=live&&!('budget' in o)&&(S.payments.some(p=>p.all===1&&!p.extra&&p.date.startsWith(ym))||" + CERO + ")?monthPayments().reduce((a,x)=>a+(x.all?x.rest:0),0):0;"
V = {
    'v0': html,
    'v1': con([(GUARD, v1_guard)]),
    'v2': con([(FILA, v2_fila), (GUARD, v2_guard)]),
    'v3': con([(PEND, PEND.replace('d.balance<=.005', 'd.balance<1')), (FILA, v2_fila.replace('d.balance<=.005', 'd.balance<1')), (GUARD, v2_guard.replace(CERO, CERO1))]),
}
for k, h in V.items():
    d = os.path.join(OUT, k)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(SRC, d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
    print(k, len(h), 'cambia' if h != html else 'igual')
