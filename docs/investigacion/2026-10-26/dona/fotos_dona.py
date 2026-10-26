"""Fotos de la dona: Deudas y la hoja «Debés en total», 440×956, día y noche, datos de ejemplo «base». Uso: python fotos_dona.py <carpeta-pruebas> <salida> <prefijo>"""
import asyncio, os, sys
sys.path.insert(0, os.path.join(sys.argv[1], 'v7662'))
sys.argv = [sys.argv[0]] + sys.argv[2:]
SAL, PRE = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[:1]
from _v7662 import correr_casos, esperar, EST
os.makedirs(SAL, exist_ok=True)
async def caso(nueva):
    R = {}
    for tema, nom in (('light', 'dia'), ('dark', 'noche')):
        ctx, pg, errs = await nueva(W=440, H=956, est=EST(theme=tema))
        await pg.evaluate("()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save(true);tab='debts';render();window.scrollTo(0,0)}")
        await esperar(pg, 1800)
        for _ in range(40):
            if not await pg.evaluate("()=>!!document.querySelector('.toast.on')"): break
            await esperar(pg, 250)
        await esperar(pg, 500)
        await pg.screenshot(path=os.path.join(SAL, f'{PRE}-deudas-{nom}.png'))
        await pg.evaluate("()=>shTotal()"); await esperar(pg, 2200)
        await pg.screenshot(path=os.path.join(SAL, f'{PRE}-hoja-{nom}.png'))
        R[f'errores_{nom}'] = errs; await ctx.close()
    return R
asyncio.run(correr_casos([('fotos', caso)], 'fotos'))
