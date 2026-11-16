"""Un caso de dolares.py con las hojas de la app: moneda $, Tarjeta Roja $963 al 30 % (interés $24.08), mínimo $23.88 (la fila pide $24),
Banco Azul $300 al 24 %, mínimo $15, pagado con «Ya pagué»; $60 al mes, bola de nieve. Se paga la fila de Tarjeta Roja con lo que trae la hoja."""
import asyncio, json, os
import h
from playwright.async_api import async_playwright
APP = {'116': h.APP116, '115': h.APP115}.get(os.environ.get('APP', '116'))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ds = [h.deuda('d0', 'Tarjeta Roja', 'card', 963, 30, 23.88), h.deuda('d1', 'Banco Azul', 'card', 300, 24, 15)]
        st = h.estado(ds, [], 60, 'snowball'); st['cur'] = '$'
        ctx, pg = await h.abrir(b, APP, st, '2026-10-14')
        await h.pagar(pg, 'd1', 15)
        f = await h.fila(pg, 'd0'); a = await pg.evaluate(h.NUMS)
        lab = lambda: pg.evaluate("()=>{const b=document.querySelector('#nav [data-tab=debts]');if(b)b.click();return new Promise(r=>setTimeout(()=>r(document.getElementById('view').innerText.split('\\n').filter(l=>/Termin/.test(l)).slice(0,1)),400))}")
        la = await lab()
        r = await h.pagar(pg, 'd0', round(f['amount'], 2))
        n = await pg.evaluate(h.NUMS); ln = await lab()
        print(json.dumps(dict(app=APP, fila=f, anotado=h.N.anot(r, ('total', 'interest', 'ins')), antes=dict(m=a['m'], F=a['F']['bal'][0], txt=la),
                              despues=dict(m=n['m'], F=n['F']['bal'][0], fila_pagada=[x['paid'] for x in n['filas'] if x['id'] == 'd0'], txt=ln), errores=pg.errs), ensure_ascii=False))
        await b.close()
asyncio.run(main())
