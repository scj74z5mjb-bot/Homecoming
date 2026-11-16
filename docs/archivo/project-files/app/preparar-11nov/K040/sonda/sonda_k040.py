"""Sonda K040 (no es prueba del repo): día de pago 30, un pago/gasto del 31 oct. Reloj fijo CR. Lee pantallas y funciones de la app v7.114."""
import asyncio, json, os, re, sys
W='/tmp/claude-0/wprep2/pruebas'
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0, os.path.join(W,'v7114','p006'))
from _p006 import *  # noqa

OUT={}
NUM="()=>{const p=monthParts();const Q=proQuin();return {hoy:localISO(),L:localISO(paydays().last),next:localISO(paydays().next),debt:p.debt,sumP:p.sumP,paid:p.paid,pm:p.pm,live:p.live,free:freeCash(),left:leftNow(),G:bgState().G,Q:Q?{h:Q.h,q1:Q.q1,q2:Q.q2,G1:Q.G1,G2:Q.G2,q1p:Q.q1p,q2p:Q.q2p}:null,pays:S.payments.map(x=>({d:x.debt,date:x.date,total:x.total,mes:x.mes||null,extra:!!x.extra})),bal:S.debts.map(d=>[d.name,d.balance])}}"

async def leer(pg, tag, R):
    n=await pg.evaluate(NUM)
    tx=await textos_pestanas(pg, ['today','savings'])
    filas=await filas_mes_de_hoy(pg)
    t=await tarjeta(pg)
    def corto(s): return [l for l in (x.strip() for x in s.split('\n')) if l][:60]
    R[tag]={'num':n,'pagos_de_este_mes':[(f['name'],f['amt'],'pagada' if f['done'] else 'por pagar',f['sub']) for f in filas],
            'tarjeta_ya_pagaste':[(r['name'],r['mes'],r['date'],r['amt']) for r in t['rows']] if t else None,
            'hoy':corto(tx['today']),'tu_plata':corto(tx['savings'])}

async def historial(pg):
    await cerrar(pg); await pg.evaluate("()=>shPays()"); await esperar(pg,500)
    s=await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText:null}")
    await cerrar(pg); return [l.strip() for l in (s or '').split('\n') if l.strip()][:40]

async def quin(pg):
    await cerrar(pg); await ir(pg,'savings'); await esperar(pg,400)
    caj=await pg.evaluate("()=>{const e=[...document.querySelectorAll('#view .cajita, #view [data-action]')].find(x=>/quincena/i.test(x.innerText||''));return e?e.innerText.replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("()=>shQuin()"); await esperar(pg,500)
    s=await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText:null}")
    await cerrar(pg); return {'cajita':caj,'hoja':[l.strip() for l in (s or '').split('\n') if l.strip()][:40]}

def DS(): return [deuda('v','Visa','card',300000,25000,5,apr=36), deuda('p','Préstamo','loan',1200000,60000,10,apr=20)]

async def prep(nueva, e, iso='2026-10-10'):
    ctx,pg,errs=await abrir(nueva,e,iso)
    n=await anotar_filas_sin_pagar(pg)
    return ctx,pg,errs,n

async def pagar_normal(pg, did, monto):
    await cerrar(pg); await pg.evaluate("([i,a])=>shPay(i,a)",[did,monto]); await esperar(pg,500)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg,800)
    si=pg.locator('#sheet [data-action=pay-all]')
    R=None
    if await si.count(): R=await pg.evaluate("()=>document.getElementById('sheet').innerText")
    await cerrar(pg); return R

async def A_tarjeta(nueva):
    R={}
    ctx,pg,errs,n=await prep(nueva, est(DS(), payday=30)); R['filas_oct_anotadas']=n
    await mover(pg,'2026-10-29'); await leer(pg,'29oct',R)
    await mover(pg,'2026-10-31'); await leer(pg,'31oct_antes',R)
    h=await tocar_si(pg); R['hoja_si']=h and {'title':h['title'],'rows':[(r['name'],r['mes'],r['amt'],r['done']) for r in h['rows']]}
    if h: R['anotadas_en_hoja']=await anotar_en_hoja_abierta(pg, filtro_id='v')
    await cerrar(pg); await recargar(pg)
    await leer(pg,'31oct_despues',R)
    await mover(pg,'2026-11-01'); await leer(pg,'1nov',R); R['historial_1nov']=await historial(pg)
    R['errores']=sin_errores(errs); await ctx.close(); return R

async def A_normal(nueva):
    R={}
    ctx,pg,errs,n=await prep(nueva, est(DS(), payday=30))
    await mover(pg,'2026-10-31'); await leer(pg,'31oct_antes',R)
    R['pregunta']=await pagar_normal(pg,'v',25000)
    await recargar(pg); await leer(pg,'31oct_despues',R)
    await mover(pg,'2026-11-01'); await leer(pg,'1nov',R); R['historial_1nov']=await historial(pg)
    R['errores']=sin_errores(errs); await ctx.close(); return R

async def B_sin_saldo(nueva):
    R={}
    for nombre,dia in (('pago_31oct','2026-10-31'),('control_pago_29oct','2026-10-29')):
        r={}
        e=est([deuda('v','Visa','card',50000,25000,5,apr=0)], payday=30, budget=25000)
        ctx,pg,errs,n=await prep(nueva,e,'2026-10-05')
        await mover(pg,dia); await leer(pg,'antes',r)
        r['pregunta']=await pagar_normal(pg,'v',25000)
        await recargar(pg); await leer(pg,'despues_mismo_dia',r)
        for d in ('2026-10-31','2026-11-01','2026-11-29','2026-11-30'):
            if d<=dia: continue
            await mover(pg,d); await leer(pg,d,r)
        r['historial']=await historial(pg)
        r['errores']=sin_errores(errs); await ctx.close(); R[nombre]=r
    return R

def gasto(i,d,a,k='otros',m=''): return {'id':i,'d':d,'a':a,'k':k,'g':'q' if k=='otros' else 'b','m':m,'src':'mano'}

async def C_gasto(nueva):
    R={}
    for nombre,gs in (('gasto_31oct',[gasto('g1','2026-10-31',100000)]),('control_gasto_29oct',[gasto('g1','2026-10-29',100000)]),('sin_gasto',[])):
        r={}
        e=est(DS(), payday=30, pro={'on':False,'g':gs,'q':{'on':True,'a':600000}})
        ctx,pg,errs,n=await prep(nueva,e)
        for d in ('2026-10-29','2026-10-31','2026-11-01','2026-11-16','2026-11-29','2026-11-30'):
            await mover(pg,d); x={}; await leer(pg,'x',x); q=await quin(pg)
            r[d]={'num':{k:x['x']['num'][k] for k in ('L','debt','free','left','G','Q')},'cajita':q['cajita'],'hoja_quincena':q['hoja'],
                  'tu_plata':x['x']['tu_plata'][:14]}
        r['errores']=sin_errores(errs); await ctx.close(); R[nombre]=r
    return R

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        for nombre,fn in (('A_tarjeta',A_tarjeta),('A_normal',A_normal),('B_sin_saldo',B_sin_saldo),('C_gasto',C_gasto)):
            if SOLO and nombre not in SOLO: continue
            try: OUT[nombre]=await fn(nueva)
            except Exception as ex:
                import traceback; OUT[nombre]={'excepcion':traceback.format_exc()[-1500:]}
        await b.close()
    json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'salida_'+('_'.join(SOLO) or 'todo')+'.json'),'w'), ensure_ascii=False, indent=1)
asyncio.run(main())
