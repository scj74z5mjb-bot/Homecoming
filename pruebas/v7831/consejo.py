"""consejo.py · prueba de la v7.83.1, spec 6z.3 «El consejo de Tu plata dice dónde quedó el ahorro».
Escrita desde el texto de «### 6z.3» del spec (y el contexto de 6p.6 y 6r.2) por otro agente, sin mirar cómo está hecho el cambio.

Qué mide (6z.3): el primer consejo del recorrido de Tu plata, en sus tres formas, en español y en inglés:
    ct_mn1_b      con lo básico anotado y sin salario (v7.87, 6ad.3: con salario hay tarjeta y sale pp_ct_mn1_b, también sin el PRO)
    ct_mn1n_b     sin lo básico
    pp_ct_mn1_b   con el PRO listo (PRO prendido, lo básico y el salario anotados)
  - termina con la oración nueva: «Tu ahorro de emergencia está en Progreso.» / «Your emergency savings are in Progress.»;
  - no contiene «está abajo» ni «further down»;
  - el resto de cada consejo no cambia (6z.3: «El resto de cada consejo no cambia»): sin la última oración, es el texto de 6p.6/6u.3;
  - paridad: las tres llaves existen en ES y EN.
Lo mide de dos maneras:
  (1) en el diccionario: I18N[idioma][llave] y t(llave) con S.lang puesto (la llave termina con la oración nueva, no trae la frase vieja; además
      ninguna llave de ningún idioma trae «Tu ahorro de emergencia está abajo» ni «Your emergency savings are further down»);
  (2) en pantalla: el consejo de verdad. Se parte de datos de ejemplo con S.tips SIN la llave de Tu plata (la llave es `money`, tipKey('savings')) y
      se va a la pestaña Tu plata; no se llama a startTour: el consejo sale solo, como le sale a una persona que no ha visto el recorrido de esa
      pestaña. Se lee el texto de #tourB (y el de toda la tarjeta #tour). 390x844, de día, reloj fijo; ES y EN × las tres formas = 6 pantallas.
      El PRO listo sí se logra mostrar en pantalla (S.pro = {on:true,...}, lo básico y el salario > 0).

Controles (para que no pase vacía): en cada pantalla el consejo salió (recorrido abierto en su primer paso, texto no vacío, empieza como el de la
llave, y es el de la forma que se quería: «Otros» para el PRO, «Anotá lo básico» sin lo básico), la pantalla sin la llave `money` tenía de verdad el
consejo por ver, el estado del PRO está listo o no según la forma, y la página cargó sin errores de consola ni de página.

Supuestos y dudas:
  · El texto esperado sale del spec y de los textos de 6p.6 y 6u.3 copiados aquí, no del diccionario de la app. Si Wilmer cambia el resto de un
    consejo, `ok_*_resto_no_cambia` y `ok_*_texto_completo` fallarán a propósito.
  · «Termina con» se mide sobre el texto con los espacios duros pasados a espacios y sin espacios al borde.
  · «La llave de Tu plata» es `money` (tipKey('savings')); lo supe de las pruebas viejas (_v770.TIPS tiene `money` y `savings`), no del cambio.
    Si el consejo no saliera solo (otra llave), los controles fallan y no se afirma nada: no pasa vacía.
  · El consejo tarda ~0,7 s en aparecer después de entrar a la pestaña; se espera hasta 6 s.
  · No comprobado en iPhone (Safari) ni con la letra de Apple; solo Chromium. A 320 px no se mide el recorte del texto (lo hace v7661test).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (todas las `ok_*` de la oración nueva, de la frase vieja y de «texto completo»; no fallan los controles ni `resto_no_cambia`).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP_DIR=/ruta/a/app python v7831/consejo.py        (sin APP_DIR: ../app)
"""
import asyncio, functools, http.server, json, os, sys, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'

# ---- lo que dice el spec (6z.3) y el resto de cada consejo, copiado de 6p.6 / 6u.3 (no de la app)
FIN = {'es': 'Tu ahorro de emergencia está en Progreso.', 'en': 'Your emergency savings are in Progress.'}
VIEJA = {'es': 'está abajo', 'en': 'further down'}
VIEJA_ORACION = {'es': 'Tu ahorro de emergencia está abajo', 'en': 'Your emergency savings are further down'}
PREFIJO = {
    'es': {'ct_mn1_b': 'Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día.',
           'ct_mn1n_b': 'Anotá lo básico y te decimos cuánto te queda del mes y por día.',
           'pp_ct_mn1_b': 'Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste.'},
    'en': {'ct_mn1_b': 'It is what is left of the month for what is not in your essentials, and how much that is per day.',
           'ct_mn1n_b': 'Add your essentials and we will tell you what is left of the month and per day.',
           'pp_ct_mn1_b': 'It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over.'}}
