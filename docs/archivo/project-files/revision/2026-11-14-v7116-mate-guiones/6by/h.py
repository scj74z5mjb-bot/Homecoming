"""Ayudas para las sondas de 6by (solo lectura de la app). Reusa las hojas de n4_f3.py (pagar, extra) para anotar con la app."""
import os, sys, json, asyncio
V = '<revisor>/v116'
sys.path.insert(0, V + '/tree/pruebas/v7116')
sys.path.insert(0, V + '/tree/pruebas/rev761')
os.environ.setdefault('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
import n4_f3 as N  # noqa: E402
import modelo as M  # noqa: E402
from decimal import Decimal as D  # noqa: E402

APP116 = V + '/tree/app'
APP115 = V + '/v115/app'
deuda, estado, abrir, pagar, extra, fila, guardado = N.deuda, N.estado, N.abrir, N.pagar, N.extra, N.fila, N.guardado

NUMS = """()=>{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());
 const mv=(typeof minVsPlan==='function')?minVsPlan():null;
 return {m:e.m,sh:e.sh,q:!!e.q,int:e.R&&e.R.interest!=null?Math.round(e.R.interest*100)/100:null,fees:e.R&&e.R.fees!=null?Math.round(e.R.fees*100)/100:null,
   F:e.F?{bal:e.F.bal,int:e.F.int,fee:e.F.fee,ii:e.F.ii}:null,ids:S.debts.map(d=>d.id),saldo:S.debts.map(d=>d.balance),
   mv:mv,more:moreTo(S.debts,S.budget,S.method).map(i=>S.debts[i]&&S.debts[i].name),
   filas:monthPayments().map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,all:!!x.all})),
   pagos:S.payments.map(p=>({debt:p.debt,date:p.date,total:p.total,interest:p.interest,ins:p.ins,extra:!!p.extra,all:p.all||0}))}}"""


def debs(st):
    return [dict(d, balance=D(str(d['balance']))) for d in st['debts']]


def modelo_mes1(st, ym='2026-10', gone=D(0)):
    fin = M.fin_mes1_b(debs(st), st['payments'], ym, st['budget'], st['method'], gone, con_interes=True)
    nb = M.terminas_b(debs(st), st['payments'], ym, st['budget'], st['method'], gone=gone)
    it = M.interes_b(debs(st), st['payments'], ym, st['budget'], st['method'], gone=gone)
    return dict(fin=[float(x) for x in fin[0]] if fin else None, it1=float(fin[1]) if fin else None, m=nb, interes=float(it) if it is not None else None)
