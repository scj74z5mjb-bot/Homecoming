"""pantallas_n3.py · Revisión (matemática), 12 nov · los ejemplos de 6bs.5, 6bs.8 y 6bs.9 POR LA PANTALLA, en ES y EN, el día del adelanto y el día 1.
python3 pantallas_n3.py <carpeta app>  (SOLO=caso)
Lee: «faltan N» en los cuatro lugares, «La próxima termina en», «Tu lista», la tarjeta «última cuota» de Hoy, la etiqueta del campo y la línea
«Te faltan … Termina en …» de «Cambiar» y de Armá tu plan, la fila del mes, y los avisos del calendario (archivo y suscripción) con su UID, fecha,
COUNT y monto. Solo informa (info_); lo esperado de cada caso va en `esperado` y se compara en el informe. Usa como lector k2a_snap (copia de
pruebas/v7114/k2a_f1.py del 12 nov, 02:30Z) con mi propio lector de .ics."""
import asyncio, json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2a_snap as K
from _p006 import *  # noqa
sys.path.insert(0, '/tmp/claude-0/-home-user/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/c1')
import ics_propio
K.leer_ics = ics_propio.leer_ics
from analiza_n3 import avisos


def estado(lang, bal, cuota=20000, due=5, pagos=()):
    e = K.base(lang)
    for d in e['debts']:
        if d['id'] == 't':
            d['balance'], d['min'], d['due'] = bal, cuota, due
    e['payments'] = [p for p in e['payments'] if p['debt'] != 't'] + list(pagos)
    return e


def cal(ics, due):
    return [{'uid': a['uid'].replace('@homecoming.app', ''), 'mes': a['meses'][0], 'count': a['cnt'], 'monto': a['monto'], 'rrule': bool(a['rrule'])}
            for a in avisos([('BEGIN:VEVENT' + x).split('END:VEVENT')[0] for x in re.sub(r'\r\n[ \t]', '', ics).split('BEGIN:VEVENT')[1:] if re.search(r'UID:homecoming-t[-@]', x)], due)]


async def extra(nueva, pg, due, id='t', nombre='Tele'):
    E = {}
    await ir(pg, 'today'); await esperar(pg, 400)
    E['hoy_ultima_cuota'] = await pg.evaluate("()=>{const c=document.getElementById('cuoCard');return c?c.innerText.replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("(id)=>shDebt(id)", id); await esperar(pg, 700)
    E['cambiar'] = await pg.evaluate("()=>{try{debtCuoPreview()}catch(e){};const l=document.querySelector('label[for=dLeft]'),r=document.getElementById('dCuoR');return {etiqueta:l?l.innerText.trim():null,campo:(document.getElementById('dLeft')||{}).value,linea:r&&r.style.display!=='none'?r.innerText.replace(/\\s+/g,' ').trim():null}}")
    await cerrar_hoja(pg); await cerrar_hoja(pg)
    E['fila_mes'] = await K.fila_del_mes(pg, id)
    E['tus_cuotas_orden'] = await pg.evaluate("()=>{const mp=monthPayments();return S.debts.filter(d=>d.type==='cuotas').map((d,i)=>({n:d.name,k:d.balance>.005&&d.min>0?cuoEndOf(d,mp):1e9,i})).sort((a,b)=>a.k-b.k||a.i-b.i).map(o=>o.n)}")
    E['archivo'] = cal(await pg.evaluate("()=>remindersICS()"), due)
    E['suscripcion'] = cal(await pg.evaluate("()=>remindersICS(true)"), due)
    E['sub_con_monto'] = '₡' in ''.join(x for x in re.sub(r'\r\n[ \t]', '', await pg.evaluate("()=>remindersICS(true)")).split('\r\n') if x.startswith('DESCRIPTION'))
    g, hoy = await estado_guardado(pg), await hoy_de_la_app(pg)
    ctx2, pg2, errs2 = await abrir(nueva, g, hoy)
    try:
        await pg2.evaluate("()=>wizOpen()"); await esperar(pg2, 700)
        if not await pg2.locator('#view [data-action=wiz-edit]').count():
            await pg2.locator('#view [data-action=wiz-next]').first.click(); await esperar(pg2, 700)
        ed = pg2.locator('#view [data-action=wiz-edit]').filter(has_text=nombre)
        if await ed.count():
            await ed.first.click(); await esperar(pg2, 700)
            E['arma'] = await pg2.evaluate("()=>{const l=document.getElementById('wLeftL'),r=document.getElementById('wCuoR');return {etiqueta:l?l.innerText.trim():null,campo:(document.getElementById('wLeft')||{}).value,linea:r&&r.style.display!=='none'?r.innerText.replace(/\\s+/g,' ').trim():null}}")
        E['errores_arma'] = K.ruido(errs2)
    finally:
        await ctx2.close()
    return E


async def todo(nueva, pg, lang, due):
    L = await K.leer(nueva, pg, lang)
    X = {'faltan': K.cuatro(L), 'proxima': L['proxima'], 'tu_lista': L['tu_lista'], 'saldo': L['saldo']}
    X.update(await extra(nueva, pg, due))
    return X


def caso_ui(nombre, bal, montos, due=5, cuota=20000, completar=False):
    """Adelanto por la hoja de «Sí» el 11 nov (noviembre pagado con la cuota), lectura ese día y el 1 dic (y, si completar, después de anotar lo que pide diciembre)."""
    async def f(nueva):
        R = {}
        for lang in ('es', 'en'):
            e = estado(lang, bal, cuota, due, [pago_mes('n1', 't', '2026-11-05', cuota)])
            ctx, pg, errs = await abrir(nueva, e, '2026-11-11')
            try:
                R[f'info_{lang}_antes'] = await todo(nueva, pg, lang, due)
                R[f'info_{lang}_adelanto'] = await K.adelantar(pg, montos=montos)
                R[f'info_{lang}_dia_del_adelanto'] = await todo(nueva, pg, lang, due)
                await mover(pg, '2026-12-01')
                R[f'info_{lang}_1_dic'] = await todo(nueva, pg, lang, due)
                if completar:
                    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
                    pick = pg.locator('#sheet .mp-pick[data-k="2026-12:t"]')
                    if await pick.count():
                        await pick.first.click(); await esperar(pg, 300)
                    await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
                    R[f'info_{lang}_completar_traia'] = await pg.evaluate("()=>{const e=document.querySelector('#sheet #pTotal');return e?e.value:null}")
                    await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 800)
                    todo_ = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
                    if await todo_.count():
                        await todo_.first.click(); await esperar(pg, 800)
                    await cerrar(pg); await cerrar(pg)
                    R[f'info_{lang}_completado'] = await todo(nueva, pg, lang, due)
                R['errores_' + lang] = K.ruido(errs)
            finally:
                await ctx.close()
        return R
    return f


