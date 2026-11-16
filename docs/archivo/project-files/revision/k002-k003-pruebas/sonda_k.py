# Revisión de la cuenta · K003 (último mes, partes < pago al mes) y K002 (céntimos el mes siguiente), contra proto/v7811 (v7.81.1).
# Solo lee. Corre la app (o una copia de variantes_k.py) con el estado escrito a mano y mira: monthPayments(), monthParts(), freeCash(),
# las filas «Tus deudas» de «Tu mes» y el total, la tarjeta de Hoy, «Terminás» (planEndQ), la meta (targetDebt), liveName, los stickers
# «debt1» y «debtall», la quincena del PRO y cuántas deudas entran al .ics (balance > 0).
# Uso: CHROME=... PRUEBAS=<carpeta pruebas de v7811> python sonda_k.py <carpeta-de-la-app> <salida.json>
import asyncio, copy, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, pago, estado, a_pestana, esperar  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SALIDA = sys.argv[2]
OCT2, NOV2 = '2026-10-02', '2026-11-02T10:00:00-06:00'

LEE = r"""()=>{const n=s=>String(s||'').replace(/\s+/g,' ').trim(),o={};
 const mp=monthPayments();o.mp=mp.map(x=>({id:x.d.id,amount:Math.round(x.amount*100)/100,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part,plan:Math.round((x.plan||0)*100)/100,all:!!x.all,rest:x.rest===undefined?null:x.rest,gone:!!x.d.gone}));
 o.suma_filas=mp.reduce((a,x)=>a+(x.plan||0),0);
 const p=monthParts();o.p={debt:p.debt,plan:p.plan,paid:p.paid,pm:p.pm,rest:p.rest,live:p.live};o.free=freeCash();o.saldos=S.debts.map(d=>[d.id,d.balance]);o.liveName=S.debts.map(d=>[d.id,liveName(d)]);
 try{const P=simulate(S.debts,S.budget,S.method);o.meses=P.months;const e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());o.termina={m:e.m,sh:e.sh,q:e.q}}catch(e){o.termina='ERR '+e.message}
 try{const g=targetDebt();o.meta=g?g.id:null}catch(e){o.meta='ERR '+e.message}
 try{o.masA=moreTo(S.debts,S.budget,S.method)}catch(e){o.masA='ERR '+e.message}
 try{const q=proQuin();o.quincena=q?{dA:q.dA,dB:q.dB}:null}catch(e){o.quincena='ERR '+e.message}
 o.stickers=ACH.filter(a=>a.id==='debt1'||a.id==='debtall').map(a=>[a.id,!!a.done()]);o.ics=S.debts.filter(d=>d.balance>0).map(d=>d.id);
 o.cero=S.payments.filter(x=>x.cero).map(x=>[x.debt,x.cero]);
 const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
   return {nombre:n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')),chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}});
 const lab=I18N[S.lang].mn_o_debts;o.tu_mes_deudas=rows.filter(r=>r.nombre===lab).map(r=>(r.chica||'')+' '+r.monto+(r.ok?' [ok]':''));const tot=document.querySelector('#mnTot');o.tu_mes_total=tot?n(tot.textContent):null;
 o.hay_payOrder=!!document.querySelector('#payOrder');
 return o}"""

HOY = r"""()=>{const f=document.querySelector('#view .focus-card');return f?String(f.innerText||'').replace(/\s+/g,' ').trim().slice(0,260):null}"""

# El pago como la hoja «Ya pagué»: el monto (el de la fila o uno escrito), el interés que la hoja propone (payInt) y payCommit.
PAGAR = r"""([id,tot,all])=>{const x=monthPayments().find(r=>r.d.id===id),d=S.debts.find(z=>z.id===id);const T=tot==null?Math.round(x.amount):tot;
  const pi=payInt(d,T,0,localISO().slice(0,7));payCommit(id,T,pi.field,0,localISO(),!!all);return {id,T,interes:pi.field}}"""

DESHACER = r"""()=>{const b=document.createElement('button');b.dataset.action='undo-pay';b.style.cssText='position:fixed;top:0;left:0;z-index:99999';document.querySelector('#view').appendChild(b);b.click();return true}"""


def U(pagos=(), a_bal=10000, b_due=15, **k):
    """El último mes: Tarjeta A ₡10,000 (36 %) y Préstamo B ₡20,000 (20 %); pago al mes ₡100,000. El plan pide ₡10,300 + ₡20,333."""
    return estado([deuda('a', 'Tarjeta A', 'card', a_bal, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 20000, 5000, b_due, apr=20)], list(pagos),
                  fund={'balance': 0, 'monthly': 0}, name='Ana', nameAsked=True, **k)


TELE = deuda('t', 'Tele', 'cuotas', 120000, 20000, 10)


