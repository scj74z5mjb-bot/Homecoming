# P3 · caso de umbral sin redondeo guardado (q3_umbral semilla 7 caso 225): «Cuánto va» deja a Tarjeta Roja en cero con ₡20,698 y F5 A le da ₡20,697.
# Se paga EXACTO lo que pide su fila, por la interfaz («Ya pagué» con la hoja sin tocar), y se lee lo que ve la persona en la app tal cual (ORIG)
# y en una copia con una sola línea cambiada (FIX: bud1 devuelve Math.round(budget) sin quitadas).
# Uso: python3 q3_caso.py [presupuesto]   (por defecto 51723.6)
import asyncio, json, sys
from playwright.async_api import async_playwright
import h

BUD = float(sys.argv[1]) if len(sys.argv) > 1 else 45698.68
DEBTS = [dict(id='x', onb=False, name='Tarjeta Roja', type='card', balance=20193, apr=30, min=5000, due=20, ins=0),
         dict(id='y', onb=False, name='Banco Azul', type='card', balance=27494, apr=0, min=5000.3, due=22, ins=0),
         dict(id='z', onb=False, name='Moto Verde', type='loan', balance=496000, apr=24, min=20000.7, due=25, ins=0)]

async def leer(pg):
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    o = await pg.evaluate(h.PARTES); v = await pg.evaluate(h.VISIBLE)
    await pg.click('#nav [data-tab=today]'); await pg.wait_for_timeout(300)
    v['extra_sugiere'] = await pg.evaluate(h.EXTRA)
    v['minVsPlan'] = await pg.evaluate("()=>minVsPlan()")
    await pg.evaluate(h.PASO5, 5); await pg.wait_for_timeout(300); v['paso5'] = await pg.evaluate(h.LEER5); await pg.evaluate("()=>{closeSheet(true);wiz=null;render(true)}")
    return o, v

async def correr(b, app, nombre):
    base, key, _ = h.servir(app)
    ctx, pg = await h.abrir(b, base, key, h.estado(DEBTS, BUD, 'snowball', []))
    antes = await leer(pg)
    fila = next(r for r in antes[0]['rows'] if r['id'] == 'x')
    # «Ya pagué» de la fila de Tarjeta Roja, con lo que trae la hoja
    await pg.evaluate("([id,a])=>shPay(id,a)", ['x', fila['amount']]); await pg.wait_for_timeout(400)
    hoja = await pg.evaluate("()=>({total:document.querySelector('#pTotal').value,int:(document.querySelector('#pInt')||{}).value})")
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    preg = await pg.evaluate("()=>!!document.querySelector('#paCajitas')")
    await h.recargar(pg)
    despues = await leer(pg)
    guardado = await pg.evaluate("k=>{const s=JSON.parse(localStorage.getItem(k));return {pagos:s.payments,saldos:s.debts.map(d=>[d.name,d.balance])}}", key)
    errs = pg.errs; await ctx.close()
    return dict(app=nombre, antes=dict(partes=antes[0], visible=antes[1]), hoja_ya_pague=hoja, pregunta_pagaste_todo=preg, guardado=guardado, despues=dict(partes=despues[0], visible=despues[1]), errores=errs)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=h.CHROME)
        r = [await correr(b, h.APP_ORIG, 'ORIG'), await correr(b, h.APP_FIX, 'FIX')]
        await b.close()
    print(json.dumps(dict(presupuesto=BUD, deudas=DEBTS, corridas=r), ensure_ascii=False, indent=1))
asyncio.run(main())
