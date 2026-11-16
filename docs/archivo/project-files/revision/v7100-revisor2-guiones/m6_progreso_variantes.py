"""m6 · Progreso: sin deudas, sin pagos, sin lo básico (y ahorro en 0), a 320×568, 375×667 y 440×956, noche, ES y EN: pasos, textos y geometría."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
VAR = {'sin_deudas': "S.debts=[];S.payments=[];", 'sin_pagos': "S.payments=[];", 'sin_basico': "S.essentials=0;", 'sin_basico_ni_ahorro': "S.essentials=0;S.fund={balance:0,monthly:0};S.payments=[];"}
async def main():
    malos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W, H in ((320, 568), (375, 667), (440, 956)):
            for lang in ('es', 'en'):
                for v, js in VAR.items():
                    ctx, pg, errs, BASE, KEY = await abrir1(b, W, H, 'dark', lang)
                    await poner(pg, BASE, KEY, estado([], lang=lang, theme='dark'))
                    await pg.evaluate(DEMO_PRO, [TIPS_HOY, False, False, f"S.lang='{lang}';S.theme='dark';" + js])
                    await recargar(pg)
                    await pg.click('.tabs [data-tab=progress]'); x = await espera_tour(pg, 5)
                    pasos = []
                    while x and x['card'] and len(pasos) < 8:
                        b_ = await pg.evaluate("()=>document.getElementById('tourB').textContent")
                        pasos.append((x['n'], x['sel'], x['t'], b_[:60], mide(x)))
                        await pg.screenshot(path=f"{SHOTS}/m6_{W}_{lang}_{v}_{len(pasos)}.png")
                        x = await siguiente(pg)
                    r = {'W': W, 'lang': lang, 'var': v, 'pasos': pasos, 'errores': errores_utiles(errs)}
                    print(json.dumps(r, ensure_ascii=False), flush=True)
                    for p_ in pasos:
                        if p_[4]: malos.append((W, lang, v, p_[0], p_[4]))
                    if not pasos: malos.append((W, lang, v, 'no salió'))
                    await ctx.close()
        await b.close()
    print('MALOS', json.dumps(malos, ensure_ascii=False))
asyncio.run(main())
