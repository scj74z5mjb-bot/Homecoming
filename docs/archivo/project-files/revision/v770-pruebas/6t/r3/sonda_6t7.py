# Revisión de la cuenta · spec 6t.7 (5a9860f) contra el código de proto/v7702-codigo (f296a9af, v7.70.2).
# Solo lee. Corre la app (o una copia con la propuesta, de variantes.py) con el estado escrito a mano y mira:
# monthPayments(), monthParts(), freeCash(), las filas de «Tu mes», «Terminás» (planEndQ), monthEnd y la quincena del PRO.
# Uso: CHROME=... python sonda_6t7.py <carpeta-de-la-app> <salida.json>
# Se apoya en pruebas/v765/_v765.py (reloj fijo, estado en localStorage desde una página del mismo origen).
import asyncio, copy, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.environ.get('PRUEBAS') or os.path.join(AQUI, '..', 'pruebas')
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import EST, deuda, pago, estado, a_pestana, esperar  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OCT1, OCT2 = '2026-10-01', '2026-10-02'
SALIDA = sys.argv[2]

LEE = r"""()=>{const n=s=>String(s||'').replace(/\s+/g,' ').trim(),o={};
 const mp=monthPayments();o.mp=mp.map(x=>({id:x.d.id,nombre:x.d.name,amount:Math.round(x.amount*100)/100,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part,plan:Math.round((x.plan||0)*100)/100,all:!!x.all,rest:x.rest===undefined?null:x.rest,gone:!!x.d.gone}));
 o.p=monthParts();o.free=freeCash();o.saldos=S.debts.map(d=>[d.id,d.balance]);o.liveName=S.debts.map(d=>[d.id,liveName(d)]);
 try{const P=simulate(S.debts,S.budget,S.method);const e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());o.termina={m:e.m,sh:e.sh,q:e.q}}catch(e){o.termina='ERR '+e.message}
 try{const g=goneSum(S.debts,S.budget),E=f5Base(S.debts,S.budget,S.method,g),r=monthEnd(S.debts,S.budget,S.method,undefined,E,g);o.monthEnd=r?{bal:r.bal,int:r.int}:null}catch(e){o.monthEnd='ERR '+e.message}
 try{o.masA=moreTo(S.debts,S.budget,S.method)}catch(e){o.masA='ERR '+e.message}
 try{const q=proQuin();o.quincena=q?{dA:q.dA,dB:q.dB,s1:q.s1,s2:q.s2,q1:q.q1,q2:q.q2}:null}catch(e){o.quincena='ERR '+e.message}
 const rows=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name');const sm=nm&&nm.querySelector('small');
   return {nombre:n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')),chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}});
 const lab=I18N[S.lang].mn_o_debts;o.tu_mes_deudas=rows.filter(r=>r.nombre===lab);const tot=document.querySelector('#mnTot');o.tu_mes_total=tot?n(tot.textContent):null;
 return o}"""


def base_x29(**k):
    """X29 de t65-p26 (visa_en_0_pagada_corta): Visa en ₡0 con ₡1,000; Tarjeta BAC ₡58,967; Préstamo ₡40,000."""
    e = EST(**k)
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 0
    e['payments'] += [pago('q1', 'a', OCT1, 58967), pago('q2', 'b', OCT1, 40000), pago('q3', 'c', OCT1, 1000)]
    return e


def con_pro(e, a=450000):
    e['pro'] = {'on': True, 'g': [], 'q': {'on': True, 'a': a}}
    return e


