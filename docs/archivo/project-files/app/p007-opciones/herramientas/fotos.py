"""P007 · fotos de las opciones W, X, Y, Z (maquetas en la copia /tmp/claude-0/sp-p007/app; app/ del repo no se toca).
Uso: python3 fotos.py <carpeta>   (servidores: copia en :8707, original en :8708)"""
import asyncio, sys, os, json
sys.path.insert(0, '/tmp/claude-0/sp-p007')
from base import *
OUT = sys.argv[1]
# W, Y: paleta del anillo (--ring-1..6). De fábrica, el color que cada deuda tiene hoy en el anillo (Carro 1, Préstamo 2, Tarjeta 3).
W_COL = {'d1': 'var(--ring-4)', 'd2': 'var(--ring-2)', 'd3': 'var(--ring-1)'}   # la persona escogió Morado para Tarjeta
Y_COL = {'d1': 'var(--ring-3)', 'd2': 'var(--ring-2)', 'd3': 'var(--ring-1)'}   # fijo, nadie escoge
Z_COL = {'d1': 'var(--g-rosado)', 'd2': 'var(--g-verde)', 'd3': 'var(--g-celeste)'}  # paleta de los grupos sin Violeta
W_HOJA = [['var(--ring-1)', 'Azul', 'en Carro'], ['var(--ring-2)', 'Naranja', 'en Préstamo Popular'], ['var(--ring-3)', 'Turquesa', ''],
          ['var(--ring-4)', 'Morado', ''], ['var(--ring-5)', 'Mostaza', ''], ['var(--ring-6)', 'Fucsia', '']]
Z_HOJA = [['var(--g-dorado)', 'Dorado', ''], ['var(--g-verde)', 'Verde', 'en Préstamo Popular'], ['var(--g-celeste)', 'Celeste', 'en Carro'],
          ['var(--g-rosado)', 'Rosado', '']]
CAP = {'W': 'Escogés · colores del anillo', 'W-anillo': 'Tarjeta: el mismo morado en el anillo', 'X': 'Solo con PRO · sin PRO, azul', 'Y': 'Fijo · nadie escoge', 'Z': 'Escogés · colores de los grupos'}

def marca(letra, cap, donde):
    pos = 'top:18px;right:18px' if donde == 'arriba' else 'bottom:18px;right:18px'
    return f"""()=>{{const W=document.createElement('div');W.style.cssText='position:fixed;{pos};z-index:99999;display:flex;flex-direction:row;align-items:center;gap:8px;pointer-events:none';
      const L=document.createElement('div');L.textContent={letra!r};L.style.cssText='font:900 80px/1 system-ui,sans-serif;color:#fff;background:#C0392B;border-radius:22px;padding:10px 26px;box-shadow:0 4px 14px rgba(0,0,0,.35)';
      const C=document.createElement('div');C.textContent={cap!r};C.style.cssText='font:800 19px/1.2 system-ui,sans-serif;color:#fff;background:#C0392B;border-radius:12px;padding:7px 12px;max-width:190px;text-align:right;box-shadow:0 4px 14px rgba(0,0,0,.35)';
      W.append(C,L);document.body.appendChild(W);}}"""

async def deudas(pg):
    await ir(pg, 'debts')
    await pg.evaluate("window.scrollTo(0,document.querySelector('.dcar').getBoundingClientRect().top+scrollY-390)"); await pg.wait_for_timeout(400)

async def foto(b, tema, nombre, letra, col, hoja=None, cols=None, gap=True):
    ctx, pg, errs = await abrir(b, COPIA, tema)
    if col: await pg.evaluate("([c,g])=>P007(c,g)", [col, gap]); await pg.wait_for_timeout(500)
    await deudas(pg)
    donde = 'arriba'
    if hoja == 'anillo':
        await pg.evaluate("shTotal()"); await pg.wait_for_timeout(900); donde = 'abajo'
    elif hoja:
        await pg.evaluate("([C,s,n])=>P007hoja('d1','Tarjeta',C,s,n)", [hoja, 3, cols]); await pg.wait_for_timeout(700)
    await pg.evaluate(marca(letra, CAP.get(nombre, CAP[letra]), donde)); await pg.wait_for_timeout(250)
    f = os.path.join(OUT, f'{nombre}-{"dia" if tema == "light" else "noche"}.png')
    await pg.screenshot(path=f)
    print(f, 'errores de consola:', errs or 'ninguno')
    await ctx.close()

async def main():
    solo = [x for x in os.environ.get('SOLO', '').split(',') if x]
    E = [('W', 'W', W_COL, None, None), ('W-hoja', 'W', W_COL, W_HOJA, 3), ('X', 'X', None, None, None),
         ('W-anillo', 'W', W_COL, 'anillo', None), ('Y', 'Y', Y_COL, None, None), ('Z', 'Z', Z_COL, None, None), ('Z-hoja', 'Z', Z_COL, Z_HOJA, 4)]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        for tema in ('light', 'dark'):
            for nombre, letra, col, hoja, cols in E:
                if solo and nombre not in solo: continue
                await foto(b, tema, nombre, letra, col, hoja, cols)
        await b.close()
asyncio.run(main())
