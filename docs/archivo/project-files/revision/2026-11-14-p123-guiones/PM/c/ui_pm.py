# PM · el pago a medias con céntimos se puede anotar con la hoja real de «Ya pagué»: se escribe «8000.50» en el monto, con el interés que trae la hoja.
# Después se leen la fila (Faltan), lo guardado y el final del mes 1, y se comparan con el estado «medio» de casos.py y con los modelos.
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import casos as K, sonda_pm as SP
from playwright.async_api import async_playwright
async def main():
    base, key, carpeta = SP.servir(); out = {}
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ['CHROME'])
            for pagina in ('index.html', 'sinc.html'):
                b1 = [K.deuda(0, 'Tarjeta Roja', 'card', 100000, 36, 5000), K.deuda(1, 'Banco Azul', 'card', 300000, 24, 12000.90)]
                st = K.estado(b1, [], 37001, 'snowball')
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica'); pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.clock.install(time='2026-10-05T10:00:00-06:00'); await pg.goto(base + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [key, json.dumps(st)]); await pg.goto(base + '/' + pagina); await pg.wait_for_timeout(500)
                await pg.evaluate("()=>{closeSheet(true);shPay('d1')}"); await pg.wait_for_timeout(200)
                hoja = await pg.evaluate("()=>({tot:document.querySelector('#pTotal')&&document.querySelector('#pTotal').value,int:document.querySelector('#pInt')&&document.querySelector('#pInt').value,ins:document.querySelector('#pIns')&&document.querySelector('#pIns').value})")
                await pg.fill('#pTotal', '8000.50'); await pg.wait_for_timeout(150)
                await pg.evaluate("()=>document.querySelector('[data-action=pay-confirm]').click()"); await pg.wait_for_timeout(300); await pg.evaluate("()=>closeSheet(true)")
                guardado = await pg.evaluate("k=>JSON.parse(localStorage.getItem(k))", key)
                await ctx.close()
                # el mismo estado, abierto el 14 (como la sonda), para leer la fila y el final del mes
                o = await SP.leer(b, base, key, guardado, pagina)
                out[pagina] = dict(hoja_trae=hoja, pago=[q for q in guardado['payments']], saldo_bancoazul=guardado['debts'][1]['balance'], faltan=SP.faltan(o['hoja'], 'Banco Azul'),
                                   fin=o['fin'], tuplan_meses=SP.meses_tuplan(o['tuplan']), errs=errs + o['errs'],
                                   modelo_viejo=K.modelo(K.VIEJO, guardado), modelo_fix=K.modelo(K.FIX, guardado))
            await b.close()
    finally:
        import shutil; shutil.rmtree(carpeta, ignore_errors=True)
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
