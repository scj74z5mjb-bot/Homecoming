"""foto_p038.py · P038 (11 nov) · foto 9 y sus medidas, con toques, en la v7.114 (no cambia la app).
Estado escrito a mano (Tarjeta ₡620,000, Préstamo Popular, Carro; día de pago 30). Con toques: «Ya pagué» de Hoy (para que la Tarjeta tenga un pago),
Deudas → Tarjeta → «Cambiar» → borrar el saldo → «Guardar». Sin toques: el estado inicial.
Uso: APP=/tmp/claude-0/wprep2/app CHROME=... python3 foto_p038.py"""
import asyncio, json, os, sys, importlib.util
DEST = os.path.dirname(os.path.abspath(__file__))
APPDIR = os.environ.get('APP', '/tmp/claude-0/wprep2/app')
sys.argv = [sys.argv[0], APPDIR]
sys.path.insert(0, os.path.join(APPDIR, '..', 'pruebas', 'v7114', 'p006'))
from _p006 import *  # noqa
_sp = importlib.util.spec_from_file_location('comun_prep', os.path.join(os.path.dirname(DEST), 'comun.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); rotular = _m.rotular
VISTA = "()=>document.getElementById('view').innerText.split('\\n').map(x=>x.trim()).filter(Boolean)"
TOAST = "()=>[...document.querySelectorAll('#toast,.toast,[role=status]')].filter(e=>e.getBoundingClientRect().height>0).map(e=>e.innerText.replace(/\\s+/g,' ').trim()).filter(Boolean)"


async def tap(pg, sel, espera=800):
    l = pg.locator(sel)
    if not await l.count():
        return False
    await l.first.scroll_into_view_if_needed(); await l.first.click(); await esperar(pg, espera); return True


async def tab(pg, t):
    await pg.locator('.tabs [data-tab="%s"]' % t).click(); await esperar(pg, 2200)


def E():
    ds = [deuda('d1', 'Tarjeta', 'card', 620000, 55500, 5, apr=36), deuda('d2', 'Préstamo Popular', 'loan', 6400000, 165000, 15, apr=18), deuda('d3', 'Carro', 'loan', 9200000, 215000, 20, apr=12)]
    e = est(ds, payday=30, budget=520000); e.update(salary=1450000, essentials=800000, fund={'balance': 0, 'monthly': 0}); e['nudge'] = {'yp': '2099-01-01'}; return e


async def caso(nueva, con_pago, foto):
    R = {}
    ctx, pg, errs = await nueva(W=440, H=956, est=E(), reloj=reloj('2026-11-11'), device_scale_factor=2)
    await esperar(pg, 1500)
    if con_pago:
        await tab(pg, 'today'); a = await tap(pg, '#view [data-action=pay]'); c = await tap(pg, '#sheet [data-action=pay-confirm]', 1200)
        await tap(pg, '#sheet [data-action=pay-all][data-v="1"]'); await cerrar(pg); await esperar(pg, 5000); R['toques_ya_pague'] = [a, c]
    e0 = await pg.evaluate("()=>(S.earned||[]).slice()")
    R['antes'] = await pg.evaluate("()=>({pagos:S.payments.map(x=>[x.debt,x.date,x.total]),saldos:S.debts.map(d=>[d.name,d.balance])})")
    await tab(pg, 'debts'); R['deudas_antes'] = (await pg.evaluate(VISTA))[2:5]
    await pg.locator('#view [data-action=dhist]').first.click(); await esperar(pg, 800)
    await pg.locator('#sheet button', has_text='Cambiar').first.click(); await esperar(pg, 800)
    f = pg.locator('#dBal'); R['campo_antes'] = await f.input_value()
    await f.click(); await pg.keyboard.press('Control+a'); await pg.keyboard.press('Delete'); await esperar(pg, 300); R['campo_borrado'] = await f.input_value()
    await tap(pg, '#sheet [data-action=debt-save]', 900)
    R['aviso_al_guardar'] = await pg.evaluate(TOAST)
    R['confirmacion'] = await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
    await esperar(pg, 5000); await cerrar(pg); await tab(pg, 'debts')
    e1 = await pg.evaluate("()=>(S.earned||[]).slice()"); R['stickers_nuevos'] = [x for x in e1 if x not in e0]
    R['despues'] = await pg.evaluate("()=>S.debts.map(d=>[d.name,d.balance])"); R['deudas_despues'] = (await pg.evaluate(VISTA))[2:12]
    if foto:
        r = pg.locator('#view').get_by_text('Esta deuda ya está en cero.').first
        await r.evaluate("e=>e.scrollIntoView({block:'center'})"); await esperar(pg, 500)
        p = os.path.join(DEST, '9-deuda-en-cero.png'); await pg.screenshot(path=p); rotular(p, '9', 'borré el saldo y toqué Guardar'); R['foto9'] = '9-deuda-en-cero.png'
    R['errores'] = sin_errores(errs); await ctx.close(); return R


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        R = {'con_un_pago_anotado': await caso(nueva, True, True), 'sin_pagos': await caso(nueva, False, False)}
        await b.close()
    json.dump(R, open(os.path.join(DEST, 'medidas.json'), 'w'), ensure_ascii=False, indent=1)
    for k, v in R.items():
        print('##', k, json.dumps(v, ensure_ascii=False)[:1500])
asyncio.run(main())
