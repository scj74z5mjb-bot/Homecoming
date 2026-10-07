# python3 capturar.py <trabajo> ...   trabajo = escena:app:clases:tema:ancho:salida  (app = v | n)
import sys, asyncio
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
OUT = SP + '/maq-L/capturas/'
async def main(jobs):
    async with async_playwright() as p:
        allerr = []
        for j in jobs:
            esc_, app, clases, tema, ancho, salida = j.split(':')
            b, ctx, pg, errs = await abrir(p, NUEVA if app == 'n' else VIEJA, int(ancho), tema, 844, clases.replace('+', ' ') if clases != '-' else '')
            await escena(pg, esc_, tema)
            await pg.screenshot(path=OUT + salida)
            allerr += [(salida, e) for e in errs]
            await b.close()
        print('errores:', allerr or 'ninguno')
asyncio.run(main(sys.argv[1:]))
