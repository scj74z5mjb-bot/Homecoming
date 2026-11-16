"""DEUDA_EN_CERO con 6by.2: préstamo N2 pagado con la póliza escrita en ₡0 (como nopf de 6by.4) y después el saldo cambiado a mano a ₡0.50 con
«Cambiar» (shDebt + debtSave). 6t.7: con menos de ₡1 y pagos este mes está terminada. 6by.2: la guarda es «saldo de hoy > ₡0.005». Se lee el final del
mes 1 de esa deuda y «Terminás», antes y después de recargar (al abrir, ceroFix la deja en ₡0). Uso: APP=carpeta python3 cero.py"""
import asyncio, json, os
import h
from playwright.async_api import async_playwright

APP = {'116': h.APP116, '115': h.APP115}.get(os.environ.get('APP', '116')) or os.path.abspath(os.environ['APP'])
dd = h.deuda


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ds = [dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)]
        ctx, pg = await h.abrir(b, APP, h.estado(ds, [], 23000, 'snowball'), '2026-10-14')
        await h.pagar(pg, 'd1', 5000)
        r = await h.pagar(pg, 'd0', 18000, interes=18000, poliza=0)
        n1 = await pg.evaluate(h.NUMS)
        # «Cambiar» el saldo a 0.50 con la hoja de la deuda
        await pg.evaluate("()=>{closeSheet(true);shDebt('d0','dBal')}")
        await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{const e=document.getElementById('dBal');e.value='0.50';e.dispatchEvent(new Event('input',{bubbles:true}))}")
        await pg.wait_for_timeout(100)
        await pg.evaluate("()=>debtSave('d0')")
        await pg.wait_for_timeout(300)
        await pg.evaluate("()=>closeSheet(true)")
        n2 = await pg.evaluate(h.NUMS)
        txt = await pg.evaluate("()=>{const b=document.querySelector('#nav [data-tab=debts]');if(b)b.click();return new Promise(r=>setTimeout(()=>r(document.getElementById('view').innerText),400))}")
        st = await h.guardado(pg)
        errs = list(pg.errs)
        await ctx.close()
        ctx, pg = await h.abrir(b, APP, st, '2026-10-14')
        n3 = await pg.evaluate(h.NUMS)
        errs += pg.errs
        await ctx.close()
        f = lambda n: dict(m=n['m'], saldo=n['saldo'], F_bal=n['F'] and n['F']['bal'], fila=[x for x in n['filas'] if x['id'] == 'd0'])
        print(json.dumps(dict(app=APP, anotado=r['anotado'], tras_pagar=f(n1), tras_cambiar_050=f(n2), tras_recargar=f(n3),
                              deudas_txt=[l for l in txt.splitlines() if 'Terminás' in l or 'Préstamo' in l][:4], errores=errs), ensure_ascii=False))
        await b.close()

asyncio.run(main())
