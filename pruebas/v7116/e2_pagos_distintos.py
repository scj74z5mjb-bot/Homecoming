"""E2 · la frase «pagos distintos a tu plan» solo sale si un pago difiere de su fila (spec, línea 542).
Caso A de P3: pagar exactamente la fila no la muestra. Control: pagar ₡1 más sí la muestra. Usa assert.
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C

PASO5 = "n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}"


def caso():
    ds = [C.deuda('x', 'Tarjeta Roja', 'card', 20193, 5000, 20, apr=30),
          C.deuda('y', 'Banco Azul', 'card', 27494, 5000.3, 22, apr=0),
          C.deuda('z', 'Moto Verde', 'loan', 496000, 20000.7, 25, apr=24)]
    return C.estado(ds, budget=45698.68, method='snowball')


async def correr(b, delta):
    ctx, pg, errs = await C.abrir(b, caso(), reloj='2026-10-14T10:00:00-06:00')
    fila = await pg.evaluate("()=>{const x=monthPayments().find(x=>x.d.id==='x');return {amount:x.amount,plan:x.plan}}")
    await pg.evaluate("([a,d])=>shPay('x',a+d)", [fila['amount'], delta])
    await C.esperar(pg, 400)
    await pg.locator('[data-action=pay-confirm]').click(); await C.esperar(pg, 900)
    await pg.reload(); await C.esperar(pg, 500)
    await pg.evaluate(PASO5, 5)
    txt = await pg.evaluate("()=>{const e=document.querySelector('.wiz');return e?e.innerText.replace(/\\s+/g,' ').trim():''}")
    await ctx.close()
    return {'fila': fila, 'pagado': fila['amount'] + delta, 'aviso': 'distintos a tu plan' in txt, 'texto': txt, 'errores': errs}


async def main():
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        exacto = await correr(b, 0)
        distinto = await correr(b, 1)
        await b.close()
    out = {'exacto': exacto, 'distinto': distinto}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    assert not exacto['aviso'], 'pagar exactamente la fila muestra el aviso'
    assert distinto['aviso'], 'pagar ₡1 de más no muestra el aviso'


if __name__ == '__main__':
    asyncio.run(main())
