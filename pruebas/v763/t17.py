"""t17.py · v7.63, punto 17 · A del spec 8e (decidido el 17 oct; 8c, sexta viñeta): deshacer y rehacer en un campo de monto no pasan por la
regla D3 de `amtEdit` (escribir delante del «0»). Deshacer después de escribir «500» y dejarlo en «0» devuelve «500», no «50»; rehacer vuelve a «0».
Sin cambio visible.

Qué prueba, con el teclado de verdad (keyboard.type y atajos de Chromium en Linux: Ctrl+Z deshace, Ctrl+Shift+Z rehace):
  17-deudas  Deudas › «+ Agregar una deuda» › el monto de la deuda (rótulo «Saldo actual»): escribir «500», seleccionar todo, escribir «0»,
             Ctrl+Z → «500»; Ctrl+Shift+Z → «0»; y después de rehacer, escribir «7» → «7» (D3 sigue viva sobre ese «0»).
  17-plan    lo mismo en Armá tu plan, paso 1, «¿Cuánto debés hoy?».
  17-d3      el control: con el campo en «0», escribir «5» delante del 0 (cursor al principio) deja «5», y detrás (cursor al final) también deja «5».
             Es lo que hace D3 hoy y tiene que seguir haciendo; si falla, el arreglo apagó D3 en vez de saltarla solo al deshacer y rehacer.
Claves «ok_*»: lo que pide el spec. «ok_control_*»: que el campo se encontró por su rótulo, que «500» y «0» quedaron escritos antes de deshacer, y D3.
«info_*»: cada valor leído. «errores*»: vacíos.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v763/t17.py [carpeta-de-la-app]   (o APP=carpeta)
                       SOLO=17-d3 corre uno. Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Termina con assert.

Supuestos:
  - El campo «¿Cuánto debés?» que nombra el pedido: en «+ Agregar una deuda» de Deudas la v7.62 lo rotula «Saldo actual» (#dBal); el que dice
    «¿Cuánto debés hoy?» es el del paso 1 de Armá tu plan (#wBal). Se prueban los dos; se buscan por su rótulo (<label for>).
  - «Seleccionar todo» = Ctrl+A con el foco en el campo. «Rehacer» = Ctrl+Shift+Z (en Chromium para Linux).
  - El valor se lee de input.value tal como se ve (con «500» no hay comas).
  - Solo Chromium: no comprobado en iPhone (agitar para deshacer, o deslizar con tres dedos) ni en WebKit.
"""
import asyncio, json, os, sys, traceback
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lista6l')))
from _comun import (APP, CHROME, FUENTE, abrir_armar_plan, deuda, esperar, estado, inyectar, nueva_deuda_deudas, paso_wiz, vigilar)  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
UNA = [deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36)]

# El id del campo visible cuyo <label> empieza con el rótulo (o null).
CAMPO_JS = """(r)=>{const L=[...document.querySelectorAll('label')].find(l=>l.getBoundingClientRect().width>0&&l.textContent.replace(/\\s+/g,' ').trim().startsWith(r));
 if(!L||!L.htmlFor)return null;const f=document.getElementById(L.htmlFor);if(!f||f.getBoundingClientRect().width===0)return null;return f.id}"""


async def campo_deudas(pg):
    """Deudas › «+ Agregar una deuda» (tipo Tarjeta): el selector del campo «Saldo actual»."""
    await inyectar(pg, estado(UNA))
    await nueva_deuda_deudas(pg)
    if await pg.locator('#dType [data-v=card]').count():
        await pg.click('#dType [data-v=card]'); await esperar(pg, 200)
    # spec 6v8.74 (P200 punto 3, Wil 24 nov 17:10:20Z, «Como en Armá tu plan»): la hoja rotula el campo como Armá tu plan, «¿Cuánto debés hoy?»
    i = await pg.evaluate(CAMPO_JS, '¿Cuánto debés hoy?') or await pg.evaluate(CAMPO_JS, 'Saldo actual')
    return ('#' + i) if i else None