def caso_estado(nombre, bal, pagos, hoy, due, cuota=20000):
    async def f(nueva):
        R = {}
        for lang in ('es', 'en'):
            ctx, pg, errs = await abrir(nueva, estado(lang, bal, cuota, due, pagos), hoy)
            try:
                R[f'info_{lang}'] = await todo(nueva, pg, lang, due)
                R['errores_' + lang] = K.ruido(errs)
            finally:
                await ctx.close()
        return R
    return f


C = 33333.33
CASOS = [
    # 6bs.5 N3: debía 95,000 con noviembre pagado; el 11 nov adelanta 15,000 de diciembre; el 1 dic; y al completar diciembre
    ('n3_adelanto_15000', caso_ui('n3', 95000, [15000], due=5, completar=True)),
    # 6bs.5 N5 control: debía 100,000; adelanta 10,000 de diciembre
    ('n5_control_10000', caso_ui('n5', 100000, [10000], due=5)),
    # 6bs.5 N3 sin adelanto: noviembre pagado con 15,000 de 20,000, saldo 80,000, día 20
    ('n3_sin_adelanto', caso_estado('n3b', 80000, [pago_mes('n1', 't', '2026-11-05', 15000)], '2026-11-11', 20)),
    # 6bs.5 N4: 33,333.33 exactos el 5 dic, saldo 133,333.32, hoy 6 dic, día 20
    ('n4_exacto', caso_estado('n4', 133333.32, [pago_mes('n1', 't', '2026-12-05', C)], '2026-12-06', 20, C)),
    # 6bs.5 Hoy: debía 35,000 y pagó 15,000 de noviembre / debía 66,666.66 y pagó 33,333.33 exactos
    ('hoy_35000_pago_15000', caso_estado('h1', 20000, [pago_mes('n1', 't', '2026-11-05', 15000)], '2026-11-11', 20)),
    ('hoy_66666_pago_exacto', caso_estado('h2', 33333.33, [pago_mes('n1', 't', '2026-11-05', C)], '2026-11-11', 20, C)),
    # 6bs.9: noviembre sin pagar y diciembre adelantado entero, debe 100,000, día 20
    ('s9_nov_sin_pagar_dic_entero', caso_estado('s9', 100000, [pago_mes('a1', 't', '2026-11-11', 20000, mes='2026-12')], '2026-11-11', 20)),
    # 6bs.8: noviembre a medias (10,000) y diciembre adelantado entero; debía 100,000; día 20
    ('s8_nov_medias_dic_entero', caso_estado('s8', 70000, [pago_mes('n1', 't', '2026-11-05', 10000), pago_mes('a1', 't', '2026-11-11', 20000, mes='2026-12')], '2026-11-11', 20)),
    # divergencia (Revisión): noviembre sin pagar, debía 35,000 (nov 20,000 y dic 15,000), adelanta los 15,000 de diciembre: queda UN pago (nov, 20,000)
    ('div_nov_sin_pagar_dic_corto_entero', caso_estado('dv', 20000, [pago_mes('a1', 't', '2026-11-11', 15000, mes='2026-12')], '2026-11-11', 20)),
    # divergencia: lo mismo con 5,000 de los 15,000 de diciembre: quedan nov 20,000 y dic 10,000
    ('div_nov_sin_pagar_dic_corto_5000', caso_estado('dv2', 30000, [pago_mes('a1', 't', '2026-11-11', 5000, mes='2026-12')], '2026-11-11', 20)),
]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'pantallas_n3'))
