"""m1_matriz.py · revisor 2, v7.100: el recorrido de cada pestaña, abierto con «¿Cómo funciona esta pantalla?» desde el final de la página,
a 320×568, 375×667, 390×844 y 440×956, día y noche, ES y EN, con datos de ejemplo y PRO con grupos. Al terminar el de Tu plata sigue el del PRO.
Mide cada paso (tarjeta dentro de la pantalla, sin tapar el marco, a ≤24 px; marco sobre lo que el motor ilumina) y guarda una captura (dsf 1)."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *

TAM = [(320, 568), (375, 667), (390, 844), (440, 956)]
SOLO = os.environ.get('COMBO')

async def un_tab(pg, tb, tag, out):
    await pg.click(f'.tabs [data-tab={tb}]'); await esperar(pg, 500)
    await pg.evaluate("()=>window.scrollTo(0,document.documentElement.scrollHeight)"); await esperar(pg, 400)
    await pg.click(f'#view [data-action=tour][data-tt={tb}]')
    x = await espera_tour(pg)
    pasos = []
    while x and x['card'] and len(pasos) < 12:
        prob = mide(x)
        await pg.screenshot(path=f"{SHOTS}/../shots_angosta/m1{os.environ.get('MOV', '')}_{tag}_{tb}_{len(pasos)+1}_{x['tourTab']}.png")
        pasos.append({'tt': x['tourTab'], 'n': x['n'], 't': x['t'], 'sel': x['sel'], 'prob': prob, 'card': x['card'], 'hole': x['hole'], 'el': x['el']})
        y = await siguiente(pg)
        if not y['card']:
            # puede seguir otro recorrido (el del PRO después de Tu plata)
            z = await espera_tour(pg, 3.5)
            if z and z['card']:
                x = z; continue
            x = None
        else:
            x = y
    fin = await lee(pg)
    out.append({'tab': tb, 'pasos': pasos, 'fin_capa': fin['layer'], 'fin_touring': fin['touring'], 'fin_lock': fin['locked']})

async def main():
    res = []; malos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W, H in TAM:
            for tema in ('light', 'dark'):
                for lang in ('es', 'en'):
                    tag = f'{W}_{tema}_{lang}'
                    if SOLO and tag not in SOLO.split(','):
                        continue
                    ctx, pg, errs, BASE, KEY = await abrir1(b, W, H, tema, lang, mov=os.environ.get('MOV', 'reduce'))
                    await poner(pg, BASE, KEY, estado([], lang=lang, theme=tema))
                    await pg.evaluate(DEMO_PRO, [TIPS_TODOS, True, True, f"S.lang='{lang}';S.theme='{tema}';"])
                    await recargar(pg)
                    out = []
                    for tb in ('debts', 'savings', 'progress', 'today'):
                        try:
                            await un_tab(pg, tb, tag, out)
                        except Exception as e:
                            out.append({'tab': tb, 'excepcion': str(e)[:300]})
                    r = {'combo': tag, 'tabs': out, 'errores': errores_utiles(errs)}
                    res.append(r)
                    for o in out:
                        if 'excepcion' in o: malos.append((tag, o['tab'], o['excepcion']))
                        for s in o.get('pasos', []):
                            if s['prob']: malos.append((tag, o['tab'], s['tt'], s['n'], s['prob']))
                        if o.get('fin_capa') or o.get('fin_touring'): malos.append((tag, o['tab'], 'capa o touring al final'))
                    if r['errores']: malos.append((tag, 'errores', r['errores'][:3]))
                    print(json.dumps({'combo': tag, 'resumen': [(o['tab'], [(s['tt'], s['n'], s['sel']) for s in o.get('pasos', [])]) for o in out]}, ensure_ascii=False), flush=True)
                    await ctx.close()
        await b.close()
    json.dump(res, open('/tmp/claude-0/rev7100-opus/m1' + os.environ.get('MOV', '') + '.json', 'w'), ensure_ascii=False, indent=1)
    print('MALOS', len(malos))
    for m in malos: print(json.dumps(m, ensure_ascii=False))

asyncio.run(main())
