"""m7 · bordes: «Saltar» en el último paso del de Tu plata (¿sigue el del PRO?); «Saltar» en el paso 1 (no sigue);
después del del PRO no queda ningún .tour-tap ni .tap-host; el del PRO con el PRO prendido y grupos que ya no suman lo básico."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
from m3_pro_vida import nueva

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        out = {}
        for k in ('ultimo', 'primero'):
            ctx, pg, errs = await nueva(b, grp=grp_de(MAQUETA_A))
            await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
            await pg.evaluate("()=>window.scrollTo(0,document.documentElement.scrollHeight)"); await esperar(pg, 300)
            await pg.click('#view [data-action=tour][data-tt=savings]'); x = await espera_tour(pg)
            if k == 'ultimo': x = await siguiente(pg)
            await pg.click('#tourSkip'); await esperar(pg, 600)
            y = await espera_tour(pg, 3)
            out['saltar_' + k] = {'paso': x['n'], 'sigue': y and (y['tourTab'], y['n'])}
            if y:
                while (await lee(pg))['card']: await siguiente(pg)
                await esperar(pg, 500)
                out['saltar_' + k]['restos'] = await pg.evaluate("()=>({tap:document.querySelectorAll('.tour-tap').length,host:[...document.querySelectorAll('.tap-host')].map(e=>e.id),touring:document.body.classList.contains('touring'),pad:document.getElementById('view').style.paddingBottom})")
            out['errores_' + k] = errores_utiles(errs)
            await ctx.close()
        # grupos que ya no suman lo básico (cambió lo básico): S.proTour pendiente no sale y no hay errores
        ctx, pg, errs = await nueva(b, grp=grp_de(MAQUETA_A))
        await pg.evaluate("()=>{S.proTour=1;S.essentials=700000;save(true);render()}")
        await pg.click('.tabs [data-tab=savings]'); y = await espera_tour(pg, 3)
        out['no_suman'] = {'sale': y and (y['tourTab'], y['n']), 'ok': await pg.evaluate("()=>bgState().ok"), 'errores': errores_utiles(errs)}
        await ctx.close()
        print(json.dumps(out, ensure_ascii=False))
        await b.close()
asyncio.run(main())
