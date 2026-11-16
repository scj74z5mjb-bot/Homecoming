"""Revisión v7.111 · después de deshacer desde la hoja «Historial de pagos», tocar la fila del pago que ya no existe (la hoja quedó vieja).
Uso: python fila_vieja.py"""
import asyncio, json
from playwright.async_api import async_playwright
from base import *
from deshacer import esc_basico, pagar

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        ctx, pg, errs = await abrir(br, servir(V111))
        await cargar(pg, esc_basico(), '2026-11-06')
        await pagar(pg, ['dA', 'dB', 'dC'])
        await pg.click('#view #paysRow [data-action=pays]'); await pg.wait_for_timeout(450)
        ultimo = await pg.evaluate("()=>S.payments[S.payments.length-1].id")
        await pg.click('#sheet [data-action=undo-pay]'); await pg.wait_for_timeout(120); await pg.click('#confirmYes'); await pg.wait_for_timeout(450)
        await pg.click(f'#sheet [data-p="{ultimo}"]'); await pg.wait_for_timeout(450)
        r = await pg.evaluate("""()=>{const b=document.getElementById('sheetBody');return {h3:(b.querySelector('h3')||{}).innerText,filas:b.querySelectorAll('.row-btn').length,
          marcada:!!b.querySelector('.dh-on'),k:SHCUR&&SHCUR.k,pila:SH.length,texto:(b.innerText||'').replace(/\\s+/g,' ').slice(0,260)}}""")
        await pg.evaluate("()=>closeSheet()"); await pg.wait_for_timeout(450)
        r2 = await pg.evaluate("()=>{const b=document.getElementById('sheetBody');return {open:document.getElementById('sheet').classList.contains('open'),k:SHCUR&&SHCUR.k,filas:b.querySelectorAll('#paysList .row-btn').length,pagos:S.payments.length}}")
        print(json.dumps({'pago deshecho': ultimo, 'al tocar su fila': r, 'al volver': r2, 'errores': errs}, ensure_ascii=False, indent=1))
        await ctx.close(); await br.close()

asyncio.run(main())
