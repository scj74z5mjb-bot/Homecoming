"""H7 · 6bu.9, línea 7092: por encima del tope, num_big va antes que wz_budget_all.
El control en el tope exacto conserva el aviso, el recorte y el avance. Usa assert.
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C
import _campos as K


def dos():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
                     C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)],
                    budget=100000, salary=1500000, planDone=True)


async def caso(b, lang, monto):
    ctx, pg, errs = await C.abrir(b, dos(), lang=lang)
    await K.wiz_al(pg, 2)
    antes = await pg.evaluate("()=>wiz.more")
    await pg.fill('#wBudget', monto)
    await C.esperar(pg, 300)
    preview = C.norm(await pg.evaluate("()=>document.getElementById('wBudgetR').innerText"))
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    despues = C.norm(await pg.evaluate("()=>(document.getElementById('wBudgetR')||{}).innerText||''"))
    error = await C.linea(pg, 'wErr')
    r = await pg.evaluate("()=>({paso:wiz.step,more:wiz.more})")
    todo = C.tx('wz_budget_all', lang)
    grande = C.tx('num_big', lang)
    if monto == '60,000,000':
        ok = todo not in preview and todo not in despues and grande in error and r['paso'] == 2 and r['more'] == antes
    else:
        ok = todo in preview and grande not in error and r['paso'] == 3 and r['more'] == 1095400
    await ctx.close()
    return {'lang': lang, 'monto': monto, 'ok': ok, 'preview': preview, 'despues': despues,
            'error': error, **r, 'more_antes': antes, 'errores': errs}


async def main():
    out = []
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for lang in ('es', 'en'):
            for monto in ('60,000,000', '50,000,000'):
                r = await caso(b, lang, monto)
                print(json.dumps(r, ensure_ascii=False))
                out.append(r)
        await b.close()
    pasan = sum(r['ok'] for r in out)
    print(json.dumps({'casos': len(out), 'pasan': pasan, 'fallan': len(out) - pasan}, ensure_ascii=False))
    assert pasan == len(out), 'H7 no cumple 6bu.9'


if __name__ == '__main__':
    asyncio.run(main())
