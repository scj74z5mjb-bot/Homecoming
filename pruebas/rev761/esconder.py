# spec 8d.5 (15 oct, con la corrección): ¿Y si…? no muestra «Pongo un pago extra» cuando ningún pago extra puede ir a una deuda (todo en ₡0, o el plan termina todo este mes);
# Tu plan no dice «Eso de más va a una sola deuda a la vez» solo sin deudas con saldo. Con solo compras a cuotas no se esconde (17b).
# Escrita por App (quien construye); los estados salen de sueltos.py y segunda_opinion.py de la revisión. Falla con afd6a41 (antes de esconder). APP=... CHROME=... python3 esconder.py
import asyncio, os, sys, json, importlib.util
from playwright.async_api import async_playwright
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
S = carga('sueltos'); d = S.deuda
COLA = {'es': 'una sola deuda a la vez', 'en': 'one debt at a time'}
async def caso(b, nombre, st, esconde, lang='es', sin_cola=None):
    st = dict(st, lang=lang); ctx, pg = await S.abrir(b, st)
    await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(300)
    tp = await pg.evaluate("()=>document.querySelector('#planCard').innerText.replace(/\\s+/g,' ').trim()")
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await pg.wait_for_timeout(300)
    chips = await pg.evaluate("()=>[...document.querySelectorAll('[data-action=whatif][data-k]')].map(b=>[b.dataset.k,b.getAttribute('aria-pressed')])")
    tiene = any(k == 'extra' for k, _ in chips); on = [k for k, a in chips if a == 'true']; cola = COLA[lang] in tp
    sin_cola = esconde if sin_cola is None else sin_cola
    ok = ((not tiene and on == ['raise']) if esconde else (tiene and on == ['extra'])) and (cola is False if sin_cola else True)
    r = {'caso': nombre, 'lang': lang, 'esconde': esconde, 'chips': chips, 'cola_en_tu_plan': cola, 'tu_plan': tp[:240], 'errs': pg.errs, 'ok': ok and not pg.errs}
    print(json.dumps(r, ensure_ascii=False)); await ctx.close(); return r
async def main():
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        T = d('t', 'Tarjeta', 'card', 200000, 20000, 36); U = d('u', 'Préstamo', 'loan', 150000, 15000, 24)
        hoy, ps = S.armar([T, U], [('t', 206000), ('u', 153000)])
        for lang in ['es', 'en']:
            res.append(await caso(b, 'todo pagado este mes', S.estado(hoy, ps, 100000, 'snowball'), True, lang))
            res.append(await caso(b, 'el plan termina todo este mes', S.estado([d('t', 'Tarjeta', 'card', 30000, 5000, 36), d('u', 'Préstamo', 'loan', 20000, 5000, 24)], [], 60000, 'snowball'), True, lang, sin_cola=False))
            res.append(await caso(b, 'solo cuotas: un pago extra sí sirve (17b)', S.estado([d('c', 'Tienda', 'cuotas', 120000, 20000, 0)], [], 50000, 'snowball'), False, lang))
            res.append(await caso(b, 'una tarjeta que el plan termina este mes', S.estado([d('t', 'Tarjeta', 'card', 30000, 5000, 36)], [], 60000, 'snowball'), True, lang, sin_cola=False))
            res.append(await caso(b, 'préstamo que el plan termina este mes y una compra a cuotas', S.estado([d('u', 'Préstamo', 'loan', 20000, 5000, 0), d('c', 'Tienda', 'cuotas', 120000, 20000, 0)], [], 60000, 'snowball'), False, lang))
            CA = d('a', 'Tarjeta Alta', 'card', 50000, 5000, 36); CB = d('b', 'Tarjeta Media', 'card', 300000, 15000, 30); CC = d('c', 'Préstamo Chico', 'loan', 20000, 10000, 12)
            h3, p3 = S.armar([CA, CB, CC], [('a', 51500)])
            res.append(await caso(b, 'control: Tarjeta Media puede recibir', S.estado(h3, p3, 50000, 'snowball'), False, lang))
            res.append(await caso(b, 'control: dos deudas, lo de más sigue', S.estado([T, U], [], 100000, 'snowball'), False, lang))
        await b.close()
    malos = [(r['caso'], r['lang']) for r in res if not r['ok']]
    print('RESUMEN', len(res) - len(malos), 'de', len(res), malos)
    assert not malos, malos
    print('TODO PASA')
asyncio.run(main())