def casos():
    C = {}
    C['x29'] = (base_x29(), None)
    C['x29_pro'] = (con_pro(base_x29()), None)
    e = base_x29(); e['payments'] = [p for p in e['payments'] if p['id'] != 'q2']
    C['x29_prestamo_sin_pagar'] = (e, None)
    # la quincena: Visa (en ₡0, con menos de su parte) vence el 10 y el Préstamo (sin pagar) el 20
    e = con_pro(base_x29()); e['payments'] = [p for p in e['payments'] if p['id'] != 'q2']
    for d in e['debts']:
        if d['id'] == 'c':
            d['due'] = 10
        if d['id'] == 'b':
            d['due'] = 20
    C['quincena_visa10_prestamo20'] = (e, None)
    # (a) pagada solo con «Me cayó plata extra»
    e = EST()
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 0
    x = pago('x1', 'c', OCT1, 150000); x['extra'] = True
    e['payments'] += [pago('q1', 'a', OCT1, 15000), x]
    C['solo_extra'] = (e, None)
    # (a) pago normal chico y después extra que la deja en 0
    e = EST()
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 0
    x = pago('x1', 'c', OCT2, 145000); x['extra'] = True
    e['payments'] += [pago('q3', 'c', OCT1, 8000, 3000), x]
    C['normal_y_extra'] = (e, None)
    # (a) en ₡0 con ₡1,000 y después quitada
    e = base_x29(); e['debts'] = [d for d in e['debts'] if d['id'] != 'c']
    C['quitada_en_0'] = (e, None)
    # (a) saldo con céntimos: el banco decía ₡1,000.40 y pagó ₡1,000 (queda ₡0.40)
    e = base_x29()
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 0.40
    C['centimos_040'] = (e, None)
    # payAsk en el caso de los céntimos: antes de pagar a Visa (saldo ₡1,000.40), ¿sale «¿Pagaste todo?» con un pago de ₡1,000?
    e = base_x29(); e['payments'] = [p for p in e['payments'] if p['id'] != 'q3']
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 1000.40
    C['centimos_pregunta'] = (e, "payAsk(S.debts.find(d=>d.id==='c'),1000,1000,'2026-10-02')")
    e = base_x29(); e['payments'] = [p for p in e['payments'] if p['id'] != 'q3']
    for d in e['debts']:
        if d['id'] == 'c':
            d['balance'] = 1000
    C['x29_pregunta'] = (e, "payAsk(S.debts.find(d=>d.id==='c'),1000,1000,'2026-10-02')")
    # (a) marca y después a ₡0: Tarjeta BAC ₡30,000; paga ₡15,000 con «Sí, era todo» y después ₡15,000 (sin intereses anotados)
    e = EST()
    for d in e['debts']:
        if d['id'] == 'a':
            d['balance'] = 0
    m = pago('q1', 'a', OCT1, 15000); m['all'] = 1
    e['payments'] += [m, pago('q1b', 'a', OCT2, 15000), pago('q2', 'b', OCT1, 40000)]
    C['marca_y_despues_cero'] = (e, None)
    # el último mes del plan: lo que piden las deudas es menos que el pago al mes
    def ultimo(pagos):
        e = estado([deuda('a', 'Tarjeta A', 'card', 10000, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 20000, 5000, 15, apr=20)], pagos,
                   fund={'balance': 0, 'monthly': 0}, name='Ana', nameAsked=True)
        return e
    C['ultimo_mes_sin_pagos'] = (ultimo([]), None)
    C['ultimo_mes_a_pagada'] = (ultimo([]), 'PAGAR:a')
    C['ultimo_mes_las_dos'] = (ultimo([]), 'PAGAR:a,b')
    return C


async def pagar_plan(pg, ids):
    """Paga a cada deuda su parte del mes (la de monthPayments) y la deja en ₡0: interés = parte − saldo."""
    for i in ids.split(','):
        await pg.evaluate("""(id)=>{const x=monthPayments().find(r=>r.d.id===id);const d=S.debts.find(z=>z.id===id);const tot=Math.round(x.amount);
          S.payments.push({id:'pp'+id,debt:id,date:'2026-10-02',total:tot,interest:Math.max(0,Math.round((tot-d.balance)*100)/100),ins:0});d.balance=0;save(true);render(true);}""", i)
        await esperar(pg, 300)


async def main():
    R = {'app': os.path.basename(os.path.abspath(FUENTE))}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, (e, extra) in casos().items():
            ctx, pg, errs = await nueva(390, 844, est=copy.deepcopy(e))
            if extra and extra.startswith('PAGAR:'):
                await pagar_plan(pg, extra[6:])
            await a_pestana(pg, 'savings')
            o = await pg.evaluate(LEE)
            if extra and not extra.startswith('PAGAR:'):
                o['extra'] = await pg.evaluate('()=>' + extra)
            o['errores'] = errs
            R[nombre] = o
            await ctx.close()
        # (c) Deshacer el pago que la dejó en ₡0: X29 antes de pagarle a Visa (saldo ₡1,000), pagar con payCommit, deshacer con el botón
        e = base_x29(); e['payments'] = [q for q in e['payments'] if q['id'] != 'q3']
        for d in e['debts']:
            if d['id'] == 'c':
                d['balance'] = 1000
        ctx, pg, errs = await nueva(390, 844, est=e)
        await a_pestana(pg, 'savings'); antes = await pg.evaluate(LEE)
        await pg.evaluate("()=>payCommit('c',1000,0,0,'2026-10-02',false)"); await esperar(pg, 1200)
        await a_pestana(pg, 'savings'); pagado = await pg.evaluate(LEE)
        pagos_pagado = await pg.evaluate("()=>S.payments.length")
        await a_pestana(pg, 'progress')
        await pg.click('#view [data-action=undo-pay]'); await esperar(pg, 400)
        await pg.click('#confirmYes'); await esperar(pg, 900)
        await a_pestana(pg, 'savings'); despues = await pg.evaluate(LEE)
        R['deshacer'] = {'antes': antes, 'pagado': pagado, 'pagos_tras_pagar': pagos_pagado, 'despues': despues, 'errores': errs,
                         'igual_que_antes': {k: antes[k] == despues[k] for k in ('mp', 'p', 'free', 'saldos', 'tu_mes_deudas', 'tu_mes_total', 'termina', 'monthEnd')}}
        await ctx.close()
        # (d) el mes siguiente: X29 con el reloj el 2 de noviembre
        ctx, pg, errs = await nueva(390, 844, est=base_x29(), reloj='2026-11-02T10:00:00-06:00')
        await a_pestana(pg, 'savings'); o = await pg.evaluate(LEE); o['errores'] = errs; R['mes_siguiente'] = o
        await ctx.close()
        await b.close()
    json.dump(R, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('listo', SALIDA)

asyncio.run(main())
