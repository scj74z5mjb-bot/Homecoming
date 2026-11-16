# Arma copias de la app para comparar las propuestas de K003 y K002. No es código para subir: solo para la revisión.
#  v0: la app tal cual (proto/v7811, v7.81.1).
#  v1: K003 estrecha: la parte de deudas es mín(pago al mes, suma de las partes de «Pagos de este mes») − resto; sin deudas con saldo, el ✓ sale siempre.
#  v2: K003 amplia: la parte de deudas es la suma de las partes − resto (sin el mín); el mismo ✓.
#  v3: K002 en la fuente: un pago que deja la deuda con menos de DEUDA_EN_CERO la deja en 0 y guarda los céntimos en el pago (cero); «Deshacer» los devuelve.
#  v4: K002 al leer: liveName, la fila del mes, live de monthParts y los dos stickers usan saldo < DEUDA_EN_CERO; el saldo guardado no cambia.
#  v5: v1 + v3.
#  v6: v2 + v3 (el paquete que se recomienda).
# Cada cambio reemplaza un texto que aparece una sola vez; si no, para.
import os, shutil, sys
SRC, OUT = sys.argv[1], sys.argv[2]
html = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()

GUARD = "rest=live&&!('budget' in o)&&(S.payments.some(p=>p.all===1&&!p.extra&&p.date.startsWith(ym))||S.debts.some(d=>d.balance<DEUDA_EN_CERO&&monthRegular(d,ym).length)) /* v7.70.3 · 6t.7 punto 2 */?monthPayments().reduce((a,x)=>a+(x.all?x.rest:0),0):0;"
RET = "debt:'budget' in o?plan:live?plan-rest:paid,"
CHK = ":p.paid>=p.plan-.5; /* v7.70.2"
REC = "...(all?{all:1}:{})},"
NB = "nb=cents(Math.max(0,d.balance-k));"
UNDO = "if(d&&isFinite(cents(d.balance+k)))d.balance=cents(d.balance+k);"
XPUSH = "S.payments.push({id:pid,debt:d.id,date:okDate($('xDate').value),total:pr,interest:0,ins:0,extra:true});"
XBAL = "d.balance=cents(Math.max(0,d.balance-pr));dropOnb();"
LIVEN = "function liveName(d){return d.balance>.005&&!(d.balance<1&&monthRegular(d).length>0);}"
PEND = "pend=fin?0:Math.max(0,plan-paidR[i]);"
LIVE = "live=S.debts.some(d=>d.balance>.005),plan=r("
ST1 = "done:()=>S.debts.some(d=>d.balance<=0&&S.payments.some(p=>p.debt===d.id))}"
ST2 = "done:()=>S.debts.length>0&&S.debts.every(d=>d.balance<=0)&&S.payments.length>0}"
for s in (GUARD, RET, CHK, REC, NB, UNDO, XPUSH, XBAL, LIVEN, PEND, LIVE, ST1, ST2):
    assert html.count(s) == 1, ('no es único', s[:60], html.count(s))

def con(cambios):
    h = html
    for a, b in cambios:
        assert h.count(a) == 1, a[:60]
        h = h.replace(a, b)
    return h

COND = "(S.payments.some(p=>p.all===1&&!p.extra&&p.date.startsWith(ym))||S.debts.some(d=>d.balance<DEUDA_EN_CERO&&monthRegular(d,ym).length))"
G1 = "MP=live&&!('budget' in o)?monthPayments():null,sumP=MP?r(MP.reduce((a,x)=>a+(+x.plan||0),0)):plan,rest=MP&&" + COND + "?MP.reduce((a,x)=>a+(x.all?x.rest:0),0):0;"
K3_EST = [(GUARD, G1), (RET, "debt:'budget' in o?plan:live?Math.min(plan,sumP)-rest:paid,"), (CHK, ":true; /* v7.70.2")]
K3_AMP = [(GUARD, G1), (RET, "debt:'budget' in o?plan:live?sumP-rest:paid,"), (CHK, ":true; /* v7.70.2")]
K2_FUENTE = [(REC, "...(all?{all:1}:{}),...(cents(d.balance-k)>0&&cents(d.balance-k)<DEUDA_EN_CERO?{cero:cents(d.balance-k)}:{})},"),
             (NB, "nb=cents(Math.max(0,d.balance-k))<DEUDA_EN_CERO?0:cents(Math.max(0,d.balance-k));"),
             (UNDO, "if(d&&isFinite(cents(d.balance+k)))d.balance=cents(d.balance+k+(+last.cero||0));"),
             (XPUSH, "const c0=cents(Math.max(0,d.balance-pr)),cz=c0>0&&c0<DEUDA_EN_CERO;S.payments.push({id:pid,debt:d.id,date:okDate($('xDate').value),total:pr,interest:0,ins:0,extra:true,...(cz?{cero:c0}:{})});"),
             (XBAL, "d.balance=cz?0:c0;dropOnb();")]
K2_LEER = [(LIVEN, "function liveName(d){return d.balance>=DEUDA_EN_CERO;}"), (PEND, "pend=fin||d.balance<DEUDA_EN_CERO?0:Math.max(0,plan-paidR[i]);"),
           (LIVE, "live=S.debts.some(d=>d.balance>=DEUDA_EN_CERO),plan=r("),
           (ST1, "done:()=>S.debts.some(d=>d.balance<DEUDA_EN_CERO&&S.payments.some(p=>p.debt===d.id))}"),
           (ST2, "done:()=>S.debts.length>0&&S.debts.every(d=>d.balance<DEUDA_EN_CERO)&&S.payments.length>0}")]
V = {'v0': html, 'v1': con(K3_EST), 'v2': con(K3_AMP), 'v3': con(K2_FUENTE), 'v4': con(K2_LEER), 'v5': con(K3_EST + K2_FUENTE), 'v6': con(K3_AMP + K2_FUENTE)}
for k, h in V.items():
    d = os.path.join(OUT, k)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(SRC, d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
    print(k, len(h), 'cambia' if h != html else 'igual')
