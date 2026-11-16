"""Cuadros de la salida de la tarjeta (animación pausada) para el informe: el caso normal (comparar con la maqueta «pago 1») y el pago
parcial («No, me falta pagar»), donde la copia dice «Pagado ✓» y debajo queda la misma deuda.
Uso: cd <repo>/pruebas && PRUEBAS=$PWD OUT=carpeta python3 cuadros.py ../app"""
import asyncio, json, os, sys
sys.path.insert(0, os.environ['PRUEBAS'] + '/v791')
import pila as P  # noqa: E402
from pila import abrir, est_n, leer, pagar_tarjeta, guardar_pago, esperar  # noqa: E402
OUT = os.environ.get('OUT', '.'); os.makedirs(OUT, exist_ok=True)
CH = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'

PAUSA = """(ms)=>{const an=document.getAnimations();an.forEach(a=>{a.pause();a.currentTime=ms});return an.length}"""


async def cuadro(b, nombre, monto, que, W=440, H=956, tema='light', ms=200):
    ctx, pg, errs = await abrir(b, W, H, est_n(3), tema=tema)
    await pg.emulate_media(reduced_motion='no-preference')
    await pagar_tarjeta(pg, monto)
    await guardar_pago(pg); await esperar(pg, 500)
    if que == 'no':
        await pg.click('[data-action=pay-all][data-v="0"]')
    await esperar(pg, 270)
    n = await pg.evaluate(PAUSA, ms)
    await pg.evaluate("()=>{const t=document.getElementById('toast');if(t)t.classList.remove('on')}")
    await pg.screenshot(path=os.path.join(OUT, nombre + '.png'))
    L = await leer(pg)
    print(json.dumps({'cuadro': nombre, 'animaciones_pausadas': n, 'arriba': L['nombre'], 'big': L['big'], 'bordes': len(L['bordes']), 'copias': L['copias'], 'errores': errs}, ensure_ascii=False))
    await ctx.close()


async def main():
    async with P.async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        await cuadro(b, 'cuadro200_normal_440_dia', None, None)
        await cuadro(b, 'cuadro200_normal_440_noche', None, None, tema='dark')
        await cuadro(b, 'cuadro200_parcial_no_me_falta_440_dia', 10000, 'no')
        await cuadro(b, 'cuadro200_parcial_bajo_minimo_390_dia', 1000, None, W=390, H=844)
        await b.close()

asyncio.run(main())
