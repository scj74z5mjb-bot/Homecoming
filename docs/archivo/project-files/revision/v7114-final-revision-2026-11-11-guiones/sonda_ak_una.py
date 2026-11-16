"""Sonda: ¿por qué ak.py «una» no encuentra la fila de la Tarjeta en Deudas? (M1). python3 sonda_ak_una.py"""
import asyncio, os, sys, re, json
sys.path.insert(0, '<worktree>/pruebas/v793')
import ak as A
async def main():
    async with A.async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME'))
        e = A.una_sola(await A.muestra(b, A.R1N))
        ctx, pg, errs = await A.abrir(b, 390, 844, e, 'light', 'es', A.R1N)
        await A.ir_tab(pg, 'debts')
        r = await pg.evaluate("""()=>[...document.querySelectorAll('#view [data-action=dhist]')].map(x=>({cls:x.className,txt:x.textContent.slice(0,60),inner:x.innerText.slice(0,60),vis:x.getBoundingClientRect().height}))""")
        print(json.dumps(r, ensure_ascii=False, indent=0))
        loc = pg.locator('#view [data-action=dhist]').filter(has_text=re.compile('^\\s*Tarjeta(?![ \\u00a0]*[A-Za-zÁÉÍÓÚÑáéíóúñ0-9])'))
        print('coinciden', await loc.count())
        print('errs', errs)
        await ctx.close(); await b.close()
asyncio.run(main())