def casos():
    C = {}
    # --- K003 ---
    C['k3_sin_pagos'] = (U(), [])
    C['k3_a_pagada'] = (U(), [('a', None, 0)])
    C['k3_las_dos'] = (U(), [('a', None, 0), ('b', None, 0)])
    C['k3_las_dos_centimos'] = (U(a_bal=10000.40), [('a', None, 0), ('b', None, 0)])
    C['k3_b_a_medias'] = (U(), [('a', None, 0), ('b', 10000, 0)])
    C['k3_b_marca'] = (U(), [('a', None, 0), ('b', 15000, 1)])
    C['k3_pro'] = (U(b_due=20, pro={'on': True, 'g': [], 'q': {'on': True, 'a': 450000}}), [])
    C['k3_solo_cuotas'] = (estado([dict(TELE)], [], fund={'balance': 0, 'monthly': 0}), [])
    C['k3_solo_cuotas_pagada'] = (estado([dict(TELE)], [], fund={'balance': 0, 'monthly': 0}), [('t', None, 0)])
    C['k3_tarjeta_y_cuotas'] = (estado([deuda('a', 'Tarjeta A', 'card', 5000, 2000, 5, apr=36), dict(TELE)], [], fund={'balance': 0, 'monthly': 0}), [])
    N = lambda: estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 300000, 15000, 15, apr=20)], [], fund={'balance': 0, 'monthly': 0})
    C['k3_normal'] = (N(), [])
    C['k3_normal_sobrepago'] = (N(), [('a', 'MAS20000', 0)])
    e = estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('t', 'Tele', 'cuotas', 60000, 10000, 10)], [], fund={'balance': 0, 'monthly': 0})
    pp = pago('pre1', 'onb1', '2026-10-01', 95000); pp['pre'] = 1; pp['name'] = 'Todas mis deudas'; e['payments'] = [pp]
    C['k3_cubierto'] = (e, [])
    C['k3_cubierto_tele_pagada'] = (copy.deepcopy(e), [('t', None, 0)])
    e = N(); g = pago('g1', 'z', '2026-10-01', 95000); g['name'] = 'Visa vieja'; e['payments'] = [g]
    C['k3_quitada_grande'] = (e, [])
    C['k3_corto'] = (estado([deuda('a', 'Tarjeta A', 'card', 500000, 60000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 500000, 60000, 15, apr=20)], [], fund={'balance': 0, 'monthly': 0}), [])
    # pago al mes en 0 con una deuda con saldo (¿se puede llegar? se mide qué pasa)
    C['k3_pago_al_mes_0'] = (estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36)], [], budget=0, fund={'balance': 0, 'monthly': 0}), [])
    SOLO = os.environ.get('SOLO')
    return {k: v for k, v in C.items() if not SOLO or k in SOLO.split(',')}


def casos_k2():
    """K002: el pago deja céntimos en octubre; se lee en octubre y otra vez el 2 de noviembre, con el mismo estado."""
    C = {}
    C['k2_040_sola'] = (estado([deuda('a', 'Tarjeta A', 'card', 10000.40, 5000, 5, apr=36)], [], fund={'balance': 0, 'monthly': 0}), [('a', None, 0)])
    C['k2_060_sola'] = (estado([deuda('a', 'Tarjeta A', 'card', 10000.60, 5000, 5, apr=36)], [], fund={'balance': 0, 'monthly': 0}), [('a', 10300, 0)])
    C['k2_060_con_b'] = (estado([deuda('a', 'Tarjeta A', 'card', 10000.60, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 50000, 5000, 15, apr=20)], [],
                                fund={'balance': 0, 'monthly': 0}), [('a', 10300, 0)])
    C['k2_dolares'] = (estado([deuda('a', 'Card A', 'card', 1000.60, 50, 5, apr=36)], [], cur='$', budget=200, salary=2000, essentials=800,
                              fund={'balance': 0, 'monthly': 0}), [('a', 1030, 0)])
    return C


async def pagar(pg, pagos):
    hechos = []
    for (i, tot, all_) in pagos:
        if tot == 'MAS20000':
            tot = await pg.evaluate("(id)=>Math.round(monthPayments().find(r=>r.d.id===id).amount)+20000", i)
        hechos.append(await pg.evaluate(PAGAR, [i, tot, all_]))
        await esperar(pg, 700)
    return hechos


async def leer(pg):
    await a_pestana(pg, 'savings')
    o = await pg.evaluate(LEE)
    await a_pestana(pg, 'today')
    o['hoy'] = await pg.evaluate(HOY)
    return o


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE))}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, (e, pagos) in casos().items():
            ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(e))
            h = await pagar(pg, pagos)
            o = await leer(pg); o['pagos'] = h; o['errores'] = errs
            if os.environ.get('TIEMPO'):
                o['ms_500_monthParts'] = await pg.evaluate("()=>{const t0=performance.now();for(let i=0;i<500;i++)monthParts();return Math.round(performance.now()-t0)}")
            R[nombre] = o
            await ctx.close()
        for nombre, (e, pagos) in ({} if os.environ.get('SOLO') else casos_k2()).items():
            ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(e))
            h = await pagar(pg, pagos)
            oct_ = await leer(pg); oct_['pagos'] = h
            S = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
            # «Deshacer» el pago que dejó los céntimos: ¿vuelve el saldo exacto?
            await a_pestana(pg, 'progress')
            await pg.evaluate(DESHACER); await esperar(pg, 500)
            try:
                await pg.click('#confirmYes', timeout=3000); await esperar(pg, 900)
                deshecho = await pg.evaluate("()=>({saldos:S.debts.map(d=>[d.id,d.balance]),pagos:S.payments.length,stickers:ACH.filter(a=>a.id==='debt1'||a.id==='debtall').map(a=>[a.id,!!a.done()])})")
            except Exception as ex:  # noqa: BLE001
                deshecho = 'ERR ' + str(ex)[:200]
            errs1 = list(errs)
            await ctx.close()
            ctx, pg, errs = await nueva(390, 844, est=S, reloj=NOV2)
            nov = await leer(pg)
            await ctx.close()
            R[nombre] = {'oct': oct_, 'deshacer': deshecho, 'nov': nov, 'errores': errs1 + errs}
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('listo', SALIDA)

asyncio.run(main())
