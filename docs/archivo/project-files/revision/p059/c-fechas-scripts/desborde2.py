"""Inglés a 320 px con la letra del contenedor y la angosta: bienvenida (todos los pasos) y Armá tu plan (todos los pasos) con nombres y fechas largas."""
import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
import _comun as C
from desborde import DET
async def main(b):
    res = {}
    for lang in ['en', 'es']:
        ctx, pg, errs = await pagina(b, None, reloj='2026-09-30T10:00:00-06:00', W=320, H=600, lang=lang)
        await pg.goto(V.APP); await pg.wait_for_timeout(900)
        if lang == 'en':
            await pg.click('#langPill'); await pg.wait_for_timeout(400)
        for i in range(12):
            r = await pg.evaluate(DET)
            if r['out'] or r['docW'] > 320: res[f'{lang}-onb{i}'] = r
            nx = pg.locator('[data-action=onb-next],[data-action=onb-h-skip],[data-action=onb-skip],[data-action=onb-finish]')
            if not await nx.count(): break
            if await pg.locator('#onbIn').count(): await pg.fill('#onbIn', '12345678')
            await nx.first.click(); await pg.wait_for_timeout(450)
        await C.cerrar_recorrido(pg); await C.sin_consejos(pg)
        await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500)
        for i in range(10):
            r = await pg.evaluate(DET)
            if r['out'] or r['docW'] > 320: res[f'{lang}-wiz{i}'] = r
            nx = pg.locator('[data-action=wiz-next]')
            if not await nx.count() or not await nx.first.is_visible(): break
            await nx.first.click(); await pg.wait_for_timeout(450)
        res[f'{lang}-errores'] = errs[:3]
        await ctx.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
correr(main)
