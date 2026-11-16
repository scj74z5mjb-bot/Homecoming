"""Fotos de decisión C2/C4 (maqueta, no es la app). Uso: APP=carpeta python fotos3.py salida/  (corre las 6 formas, día y noche, 440×956)"""
import asyncio, os, sys, subprocess, json
sys.path.insert(0, '/tmp/claude-0/w786/pruebas/v780')
OUT = sys.argv.pop(1)
UNA = sys.argv.pop(1) if len(sys.argv) > 1 else None
AQUI = os.path.dirname(os.path.abspath(__file__))
MODOS = ['C2a', 'C2b', 'C2c', 'C4a', 'C4b', 'C4c']
GRID = ['🏠','🍚','🛒','🚌','⛽','❤️','💊','👶','🎓','🐶','🍦','🎉','☕','📱','💡','🚗','👕','🎁','✈️']

async def una(modo):
    import _v780 as V
    from playwright.async_api import async_playwright
    est = V.est_base(grp=V.grp_de(V.MAQUETA_A), gastos=V.gastos_de(V.MAQUETA_S, '2026-10-27'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=V.CHROME)
        nueva = V.hacer_nueva(b)
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva(440, 956, est, tema)
            await pg.evaluate("()=>{tab='savings';render();shBgSplit();}")
            await V.esperar(pg, 700)
            await pg.evaluate("()=>shBgColor('gustos')")
            await V.esperar(pg, 900)
            await pg.screenshot(path=f'{OUT}/{modo}-{tema}.png')
            if modo == 'C4b':
                g = ''.join(f'<button class="bg-e{" on" if e=="🍦" else ""}">{e}</button>' for e in GRID) + '<button class="bg-e none">Otro</button>'
                await pg.evaluate("g=>{window.__MARCA_HECHO=1;document.getElementById('sheetBody').innerHTML=`<h3 id=\"sheetT\">Emoji de Gustitos</h3><p class=\"hint\">Tocá uno y volvés al color.</p><div class=\"bg-es\">${g}</div>`}", g)
                await V.esperar(pg, 500)
                await pg.screenshot(path=f'{OUT}/C4b2-{tema}.png')
            print(modo, tema, 'errores:', errs)
            await ctx.close()
        await b.close()

if UNA:
    asyncio.run(una(UNA))
else:
    os.makedirs(OUT, exist_ok=True)
    for m in MODOS:
        mf = f'/tmp/claude-0/v787s/modo-{m}.js'
        open(mf, 'w').write(f"window.__MODO={json.dumps(m)};")
        env = dict(os.environ, V780_MAQUETA=f'{mf},{AQUI}/maqueta3.js')
        subprocess.run([sys.executable, __file__, OUT, m], env=env, check=True)
