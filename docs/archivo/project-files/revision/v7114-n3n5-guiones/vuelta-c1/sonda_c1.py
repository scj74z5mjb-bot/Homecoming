"""Sonda de Revisión (vuelta C1, no es del repo): adelantos de la cuota de diciembre por la hoja de «Sí», en casos que k2a_f1 no cubre.
Cuota con céntimos (₡33,333.33, 6bh.3), última cuota a medias (k2), adelanto de más (N1) y saldo que no es múltiplo de la cuota.
Lee el calendario (archivo y suscripción), lo que dice la app ese día y el 1 dic. python3 sonda_c1.py <carpeta app>"""
import asyncio, os, sys, json
P = '/tmp/claude-0/wn3/pruebas/v7114'
sys.path.insert(0, os.path.join(P, 'p006')); sys.path.insert(0, P)
import k2a_f1 as K
sys.path.insert(0, '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/c1')
import ics_propio
K.leer_ics = ics_propio.leer_ics
from _p006 import *  # noqa


def estado_con(tele_bal, tele_c, nov_total, lang='es'):
    e = K.base(lang)
    for d in e['debts']:
        if d['id'] == 't':
            d['balance'], d['min'] = tele_bal, tele_c
    for p in e['payments']:
        if p['debt'] == 't':
            p['total'] = nov_total
    return e


async def adelantar(pg, montos, id='t', mes='2026-12'):
    (si,) = await textos_app(pg, 'yp_yes')
    await ir(pg, 'today'); await esperar(pg, 300)
    if not await tarjeta_espera(pg, 1500) or not await clic_tarjeta(pg, si):
        return {'tarjeta': False}
    await esperar(pg, 400)
    O = {'tarjeta': True, 'pagos': []}
    for monto in montos:
        pick = pg.locator(f'#sheet .mp-pick[data-k="{mes}:{id}"]')
        if not await pick.count() or await pick.first.is_disabled():
            O['pagos'].append({'fila': False}); break
        fila = await pg.evaluate("([i,m])=>{const r=document.querySelector(`#sheet .mp-row[data-id=\"${i}\"][data-mes=\"${m}\"] .amt`);return r?r.innerText.trim():null}", [id, mes])
        await pick.first.click(); await esperar(pg, 400)
        await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
        pre = await pg.evaluate("()=>{const e=document.querySelector('#sheet #pTotal');return e?e.value:null}")
        if monto is not None:
            await pg.fill('#sheet #pTotal', str(monto)); await esperar(pg, 300)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
        aviso = await pg.evaluate("()=>{const w=document.querySelector('#sheet #pWarn');return w?w.innerText.trim():''}")
        todo = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        pregunto = await todo.count() > 0
        if pregunto:
            await todo.first.click(); await esperar(pg, 800)
        O['pagos'].append({'fila_decia': fila, 'ya_pague_traia': pre, 'escrito': monto, 'aviso': aviso, 'pregunto_pagaste_todo': pregunto})
    await cerrar(pg); await cerrar(pg)
    return O


async def leer(pg):
    s = await estado_app(pg)
    d = next((x for x in s['debts'] if x['id'] == 't'), None)
    r = {'saldo': d['balance'] if d else None,
         'pagos': sorted((p['date'], p.get('mes') or '', p['total'], p.get('red', 0)) for p in s['payments'] if p['debt'] == 't')}
    r['cal'] = K.leer_ics(await pg.evaluate("()=>remindersICS()"), 't')
    r['cal_sub'] = K.leer_ics(await pg.evaluate("()=>remindersICS(true)"), 't')
    r['motor'] = await pg.evaluate("""()=>{const d=S.debts.find(x=>x.id==='t');if(!d)return null;const mp=monthPayments(),k=cuoEndOf(d,mp),x=mp.find(r=>r.d.id==='t')||{};
        return {cuoLeft:cuoLeft(d),termina:Math.floor(k/12)+'-'+String(k%12+1).padStart(2,'0'),balAdv:balAdv(d),fila_amount:x.amount,fila_pagada:!!x.paid,fila_all:!!x.all,monthDone:monthDone(d,mp)}}""")
    r['fila_hoy'] = await K.fila_del_mes(pg)
    return r


def caso(nombre, bal, c, nov, montos):
    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, estado_con(bal, c, nov), K.HOY)
        try:
            R['info_antes'] = await leer(pg)
            R['info_adelanto'] = await adelantar(pg, montos)
            R['info_dia_adelanto'] = await leer(pg)
            await mover(pg, K.DIA1)
            R['info_1_dic'] = await leer(pg)
            R['errores'] = K.ruido(errs)
        finally:
            await ctx.close()
        return R
    return f


C = 33333.33
CASOS = [
    # cuota con céntimos (6bh.3): 5 por pagar después de noviembre (pagada con lo que pide la fila, ₡33,334)
    ('cen_hoja_sin_tocar', caso('cen_hoja_sin_tocar', round(5 * C, 2), C, 33334, [None])),
    ('cen_exacto_33333.33', caso('cen_exacto', round(5 * C, 2), C, 33334, [33333.33])),
    ('cen_un_colon_menos_33333', caso('cen_33333', round(5 * C, 2), C, 33334, [33333])),
    ('cen_dos_partes_16666.67_16666.66', caso('cen_dos', round(5 * C, 2), C, 33334, [16666.67, 16666.66])),
    ('cen_a_medias_10000', caso('cen_medias', round(5 * C, 2), C, 33334, [10000])),
    # la última cuota (k2): solo queda diciembre
    ('k2_ultima_a_medias_10000', caso('k2_medias', 20000, 20000, 20000, [10000])),
    ('k2_ultima_hoja_sin_tocar', caso('k2_entera', 20000, 20000, 20000, [None])),
    ('k2_ultima_cen_un_colon_menos', caso('k2_cen_33333', C, C, 33334, [33333])),
    ('k2_ultima_cen_hoja_sin_tocar', caso('k2_cen_entera', C, C, 33334, [None])),
    # adelanto de más (N1)
    ('n1_de_mas_40000', caso('n1', 100000, 20000, 20000, [40000])),
    # saldo que no es múltiplo de la cuota (un extra de ₡5,000 antes): 95,000 = 4 × 20,000 + 15,000
    ('irreg_a_medias_15000', caso('irreg15', 95000, 20000, 20000, [15000])),
    ('irreg_a_medias_10000', caso('irreg10', 95000, 20000, 20000, [10000])),
]
if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'sonda_c1'))
