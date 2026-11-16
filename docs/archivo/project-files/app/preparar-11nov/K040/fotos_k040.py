"""fotos_k040.py · K040 (11 nov) · fotos 6, 7 y 8 y sus medidas, con toques, en la v7.114 (no cambia la app).
Caso de origen (revision/p059/a-plata-2026-11-02.md, D1): sin deudas con saldo y con quincena, el último pago del 31 oct con día de pago 30.
Llega ₡1,000,000 · lo básico ₡400,000 · quincena ₡500,000 del 1 al 15 · Visa ₡300,000 sin interés, toca el 5.
Con toques: «Ya pagué» de Hoy y su confirmación, la pestaña Tu plata, la cajita «Esta quincena», la fila «Tus deudas», «Anotar un pago extra».
Sin toques: el estado inicial (se escribe en localStorage) y el cambio de día (reloj y recarga).
Uso: APP=/tmp/claude-0/wprep2/app CHROME=... python3 fotos_k040.py"""
import asyncio, json, os, sys
DEST = os.path.dirname(os.path.abspath(__file__))
APPDIR = os.environ.get('APP', '/tmp/claude-0/wprep2/app')
sys.argv = [sys.argv[0], APPDIR]
sys.path.insert(0, os.path.join(APPDIR, '..', 'pruebas', 'v7114', 'p006'))
from _p006 import *  # noqa
import importlib.util
_sp = importlib.util.spec_from_file_location('comun_prep', os.path.join(os.path.dirname(DEST), 'comun.py')); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); rotular = _m.rotular
SHT = "()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText.split('\\n').map(x=>x.trim()).filter(Boolean):null}"
VISTA = "()=>document.getElementById('view').innerText.split('\\n').map(x=>x.trim()).filter(Boolean)"
W, H = 440, 956


async def tap(pg, sel, espera=800):
    l = pg.locator(sel)
    if not await l.count():
        return False
    await l.first.scroll_into_view_if_needed(); await l.first.click(); await esperar(pg, espera); return True


async def tab(pg, t):
    await pg.locator('.tabs [data-tab="%s"]' % t).click(); await esperar(pg, 2600)


def seg(L, k, n):
    return L[L.index(k):L.index(k) + n] if k in L else None


async def leer(pg):
    await cerrar(pg); await tab(pg, 'today'); h = await pg.evaluate(VISTA)
    await tab(pg, 'savings'); s = await pg.evaluate(VISTA)
    R = {'hoy': seg(h, 'Tu próximo pago', 3), 'hoy_hasta': seg(h, 'Hasta tu día de pago', 3), 'lo_que_te_queda': s[2:4], 'tu_mes': seg(s, 'Tu mes', 20)}
    c = pg.locator('#view [data-action=pf-quin]')
    if await c.count():
        R['cajita'] = (await c.first.inner_text()).replace('\n', ' | ')
        await c.first.scroll_into_view_if_needed(); await c.first.click(); await esperar(pg, 900)
        R['hoja_quincena'] = await pg.evaluate(SHT)
    return R


async def foto(pg, nombre, etiqueta, nota):
    p = os.path.join(DEST, nombre)
    await pg.screenshot(path=p); rotular(p, etiqueta, nota); return nombre


async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        # ---- D1: el último pago el 31 oct, con quincena
        e = est([deuda('v', 'Visa', 'card', 300000, 25000, 5, apr=0)], payday=30, budget=300000, pro={'on': False, 'g': [], 'q': {'on': True, 'a': 500000}}); e.update(salary=1000000)
        ctx, pg, errs = await nueva(W=W, H=H, est=e, reloj=reloj('2026-10-31'), device_scale_factor=2)
        R['31oct_antes'] = await leer(pg); await cerrar(pg)
        await tab(pg, 'today'); ok1 = await tap(pg, '#view [data-action=pay]'); ok2 = await tap(pg, '#sheet [data-action=pay-confirm]', 1200)
        await tap(pg, '#sheet [data-action=pay-all][data-v="1"]'); await cerrar(pg); await esperar(pg, 4500)
        R['toques_ya_pague'] = [ok1, ok2]; R['guardado'] = await pg.evaluate("()=>({pagos:S.payments.map(x=>[x.debt,x.date,x.total,x.mes||null,!!x.extra]),saldo:S.debts.map(d=>[d.name,d.balance])})")
        R['31oct_despues'] = await leer(pg); R['foto6'] = await foto(pg, '6-quincena-31oct.png', '6', '31 oct · pagaste ₡300,000 hoy')
        for d in ('2026-11-02', '2026-11-16', '2026-11-20', '2026-11-29', '2026-11-30'):
            await mover(pg, d); R[d] = await leer(pg)
            if d == '2026-11-02':
                R['foto7'] = await foto(pg, '7-quincena-2nov.png', '7', '2 nov · el mismo pago')
            if d == '2026-11-20':
                await cerrar(pg); f = pg.locator('#view').get_by_text('Pagadas este mes ✓').first
                await f.evaluate("e=>e.scrollIntoView({block:'center'})"); await esperar(pg, 500)
                R['foto8'] = await foto(pg, '8-pagadas-este-mes-20nov.png', '8', '20 nov · el pago fue el 31 oct')
                await f.click(); await esperar(pg, 900); R['hoja_de_la_fila_20nov'] = (await pg.evaluate(SHT) or [])[:18]; await cerrar(pg)
        R['errores_d1'] = sin_errores(errs); await ctx.close()
        # ---- M5: lo último de la deuda como «Anotar un pago extra» el 31 oct (sin quincena), contra «Ya pagué»
        for nombre, extra in (('extra_31oct', True), ('ya_pague_31oct', False)):
            e = est([deuda('v', 'Visa', 'card', 25000, 25000, 5, apr=0)], [pago_mes('o1', 'v', '2026-10-05', 25000)], payday=30, budget=25000)
            ctx, pg, errs = await nueva(W=W, H=H, est=e, reloj=reloj('2026-10-31'), device_scale_factor=2)
            r = {}
            await tab(pg, 'today')
            if extra:
                a = await tap(pg, '#view [data-action=extra]'); f = pg.locator('#xAmt'); await f.click(); await pg.keyboard.type('25000'); await esperar(pg, 400)
                r['hoja'] = (await pg.evaluate(SHT) or [])[:10]; c = await tap(pg, '#sheet [data-action=extra-confirm]', 1200); r['toques'] = [a, c]
            else:
                r['nota'] = 'octubre ya está pagado: no hay «Ya pagué» en Hoy; el pago se anota llamando shPay (no es un camino real)'
                await pg.evaluate("()=>shPay('v',25000)"); await esperar(pg, 500); await tap(pg, '#sheet [data-action=pay-confirm]', 1200)
            await cerrar(pg); await esperar(pg, 4500)
            r['guardado'] = await pg.evaluate("()=>({pagos:S.payments.map(x=>[x.debt,x.date,x.total,!!x.extra]),saldo:S.debts.map(d=>[d.name,d.balance])})")
            for d in ('2026-10-31', '2026-11-02', '2026-11-30'):
                await mover(pg, d); x = await leer(pg); r[d] = {k: x[k] for k in ('hoy', 'hoy_hasta', 'lo_que_te_queda', 'tu_mes')}
            r['errores'] = sin_errores(errs); await ctx.close(); R[nombre] = r
        await b.close()
    json.dump(R, open(os.path.join(DEST, 'medidas.json'), 'w'), ensure_ascii=False, indent=1)
    for k, v in R.items():
        print('##', k, json.dumps(v, ensure_ascii=False)[:900])
asyncio.run(main())