async def campo_plan(pg):
    """Armá tu plan › Empezar › paso 1 (una deuda nueva, tipo Tarjeta): el selector del campo «¿Cuánto debés hoy?»."""
    await inyectar(pg, estado(UNA))
    await abrir_armar_plan(pg)
    if await paso_wiz(pg) != 1:
        return None
    if await pg.locator('#wType [data-v=card]').count():
        await pg.click('#wType [data-v=card]'); await esperar(pg, 200)
    i = await pg.evaluate(CAMPO_JS, '¿Cuánto debés hoy?')
    return ('#' + i) if i else None


async def valor(pg, sel):
    return await pg.input_value(sel)


async def deshacer_rehacer(nueva, abrir, pre):
    R = {}
    ctx, pg, errs = await nueva()
    sel = await abrir(pg)
    R[f'info_{pre}_campo'] = sel
    R[f'ok_control_{pre}_campo'] = sel is not None
    if sel:
        await pg.click(sel); await esperar(pg, 150)
        await pg.keyboard.type('500', delay=60); v1 = await valor(pg, sel)
        await pg.keyboard.press('Control+a'); await pg.keyboard.type('0', delay=60); v2 = await valor(pg, sel)
        await pg.keyboard.press('Control+z'); await esperar(pg, 150); v3 = await valor(pg, sel)
        await pg.keyboard.press('Control+Shift+z'); await esperar(pg, 150); v4 = await valor(pg, sel)
        await pg.keyboard.press('End'); await pg.keyboard.type('7', delay=60); v5 = await valor(pg, sel)
        R[f'info_{pre}_valores'] = {'escribir_500': v1, 'todo_y_0': v2, 'deshacer': v3, 'rehacer': v4, 'escribir_7': v5}
        R[f'ok_control_{pre}_escribio_500'] = v1 == '500'
        R[f'ok_control_{pre}_quedo_en_0'] = v2 == '0'
        R[f'ok_{pre}_deshacer_devuelve_500'] = v3 == '500'
        R[f'ok_{pre}_rehacer_vuelve_a_0'] = v4 == '0'
        R[f'ok_{pre}_d3_despues_de_rehacer'] = v4 == '0' and v5 == '7'
    R[f'errores_{pre}'] = errs
    await ctx.close()
    return R


async def caso_deudas(nueva):
    return await deshacer_rehacer(nueva, campo_deudas, '17_deudas')


async def caso_plan(nueva):
    return await deshacer_rehacer(nueva, campo_plan, '17_plan')


async def caso_d3(nueva):
    R = {}
    for donde, abrir in (('deudas', campo_deudas), ('plan', campo_plan)):
        for cursor in ('Home', 'End'):
            pre = f'17_d3_{donde}_{"delante" if cursor == "Home" else "detras"}'
            ctx, pg, errs = await nueva()
            sel = await abrir(pg)
            R[f'ok_control_{pre}_campo'] = sel is not None
            if sel:
                await pg.click(sel); await esperar(pg, 150)
                await pg.keyboard.type('0', delay=60); v0 = await valor(pg, sel)
                await pg.keyboard.press(cursor); await pg.keyboard.type('5', delay=60); v1 = await valor(pg, sel)
                R[f'info_{pre}_valores'] = {'escribir_0': v0, 'escribir_5': v1}
                R[f'ok_control_{pre}_quedo_en_0'] = v0 == '0'
                R[f'ok_control_{pre}_d3_deja_5'] = v1 == '5'
            R[f'errores_{pre}'] = errs
            await ctx.close()
    return R


CASOS = [('17-deudas', caso_deudas), ('17-plan', caso_plan), ('17-d3', caso_d3)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 't17' in l][-4:]}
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
    print(json.dumps({'resumen': 't17', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 't17 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
