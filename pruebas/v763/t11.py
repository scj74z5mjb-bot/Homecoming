"""t11.py · v7.63, punto 11 · B del spec 8e (17 oct), cambiado por 6r.6 (v7.66.2, Wilmer 26 oct, app-p24 A): el mes corto de setiembre es «set.»
(antes «sept.», y antes «sep.») y el largo «setiembre» (antes «septiembre»), solo en español. El inglés sigue «Sep» y «September». Se ve en la caja «Terminás» del paso 5 de «Armá tu plan».

Qué prueba (todo a 320 px, en la pantalla):
  11-es    los 12 meses cortos en la caja «Terminás», en español: setiembre dice «set. 2027»; los otros 11 no cambian («ene.» … «dic.»).
           Cada fecha cabe en un renglón, dentro del relleno de su caja (sin tocar el borde), y la página no se desborda a lo ancho.
  11-en    lo mismo en inglés: setiembre sigue «Sep 2027» y los otros 11 tampoco cambian («Jan» … «Dec»).
  11-largo dos compras a cuotas (Ropa 12 cuotas, Tele 24): «Terminás» dice «set. 2028» («Sep 2028» en inglés) y la cajita de «queda en cero»
           sigue con el nombre largo: «Ropa queda en cero en setiembre de 2027» / «Ropa reaches zero in September 2027».
Claves «ok_*»: lo que pide el spec. «ok_control_*»: que se llegó al paso 5, que la caja es la de «Terminás» y que el plan dura los meses que se
armaron (si fallan, la prueba no está midiendo el mes corto). «info_*»: solo se leen (el aire a la derecha, la letra). «errores*»: vacíos.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v763/t11.py [carpeta-de-la-app]   (o APP=carpeta)
                       y otra vez con FONTCONFIG_FILE=$PWD/letra-angosta.conf (la letra angosta). SOLO=11-es corre uno.
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Termina con assert.

Supuestos (lo que el spec no fija o se tomó de pruebas viejas):
  - Con el reloj del 2 de octubre y el pago el día 5, un préstamo al 0 % de ₡30,000 × k con cuota y pago al mes de ₡30,000 termina en el mes k
    contando octubre de 2026 como el 1 (k = 12 → setiembre de 2027). Lo mismo con las cuotas. El control «en k meses» lo comprueba en pantalla.
  - Los otros meses cortos son los de v7602test.py («ene.», «feb.», «mar.», «abr.», «may.», «jun.», «jul.», «ago.», «oct.», «nov.», «dic.»;
    en inglés «Jan» … «Dec»): el spec solo cambia setiembre.
  - «Sin tocar el borde» = el texto queda dentro del relleno de la caja (ni a la izquierda ni a la derecha), en un solo renglón.
  - La caja es la segunda .wz-stat de .wz-top (como v7602test.py), y su rótulo dice «Terminás» / «You finish».
  - El nombre largo se mira solo en la cajita de «queda en cero» del mismo paso.
No comprobado en iPhone (la letra de Apple no está en el contenedor).
"""
import asyncio, json, os, subprocess, sys, traceback
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lista6l')))
from _comun import (APP, CHROME, FUENTE, abrir_armar_plan, deuda, esperar, estado, inyectar, paso_wiz, vigilar)  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
# Los meses desde octubre de 2026 (el mes 1 del plan): k = 1 → octubre de 2026, k = 12 → setiembre de 2027.
CORTO = {'es': ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'set.', 'oct.', 'nov.', 'dic.'],
         'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']}
NOMBRE = {'es': 'Terminás', 'en': 'You finish'}
MESES = {'es': 'en {n} meses', 'en': 'in {n} months'}
# v7.113, spec 6bl.3: «en N meses» es N = meses de calendario entre este mes y el de la fecha (m − 1 + sh), no los meses del plan.
# Con el reloj de octubre de 2026 y sin pagos, un plan de k meses dice N = k − 1; 0 y 1 usan los textos nuevos de Tu lista.
CAL0 = {'es': 'este mes', 'en': 'this month'}
CAL1 = {'es': 'en 1 mes', 'en': 'in 1 month'}


def en_meses(lang, k):
    n = max(k - 1, 0)
    return CAL0[lang] if n == 0 else CAL1[lang] if n == 1 else MESES[lang].format(n=n)
CERO = {'es': 'Ropa queda en cero en setiembre de 2027', 'en': 'Ropa reaches zero in September 2027'}


def mes_k(lang, k):
    i = 9 + k - 1   # octubre = índice 9
    return f'{CORTO[lang][i % 12]} {2026 + i // 12}'


