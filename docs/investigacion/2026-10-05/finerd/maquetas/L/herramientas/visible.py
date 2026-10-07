# ¿«Empezar» se ve sin bajar? (borde de abajo del botón contra el alto de la pantalla) en la bienvenida, en tres tamaños
import sys, asyncio, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
async def main():
    async with async_playwright() as p:
        for (W, H) in [(390, 844), (375, 667), (320, 568)]:
            fila = []
            for nombre, app, cl in [('como está', VIEJA, ''), ('opción 1', NUEVA, 'bienv-1'), ('opción 2', NUEVA, 'bienv-2'), ('opción 3', NUEVA, 'bienv-3')]:
                b, ctx, pg, errs = await abrir(p, app, W, 'light', H, cl)
                await escena(pg, 'bienv0')
                r = await pg.evaluate("(()=>{const e=document.querySelector('[data-action=onb-next]').getBoundingClientRect(),d=document.querySelector('[data-action=onb-demo]').getBoundingClientRect();return [Math.round(e.bottom),Math.round(d.bottom),innerHeight,document.documentElement.scrollHeight]})()")
                fila.append('%s: Empezar abajo=%d, ejemplo abajo=%d, alto=%d, página=%d -> %s' % (nombre, r[0], r[1], r[2], r[3], 'VISIBLE' if r[0] <= r[2] else 'hay que bajar'))
                if W == 320: await pg.screenshot(path=SP + '/maq-L/capturas/l-bienv0-%s-320.png' % {'como está': 'hoy', 'opción 1': 'op1', 'opción 2': 'op2', 'opción 3': 'op3'}[nombre])
                await b.close()
            print('%dx%d' % (W, H)); [print('  ' + f) for f in fila]
asyncio.run(main())