LLAVES = ('ct_mn1_b', 'ct_mn1n_b', 'pp_ct_mn1_b')
# v7.87 · spec 6ad.3 (línea ~4199): la tarjeta de «Tu mes» sale con salario y lo básico, con el PRO o sin él (bgState().card), así que con lo básico y el
# salario el consejo de la pantalla es pp_ct_mn1_b, también sin el PRO; ct_mn1_b solo sale con lo básico y SIN salario (sin tarjeta).
# (llave que se espera en pantalla, forma de la pantalla). Antes: {'ct_mn1_b': 'basico', 'ct_mn1n_b': 'sin_basico', 'pp_ct_mn1_b': 'pro'}
PANTALLAS = (('pp_ct_mn1_b', 'basico'), ('ct_mn1n_b', 'sin_basico'), ('pp_ct_mn1_b', 'pro'), ('ct_mn1_b', 'sin_salario'))
MARCA = {'es': {'ct_mn1_b': 'cuánto es por día', 'ct_mn1n_b': 'Anotá lo básico', 'pp_ct_mn1_b': '«Otros»'},
         'en': {'ct_mn1_b': 'how much that is per day', 'ct_mn1n_b': 'Add your essentials', 'pp_ct_mn1_b': 'logged in Other'}}


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


def norm(s):
    return ' '.join(str(s or '').replace(' ', ' ').replace(' ', ' ').split())


def sin_ultima(s):
    """El texto sin su última oración (la que termina en el último «. » antes del punto final)."""
    s = norm(s)
    i = s[:-1].rfind('. ')
    return s[:i + 1] if i >= 0 else ''


DIC_JS = """(arg)=>{const [L,k]=arg;const dic=I18N[L]||{};const o={i18n:dic[k]===undefined?null:dic[k]};
  const antes=S.lang;try{S.lang=L;o.t=t(k)}finally{S.lang=antes}return o}"""
VIEJAS_JS = """(arg)=>{const out={};for(const L of ['es','en']){out[L]=Object.keys(I18N[L]).filter(k=>String(I18N[L][k]).includes(arg[L]))}return out}"""
MONTAR_JS = """(c)=>{S=sample();S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;S.lang=c.lang;S.theme='light';
  S.tips={today:true,debts:true,savings:true,progress:true,progress2:true};   /* sin la llave money: el recorrido de Tu plata no se ha visto */
  if(c.forma==='sin_basico')S.essentials=0;
  if(c.forma==='sin_salario')S.salary=0;   /* v7.87 · 6ad.3: sin salario no hay tarjeta */
  if(c.forma==='pro')S.pro={on:true,g:[],q:{on:false,a:0}};
  save(true);try{applyTheme()}catch(e){}tab='savings';render();
  return {sinLlave:!S.tips.money,ess:S.essentials,sal:S.salary,pro:!!(S.pro&&S.pro.on),pfReady:typeof pfReady==='function'?!!pfReady():null,tourI:tourI}}"""
CONSEJO_JS = """()=>{const c=document.getElementById('tour'),b=document.getElementById('tourB');
  return {tourI:tourI,tour_visible:!!c&&!c.hidden,cuerpo:b?b.textContent:null,tarjeta:c?c.innerText:null,tab:tab}}"""


async def pagina(b, W, H, errs):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(400)
    return ctx, pg