def letra():
    try:
        return subprocess.run(['fc-match', 'sans-serif'], capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception as ex:
        return 'fc-match no corrió: ' + type(ex).__name__


# La caja «Terminás» del paso 5: rótulo, fecha, tercer renglón; cuántos renglones ocupa la fecha; dónde queda el texto respecto del relleno de la caja.
CAJA_JS = """()=>{const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const st=[...document.querySelectorAll('.wz-top .wz-stat')];const c=st[1];if(!c)return {hay:false,n:st.length};
 const k=c.querySelector('.wz-k'),v=c.querySelector('.wz-v'),h=c.querySelector('.wz-h');if(!v)return {hay:false,n:st.length};
 const g=document.createRange();g.selectNodeContents(v);const rs=[...g.getClientRects()].filter(r=>r.width>0);const tr=g.getBoundingClientRect();
 const cr=c.getBoundingClientRect(),cs=getComputedStyle(c);
 const izq=cr.left+parseFloat(cs.borderLeftWidth)+parseFloat(cs.paddingLeft),der=cr.right-parseFloat(cs.borderRightWidth)-parseFloat(cs.paddingRight);
 const zero=document.querySelector('.wz-zero .wz-k');
 return {hay:true,n:st.length,k:n(k&&k.textContent),v:n(v.textContent),h:n(h&&h.textContent),renglones:new Set(rs.map(r=>Math.round(r.top))).size,
   texto:[Math.round(tr.left*10)/10,Math.round(tr.right*10)/10],relleno:[Math.round(izq*10)/10,Math.round(der*10)/10],
   aire_der:Math.round((der-tr.right)*10)/10,aire_izq:Math.round((tr.left-izq)*10)/10,corta_v:v.scrollWidth>v.clientWidth+1,
   desborda:document.documentElement.scrollWidth>innerWidth+0.5,cero:zero?n(zero.textContent):null}}"""


async def paso5(pg):
    """Deudas › Armá tu plan › Empezar, y «Siguiente» (en el paso 4, elegir lo que la app sugiere) hasta el paso 5."""
    await abrir_armar_plan(pg)
    for _ in range(8):
        s = await paso_wiz(pg)
        if s == 5:
            return True
        if s == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.click('.wiz [data-action=wiz-choose]')
        elif await pg.locator('.wiz [data-action=wiz-next]').count():
            await pg.click('.wiz [data-action=wiz-next]')
        else:
            return False
        await esperar(pg, 450)
    return await paso_wiz(pg) == 5


def medir(R, pre, c, quiero_v, quiero_k, quiero_h):
    R[f'info_{pre}'] = c
    R[f'ok_control_{pre}_caja'] = bool(c.get('hay')) and c.get('n') == 2 and c.get('k') == quiero_k
    if quiero_h is not None:
        R[f'ok_control_{pre}_meses'] = c.get('h') == quiero_h
    R[f'ok_{pre}_dice'] = c.get('v') == quiero_v
    R[f'ok_{pre}_un_renglon'] = c.get('renglones') == 1 and not c.get('corta_v')
    t, r = c.get('texto') or [0, 0], c.get('relleno') or [0, 0]
    R[f'ok_{pre}_dentro_del_relleno'] = bool(c.get('hay')) and t[0] >= r[0] - 0.5 and t[1] <= r[1] + 0.5
    R[f'ok_{pre}_sin_desborde'] = c.get('desborda') is False


async def meses(nueva, lang):
    R = {'info_letra': letra(), 'info_ancho': 320}
    ctx, pg, errs = await nueva(W=320, H=700, locale='es-CR' if lang == 'es' else 'en-US')
    for k in range(1, 13):
        pre = f'11_{lang}_k{k:02d}'
        e = estado([deuda('p', 'Banco', 'loan', 30000 * k, 30000, 5, apr=0)], budget=30000, lang=lang)
        await inyectar(pg, e)
        R[f'ok_control_{pre}_paso5'] = await paso5(pg)
        c = await pg.evaluate(CAJA_JS)
        medir(R, pre, c, mes_k(lang, k), NOMBRE[lang], en_meses(lang, k))
    R['errores'] = errs
    await ctx.close()
    return R


async def caso_es(nueva):
    return await meses(nueva, 'es')


async def caso_en(nueva):
    return await meses(nueva, 'en')


async def caso_largo(nueva):
    R = {'info_letra': letra(), 'info_ancho': 320}
    for lang in ('es', 'en'):
        pre = f'11_largo_{lang}'
        ctx, pg, errs = await nueva(W=320, H=700, locale='es-CR' if lang == 'es' else 'en-US')
        e = estado([deuda('r', 'Ropa', 'cuotas', 240000, 20000, 10), deuda('t', 'Tele', 'cuotas', 480000, 20000, 10)], budget=40000, lang=lang)
        await inyectar(pg, e)
        R[f'ok_control_{pre}_paso5'] = await paso5(pg)
        c = await pg.evaluate(CAJA_JS)
        medir(R, pre, c, mes_k(lang, 24), NOMBRE[lang], en_meses(lang, 24))
        R[f'ok_{pre}_nombre_largo'] = c.get('cero') == CERO[lang]
        R[f'errores_{lang}'] = errs
        await ctx.close()
    return R


CASOS = [('11-es', caso_es), ('11-en', caso_en), ('11-largo', caso_largo)]


async def principal():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=320, H=700, reloj=RELOJ, locale='es-CR', **kw):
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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 't11' in l][-4:]}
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
    print(json.dumps({'resumen': 't11', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 't11 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
