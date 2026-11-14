# Prueba del revisor, ronda 3 (15 oct): un pago normal a medias y después plata extra a la misma deuda.
# Préstamo de ₡317,000 al 36 % (interés del mes ₡9,510), cuota ₡10,000, pago al mes ₡50,000. El 14 oct: «Ya pagué» ₡25,000 (lo que trae la hoja),
# después «Anotar un pago extra» con X. Se lee la fila de «Cuánto va a cada deuda» (monto y si dice «con esto queda en cero») y «Terminás»;
# se paga la fila con «Ya pagué» y se lee el saldo; el 3 nov se lee «Terminás» otra vez.
# Uso: CHROME=... APP=/ruta/index.html python3 fila_cero.py
import asyncio, os, sys, json
sys.argv = sys.argv[:1]
import importlib.util
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
E = carga('extras_azar')
from playwright.async_api import async_playwright
MES = "()=>{try{const P=plan(),e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());return e.m+e.sh}catch(x){return plan().months}}"
FILA = "()=>monthPayments().filter(x=>!x.d.gone).map(x=>({id:x.d.id,amount:x.amount,paid:!!x.paid,clears:!!x.clears}))"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for X in [290000, 250000, 150000]:
            ds = [dict(id='d0', onb=False, name='Tarjeta Roja', type='loan', balance=317000, apr=36, min=10000, due=15, ins=0)]
            ctx, pg = await E.abrir(b, E.estado(ds, [], 50000, 'snowball'), '2026-10-14')
            await E.ya_pague(pg, 'd0', 25000); await E.extra(pg, 'd0', X)
            st = json.loads(await pg.evaluate(E.LEER, E.KEY)); fila = await pg.evaluate(FILA); m_oct = await pg.evaluate(MES)
            await pg.evaluate("()=>{closeSheet(true);render(true)}"); await pg.wait_for_timeout(300)   # Hoy ya redibujado
            hoy = await pg.evaluate("()=>document.body.innerText.replace(/\\s+/g,' ')")
            txt_fila = hoy[hoy.find('TU PRÓXIMO PAGO'):][:120] + ' … ' + hoy[hoy.find('TU DEUDA'):][:80]
            for x in fila:
                if not x['paid'] and x['amount'] > 0: await E.ya_pague(pg, x['id'], x['amount'])
            st2 = json.loads(await pg.evaluate(E.LEER, E.KEY)); m_pag = await pg.evaluate(MES); errs = list(pg.errs); await ctx.close()
            ctx, pg = await E.abrir(b, st2, '2026-11-03'); m_nov = await pg.evaluate(MES); await ctx.close()
            print(json.dumps(dict(extra=X, saldo_tras_extra=st['debts'][0]['balance'], fila=fila, texto_hoy=txt_fila, fechas=[E.mes_abs('2026-10', m_oct), E.mes_abs('2026-10', m_pag), E.mes_abs('2026-11', m_nov)],
                             saldo_tras_pagar_fila=st2['debts'][0]['balance'], pagos=[(q['total'], q.get('interest'), q.get('extra', False)) for q in st2['payments']], errs=errs), ensure_ascii=False), flush=True)
        await b.close()
asyncio.run(main())
