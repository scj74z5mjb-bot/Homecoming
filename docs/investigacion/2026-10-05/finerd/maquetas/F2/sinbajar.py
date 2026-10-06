# ¿Qué se ve sin bajar? Mide en Chromium a 390×844, 375×667 y 320×568 (día y noche) qué elementos de Hoy y de Deudas quedan ENTEROS por encima de la barra de pestañas.
# Un elemento cuenta como visible si su rectángulo entero queda dentro de la pantalla y por encima de la barra de pestañas (arriba de nav.tabs).
# Uso: python3 sinbajar.py [carpeta_app] [--json]   (por defecto ../maq-F2/app)
import sys, os, asyncio, json
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
APP = 'file://' + os.path.abspath(os.path.join(args[0] if args else os.path.join(AQUI, 'app'), 'index.html'))
PANTALLAS = [(390, 844), (375, 667), (320, 568)]
# nombre: (selector, cuál: 'todos' o índice)
HOY = {'horas (cifra)': '#hoursCard .num', 'horas (cabecera entera)': '#hoursCard', 'tarjeta del próximo pago': '.focus-card', 'botón «Ya pagué»': '.focus-card .btn[data-action=pay]',
       'puerta «Ver los 3 pagos»': '.focus-card .door', 'cajita 1 (Horas a casa)': '#homeCard', 'cajita 2 (Hasta que te paguen)': '#untilCard', 'fila «plata extra»': '#extraCard'}
DEUDAS = {'«Debés en total» (cabecera)': '#totalCard', 'saldo total (cifra)': '#totalCard .num', 'primer sobre entero': '.f2-sobre:nth-child(1)', 'saldo del primer sobre': '.f2-sobre:nth-child(1) .f2-amt',
          'botón «Ya pagué» del primer sobre': '.f2-sobre:nth-child(1) .btn', 'puntitos y «1 de 3»': '.f2-pos', 'fila «Ver todas en lista»': '.f2-tog'}
JS = """(sel)=>{const nav=document.querySelector('nav.tabs').getBoundingClientRect().top,W=innerWidth;
 const out=[];for(const el of document.querySelectorAll(sel)){const r=el.getBoundingClientRect();out.push({top:Math.round(r.top),bottom:Math.round(r.bottom),left:Math.round(r.left),right:Math.round(r.right),
   entero:r.top>=0&&r.bottom<=nav+.5&&r.left>=-.5&&r.right<=W+.5,parte:r.top<nav&&r.bottom>0&&r.left<W&&r.right>0,nav:Math.round(nav)})}return out}"""
async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for (W, H) in PANTALLAS:
            for tema in ('light', 'dark'):
                ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', color_scheme=tema)
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(APP); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()" % tema)
                k = f'{W}x{H}-{"dia" if tema == "light" else "noche"}'; res[k] = {}
                for pant, tab, sels in (('hoy', 'today', HOY), ('deudas', 'debts', DEUDAS)):
                    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % tab); await pg.wait_for_timeout(1500)
                    d = {}
                    for nombre, sel in sels.items():
                        r = await pg.evaluate(JS, sel)
                        d[nombre] = r[0] if r else None
                    if pant == 'deudas':
                        d['sobres enteros'] = sum(1 for x in await pg.evaluate(JS, '.f2-sobre') if x['entero'])
                        d['sobres que asoman'] = sum(1 for x in await pg.evaluate(JS, '.f2-sobre') if x['parte'] and not x['entero'])
                    else:
                        d['tarjetas/cajitas enteras'] = sum(1 for x in await pg.evaluate(JS, '.focus-card,.e1-duo>.card') if x['entero'])
                    res[k][pant] = d
                res[k]['errores'] = errs
                await ctx.close()
        await b.close()
    if '--json' in sys.argv:
        print(json.dumps(res, ensure_ascii=False, indent=1)); return
    for k, v in res.items():
        print('==', k, 'errores:', v['errores'] or 'ninguno')
        for pant in ('hoy', 'deudas'):
            for nombre, r in v[pant].items():
                if isinstance(r, dict):
                    print('  %-7s %-36s %s  (arriba %d, abajo %d, barra de pestañas en %d)' % (pant, nombre, 'ENTERO' if r['entero'] else ('en parte' if r['parte'] else 'NO SE VE'), r['top'], r['bottom'], r['nav']))
                elif r is None:
                    print('  %-7s %-36s no existe' % (pant, nombre))
                else:
                    print('  %-7s %-36s %s' % (pant, nombre, r))
asyncio.run(main())
