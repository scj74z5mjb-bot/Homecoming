"""v7104hipoteca.py · spec 6bd.2: un plan largo y normal (una hipoteca de 23 años) no lleva el aviso de «no empieza a bajar».

Wilmer, 6 nov 02:22:13Z: «digamos que sea una hipoteca a 23 años, entonces ahí tenemos que cubrir ese escenario».
Regla 12: la escribió un agente que NO construyó la v7.104. Usa la armazón de v7101test.py (estado sembrado en localStorage, reloj fijo
28 oct 2026, Chromium, un JSON por caso, assert al final).

El estado: una sola deuda, «Hipoteca», préstamo de ₡45,000,000 al 9.5 % anual con póliza de ₡18,000. La cuota sale AQUÍ, en Python, con la fórmula
de amortización a 276 meses (P·r / (1 − (1+r)^−276), hacia arriba a colones) más la póliza: ₡419,839. Esa cuota cubre los intereses y la póliza,
así que el saldo baja desde el mes 1. Pago al mes = la cuota («cuota») y la cuota más ₡5,000 («extra»).

Oráculos que no salen de la app:
  · los meses salen de un recorrido mes a mes escrito aquí (interés del mes a céntimos, póliza, cuota a capital, lo de más a capital);
  · las frases prohibidas salen del diccionario de la página (I18N, así la prueba sigue al diccionario) Y de textos fijos: los viejos
    («el plan no termina», «plan never finishes», el «Ojo: con eso la deuda no termina de bajar» de wz2_never, que ya no existe) y los que
    nombra 6bd.2 («no termina», «no empieza a bajar», «no termina de bajar», «no cubre los intereses»);
  · un control positivo («malo»: la misma hipoteca con una cuota menor que los intereses) prueba que el detector SÍ ve el aviso en la página.

Casos (SOLO=id,id):
  motor        a)  simulate(S.debts,S.budget,S.method) da ok:true; con la cuota, entre 270 y 280 meses; los meses de la página = los de Python (±1);
                   con «extra», menos meses que con la cuota y más de 240
  pantallas    b)  Hoy, Deudas, Tu plata, Progreso (y las hojas Pagos del mes, Debés en total, Cambiar mi pago, el historial de la deuda) en ES y EN,
                   día y noche: ninguna frase prohibida en document.body.innerText
  ysi          b)  ¿Y si…?: plata extra (₡300,000), me sube el salario (10 %), gasto sorpresa (₡450,000 y ₡1,500,000, más que el ahorro):
                   sin frase prohibida y con sus cajitas normales (Va a Hipoteca / Terminás antes; Más al mes, Va al plan, Para vos; Lo cubre el
                   ahorro, El resto); ES y EN
  arma         b)  Armá tu plan, pasos 2 a 5 (el paso 2 es el del pago): sin frase prohibida, sin «Usar ₡N», el paso 2 dice su línea normal
                   (wz2_zero / wz2_sooner / wz2_same / wz2_ends) y el paso 5 tiene «Listo»; ES y EN
  desborde     c)  a 320 × 568, ES y EN, día y noche: la hoja ¿Y si…? con cada opción sin nada fuera de la hoja ni de la pantalla
  control      —   con la cuota menor que los intereses («malo») la página SÍ dice wi_no_plan en ¿Y si…? y el detector lo encuentra (que no sea vacía)
  consola      —   sin errores de consola ni de página

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7104hipoteca.py                          (la app de ../app)
  V7104_HTML=/ruta/index.html python v7104hipoteca.py      (otra versión; o el primer argumento)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7104hipoteca.py
Falla con un motor que marque ok:false en planes de más de 240 meses (comprobado con una copia mutante, no guardada).
No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, json, math, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402  (la armazón)
from v7101test import ok, norm, hoja, V, async_playwright  # noqa: E402

_h = os.environ.get('V7104_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]

# ---------------------------------------------------------------- la hipoteca, calculada aquí
P, APR, N, INS = 45_000_000, 9.5, 276, 18_000
_r = APR / 1200
CUOTA_AMORT = P * _r / (1 - (1 + _r) ** -N)            # ₡401,838.42
CUOTA = math.ceil(CUOTA_AMORT) + INS                     # ₡419,839: lo que se paga al mes, póliza incluida
EXTRA = 5_000
MALA = 300_000                                           # control: menos que los intereses del mes 1 (₡356,250) más la póliza


def c2(x):
    return math.floor(x * 100 + 0.5) / 100


def meses_py(saldo, apr, cuota, ins, pago):
    """Mes a mes: interés del mes a céntimos; del pago, primero la póliza, después la cuota a capital, después lo de más. None si el saldo no baja."""
    b = saldo
    for m in range(1, 1201):
        antes = b
        b = c2(b + c2(b * apr / 1200))
        pot = pago
        pot = c2(pot - min(ins, pot))
        p = min(b, max(0, cuota - ins), pot); b = c2(b - p); pot = c2(pot - p)
        p = min(pot, b); b = c2(b - p)
        if b <= .005:
            return m
        if b >= antes:
            return None
    return None


MESES = {'cuota': meses_py(P, APR, CUOTA, INS, CUOTA), 'extra': meses_py(P, APR, CUOTA, INS, CUOTA + EXTRA)}
assert MESES['cuota'] and 270 <= MESES['cuota'] <= 280, MESES        # la propia cuenta de la prueba: 23 años
assert MESES['extra'] and 240 < MESES['extra'] < MESES['cuota'], MESES
assert meses_py(P, APR, MALA, INS, MALA) is None                    # el control de verdad no baja


def estado(v='cuota', lang='es'):
    e = T._estado_base('base', lang)
    mn, pago = (MALA, MALA) if v == 'malo' else (CUOTA, CUOTA + (EXTRA if v == 'extra' else 0))
    e.update(salary=1_800_000, essentials=600_000, budget=pago, method='snowball', planDone=True, payments=[], yearly=[], payday=30,
             debts=[T.deuda('h1', 'Hipoteca', 'loan', P, mn, 10, APR, ins=INS)],
             fund={'balance': 300_000, 'monthly': 50_000})
    e['pro'] = {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}
    return e


if not hasattr(T, '_estado_base'):
    T._estado_base = T.estado
T.estado = estado   # Sesion.pagina lo busca en el módulo al abrir cada página

# ---------------------------------------------------------------- frases prohibidas
CLAVES = ['wi_no_plan', 'wz2_need', 'wz2_use', 'st_under_t', 'st_under_b', 'st_eq_t', 'st_eq_b', 'step_plan_under',
          'plan_under', 'plan_under_ins', 'plan_eq', 'plan_eq_ins']
FIJAS = {
    'es': ['Con tu pago de ahora el plan no termina', 'el plan no termina', 'Ojo: con eso la deuda no termina de bajar', 'no termina de bajar',
           'no termina', 'no empieza a bajar', 'no cubre los intereses', 'así la deuda crece', 'así la deuda no baja',
           'Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.'],
    'en': ['With your current payment the plan never finishes', 'plan never finishes', 'never finishes going down', 'never finishes',
           "doesn't start going down", "won't start going down", 'does not cover the interest', "doesn't cover the interest",
           'this way the debt grows', 'this way the debt does not go down',
           "With your current payment the debt doesn't start going down. First the payment has to go up.",
           "With your current payment, the debt won't start going down. You need to raise your payment first."],
}
# los pedazos de cada clave del diccionario, sin HTML y sin {variables}; pedazos de 12 letras o más
PEDAZOS_JS = r"""([ks,l])=>{const out=[];for(const k of ks){const s=I18N[l][k];if(typeof s!=='string'||!s)continue;
  const p=s.replace(/<[^>]*>/g,'').split(/\{[a-z_]+\}/);for(const x of p){const y=__V.N(x).replace(/^[\s:.,]+|[\s:.,]+$/g,'');if(y.length>=12)out.push({k,s:y});}}return out;}"""


async def prohibidas(pg, lang):
    ped = await pg.evaluate(PEDAZOS_JS, [CLAVES, lang])
    claves_vistas = sorted({x['k'] for x in ped})
    assert 'wi_no_plan' in claves_vistas and 'st_under_t' in claves_vistas, ('el diccionario no trae las claves', claves_vistas)
    return [(x['k'], x['s']) for x in ped] + [('fija', s) for s in FIJAS[lang]]


async def visible(pg):
    return norm(await pg.evaluate("()=>document.body.innerText"))


async def buscar(pg, lang, donde):
    txt = (await visible(pg)).lower()
    hall = [(k, s) for k, s in await prohibidas(pg, lang) if norm(s).lower() in txt]
    return {'donde': donde, 'halladas': hall[:6]} if hall else None


async def ir(pg, tab):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.click(f'.tabs [data-tab={tab}]'); await pg.wait_for_timeout(500)


async def tx(pg, k, lang):
    return norm(await pg.evaluate("([k,l])=>I18N[l][k].replace(/<[^>]*>/g,'')", [k, lang]))


# ---------------------------------------------------------------- casos
async def c_motor(S, R):
    for v in ('cuota', 'extra'):
        for lang in ('es', 'en'):
            pg = await S.pagina(v, lang=lang, caso='motor')
            r = await pg.evaluate("()=>{const r=simulate(S.debts,S.budget,S.method);return {ok:r.ok,months:r.months,short:!!r.short,budget:S.budget,n:S.debts.length,"
                                  "min:S.debts[0].min,ins:S.debts[0].ins,apr:S.debts[0].apr,bal:S.debts[0].balance,type:S.debts[0].type}}")
            info = {'pagina': r, 'python': MESES[v], 'cuota': CUOTA}
            ok(R, f'sembrado_{v}_{lang}', r['n'] == 1 and r['bal'] == P and r['min'] == CUOTA and r['ins'] == INS and r['apr'] == APR and r['type'] == 'loan', info)
            ok(R, f'ok_true_{v}_{lang}', r['ok'] is True and not r['short'], info)
            m = r['months'] if isinstance(r['months'], (int, float)) else None
            ok(R, f'meses_igual_que_python_{v}_{lang}', m is not None and abs(m - MESES[v]) <= 1, info)
            if v == 'cuota':
                ok(R, f'meses_270_a_280_{lang}', m is not None and 270 <= m <= 280, info)
            else:
                ok(R, f'extra_menos_meses_y_mas_de_240_{lang}', m is not None and 240 < m < MESES['cuota'] + 1, info)
            R[f'meses_{v}_{lang}'] = {'pagina': m, 'python': MESES[v]}


HOJAS = [('pagos_del_mes', 'shMonth()'), ('debes_en_total', 'shTotal()'), ('cambiar_mi_pago', 'shBudget()'), ('historial_deuda', "shHist('h1')")]


async def c_pantallas(S, R):
    for v in ('cuota', 'extra'):
        for lang, tema in (('es', 'light'), ('en', 'dark'), ('en', 'light'), ('es', 'dark')):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, caso='pantallas')
            malas, vistas = [], []
            for tab in ('today', 'debts', 'savings', 'progress'):
                await ir(pg, tab)
                txt = await visible(pg)
                vistas.append((tab, len(txt)))
                x = await buscar(pg, lang, tab)
                if x:
                    malas.append(x)
            # Deudas nombra la deuda (no es una pantalla vacía)
            await ir(pg, 'debts')
            ok(R, f'deudas_dice_hipoteca_{tg}', 'Hipoteca' in await visible(pg))
            for nom, js in HOJAS:
                try:
                    await hoja(pg, js)
                except AssertionError as ex:
                    malas.append({'donde': nom, 'no_abre': str(ex)}); continue
                x = await buscar(pg, lang, nom)
                if x:
                    malas.append(x)
            ok(R, f'sin_aviso_{tg}', not malas, malas)
            ok(R, f'pantallas_con_texto_{tg}', all(n > 40 for _, n in vistas), vistas)


SI = [('extra', '300000'), ('raise', '10'), ('surprise', '450000'), ('surprise', '1500000')]
ESPERA = {'extra': ['wi_sooner'], 'raise': ['wi_more', 'wi_plan', 'wi_yours'], 'surprise': ['wi_cover', 'wi_rest']}


async def ysi(pg, k, amt):
    await hoja(pg, f"shWhatIf({json.dumps(k)})")
    await pg.fill('#wAmt', amt); await pg.wait_for_timeout(350)
    return await pg.evaluate(r"""()=>{const r=document.getElementById('wRes');return {t:__V.N(r.innerText),
      caj:[...r.querySelectorAll('.cajita')].map(c=>__V.N((c.querySelector('.eyebrow')||c).innerText)),chip:__V.N((document.querySelector('#sheetBody .chip.on')||{}).innerText||'')}}""")


async def c_ysi(S, R):
    for v in ('cuota', 'extra'):
        for lang, tema in (('es', 'light'), ('en', 'dark')):
            pg = await S.pagina(v, lang=lang, tema=tema, caso='ysi')
            for k, amt in SI:
                tg = f'{v}_{k}_{amt}_{lang}'
                res = await ysi(pg, k, amt)
                x = await buscar(pg, lang, 'ysi_' + k)
                ok(R, f'sin_aviso_{tg}', not x and await tx(pg, 'wi_no_plan', lang) not in res['t'], {'hallado': x, 'res': res})
                ok(R, f'opcion_{tg}', res['chip'] == await tx(pg, 'wi_' + k, lang), res)
                labs = [await tx(pg, e, lang) for e in ESPERA[k]]
                ok(R, f'cajitas_normales_{tg}', all(any(c.startswith(l) for c in res['caj']) for l in labs), {'esperadas': labs, 'res': res})
                if k == 'extra':
                    ok(R, f'va_a_hipoteca_{tg}', 'Hipoteca' in res['t'], res)


async def c_arma(S, R):
    for v in ('cuota', 'extra'):
        for lang, tema in (('es', 'light'), ('en', 'dark')):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, caso='arma')
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}tab='debts';render();wizOpen();wiz.step=2;render()}"); await pg.wait_for_timeout(500)
            malas = []
            p2 = await pg.evaluate("()=>{const r=document.getElementById('wBudgetR'),i=document.getElementById('wBudget');return {step:wiz&&wiz.step,more:wiz&&wiz.more,"
                                   "val:i?i.value:null,res:r?__V.N(r.innerText):null}}")
            x = await buscar(pg, lang, 'paso2')
            if x:
                malas.append(x)
            normales = []
            for k in ('wz2_zero', 'wz2_sooner', 'wz2_same', 'wz2_ends'):
                s = await pg.evaluate("([k,l])=>I18N[l][k].replace(/<[^>]*>/g,'')", [k, lang])
                normales.append(norm(s.split('{')[0]))
            ok(R, f'paso2_{tg}', p2['step'] == 2 and p2['more'] == (EXTRA if v == 'extra' else 0) and p2['res']
               and any(p2['res'].startswith(n) for n in normales if n), {'paso2': p2, 'normales': normales})
            for st in (3, 4, 5):
                await pg.evaluate(f"()=>{{wiz.step={st};render()}}"); await pg.wait_for_timeout(450)
                x = await buscar(pg, lang, f'paso{st}')
                if x:
                    malas.append(x)
                if await pg.locator('[data-action=wiz-use-need]').count():
                    malas.append({'donde': f'paso{st}', 'usar_need': True})
            fin = await pg.locator('.wiz [data-action=wiz-finish]').count()
            ok(R, f'paso5_con_listo_{tg}', fin == 1, {'wiz-finish': fin})
            ok(R, f'sin_aviso_{tg}', not malas, malas)


async def c_desborde(S, R):
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            pg = await S.pagina('cuota', W=320, H=568, tema=tema, lang=lang, caso='desborde')
            malos = []
            for k, amt in SI + [('job', None)]:
                if amt:
                    await ysi(pg, k, amt)
                else:
                    await hoja(pg, "shWhatIf('job')")
                d = await V(pg, 'desborde()')
                sw = await pg.evaluate("()=>({sw:document.documentElement.scrollWidth,W:innerWidth})")
                if d['sw'] > d['cw'] + 1 or d['bsw'] > d['bcw'] + 1 or d['out'] or sw['sw'] > sw['W'] + 1:
                    malos.append({'opcion': k, 'monto': amt, 'hoja': d, 'pagina': sw})
            ok(R, f'320_{tema}_{lang}', not malos, malos[:6])


async def c_control(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('malo', lang=lang, caso='control')
        r = await pg.evaluate("()=>{const r=simulate(S.debts,S.budget,S.method);return {ok:r.ok,short:!!r.short}}")
        ok(R, f'motor_ok_false_{lang}', r['ok'] is False and not r['short'], r)
        for k, amt in SI[:3]:
            await ysi(pg, k, amt)
            x = await buscar(pg, lang, 'ysi_' + k)
            ok(R, f'detector_ve_wi_no_plan_{k}_{lang}', x and any(h[0] == 'wi_no_plan' for h in x['halladas']), x)
        await ir(pg, 'today')
        x = await buscar(pg, lang, 'today')
        ok(R, f'detector_ve_el_aviso_en_hoy_{lang}', x is not None, x)


CASOS = [('motor', c_motor), ('pantallas', c_pantallas), ('ysi', c_ysi), ('arma', c_arma), ('desborde', c_desborde), ('control', c_control), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base = T.servir_html(HTML)
    resumen, fallan = {}, []
    print(json.dumps({'hipoteca': {'saldo': P, 'tasa': APR, 'meses_objetivo': N, 'poliza': INS, 'cuota_amortizacion': round(CUOTA_AMORT, 2), 'cuota': CUOTA,
                                   'extra': EXTRA, 'meses_python': MESES}}, ensure_ascii=False))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base, base)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    # el control «malo» puede dejar errores propios; los de los casos de la hipoteca son los que cuentan
                    ok(R, 'sin_errores', not T.ERRS, T.ERRS[:8])
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-600:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7104hipoteca', 'html': HTML, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan},
                     ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
