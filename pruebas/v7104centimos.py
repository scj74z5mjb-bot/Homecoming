"""v7104centimos.py · spec 6bd.3 (P074 y K038): con céntimos, las partes que se muestran suman el total que se muestra.

Regla 12: la escribió un agente que NO construyó la v7.104, desde el texto de 6bd.3, 6aa y 6ba.7. Usa la armazón de v7101test.py (estado sembrado
en localStorage, reloj fijo 28 oct 2026 10:00 en Costa Rica, Chromium, un JSON por caso, assert al final).

El oráculo NO sale de la app: `reparto()` es la regla de 6bd.3 escrita aquí, en céntimos enteros (parte entera de cada parte; los colones que faltan
para llegar a T, de a uno: primero a las que mostrarían ₡0 teniendo céntimos, después a las de mayor fracción, en empate la que va primero; si sobran,
se quitan de a uno desde la última). Las partes del pago extra salen de 6aa.2 (la elegida, su saldo; la del campo hasta su saldo; las demás en el orden
que muestra la hoja). Los textos se arman con las claves del diccionario (extra_pass_n, wi_part, list_and), no con el código de la hoja.

Casos (SOLO=id,id):
  regla        la función fitRound(v,T) que nombra el spec da lo mismo que reparto() en 14 vectores (el ejemplo de P074, empates, partes de ₡0 con
               céntimos, más partes de céntimos que colones, sin céntimos igual a la parte entera, colones de más)
  p074         «Anotar un pago extra» (shExtra), ES y EN: el ejemplo del spec (A ₡50,000; B ₡1,400.40; C ₡80,000; monto ₡51,400.80 → «los otros
               ₡1,401 … ₡1,400 a B y ₡1 a C»); cuatro deudas (B ₡1,000.60, C ₡500.70, D ₡80,000; monto ₡51,501.50); más partes de céntimos que
               colones (C y D de ₡0.40); el texto entero igual al armado aquí; las partes mostradas suman el {rest} mostrado; ninguna en ₡0 con
               céntimos si hay colones para dárselos
  p074-igual   sin céntimos (B ₡1,400, monto ₡52,400): el aviso es el mismo de la v7.103, letra por letra, ES y EN
  p074-guarda  lo que se guarda al confirmar es exacto (₡50,000 + ₡1,400.40 + ₡0.40, mismo grp, extra) y es lo mismo que guarda la v7.103;
               «Deshacer el último pago» deja los tres saldos exactos y quita las tres partes
  k038         «Pagos de este mes» (shMonth), spec 6bd.3 corregido el 6 nov (99301349), ES y EN, día y noche, con datos reales:
               · «k», el ejemplo del spec: cuotas de ₡100.50 (pagada con ₡100.50) y ₡200.50 (₡50.50 pagado) y una tarjeta;
               · «k3»: tres cuotas, una pagada con ₡100.50 y dos a medias con ₡0.70 y ₡99.70 (la de ₡0 con céntimos va primero);
               · «kn»: lo mismo que «k» sin céntimos.
               «Pagaste» = «Pagado ✓» de Tu mes y «Por pagar» = «Por pagar» de Tu mes; cada fila muestra lo de reparto(): lo pagado de cada fila
               (lo anotado en los pagos sembrados, sin redondear por deuda) repartido para sumar el «Pagado» de Tu mes, y lo que falta (las
               filas pendientes de la v7.103, que son colones enteros) para sumar su «Por pagar»; «Faltan» dice lo de su fila; Tu mes no cambia
               desde la v7.103; sin céntimos, la hoja igual a la v7.103
  desborde     a 320 × 568, día y noche, ES y EN: nada fuera de la hoja ni de la pantalla, y ni el aviso ni los montos cortados, en «Anotar un pago
               extra» con el aviso del ejemplo y en «Pagos de este mes»
  consola      sin errores de consola ni de página

De dónde sale k038 así (barrido de 12,000 estados al azar en la v7.103): monthPayments() siempre da colones enteros y la suma de la hoja ya era
el total de Tu mes; el ₡1 que se ve está en cómo se parte: la hoja decía «Pagaste ₡152» (₡101 + ₡51, redondeado por deuda) y Tu mes «Pagado ✓
−₡151» (₡151, redondeado una vez). El spec se corrigió (6bd.3, K038) y esta prueba pide que los dos digan lo mismo.
Nota: si una fila tiene pagos que redondean a ₡0 (menos de ₡0.50), el código de 7600732c le cuenta 0 pagado; el spec dice «lo anotado». No se prueba.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7104centimos.py                              (la app de ../app)
  V7104C_HTML=/ruta/index.html python v7104centimos.py  (otra versión; o el primer argumento)
  V7103_REF=/ruta/index.html  (la v7.103 para comparar; si no, `git show f08eda38:app/index.html`)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7104centimos.py
Falla con la v7.103 (regla, p074, k038). No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, atexit, json, os, shutil, subprocess, sys, tempfile, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402  (la armazón)
from v7101test import ok, norm, hoja, V, cifra, async_playwright  # noqa: E402

_h = os.environ.get('V7104C_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF_COMMIT = 'f08eda38'   # la v7.103 final
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
HOY = '2026-10-28'


def html_ref():
    p = os.environ.get('V7103_REF')
    if p:
        return os.path.abspath(p)
    d = tempfile.mkdtemp(prefix='v7104c-ref-'); atexit.register(shutil.rmtree, d, True)
    out = os.path.join(d, 'index.html')
    with open(out, 'wb') as f:
        f.write(subprocess.run(['git', '-C', T.REPO, 'show', REF_COMMIT + ':app/index.html'], capture_output=True, check=True).stdout)
    return out


# ---------------------------------------------------------------- el oráculo: la regla de 6bd.3, en céntimos enteros
def cts(x):
    return int(round(x * 100))


def redondeo(x):
    """Como se muestra un monto: a la unidad, .5 hacia arriba (no el redondeo bancario de Python)."""
    c = cts(x)
    return (c + 50) // 100


def reparto(partes, T_):
    c = [cts(x) for x in partes]
    o = [x // 100 for x in c]
    d = T_ - sum(o)
    # las que reciben: las que tienen algo (una parte en ₡0 exacto no recibe); primero las de ₡0 con céntimos, después mayor fracción, en empate
    # la que va primero (también entre partes sin céntimos, cuando T es de otro lado: el «Por pagar» de Tu mes), de a uno
    cand = [i for i, x in enumerate(c) if x > 0]
    cand.sort(key=lambda i: (0 if o[i] == 0 else 1, -(c[i] % 100), i))
    k = 0
    while d > 0 and cand:
        o[cand[k % len(cand)]] += 1; d -= 1; k += 1
    i = len(o) - 1
    while d < 0:
        if o[i] > 0:
            o[i] -= 1; d += 1
        i = (i - 1) % len(o)
    return o


VECTORES = [  # (partes, T, lo que tiene que dar, para qué)
    ([1400.40, 0.40], 1401, [1400, 1], 'ejemplo de P074'),
    ([1400.00, 1000.00], 2400, [1400, 1000], 'sin céntimos'),
    ([1000.60, 500.70, 0.20], 1502, [1000, 501, 1], 'primero la de ₡0, después la de mayor fracción'),
    ([1000.70, 500.60, 0.20], 1502, [1001, 500, 1], 'mayor fracción gana sin importar el orden'),
    ([1000.40, 0.40, 0.40], 1001, [1000, 1, 0], 'más partes de céntimos que colones: una sigue en ₡0'),
    ([0.30, 0.30, 0.30], 1, [1, 0, 0], 'solo céntimos, empate: la primera'),
    ([100.50, 0, 50.50, 150, 0, 25000], 25301, [101, 0, 50, 150, 0, 25000], 'empate de fracción: la que va primero'),
    ([100.40, 0, 0.40, 200.70, 0, 25000.50], 25302, [100, 0, 1, 201, 0, 25000], 'la de ₡0 con céntimos, después la de mayor fracción (seis partes)'),
    ([10.25, 20.25, 30.25, 40.25], 101, [11, 20, 30, 40], 'empate de cuatro, un colón'),
    ([10.25, 20.25, 30.25, 40.25], 102, [11, 21, 30, 40], 'empate de cuatro, dos colones'),
    ([5.99, 5.01], 11, [6, 5], 'T igual a la suma exacta'),
    ([12, 0, 7], 19, [12, 0, 7], 'enteros con ceros'),
    ([10.20, 20.30], 29, [10, 19], 'sobra un colón: se quita de la última'),
    ([0.60], 1, [1], 'una sola parte de céntimos'),
    ([149, 25001], 25151, [150, 25001], 'sin céntimos y falta un colón (el Por pagar de Tu mes): la primera'),
    ([100.50, 0.70, 99.70], 201, [100, 1, 100], 'k3: la de ₡0 con céntimos, después la de mayor fracción'),
]
for _v, _t, _e, _m in VECTORES:
    assert reparto(_v, _t) == _e, (_m, reparto(_v, _t), _e)   # la propia cuenta de la prueba


def money(n):
    return '₡' + f'{n:,}'


# ---------------------------------------------------------------- estados
D, P = T.deuda, T.pago
DEUDAS_P = {
    'p3':  [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1400.40), ('c', 'Tienda Cora', 80000)],
    'p3n': [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1400), ('c', 'Tienda Cora', 80000)],
    'p4':  [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1000.60), ('c', 'Tienda Cora', 500.70), ('e', 'Banco Eme', 80000)],
    'p4z': [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1000.40), ('c', 'Tienda Cora', 0.40), ('e', 'Banco Eme', 0.40)],
}
MONTO_P = {'p3': '51400.80', 'p3n': '52400', 'p4': '51501.50', 'p4z': '51001.20'}


def estado(v='p3', lang='es'):
    e = T._estado_base('base', lang)
    e['pro'] = {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}
    e.update(yearly=[], salary=900000, essentials=400000, payday=30, method='snowball', planDone=True)
    if v in DEUDAS_P:
        e['debts'] = [D(i, n, 'card', b, 5000 if b >= 5000 else 1, 10 + k, 30) for k, (i, n, b) in enumerate(DEUDAS_P[v])]
        e['budget'] = sum(d['min'] for d in e['debts']) + 10000
        e['payments'] = []
    elif v == 'k3':
        e['debts'] = [D('d1', 'Tarjeta Azul', 'card', 300000, 25000, 15, 42),
                      D('d2', 'Celular', 'cuotas', 1000, 100.50, 5, n=10),
                      D('d3', 'Tele', 'cuotas', 2000, 200.70, 10, n=10),
                      D('d4', 'Radio', 'cuotas', 3000, 300.30, 12, n=10)]
        e['payments'] = [P('k1', 'd2', '2026-10-05', 100.50), P('k2', 'd3', '2026-10-06', 0.70), P('k3', 'd4', '2026-10-07', 99.70)]
        e['budget'] = 25603
    elif v in ('k', 'kn'):
        cen = v == 'k'
        e['debts'] = [D('d1', 'Tarjeta Azul', 'card', 300000, 25000, 15, 42),
                      D('d2', 'Celular', 'cuotas', 1000, 100.50 if cen else 100, 5, n=10),
                      D('d3', 'Tele', 'cuotas', 2000, 200.50 if cen else 200, 10, n=10)]
        e['payments'] = [P('k1', 'd2', '2026-10-05', 100.50 if cen else 100), P('k2', 'd3', '2026-10-06', 50.50 if cen else 50)]
        e['budget'] = 25302 if cen else 25300
    else:
        raise KeyError(v)
    return e


if not hasattr(T, '_estado_base'):
    T._estado_base = T.estado
T.estado = estado   # Sesion.pagina lo busca en el módulo al abrir cada página


async def tx(pg, k, lang):
    return await pg.evaluate("([k,l])=>I18N[l][k]", [k, lang])


async def aviso_esperado(pg, lang, nombre, saldo, rest_t, partes):
    """extra_pass_n con {parts} = wi_part unidas con list_and (6aa.1), cada monto ya entero."""
    wi, la, tpl = await tx(pg, 'wi_part', lang), await tx(pg, 'list_and', lang), await tx(pg, 'extra_pass_n', lang)
    L = [wi.replace('{amount}', money(a)).replace('{name}', n) for n, a in partes]
    pa = L[0] if len(L) < 2 else la.replace('{a}', ', '.join(L[:-1])).replace('{b}', L[-1])
    return norm(tpl.replace('{name}', nombre).replace('{balance}', saldo).replace('{rest}', money(rest_t)).replace('{parts}', pa))


async def abrir_extra(pg, v, rid='b'):
    await hoja(pg, 'shExtra()')
    await pg.select_option('#xDebt', 'a'); await pg.wait_for_timeout(120)
    await pg.fill('#xAmt', MONTO_P[v]); await pg.wait_for_timeout(200)
    await pg.select_option('#xRest', rid); await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>({t:__V.N(document.getElementById('xPrev').innerText),rest:[...document.querySelectorAll('#xRest option')].map(o=>o.value),"
                             "sel:document.getElementById('xRest').value,btn:__V.N(document.getElementById('xBtn').innerText)})")


def partes_6aa(v, orden):
    """6aa.2: la elegida (a) su saldo; las demás en el orden dado (el campo primero), cada una hasta su saldo. Devuelve [(id, monto)] sin la elegida."""
    bal = {i: b for i, _, b in DEUDAS_P[v]}
    rem = cts(float(MONTO_P[v])) - cts(bal['a'])
    out = []
    for i in orden:
        if rem <= 0:
            break
        k = min(rem, cts(bal[i]))
        if k > 0:
            out.append((i, k / 100)); rem -= k
    assert rem <= 50, ('se pasa de todo', v, rem)
    return out


# ---------------------------------------------------------------- casos
async def c_regla(S, R):
    pg = await S.pagina('p3', caso='regla')
    hay = await pg.evaluate("()=>typeof fitRound==='function'")
    ok(R, 'existe_fitRound', hay)
    malos = []
    for v, t_, esp, m in VECTORES:
        got = await pg.evaluate("([v,t])=>typeof fitRound==='function'?fitRound(v,t):null", [v, t_]) if hay else None
        if got != esp:
            malos.append({'para': m, 'v': v, 'T': t_, 'esperado': esp, 'app': got})
    ok(R, 'fitRound_igual_al_oraculo', hay and not malos, malos[:6])


async def c_p074(S, R):
    for lang in ('es', 'en'):
        for v in ('p3', 'p4', 'p4z'):
            tg = f'{v}_{lang}'
            pg = await S.pagina(v, lang=lang, caso='p074')
            h = await abrir_extra(pg, v)
            nombres = {i: n for i, n, _ in DEUDAS_P[v]}
            # el orden en que la hoja nombra las partes (la del campo primero, después las demás como las pone la app): se lee del texto
            pos = sorted(((h['t'].find(nombres[i]), i) for i in nombres if i != 'a' and h['t'].find(nombres[i]) >= 0))
            orden = [i for _, i in pos]
            ok(R, f'campo_en_b_{tg}', h['sel'] == 'b' and orden[:1] == ['b'], {'hoja': h, 'orden': orden})
            P6 = partes_6aa(v, orden)
            rest_exacto = sum(cts(k) for _, k in P6) / 100
            rest_t = redondeo(rest_exacto)
            esp = reparto([k for _, k in P6], rest_t)
            texto = await aviso_esperado(pg, lang, nombres['a'], money(50000), rest_t, [(nombres[i], a) for (i, _), a in zip(P6, esp)])
            ok(R, f'aviso_{tg}', h['t'] == texto, {'visto': h['t'], 'esperado': texto})
            # lo que muestra la hoja, leído del texto: cada «₡N a Nombre» y el {rest}
            vistos = []
            for i, _ in P6:
                wi = (await tx(pg, 'wi_part', lang)).replace('{name}', nombres[i])
                pre, post = wi.split('{amount}')
                j = h['t'].find(post) if post else -1
                k = h['t'].rfind('₡', 0, j) if j >= 0 else -1
                vistos.append(cifra(h['t'][k:j]) if k >= 0 else None)
            ok(R, f'partes_suman_rest_{tg}', None not in vistos and sum(vistos) == rest_t and money(rest_t) in h['t'], {'partes': vistos, 'rest': rest_t})
            sin_cero = [x for x, (_, k) in zip(vistos, P6) if x == 0 and k > 0]
            if v != 'p4z':
                ok(R, f'ninguna_en_0_con_centimos_{tg}', not sin_cero, vistos)
            R[f'visto_{tg}'] = {'aviso': h['t'], 'partes_exactas': [k for _, k in P6], 'partes_mostradas': vistos, 'rest_mostrado': rest_t}


async def c_p074_igual(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('p3n', lang=lang, caso='p074-igual'); pr = await S.pagina('p3n', lang=lang, ref=True, caso='p074-igual')
        h, hr = await abrir_extra(pg, 'p3n'), await abrir_extra(pr, 'p3n')
        nombres = {i: n for i, n, _ in DEUDAS_P['p3n']}
        texto = await aviso_esperado(pg, lang, nombres['a'], money(50000), 2400, [(nombres['b'], 1400), (nombres['c'], 1000)])
        ok(R, f'igual_a_v7103_{lang}', h['t'] == hr['t'] and h['btn'] == hr['btn'], {'v7104': h, 'v7103': hr})
        ok(R, f'aviso_{lang}', h['t'] == texto, {'visto': h['t'], 'esperado': texto})


GUARDA_JS = """()=>({bal:S.debts.map(d=>[d.id,d.balance,d.cero===undefined?null:d.cero]),
  pays:S.payments.map(p=>({debt:p.debt,date:p.date,total:p.total,interest:p.interest,ins:p.ins,extra:!!p.extra,grp:p.grp||null,cero:p.cero===undefined?null:p.cero}))})"""


async def guardar(pg):
    await abrir_extra(pg, 'p3')
    await pg.click('#xBtn'); await pg.wait_for_timeout(1400)
    return await pg.evaluate(GUARDA_JS)


async def c_p074_guarda(S, R):
    pg = await S.pagina('p3', caso='p074-guarda'); pr = await S.pagina('p3', ref=True, caso='p074-guarda')
    antes = await pg.evaluate(GUARDA_JS)
    g, gr = await guardar(pg), await guardar(pr)
    esperado = [('a', 50000), ('b', 1400.40), ('c', 0.40)]
    pays = g['pays']
    grps = {p['grp'] for p in pays}
    ok(R, 'tres_partes_exactas', [(p['debt'], p['total']) for p in pays] == esperado
       and all(p['extra'] and p['interest'] == 0 and p['ins'] == 0 and p['date'] == HOY for p in pays) and len(grps) == 1 and None not in grps, pays)
    ok(R, 'saldos_exactos', g['bal'] == [['a', 0, None], ['b', 0, None], ['c', 79999.6, None]], g['bal'])
    sin_grp = lambda x: {'bal': x['bal'], 'pays': [{k: v for k, v in p.items() if k != 'grp'} for p in x['pays']]}
    ok(R, 'igual_que_v7103', sin_grp(g) == sin_grp(gr), {'v7104': g, 'v7103': gr})
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(700)
    await pg.click('[data-action=undo-pay]'); await pg.wait_for_timeout(400)
    await pg.click('#confirmYes'); await pg.wait_for_timeout(800)
    d = await pg.evaluate(GUARDA_JS)
    ok(R, 'deshacer_exacto', d == antes and d['bal'] == [['a', 50000, None], ['b', 1400.4, None], ['c', 80000, None]] and d['pays'] == [], {'despues': d, 'antes': antes})


HOJA_MES = """()=>{const h=document.getElementById('mpHero');return {big:__V.N(h.querySelector('.big').innerText),lineas:[...h.querySelectorAll('p')].map(p=>__V.N(p.innerText)),
  filas:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.dataset.id,done:r.classList.contains('done'),amt:__V.N(r.querySelector('.amt').innerText),sm:__V.N(r.querySelector('.mp-r small').innerText)}))}}"""
TU_MES = """(lab)=>[...document.querySelectorAll('#payOrder .row-btn')].map(r=>{const n=r.querySelector('.name').cloneNode(true),s=n.querySelector('small');const sm=s?__V.N(s.innerText):'';if(s)s.remove();
  return {lab:__V.N(n.textContent),sm,amt:__V.N(r.querySelector('.amt').innerText)}}).filter(x=>x.lab===lab)"""


async def leer_mes(pg, lang):
    await hoja(pg, 'shMonth()')
    m = await pg.evaluate(HOJA_MES)
    pagaste_k = norm(await tx(pg, 'pa_paid', lang))
    lin = [x for x in m['lineas'] if x.startswith(pagaste_k)]
    m['pagaste'] = cifra(lin[0][len(pagaste_k):]) if lin else None
    m['por_pagar'] = cifra(m['big'])
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(600)
    tm = await pg.evaluate(TU_MES, norm(await tx(pg, 'mn_o_debts', lang)))
    m['tu_mes'] = tm
    m['tu_mes_total'] = sum(abs(cifra(x['amt'])) for x in tm) if tm else None   # «−₡151»: las salidas de Tu mes llevan «−»
    await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(300)
    return m


def pagado_anotado(v):
    """Lo anotado este mes por deuda (pagos normales sembrados), sin redondear."""
    out = {}
    for p in estado(v)['payments']:
        if not p.get('extra') and p['date'].startswith(HOY[:7]) and p['date'] <= HOY:
            out[p['debt']] = out.get(p['debt'], 0) + cts(p['total'])
    return {k: x / 100 for k, x in out.items()}


def partes_tu_mes(tm, paid_k):
    pag = sum(abs(cifra(x['amt'])) for x in tm if x['sm'] == paid_k)
    return pag, sum(abs(cifra(x['amt'])) for x in tm if x['sm'] != paid_k)


async def c_k038(S, R):
    for v in ('k', 'k3', 'kn'):
        anot = pagado_anotado(v)
        for lang, tema in (('es', 'light'), ('en', 'dark'), ('es', 'dark'), ('en', 'light')):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, caso='k038'); pr = await S.pagina(v, lang=lang, tema=tema, ref=True, caso='k038')
            m, mr = await leer_mes(pg, lang), await leer_mes(pr, lang)
            paid_k = norm(await tx(pg, 'yv_row_paid', lang))
            tm_pag, tm_pend = partes_tu_mes(m['tu_mes'], paid_k)
            ids = [f['id'] for f in m['filas']]
            ok(R, f'control_filas_{tg}', ids == [f['id'] for f in mr['filas']] and len(ids) >= 3 and any(f['done'] for f in m['filas'])
               and any(not f['done'] and f['id'] in anot for f in m['filas']) and tm_pag > 0, {'v7104': m, 'v7103': mr})
            ok(R, f'tu_mes_igual_a_v7103_{tg}', m['tu_mes'] == mr['tu_mes'], {'v7104': m['tu_mes'], 'v7103': mr['tu_mes']})
            # el oráculo: lo pagado de cada fila (lo anotado) para sumar «Pagado» de Tu mes; lo que falta (filas pendientes de la v7.103) para su «Por pagar»
            pid = [i for i in ids if anot.get(i, 0) > 0]
            pend_ref = {f['id']: cifra(f['amt']) for f in mr['filas'] if not f['done']}
            lid = [i for i in ids if i in pend_ref]
            ep = dict(zip(pid, reparto([anot[i] for i in pid], tm_pag)))
            el = dict(zip(lid, reparto([pend_ref[i] for i in lid], tm_pend)))
            esp = [ep[f['id']] if f['done'] else el[f['id']] for f in m['filas']]
            vis = [cifra(f['amt']) for f in m['filas']]
            info = {'hoja': {'pagaste': m['pagaste'], 'por_pagar': m['por_pagar'], 'filas': list(zip(ids, vis))},
                    'tu_mes': {'pagado': tm_pag, 'por_pagar': tm_pend}, 'esperado_filas': list(zip(ids, esp)),
                    'v7103': {'pagaste': mr['pagaste'], 'por_pagar': mr['por_pagar'], 'filas': [(f['id'], cifra(f['amt'])) for f in mr['filas']]}}
            ok(R, f'pagaste_es_pagado_de_tu_mes_{tg}', m['pagaste'] == tm_pag, info)
            ok(R, f'por_pagar_es_el_de_tu_mes_{tg}', m['por_pagar'] == tm_pend, info)
            ok(R, f'filas_del_reparto_{tg}', vis == esp, info)
            ok(R, f'filas_suman_el_titular_{tg}', m['por_pagar'] == sum(x for x, f in zip(vis, m['filas']) if not f['done'])
               and m['pagaste'] == sum(x for x, f in zip(vis, m['filas']) if f['done']) + sum(ep[i] for i in pid if i in el), info)
            faltan = [(f['sm'], norm((await tx(pg, 'mp_left', lang)).replace('{amount}', f['amt']))) for f in m['filas'] if not f['done'] and f['id'] in anot]
            ok(R, f'faltan_dice_lo_de_su_fila_{tg}', faltan and all(a == b for a, b in faltan), faltan)
            if v == 'kn':
                ok(R, f'sin_centimos_igual_a_v7103_{tg}', {k: m[k] for k in ('big', 'lineas', 'filas', 'tu_mes')} == {k: mr[k] for k in ('big', 'lineas', 'filas', 'tu_mes')},
                   {'v7104': m, 'v7103': mr})
            if lang == 'es' and tema == 'light':
                R[f'visto_{v}'] = info


async def c_desborde(S, R):
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            tg = f'{tema}_{lang}'
            malos = []
            pg = await S.pagina('p3', W=320, H=568, tema=tema, lang=lang, caso='desborde')
            h = await abrir_extra(pg, 'p3')
            for nom in ('extra', 'mes'):
                if nom == 'mes':
                    pg = await S.pagina('k', W=320, H=568, tema=tema, lang=lang, caso='desborde')
                    await hoja(pg, 'shMonth()')
                # #sheetBody.scrollWidth no cuenta: el dibujo (.card-art) y las filas de .mp-row salen a propósito sobre el relleno de la hoja,
                # también en la v7.103. Cuenta lo que sale de la hoja (#sheet) o de la pantalla, y el texto cortado dentro de un elemento.
                d = await V(pg, 'desborde()')
                sw = await pg.evaluate("()=>({sw:document.documentElement.scrollWidth,W:innerWidth})")
                corte = await pg.evaluate("()=>[...document.querySelectorAll('#xPrev,#payList .mp-r,#payList .mp-n,#mpHero .big,#mpHero p')].filter(e=>e.offsetWidth>0&&e.scrollWidth>e.clientWidth+1).map(e=>e.id||e.className)")
                if d['sw'] > d['cw'] + 1 or d['out'] or sw['sw'] > sw['W'] + 1 or corte:
                    malos.append({'hoja': nom, 'd': d, 'pagina': sw, 'cortado': corte})
            ok(R, f'control_aviso_{tg}', '₡1,401' in h['t'], h)
            ok(R, f'320_{tg}', not malos, malos[:4])


CASOS = [('regla', c_regla), ('p074', c_p074), ('p074-igual', c_p074_igual), ('p074-guarda', c_p074_guarda), ('k038', c_k038),
         ('desborde', c_desborde), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    ref = html_ref()
    base, base_ref = T.servir_html(HTML), T.servir_html(ref)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base, base_ref)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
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
    print(json.dumps({'resumen': 'v7104centimos', 'html': HTML, 'ref_v7103': ref, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': T.LETRA,
                      'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
