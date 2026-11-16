# PM-v · con la hoja real de «Ya pagué»: Banco Azul debe ₡12,000.80 (mínimo ₡12,000.90); se escribe «12000.50» y los intereses en 0.
# La deuda queda en menos de ₡1 (6y.2: la app la deja en ₡0 y guarda cero). Se lee la fila y el final del mes 1, y se comparan con los modelos.
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import casos as K, sonda_pm as SP
from playwright.async_api import async_playwright
F3 = K.cargar('fix_m6bh3')
async def main():
    base, key, carpeta = SP.servir(); out = {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ['CHROME'])
            for interes in (os.environ.get('INT', '0'),):
                ds = [K.deuda(0, 'Tarjeta Roja', 'card', 50000, 36, 5000), K.deuda(1, 'Banco Azul', 'card', 12000.80, 24, 12000.90)]
                st = K.estado(ds, [], 27001, 'avalanche')
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.clock.install(time='2026-10-05T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/index.html'); await pg.wait_for_timeout(500)
                await pg.evaluate("()=>{closeSheet(true);shPay('d1')}"); await pg.wait_for_timeout(200)
                await pg.fill('#pTotal', '12000.50'); await pg.wait_for_timeout(150)
                trae = await pg.evaluate("()=>document.querySelector('#pInt').value")
                await pg.click('.yp-more summary'); await pg.wait_for_timeout(150); await pg.fill('#pInt', interes); await pg.wait_for_timeout(150)
                await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(300)
                aviso = await pg.evaluate("()=>{const e=document.querySelector('#sheet');return e?e.innerText.replace(/\\s+/g,' ').slice(0,300):null}")
                await pg.evaluate("()=>closeSheet(true)")
                g = await pg.evaluate("k=>JSON.parse(localStorage.getItem(k))", key); await ctx.close()
                o = await SP.leer(b, base, key, g, 'index.html')
                out['int=' + interes] = dict(hoja_trae_interes=trae, hoja_despues=aviso, pagos=g['payments'], saldos=[d['balance'] for d in g['debts']], faltan_ba=SP.faltan(o['hoja'], 'Banco Azul'),
                                            fin_app=o['fin'], errs=errs + o['errs'], viejo=K.modelo(K.VIEJO, g), viejo_v=K.modelo(K.VIEJO_V, g), fix=K.modelo(K.FIX, g), fix_m6bh3=K.modelo(F3, g))
            await b.close()
    finally:
        import shutil; shutil.rmtree(carpeta, ignore_errors=True)
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
