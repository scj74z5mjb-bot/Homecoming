# Casos extra de F2 (Chromium): compras a cuotas, nombre largo con saldo enorme, una sola deuda, ocho deudas, deuda en cero, pagar desde el sobre (clic real), inglés, Hoy con todo pagado.
# Mide: scrollWidth <= innerWidth, nada del sobre se sale de su sobre, el saldo cabe. Capturas en capturas-extra/. python3 casos-extra.py
import sys, os, asyncio, json
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
APP = 'file://' + os.path.join(AQUI, 'app', 'index.html'); SAL = os.path.join(AQUI, 'capturas-extra'); os.makedirs(SAL, exist_ok=True)
BASE = "loadDemo('%s');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='debts';render();window.scrollTo(0,0)"
MIDE = """()=>{const W=innerWidth,o={sw:document.documentElement.scrollWidth,W,sobres:document.querySelectorAll('.f2-sobre').length,filas:document.querySelectorAll('.f2-lrow').length,fuera:[]};
 for(const s of document.querySelectorAll('.f2-sobre')){const R=s.getBoundingClientRect();for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect();if(r.width&&(r.right>R.right+.5||r.left<R.left-.5))o.fuera.push((e.className||e.tagName)+':'+Math.round(r.right-R.right))}}
 for(const a of document.querySelectorAll('.f2-amt,.f2-lamt,.f2-tot .num,.f2-hours .num')){if(a.scrollWidth>a.clientWidth+1)o.fuera.push('número cortado:'+a.textContent.trim())}
 const car=document.getElementById('f2Car');o.car=car?{w:Math.round(car.getBoundingClientRect().width),s0:Math.round(car.children[0].getBoundingClientRect().width),n:car.children.length,pos:!!document.getElementById('f2Dots'),tog:!!document.getElementById('f2Tog')}:null;
 o.colores=[...document.querySelectorAll('.f2-sobre')].map(s=>s.getAttribute('style').replace('--rc:',''));return o}"""
async def caso(b, nombre, W, tema, prep, H=844, lang='es', demo='base', despues=None, tab='debts'):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR' if lang == 'es' else 'en-US', color_scheme=tema)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
    await pg.evaluate(BASE % (demo, lang, tema))
    if prep: await pg.evaluate(prep)
    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(3600)
    if despues: await despues(pg)
    r = await pg.evaluate(MIDE); r['errores'] = errs
    await pg.screenshot(path=f'{SAL}/{nombre}-{W}-{"dia" if tema == "light" else "noche"}.png'); await ctx.close(); return r
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (390, 320):
            for tema in ('light', 'dark'):
                k = f'{W}-{"dia" if tema=="light" else "noche"}'
                out[f'cuotas {k}'] = await caso(b, 'deudas-cuotas', W, tema, None, demo='cuotas')
                out[f'nombre largo y saldo enorme {k}'] = await caso(b, 'deudas-largo', W, tema, "S.debts[0].name='Tarjeta de crédito del Banco Nacional de Costa Rica con un nombre larguísimo';S.debts[0].balance=16220000;save()")
                out[f'una sola deuda {k}'] = await caso(b, 'deudas-una', W, tema, "S.debts=S.debts.slice(0,1);save()")
                out[f'ocho deudas {k}'] = await caso(b, 'deudas-ocho', W, tema, "const d0=S.debts[0];for(let i=0;i<5;i++){S.debts.push({...d0,id:'x'+i,name:'Deuda extra '+(i+1),balance:100000*(i+1)})};save()")
                out[f'deuda en cero {k}'] = await caso(b, 'deudas-cero', W, tema, "S.debts[1].balance=0;save()")
                out[f'inglés {k}'] = await caso(b, 'deudas-en', W, tema, None, lang='en')
                out[f'Hoy en inglés {k}'] = await caso(b, 'hoy-en', W, tema, None, lang='en', tab='today')
                async def pagar(pg):
                    await pg.click('.f2-sobre:nth-child(1) .btn'); await pg.wait_for_timeout(600)
                    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(3600)
                out[f'pagar desde el sobre {k}'] = await caso(b, 'deudas-pagado', W, tema, None, despues=pagar)
                async def todo(pg):
                    for i in range(3):
                        bt = await pg.query_selector('.focus-card .btn[data-action=pay]')
                        if not bt: break
                        await bt.click(); await pg.wait_for_timeout(500); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
                    await pg.wait_for_timeout(3000)
                out[f'Hoy con todo pagado {k}'] = await caso(b, 'hoy-pagado', W, tema, None, despues=todo, tab='today')
        await b.close()
    mal = 0
    for k, r in out.items():
        ok = r['sw'] <= r['W'] and not r['fuera'] and not r['errores']
        mal += (not ok)
        print(('OK  ' if ok else 'FALLA'), k, '| sw', r['sw'], '/', r['W'], '| sobres', r['sobres'], 'filas', r['filas'], '| car', r['car'], '| fuera', r['fuera'][:3], '| errores', r['errores'][:2])
    print('casos:', len(out), 'con falla:', mal)
asyncio.run(main())
