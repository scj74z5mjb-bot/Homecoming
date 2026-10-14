# Prueba: los números de la curva no se montan ni se salen, a 320, 360, 390 y 900 px, en 10 estados.
# Necesita playwright y Chromium (CHROME en /opt/pw-browsers). Falló en 11 de 40 casos antes del arreglo del 14 oct.
import asyncio
from playwright.async_api import async_playwright
HTML = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'calculadora-pro.html'), encoding='utf-8').read()
PAGE = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + HTML + '</body></html>'
ESTADOS = [{}, {'meta': '250000'}, {'meta': '1000000'}, {'usuarios': '7000'}, {'canal': 'pasarela'}, {'herr': '0'}, {'conv': '10'}, {'conv': '0.5'}, {'pAnual': '3000'}, {'usuarios': '50000'}]
async def main():
    malos = 0; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        for w in (320, 360, 390, 900):
            for est in ESTADOS:
                pg = await b.new_page(viewport={'width': w, 'height': 900})
                errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.set_content(PAGE, wait_until='load')
                for k, v in est.items():
                    if k == 'canal': await pg.click('[data-canal="pasarela"]')
                    else: await pg.fill('#' + k, v)
                await pg.wait_for_timeout(80)
                res = await pg.evaluate('''() => {
                  const svg = document.getElementById('curva').getBoundingClientRect();
                  const ts = [...document.querySelectorAll('#curva text')].map(t => ({t: t.textContent, r: t.getBoundingClientRect()}));
                  const xs = ts.filter(o => Math.abs(o.r.top - ts[ts.length-1].r.top) > 5 && o.r.top > svg.top + svg.height*0.7);
                  const ys = ts.filter(o => !xs.includes(o) && o.t !== 'personas que usan la app');
                  const prob = [];
                  for (const g of [xs, ys]) for (let i = 0; i < g.length; i++) for (let j = i+1; j < g.length; j++) {
                    const a = g[i].r, c = g[j].r;
                    if (a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom - 1 && c.top < a.bottom - 1) prob.push(g[i].t + '|' + g[j].t);
                  }
                  for (const o of ts) if (o.r.left < svg.left - 1 || o.r.right > svg.right + 1) prob.push('fuera:' + o.t);
                  return {prob, xs: xs.map(o => o.t), sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth};
                }''')
                n += 1
                if res['prob'] or errs or res['sw'] > res['cw']:
                    malos += 1; print('MAL', w, est, res['prob'], errs, res['xs'])
                await pg.close()
        await b.close()
    print(f'{n - malos} de {n} casos sin números encimados ni cortados')
asyncio.run(main())
