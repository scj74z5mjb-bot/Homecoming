"""m5_bienvenida_noche.py · revisor 2, v7.100: la bienvenida de noche con los dibujos del carro de noche lentos (4 s), rotos (abort) o
con reducir movimiento; y de día, que no cambia. Mira .bz-esp-ok en .bz-escena y la visibilidad de .bz-noche .bz-espejo."""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
NOCHE = re.compile(r'barrio-carro-.*-noche\.png')

def rutas(modo, ms=4000):
    async def r(ctx):
        async def h(route):
            if modo == 'lento':
                await asyncio.sleep(ms / 1000); await route.continue_()
            elif modo == 'roto':
                await route.abort()
            else:
                await route.continue_()
        await ctx.route(NOCHE, h)
    return r

MIRA = r"""()=>{const s=document.querySelector('#view .onb-barrio'),e=s&&s.querySelector('.bz-escena');if(!e)return {hay:false};
 const es=[...e.querySelectorAll('.bz-noche .bz-espejo')],ed=[...e.querySelectorAll('.bz-espejo')].filter(x=>!x.closest('.bz-noche'));
 const ims=[...e.querySelectorAll('.bz-noche .bz-espejo img')];
 return {hay:true,ok:e.classList.contains('bz-esp-ok'),cls:s.className,nEspN:es.length,visN:es.map(x=>getComputedStyle(x).visibility),
  visD:ed.map(x=>getComputedStyle(x).visibility),imgs:ims.map(i=>i.complete&&i.naturalWidth>0),
  noche_op:(e.querySelector('.bz-noche')?getComputedStyle(e.querySelector('.bz-noche')).opacity:null),
  boton:!!document.querySelector('[data-action=onb-next]')}}"""

async def caso(b, nombre, tema, modo, mov='no-preference'):
    ctx, pg, errs, BASE, KEY = await abrir1(b, 390, 844, tema, 'es', mov=mov, rutas=rutas(modo))
    await pg.goto(BASE + '/index.html', wait_until='domcontentloaded')
    await pg.wait_for_function("()=>document.getElementById('view')&&document.getElementById('view').children.length>0")
    seq = []
    for t in (300, 1500, 3000, 6000, 9000):
        await pg.wait_for_timeout(t - (seq[-1][0] if seq else 0))
        m = await pg.evaluate(MIRA)
        seq.append((t, {k: m.get(k) for k in ('ok', 'visN', 'visD', 'imgs', 'noche_op', 'boton')}))
    await pg.screenshot(path=f'{SHOTS}/m5_{nombre}.png')
    # tocar Empezar funciona
    pasa = False
    try:
        await pg.click('[data-action=onb-next]', timeout=3000); await esperar(pg, 500); pasa = True
    except Exception as e:
        pasa = repr(e)[:200]
    r = {'caso': nombre, 'seq': seq, 'empezar': pasa, 'errores': [x for x in errs if 'net::ERR_FAILED' not in x and 'Failed to load resource' not in x], 'errores_red': len([x for x in errs if 'Failed to load' in x or 'ERR_' in x])}
    await ctx.close(); return r

async def cambio_tema(b):
    """De día en la bienvenida (dibujos de noche lentos), se cambia el teléfono a noche a los 1,5 s: ¿el carro de noche aparece al llegar sus dibujos?"""
    ctx, pg, errs, BASE, KEY = await abrir1(b, 390, 844, 'light', 'es', mov='no-preference', rutas=rutas('lento', 3000))
    await pg.goto(BASE + '/index.html', wait_until='domcontentloaded'); await pg.wait_for_function("()=>document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(1500); a = await pg.evaluate(MIRA)
    await pg.emulate_media(color_scheme='dark'); await pg.wait_for_timeout(500); b1 = await pg.evaluate(MIRA)
    await pg.wait_for_timeout(4000); c = await pg.evaluate(MIRA)
    r = {'caso': 'dia_a_noche', 'antes': (a['ok'], a['noche_op']), 'recien': (b1['ok'], b1['noche_op'], b1['visN'][:2]), 'despues': (c['ok'], c['noche_op'], c['visN'][:2]), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for args in (('noche_normal', 'dark', 'normal'), ('noche_lento', 'dark', 'lento'), ('noche_roto', 'dark', 'roto'),
                     ('noche_reducir_lento', 'dark', 'lento', 'reduce'), ('dia_lento', 'light', 'lento'), ('dia_roto', 'light', 'roto')):
            print(json.dumps(await caso(b, *args), ensure_ascii=False), flush=True)
        print(json.dumps(await cambio_tema(b), ensure_ascii=False), flush=True)
        await b.close()

asyncio.run(main())
