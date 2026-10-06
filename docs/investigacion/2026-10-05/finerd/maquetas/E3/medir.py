# Mide la maqueta E3: desborde horizontal, botones cortados, parallax, reducir movimiento, carrusel y puntitos. Misma receta que shot.py.
import os, asyncio, json, sys
from playwright.async_api import async_playwright
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
APP = 'file://' + os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'app') + '/index.html'
TABS = {'hoy': 'today', 'deudas': 'debts', 'plata': 'savings'}
MED = """() => {
  const W = innerWidth, de = document.documentElement;
  const inCar = e => !!e.closest('.dcar');
  const cut = [...document.querySelectorAll('#view button, #view a, #view [data-action], .tabs button, .brand-bar button')]
    .filter(e => !inCar(e)).map(e => [e, e.getBoundingClientRect()]).filter(([e, r]) => r.width > 0 && (r.right > W + 0.5 || r.left < -0.5))
    .map(([e, r]) => (e.textContent || '').trim().slice(0, 40) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
  const c = document.getElementById('dcar'); let car = null;
  if (c) { const cr = c.getBoundingClientRect(), f = c.firstElementChild.getBoundingClientRect();
    car = {cards: c.children.length, primera_visible: f.left >= -0.5 && f.right <= W + 0.5, ancho_tarjeta: Math.round(f.width), pct_del_ancho: Math.round(f.width / (cr.width - 40) * 100), contenedor_dentro: cr.left >= -0.5 && cr.right <= W + 0.5}; }
  return {scrollWidth: de.scrollWidth, innerWidth: W, sin_desborde: de.scrollWidth <= W, cortados: cut, carrusel: car};
}"""
async def main():
    out = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 360, 390):
            for tema in ('light', 'dark'):
                for rm in ('no-preference', 'reduce'):
                    ctx = await b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme=tema, reduced_motion=rm)
                    pg = await ctx.new_page()
                    pg.on('pageerror', lambda e: errs.append(f'{W}/{tema}/{rm}: {e}'))
                    pg.on('console', lambda m: errs.append(f'{W}/{tema}/{rm}: {m.text}') if m.type == 'error' else None)
                    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
                    await pg.goto(APP); await pg.wait_for_timeout(400)
                    await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()" % tema)
                    await pg.wait_for_timeout(500)
                    for pant, k in TABS.items():
                        await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % k); await pg.wait_for_timeout(700)
                        r = await pg.evaluate(MED)
                        if pant in ('hoy', 'plata'):
                            await pg.evaluate("window.scrollTo(0,60)"); await pg.wait_for_timeout(150)
                            t60 = await pg.evaluate("(document.querySelector('#view .e3-art')||{style:{}}).style.transform||''")
                            await pg.evaluate("window.scrollTo(0,300)"); await pg.wait_for_timeout(150)
                            t300 = await pg.evaluate("(document.querySelector('#view .e3-art')||{style:{}}).style.transform||''")
                            await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(150)
                            t0 = await pg.evaluate("(document.querySelector('#view .e3-art')||{style:{}}).style.transform||''")
                            r['parallax'] = {'0': t0, '60': t60, '300': t300}
                        if pant == 'deudas':
                            await pg.evaluate("(()=>{const c=document.getElementById('dcar');c.scrollTo({left:c.firstElementChild.getBoundingClientRect().width+12,behavior:'instant'});})()"); await pg.wait_for_timeout(300)
                            r['puntito_tras_pasar_1'] = await pg.evaluate("[...document.querySelectorAll('#dcarDots i')].findIndex(i=>i.classList.contains('on'))")
                            r['segunda_alineada'] = await pg.evaluate("(()=>{const c=document.getElementById('dcar'),s=c.children[1].getBoundingClientRect();return Math.round(s.left)})()")
                            r['cuenta_sin_desborde_tras_pasar'] = await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
                        out[f'{pant}-{W}-{tema}-{rm}'] = r
                    await ctx.close()
        await b.close()
    bad = {k: v for k, v in out.items() if not v['sin_desborde'] or v['cortados'] or (v.get('carrusel') and not (v['carrusel']['primera_visible'] and v['carrusel']['contenedor_dentro']))}
    print(json.dumps(out, ensure_ascii=False, indent=1)[:200000])
    print('PROBLEMAS:', json.dumps(bad, ensure_ascii=False) if bad else 'ninguno')
    print('errores:', errs if errs else 'ninguno')
asyncio.run(main())