async def main():
    global URL
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        # ---------------------------------------------------------------- (1) el diccionario
        ctx, pg = await pagina(b, 390, 844, errs)
        for L in ('es', 'en'):
            for k in LLAVES:
                d = await pg.evaluate(DIC_JS, [L, k])
                info[f'dic_{L}_{k}'] = d
                vi, vt = norm(d['i18n']), norm(d['t'])
                R[f'ok_dic_{L}_{k}_existe_y_no_vacia'] = bool(vi) and bool(vt)
                R[f'ok_dic_{L}_{k}_t_igual_al_diccionario'] = bool(vi) and vi == vt
                R[f'ok_dic_{L}_{k}_termina_con_la_oracion_nueva'] = vi.endswith(FIN[L]) and vt.endswith(FIN[L])
                R[f'ok_dic_{L}_{k}_sin_la_frase_vieja'] = bool(vi) and VIEJA[L] not in vi and VIEJA[L] not in vt
                R[f'ok_dic_{L}_{k}_resto_no_cambia'] = sin_ultima(vi) == PREFIJO[L][k]
                R[f'ok_dic_{L}_{k}_texto_completo'] = vi == PREFIJO[L][k] + ' ' + FIN[L]
        for k in LLAVES:
            hay = [await pg.evaluate("(a)=>typeof (I18N[a[0]]||{})[a[1]]==='string'&&I18N[a[0]][a[1]].length>0", [L, k]) for L in ('es', 'en')]
            R[f'ok_paridad_{k}_en_es_y_en'] = all(hay)
        viejas = await pg.evaluate(VIEJAS_JS, VIEJA_ORACION)
        info['llaves_con_la_oracion_vieja'] = viejas
        for L in ('es', 'en'):
            R[f'ok_dic_{L}_ninguna_llave_con_la_oracion_vieja'] = viejas[L] == []
        await ctx.close()

        # ---------------------------------------------------------------- (2) en pantalla: el consejo de verdad
        for L in ('es', 'en'):
            for k, forma in PANTALLAS:
                n = f'{L}_{forma}'
                e0 = len(errs)
                ctx, pg = await pagina(b, 390, 844, errs)
                est = await pg.evaluate(MONTAR_JS, {'lang': L, 'forma': forma})
                dic = norm((await pg.evaluate(DIC_JS, [L, k]))['t'])
                c = None
                try:
                    await pg.wait_for_function("()=>tourI>=0&&!document.getElementById('tour').hidden", timeout=6000)
                except Exception:
                    pass
                await pg.wait_for_timeout(500)
                c = await pg.evaluate(CONSEJO_JS)
                info[f'pantalla_{n}'] = {'estado': est, 'consejo': c}
                cuerpo, tarjeta = norm(c['cuerpo']), norm(c['tarjeta'])
                # controles
                R[f'ok_control_{n}_el_estado_esta_como_se_quiso'] = bool(est['sinLlave']) and (
                    (est['pro'] and est['pfReady'] is True) if forma == 'pro' else
                    (not est['pro'] and (est['ess'] == 0 if forma == 'sin_basico' else (est['ess'] or 0) > 0)))
                R[f'ok_control_{n}_el_consejo_salio_solo_en_su_primer_paso'] = est['tourI'] == -1 and c['tourI'] == 0 and c['tour_visible'] and c['tab'] == 'savings'
                R[f'ok_control_{n}_el_texto_no_esta_vacio_y_empieza_como_la_llave'] = bool(cuerpo) and cuerpo.startswith(PREFIJO[L][k])
                R[f'ok_control_{n}_es_la_forma_{forma}'] = MARCA[L][k] in cuerpo and all(MARCA[L][o] not in cuerpo for o in LLAVES if o != k and MARCA[L][o] not in MARCA[L][k])
                # lo que se afirma
                R[f'ok_pantalla_{n}_termina_con_la_oracion_nueva'] = cuerpo.endswith(FIN[L])
                R[f'ok_pantalla_{n}_sin_la_frase_vieja'] = bool(cuerpo) and VIEJA[L] not in cuerpo and VIEJA[L] not in tarjeta
                R[f'ok_pantalla_{n}_resto_no_cambia'] = sin_ultima(cuerpo) == PREFIJO[L][k]
                R[f'ok_pantalla_{n}_texto_completo'] = cuerpo == PREFIJO[L][k] + ' ' + FIN[L]
                R[f'ok_pantalla_{n}_igual_al_diccionario'] = bool(cuerpo) and cuerpo == dic
                R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
                await ctx.close()
        await b.close()
    srv.shutdown()

    R['ok_control_la_pagina_cargo_sin_errores_de_consola_ni_de_pagina'] = not errs
    oks = {k: v for k, v in R.items() if k.startswith('ok_')}
    fallan = [k for k, v in oks.items() if v is not True]
    out = dict(R)
    out['errores'] = errs[:10]
    out['info'] = info
    out['app'] = APP_DIR
    out['n_comprobaciones'] = len(oks)
    out['fallan'] = fallan
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'consejo.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
