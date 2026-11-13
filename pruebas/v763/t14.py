"""t14.py · v7.63, punto 14 · A del spec 8e (decidido el 17 oct; 8c, primera viñeta): el paso «A cuál le toca primero» del recorrido de Deudas
no sale con lo de más en ₡0 (el pago del mes igual a los mínimos), como ya pasa con solo compras a cuotas. El recorrido de Deudas queda en un paso.

Qué prueba (en la pantalla, a 390 px):
  14-cero     Tarjeta ₡300,000 (mínimo ₡15,000) y Banco ₡500,000 (cuota ₡20,000), ₡35,000 al mes: lo de más es ₡0. El recorrido de Deudas
              que sale solo la primera vez tiene un paso («Tu plan») y nunca «A cuál le toca primero». Lo mismo al abrirlo otra vez con
              «¿Cómo funciona esta pantalla?». En inglés, también un paso.
  14-control  las mismas deudas con ₡50,000 al mes (₡15,000 de más): el recorrido sigue con dos pasos y el segundo es «A cuál le toca primero».
              Con solo compras a cuotas: un paso (como hoy). Si este caso falla, el arreglo quitó el paso de más.
Claves «ok_*»: lo que pide el spec. «ok_control_*»: que el recorrido de Deudas sí se abrió en «Tu plan», que en pantalla lo de más dice ₡0 (o
₡15,000) y lo que ya pasa hoy. «info_*»: los pasos leídos (número, título, texto). «errores*»: vacíos.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v763/t14.py [carpeta-de-la-app]   (o APP=carpeta)
                       SOLO=14-cero corre uno. Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Termina con assert.

Supuestos:
  - El recorrido de Deudas sale solo al entrar a Deudas cuando S.tips no tiene «debts» (se prepara así, con S.toured verdadero; como tourtest.py)
    y se abre otra vez con «¿Cómo funciona esta pantalla?» (data-action=tour) de Deudas.
  - Se cuentan los pasos tocando «Siguiente» (#tourNext) hasta que el recorrido se cierra; cada paso se lee de #tourN, #tourT y #tourB.
  - Los textos del paso 2 son los que copia el spec en 8c: «A cuál le toca primero» / «Todas reciben sus pagos. Cuando una se termina, va a la
    siguiente.». En inglés no se busca el título: se cuentan los pasos.
  - «Lo de más en ₡0» = el pago del mes igual a la suma de los mínimos de las deudas con saldo; se lee en Tu plan, la fila «Lo de más».
  - Un pago menor que los mínimos no se prueba: el spec no dice qué pasa ahí.
  - «Queda en un paso» se lee como con solo compras a cuotas hoy: el contador dice «1 de 1» («1 of 1») y el botón «Listo» («Done»).
  - Desde la v7.70.1 (spec 6s.1) Deudas lleva al final el paso del atajo («Atajo para «Ya pagué»»), que sale con dos deudas o más y una fila
    pendiente este mes. DOS no tiene pagos en octubre: el atajo sale, así que con ₡0 de más son «2 de 2» y con lo de más «3 de 3». Lo de 14 A
    se mide sin el atajo (pasos_8e); que el atajo esté y sea el último se mide aparte (ok_6s_*). Con solo cuotas el atajo no sale: «1 de 1».
"""
import asyncio, json, os, sys, traceback
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lista6l')))
from _comun import (APP, CHROME, FUENTE, desglose_plan, deuda, esperar, estado, inyectar, ir, limpio, vigilar)  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
PASO2_T = 'A cuál le toca primero'
PASO2_B = 'Todas reciben sus pagos. Cuando una se termina, va a la siguiente.'
DOS = [deuda('a', 'Tarjeta', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Banco', 'loan', 500000, 20000, 10, apr=24)]   # mínimos: ₡35,000
CUOTAS = [deuda('r', 'Ropa', 'cuotas', 240000, 20000, 10), deuda('t', 'Tele', 'cuotas', 480000, 20000, 10)]
SIN_DEUDAS_TIP = {'today': True, 'money': True, 'progress': True}   # sin «debts»: el recorrido de Deudas sale al entrar

TOUR_JS = """()=>{const t=document.getElementById('tour');if(!t||t.hidden)return null;const r=t.getBoundingClientRect();
 if(r.width===0||r.height===0||getComputedStyle(t).visibility==='hidden')return null;const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const g=id=>{const e=document.getElementById(id);return e?n(e.innerText):null};return {n:g('tourN'),t:g('tourT'),b:g('tourB'),boton:g('tourNext')}}"""


async def leer_pasos(pg, espera_ms=5000):
    """Espera a que el recorrido se vea; después lee cada paso y toca «Siguiente» hasta que se cierra. Devuelve la lista de pasos."""
    pasos = []
    for _ in range(espera_ms // 100):
        if await pg.evaluate(TOUR_JS):
            break
        await pg.wait_for_timeout(100)
    for _ in range(6):
        p = await pg.evaluate(TOUR_JS)
        if not p:
            break
        pasos.append(p)
        await pg.click('#tourNext'); await esperar(pg, 1100)
    return pasos


async def lo_de_mas(pg):
    """Tu plan en Deudas: el monto de la fila «Lo de más» (o None)."""
    for fila in await desglose_plan(pg):
        if fila and limpio(fila[0]).startswith('Lo de más'):
            return limpio(fila[-1])
    return None


async def recorrido(nueva, R, pre, debts, budget, lang='es', puerta=True, mas=None):
    ctx, pg, errs = await nueva(locale='es-CR' if lang == 'es' else 'en-US')
    await inyectar(pg, estado(debts, budget=budget, lang=lang, tips=dict(SIN_DEUDAS_TIP)))
    await ir(pg, 'debts')
    pasos = await leer_pasos(pg)
    R[f'info_{pre}_pasos'] = pasos
    R[f'ok_control_{pre}_se_abre_en_tu_plan'] = bool(pasos) and (pasos[0]['t'] in ('Tu plan', 'Your plan')) and (pasos[0]['n'] or '').startswith('1')
    if mas is not None:
        m = await lo_de_mas(pg)
        R[f'info_{pre}_lo_de_mas'] = m
        R[f'ok_control_{pre}_lo_de_mas_{mas.replace("₡", "").replace(",", "")}'] = m == mas
    otra = None
    if puerta:
        await ir(pg, 'debts'); await pg.evaluate("()=>scrollTo(0,0)")
        if await pg.locator('#view [data-action=tour], .brand-bar [data-action=tour]').count():
            await pg.click('#view [data-action=tour], .brand-bar [data-action=tour]'); await esperar(pg, 400)
            otra = await leer_pasos(pg)
        R[f'info_{pre}_pasos_con_la_puerta'] = otra
        R[f'ok_control_{pre}_la_puerta_lo_abre'] = bool(otra) and otra[0]['t'] in ('Tu plan', 'Your plan')
    R[f'errores_{pre}'] = errs
    await ctx.close()
    return pasos, otra


ATAJO_T = ('Atajo para «Ya pagué»', 'Shortcut for “I paid”')   # spec 6s.3, ct_debts3_t


def pasos_8e(pasos):
    """Los pasos sin el atajo de la v7.70.1 (spec 6s.1), que va al final cuando sale."""
    return [p for p in (pasos or []) if p['t'] not in ATAJO_T]


def atajo_al_final(pasos):
    """spec 6s.1: el atajo sale una vez y es el último paso, con «Listo» («Done»)."""
    return bool(pasos) and sum(p['t'] in ATAJO_T for p in pasos) == 1 and pasos[-1]['t'] in ATAJO_T and pasos[-1]['boton'] in ('Listo', 'Done')


def sin_paso2(pasos):
    return not any(p['t'] == PASO2_T or p['b'] == PASO2_B for p in pasos)


async def caso_cero(nueva):
    R = {}
    pasos, otra = await recorrido(nueva, R, '14_cero_es', DOS, 35000, mas='₡0')
    R['ok_14_cero_es_un_paso'] = len(pasos_8e(pasos)) == 1
    R['ok_14_cero_es_sin_a_cual_le_toca'] = bool(pasos) and sin_paso2(pasos)
    R['ok_14_cero_es_un_paso_con_la_puerta'] = otra is not None and len(pasos_8e(otra)) == 1 and sin_paso2(otra)
    R['ok_6s_14_cero_es_atajo_al_final'] = atajo_al_final(pasos) and atajo_al_final(otra)
    R['ok_14_cero_es_dice_1_de_2_y_listo_al_final'] = len(pasos) == 2 and pasos[0]['n'] == '1 de 2' and pasos[1]['n'] == '2 de 2' and pasos[1]['boton'] == 'Listo'
    pasos, otra = await recorrido(nueva, R, '14_cero_en', DOS, 35000, lang='en')
    R['ok_14_cero_en_un_paso'] = len(pasos_8e(pasos)) == 1
    R['ok_14_cero_en_un_paso_con_la_puerta'] = otra is not None and len(pasos_8e(otra)) == 1
    R['ok_6s_14_cero_en_atajo_al_final'] = atajo_al_final(pasos) and atajo_al_final(otra)
    R['ok_14_cero_en_dice_1_of_2_y_done_al_final'] = len(pasos) == 2 and pasos[0]['n'] == '1 of 2' and pasos[1]['n'] == '2 of 2' and pasos[1]['boton'] == 'Done'
    return R


async def caso_control(nueva):
    R = {}
    pasos, otra = await recorrido(nueva, R, '14_mas_es', DOS, 50000, mas='₡15,000')
    q, qo = pasos_8e(pasos), pasos_8e(otra)
    R['ok_control_14_mas_es_dos_pasos'] = len(q) == 2
    R['ok_control_14_mas_es_paso2_es_a_cual_le_toca'] = len(q) == 2 and q[1]['t'] == PASO2_T and q[1]['b'] == PASO2_B
    R['ok_control_14_mas_es_dos_pasos_con_la_puerta'] = otra is not None and len(qo) == 2 and qo[1]['t'] == PASO2_T
    R['ok_6s_14_mas_es_atajo_al_final_3_de_3'] = atajo_al_final(pasos) and len(pasos) == 3 and pasos[2]['n'] == '3 de 3' and atajo_al_final(otra)
    pasos, otra = await recorrido(nueva, R, '14_mas_en', DOS, 50000, lang='en', puerta=False)
    R['ok_control_14_mas_en_dos_pasos'] = len(pasos_8e(pasos)) == 2 and atajo_al_final(pasos)
    pasos, otra = await recorrido(nueva, R, '14_cuotas_es', CUOTAS, 40000, puerta=False)
    R['ok_control_14_cuotas_es_un_paso'] = len(pasos) == 1 and sin_paso2(pasos) and pasos[0]['n'] == '1 de 1' and pasos[0]['boton'] == 'Listo'
    return R


CASOS = [('14-cero', caso_cero), ('14-control', caso_control)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 't14' in l][-4:]}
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
    print(json.dumps({'resumen': 't14', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 't14 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
