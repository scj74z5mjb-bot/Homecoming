"""P118 · capturas a 440×956: la app de hoy (HOY) y las maquetas A, B y C (solo se cambia el texto de la cajita en la página abierta,
el index.html no se toca). Caso: 60/40, día 20 de octubre, sin gastos anotados. Los números de A, B y C salen de modelo.py.
Uso: CHROME=... python3 capturas.py [carpeta-de-la-app] [carpeta-de-salida] [light|dark]"""
import asyncio, os, sys
WT = os.environ.get('WT', '/tmp/claude-0/wt118')
APPDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WT, 'app')
OUT = sys.argv[2] if len(sys.argv) > 2 else '.'
TEMA = sys.argv[3] if len(sys.argv) > 3 else 'light'
sys.argv[1:] = [APPDIR]
sys.path.insert(0, os.path.join(WT, 'pruebas', 'v780'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import hacer_nueva, est_base, esperar, CHROME  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
from modelo import reglas, m  # noqa: E402

r = reglas(600_000, 20)
VARIANTES = [('HOY', None, None), ('L', m(r['A']), 'te queda'), ('M', m(r['B']), 'te queda'), ('R', m(r['C']), 'la otra quincena lo cubre')]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or CHROME); nueva = hacer_nueva(b)
        for letra, num, sub in VARIANTES:
            e = est_base(on=False, q={'on': True, 'a': 600000}, salary=1000000, essentials=700000, payday=30, theme=TEMA)
            ctx, pg, errs = await nueva(W=440, H=956, est=e, tema=TEMA, reloj='2026-10-20T10:00:00-06:00')
            await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 2500)
            await pg.evaluate("""([num,sub,letra])=>{const t=document.getElementById('toast');if(t)t.style.display='none';
              const c=document.getElementById('pfQNow');if(num!==null){c.querySelector('.num').textContent=num;c.querySelector('.sub').textContent=sub;
                if(letra==='R')c.querySelector('.sub').style.cssText='font-weight:700'}
              c.scrollIntoView({block:'center'});window.scrollBy(0,-110);
              const L=document.createElement('div');L.textContent=letra;L.style.cssText='position:fixed;top:14px;right:18px;z-index:99999;font:900 '+(letra.length>1?'64':'110')+'px/1 system-ui,sans-serif;color:#fff;background:#C0392B;border-radius:22px;padding:8px 26px;box-shadow:0 4px 14px rgba(0,0,0,.35)';document.body.appendChild(L);}""", [num, sub, letra])
            await esperar(pg, 300)
            await pg.screenshot(path=os.path.join(OUT, f'{letra}-{"dia" if TEMA == "light" else "noche"}.png'))
            if errs: print(letra, errs)
            await ctx.close()
        await b.close()

asyncio.run(main())
