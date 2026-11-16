"""El modelo del mes 1 de n4_f3.py (fin_mes1) suma a la base el capital de la plata extra; F1 (8e.9: «La base del mes (F1) no cuenta la plata
extra») y modelo.py de rev761 no. Caso: préstamo N2 pagado con la hoja y después «Me cayó plata extra» ₡100,000 a la misma deuda.
Imprime lo que da la app, n4_f3.fin_mes1 y rev761 modelo.fin_mes1_b. Uso: python3 oraculo.py"""
import asyncio, json, os
import h
from playwright.async_api import async_playwright

dd = h.deuda


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        ds = [dd('d0', 'Préstamo Rojo', 'loan', 607000, 36, 18000, 1500), dd('d1', 'Banco Azul', 'card', 76000, 24, 5000)]
        ctx, pg = await h.abrir(b, h.APP116, h.estado(ds, [], 23000, 'snowball'), '2026-10-14')
        await h.pagar(pg, 'd1', 5000)
        await h.pagar(pg, 'd0', 18000)
        await h.extra(pg, 'd0', 100000)
        n = await pg.evaluate(h.NUMS)
        st = await h.guardado(pg)
        await ctx.close()
        await b.close()
    d0 = next(d for d in st['debts'] if d['id'] == 'd0')
    t = h.N.fin_mes1(d0, st['payments'])
    m = h.modelo_mes1(st)
    print(json.dumps(dict(pagos_d0=[(p['total'], p['interest'], p['ins'], bool(p.get('extra'))) for p in st['payments'] if p['debt'] == 'd0'],
                          saldo_hoy=d0['balance'], app_F_bal=n['F']['bal'][0], app_m=n['m'], n4_f3_fin_mes1=t[0], n4_f3_se_activa=t[2],
                          rev761_modelo_fin=m['fin'][0], rev761_modelo_m=m['m']), ensure_ascii=False))

asyncio.run(main())
