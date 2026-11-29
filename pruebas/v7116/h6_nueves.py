"""H6 · 400 nueves: cada campo de 6bu.3 con rechazo definido muestra su aviso y no guarda.
ES y EN. Usa assert. En sQ1 el aviso es la sacudida de 70-Q11, no num_big. Los campos que 6bu.4 deja expresamente sin tope no forman parte de H6.
"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C
import _campos as K

NUEVES = '9' * 400
CASOS = {}
for nm in ('wBal', 'wMin', 'wIns', 'wBudget', 'wFund', 'wMore5', 'dBal', 'dMin', 'dIns', 'sEss', 'eEss', 'sFund', 'bAmt', 'yAmt', 'onbIn_paso2', 'onbIn_paso3'):
    CASOS[nm] = 'num_big'
CASOS['sQ1'] = 'sacudida_70_Q11'
for nm in ('sSal', 'onbIn_paso4'):
    CASOS[nm] = 'sal_range'
CASOS['onbIn_paso5'] = 'ob_h_err'
CASOS['sHrs'] = 'hrs_range'
CASOS['wApr'] = 'rate_bad'  # 6v8.100 (K117, hallazgo 2 de Revisión 2): una tasa que no es un número finito no se entiende (T3); antes rate_big
CASOS['dApr'] = 'rate_bad'


async def onb5(pg):
    await K.onb_hasta(pg, 4)
    await pg.fill('#onbIn', '900,000')
    if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
        await pg.select_option('#onbDay', '15')
    else:
        await pg.fill('#onbDay', '15')
    await K.clic(pg, '[data-action=onb-next]', 400)
    await K.clic(pg, '[data-action=onb-hw-other]', 400)


def especial(nm):
    if nm == 'wApr':
        return K.wiz1('wApr', 'apr')
    if nm == 'dApr':
        return dict(nombre='dApr', est=K.base(), sel='#dApr', aviso='dErr', mes=None,
                    ir=lambda pg: K.ev(pg, "()=>shDebt('b')", 550),
                    guardar=lambda pg: K.clic(pg, '#sheet [data-action=debt-save]', 600),
                    leer="()=>S.debts.find(d=>d.id==='b').apr")
    if nm == 'sHrs':
        return dict(nombre='sHrs', est=K.base(), sel='#sHrs', aviso='toast', mes=None,
                    ir=lambda pg: K.ev(pg, "()=>shSetField('hrs')", 500),
                    guardar=lambda pg: K.clic(pg, '#sheet [data-action=set-save]', 600), leer="()=>S.hours")
    if nm == 'onbIn_paso5':
        return dict(nombre='onbIn_paso5', est=None, sel='#onbIn', aviso='onbErr', mes=None,
                    ir=onb5, guardar=lambda pg: K.onb_siguiente(pg, 5),
                    leer="()=>typeof onbStep!=='undefined'&&onbStep>5?onbData.hw:null")
    return K.POR_NOMBRE[nm]


def texto(que, lang):
    if que == 'sacudida_70_Q11':
        return que
    if que == 'ob_h_err':
        return 'Poné un número entre 1 y 112, o tocá «No sé».' if lang == 'es' else 'Enter a number between 1 and 112, or tap “I don\'t know”.'
    return C.tx(que, lang, rate='Infinity')


async def escribir(b, f, lang):
    ctx, pg, errs = await K.preparar(b, f, lang=lang)
    g0 = await pg.evaluate(f['leer'])
    await pg.fill(f['sel'], NUEVES)
    await C.esperar(pg, 120)
    t0 = await C.ahora(pg)
    await f['guardar'](pg)
    await C.esperar(pg, 200)
    g1 = await pg.evaluate(f['leer'])
    av = await K.aviso(pg, f, t0)
    if f['nombre'] in ('wApr', 'dApr'):
        av.append(await C.linea(pg, 'confirm'))
    if f['nombre'] == 'sQ1' and await pg.locator('#sQ1.shake').count():
        av.append('sacudida_70_Q11')
    await ctx.close()
    return g0, g1, av, errs


async def main():
    fallas = []
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for nm, que in CASOS.items():
            for lang in ('es', 'en'):
                f = especial(nm)
                try:
                    g0, g1, av, errs = await escribir(b, f, lang)
                    ok_aviso = any(texto(que, lang) in (a or '') for a in av)
                    ok_guarda = g1 == g0
                except Exception as ex:
                    ok_aviso = ok_guarda = False
                    av = [str(ex)[:240]]
                    errs = [str(ex)[:240]]
                print(json.dumps({'campo': nm, 'lang': lang, 'aviso_esperado': que, 'ok_aviso': ok_aviso, 'ok_nada_guardado': ok_guarda,
                                  'avisos': av, 'errores': errs}, ensure_ascii=False))
                if not ok_aviso or not ok_guarda:
                    fallas.append(f'{nm}_{lang}')
        await b.close()
    print(json.dumps({'casos': len(CASOS) * 2, 'fallan': fallas}, ensure_ascii=False))
    assert not fallas, 'H6 falla: ' + ', '.join(fallas)


if __name__ == '__main__':
    asyncio.run(main())
