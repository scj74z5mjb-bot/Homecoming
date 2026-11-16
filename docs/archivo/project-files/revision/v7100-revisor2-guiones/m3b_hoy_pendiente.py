"""m3b · el recorrido de Hoy a medias (S.toured falso, S.tourStep de Hoy) y se guardan los grupos del PRO por primera vez.
Control: sin guardar grupos, al recargar vuelve el de Hoy. Caso: con el del PRO a medias o terminado, ¿vuelve el de Hoy al recargar?"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
from m3_pro_vida import nueva, guarda

async def uno(b, guardar, terminar):
    ctx, pg, errs = await nueva(b)
    await pg.evaluate("()=>{delete S.tips;S.toured=false;S.tourStep={t:'today',i:1};save(true)}"); await recargar(pg)
    h = await espera_tour(pg, 3)
    await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
    a = await pg.evaluate("()=>JSON.stringify(S.tourStep||null)")
    pro = None
    if guardar:
        await guarda(pg); pro = await espera_tour(pg, 4)
        if pro and terminar:
            while (await lee(pg))['card']:
                await siguiente(pg)
        elif pro:
            await siguiente(pg); await pg.evaluate("()=>history.back()"); await esperar(pg, 900)
    else:
        await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 2500)
    bst = await pg.evaluate("()=>JSON.stringify(S.tourStep||null)")
    await recargar(pg); await esperar(pg, 1000); x = await espera_tour(pg, 3)
    r = {'guardar': guardar, 'terminar': terminar, 'hoy_al_abrir': h and h['n'], 'tourStep_tras_atras': a, 'pro': pro and pro['n'], 'tourStep_antes_de_recargar': bst,
         'tras_recargar': x and (x['tourTab'], x['n']), 'errores': errores_utiles(errs)}
    await ctx.close(); return r

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for g, t in ((False, False), (True, False), (True, True)):
            print(json.dumps(await uno(b, g, t), ensure_ascii=False), flush=True)
        await b.close()
asyncio.run(main())
