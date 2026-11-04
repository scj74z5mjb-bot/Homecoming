"""t16.py · v7.63, punto 16 · A del spec 8e (decidido el 17 oct; 8c, tercera viñeta): `ct_debts1_b` dice «Cuánto pagás al mes, si seguís así.»
y en inglés «How much you pay each month, if you keep going.». Antes decía «el mes en que terminás», y la tarjeta de Tu plan ya no dice el mes.

Qué prueba (en la pantalla, a 390 px): el paso 1 del recorrido de Deudas («Tu plan») trae exactamente esa frase, en español y en inglés, con lo
de más mayor que ₡0 (el recorrido de dos pasos) y con lo de más en ₡0. También se mira la clave en el diccionario (I18N), solo de apoyo.
  16-es   en español
  16-en   en inglés
Claves «ok_*»: lo que pide el spec. «ok_control_*»: que el recorrido de Deudas se abrió en su paso 1 (si falla, la prueba no llegó a la frase).
«info_*»: lo que se leyó. «errores*»: vacíos.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v763/t16.py [carpeta-de-la-app]   (o APP=carpeta)
                       SOLO=16-en corre uno. Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Termina con assert.

Supuestos:
  - El recorrido de Deudas sale solo al entrar a Deudas cuando S.tips no tiene «debts» (como tourtest.py); la frase se lee de #tourB.
  - El paso 1 se reconoce por su contador («1 de …» / «1 of …») y su título «Tu plan» / «Your plan» (los de la v7.62).
  - La frase es exacta: con el punto final y sin espacios de más (los espacios duros se leen como espacios).
"""
import asyncio, json, os, sys, traceback
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lista6l')))
from _comun import (APP, CHROME, FUENTE, deuda, esperar, estado, inyectar, ir, vigilar)  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
FRASE = {'es': 'Cuánto pagás al mes, si seguís así.', 'en': 'How much you pay each month, if you keep going.'}
TITULO = {'es': 'Tu plan', 'en': 'Your plan'}
UNO = {'es': '1 de', 'en': '1 of'}
DOS = [deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Banco', 'loan', 500000, 20000, 10, apr=24)]   # mínimos: ₡35,000
SIN_DEUDAS_TIP = {'today': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True}

TOUR_JS = """()=>{const t=document.getElementById('tour');if(!t||t.hidden)return null;const r=t.getBoundingClientRect();
 if(r.width===0||r.height===0||getComputedStyle(t).visibility==='hidden')return null;const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const g=id=>{const e=document.getElementById(id);return e?n(e.innerText):null};return {n:g('tourN'),t:g('tourT'),b:g('tourB'),todo:n(t.innerText)}}"""


async def paso1(pg, espera_ms=5000):
    for _ in range(espera_ms // 100):
        p = await pg.evaluate(TOUR_JS)
        if p:
            return p
        await pg.wait_for_timeout(100)
    return None


async def idioma(nueva, lang):
    R = {}
    for budget, nom in ((50000, 'con_mas'), (35000, 'mas_en_0')):
        pre = f'16_{lang}_{nom}'
        ctx, pg, errs = await nueva(locale='es-CR' if lang == 'es' else 'en-US')
        await inyectar(pg, estado(DOS, budget=budget, lang=lang, tips=dict(SIN_DEUDAS_TIP)))
        await ir(pg, 'debts')
        p = await paso1(pg)
        R[f'info_{pre}_paso1'] = p
        R[f'ok_control_{pre}_recorrido_en_el_paso_1'] = bool(p) and p['t'] == TITULO[lang] and (p['n'] or '').startswith(UNO[lang])
        R[f'ok_{pre}_frase_en_pantalla'] = bool(p) and p['b'] == FRASE[lang]
        R[f'info_{pre}_dice_el_mes'] = bool(p) and ('el mes en que' in (p['b'] or '') or 'the month you' in (p['b'] or ''))
        R[f'errores_{pre}'] = errs
        if nom == 'con_mas':
            d = await pg.evaluate("(l)=>{try{return I18N[l].ct_debts1_b}catch(e){return null}}", lang)
            R[f'info_16_{lang}_diccionario'] = d
            R[f'ok_16_{lang}_diccionario'] = d == FRASE[lang]
        await ctx.close()
    return R


async def caso_es(nueva):
    return await idioma(nueva, 'es')


async def caso_en(nueva):
    return await idioma(nueva, 'en')


CASOS = [('16-es', caso_es), ('16-en', caso_en)]


async def principal():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, H=844, reloj=RELOJ, locale='es-CR', **kw):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                                      reduced_motion='reduce', **kw)
            ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            if reloj:
                await pg.clock.install(time=reloj)
            await pg.goto(APP); await esperar(pg, 700)
            return ctx, pg, errs

        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 't16' in l][-4:]}
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R:
                malos.append('excepcion')
            if [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]:
                malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, 'app': FUENTE, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 't16', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 't16 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
