"""Sonda de Revisión (no es del repo): el calendario de una compra a cuotas con un adelanto a medias o de más (88ab05bf, spec 6bo.7 punto 10 i).
Usa los ayudantes de k2a_f1 / p006. python3 sonda_k2a.py <carpeta app>"""
import asyncio, os, sys, json
P = '<worktree>/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
import k2a_f1 as K
from _p006 import *  # noqa

async def adelantar_monto(pg, monto, id='t', mes='2026-12'):
    (si,) = await textos_app(pg, 'yp_yes')
    await ir(pg, 'today'); await esperar(pg, 300)
    if not await tarjeta_espera(pg, 1500) or not await clic_tarjeta(pg, si):
        return {'tarjeta': False}
    await esperar(pg, 400)
    pick = pg.locator(f'#sheet .mp-pick[data-k="{mes}:{id}"]')
    if not await pick.count(): return {'fila': False}
    await pick.first.click(); await esperar(pg, 400)
    btn = pg.locator('#sheet #mpPay'); await btn.first.click(); await esperar(pg, 500)
    pre = await pg.evaluate("()=>{const e=document.getElementById('pTotal');return e?e.value:null}")
    if monto is not None:
        await pg.fill('#sheet #pTotal', str(monto)); await esperar(pg, 300)
    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
    todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
    pregunta = await todo.count() > 0
    if pregunta:
        await todo.first.click(); await esperar(pg, 800)
    await cerrar(pg); await cerrar(pg)
    return {'prellenado': pre, 'monto': monto, 'pregunto_pagaste_todo': pregunta}

async def leer_corto(pg):
    s = await estado_app(pg)
    d = next(x for x in s['debts'] if x['id'] == 't')
    r = {'saldo': d['balance'], 'pagos': sorted((p['date'], p.get('mes') or '', p['total']) for p in s['payments'] if p['debt'] == 't')}
    r['cal'] = K.leer_ics(await pg.evaluate("()=>remindersICS()"), 't')
    r['motor'] = await pg.evaluate("""()=>{const d=S.debts.find(x=>x.id==='t'),mp=monthPayments(),k=cuoEndOf(d,mp);return {cuoLeft:cuoLeft(d),termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'),balAdv:balAdv(d),fila:(mp.find(x=>x.d.id==='t')||{}).amount}}""")
    await ir(pg, 'debts'); await esperar(pg, 400)
    prox = pg.locator('#view #cuoGroup small')
    r['proxima'] = K.limpio_txt(await prox.first.inner_text()) if await prox.count() else None
    return r

def caso(nombre, monto):
    async def f(nueva):
        out = {}
        ctx, pg, errs = await abrir(nueva, K.base('es'), K.HOY)
        try:
            out['info_antes'] = await leer_corto(pg)
            out['info_adelanto'] = await adelantar_monto(pg, monto)
            out['info_dia_adelanto'] = await leer_corto(pg)
            await mover(pg, K.DIA1)
            out['info_dia1'] = await leer_corto(pg)
            out['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return out
    return f

CASOS = [(n, caso(n, m)) for n, m in (('completo', None), ('a_medias_10000', 10000), ('de_mas_40000', 40000))]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'sonda_k2a'))
