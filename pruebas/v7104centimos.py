"""v7104centimos.py · spec 6bd.3 (P074 y K038): con céntimos, las partes que se muestran suman el total que se muestra.

Regla 12: la escribió un agente que NO construyó la v7.104, desde el texto de 6bd.3, 6aa y 6ba.7. Usa la armazón de v7101test.py (estado sembrado
en localStorage, reloj fijo 28 oct 2026 10:00 en Costa Rica, Chromium, un JSON por caso, assert al final).

El oráculo NO sale de la app: `reparto()` es la regla de 6bd.3 escrita aquí, en céntimos enteros (parte entera de cada parte; los colones que faltan
para llegar a T, de a uno: primero a las que mostrarían ₡0 teniendo céntimos, después a las de mayor fracción, en empate la que va primero; si sobran,
se quitan de a uno desde la última). Las partes del pago extra salen de 6aa.2 (la elegida, su saldo; la del campo hasta su saldo; las demás en el orden
que muestra la hoja). Los textos se arman con las claves del diccionario (extra_pass_n, wi_part, list_and), no con el código de la hoja.

Casos (SOLO=id,id):
  regla        la función fitRound(v,T) que nombra el spec da lo mismo que reparto() en 17 vectores (el ejemplo de P074, empates, partes de ₡0 con
               céntimos, más partes de céntimos que colones, sin céntimos igual a la parte entera, colones de más, y A3 de la revisión 2:
               ₡38,800.70 y ₡32,010.70 empatan en céntimos enteros, la primera gana)
  p074         «Anotar un pago extra» (shExtra), ES y EN; {rest} es lo que se anota en las otras deudas (6bd.3, revisión 2):
               · p3: el ejemplo del spec (A ₡50,000; B ₡1,400.40; C ₡80,000; monto ₡51,400.80 → «los otros ₡1,401 … ₡1,400 a B y ₡1 a C»);
               · p4: cuatro deudas (B ₡1,000.60, C ₡500.70, D ₡80,000; monto ₡51,501.50);
               · p4z: más partes de céntimos que colones (C y D de ₡0.40);
               · a3 (A3): B ₡38,800.70 y C ₡32,010.70, monto ₡120,811.40 → ₡38,801 a B y ₡32,010 a C;
               · a4 (A4): B ₡1,000 y C ₡500, monto ₡51,500.50 (₡0.50 no se anota) → «los otros ₡1,500 … ₡1,000 a B y ₡500 a C», no «₡1,001»;
               · p2: dos deudas (extra_pass), B ₡1,000.30, monto ₡51,000.70 (₡0.40 no se anota) → «los otros ₡1,000», no «₡1,001».
               El texto entero igual al armado aquí; las partes mostradas suman el {rest} mostrado; ninguna en ₡0 con céntimos si hay colones para
               dárselos; una parte en colones enteros dice ese monto (no más de lo que la deuda debe)
  p074-igual   sin céntimos (B ₡1,400, monto ₡52,400): el aviso es el mismo de la v7.103, letra por letra, ES y EN
  p074-guarda  lo que se guarda al confirmar es exacto (₡50,000 + ₡1,400.40 + ₡0.40, mismo grp, extra) y es lo mismo que guarda la v7.103;
               «Deshacer el último pago» deja los tres saldos exactos y quita las tres partes
  k038         K038 salió de la v7.104 (6bd.3, 9d5209e6) y vuelve con la propuesta 6bg: «Pagos de este mes» (shMonth) igual a la v7.103, letra
               por letra, y Tu mes con los dos números de la hoja («Pagado ✓» = «Pagaste», «Por pagar» = «Por pagar»), ES y EN, día y noche,
               en tres estados: «k» (cuotas de ₡100.50 pagada y ₡200.50 con ₡50.50), «k3» (₡100.50 pagada, ₡0.70 y ₡99.70 a medias) y «kn»
               (sin céntimos: Tu mes también igual a la v7.103)
  desborde     a 320 × 568, día y noche, ES y EN: nada fuera de la hoja ni de la pantalla, y ni el aviso ni los montos cortados, en «Anotar un pago
               extra» con el aviso del ejemplo y en «Pagos de este mes»
  consola      sin errores de consola ni de página

Historia de k038: la hoja dice «Pagaste ₡152» (₡101 + ₡51, redondeado por deuda) y Tu mes «Pagado ✓ −₡151» (₡151, redondeado una vez). Se probó
igualarlos (7600732c, 5673aa5b) y la revisión 2 encontró que rompía el mes ya pagado; vuelve a Wilmer. Mientras tanto la hoja es la de la v7.103.
Propuesta 6bg (proto/k038): la hoja sigue igual y Tu mes toma sus dos números («Pagado ✓ −₡152», «Por pagar −₡25,150» en «k»).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7104centimos.py                              (la app de ../app)
  V7104C_HTML=/ruta/index.html python v7104centimos.py  (otra versión; o el primer argumento)
  V7103_REF=/ruta/index.html  (la v7.103 para comparar; si no, `git show f08eda38:app/index.html`)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7104centimos.py
Falla con la v7.103 (regla, p074) y con 5673aa5b (regla: A3; p074: a3, a4, p2; k038). No comprobado en iPhone (letra SF Pro) ni en WebKit.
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
    ([149, 25001], 25151, [150, 25001], 'sin céntimos y falta un colón: la primera'),
    ([100.50, 0.70, 99.70], 201, [100, 1, 100], 'la de ₡0 con céntimos, después la de mayor fracción'),
    ([38800.70, 32010.70], 70811, [38801, 32010], 'A3: fracciones en céntimos enteros, empate: la primera'),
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
    'a3':  [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 38800.70), ('c', 'Tienda Cora', 32010.70)],
    'a4':  [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1000), ('c', 'Tienda Cora', 500)],
    'p2':  [('a', 'Tarjeta Azul', 50000), ('b', 'Préstamo Beto', 1000.30)],
}
MONTO_P = {'p3': '51400.80', 'p3n': '52400', 'p4': '51501.50', 'p4z': '51001.20', 'a3': '120811.40', 'a4': '51500.50', 'p2': '51000.70'}
# lo que el spec dice a mano para la revisión 2 (además del oráculo): (rest mostrado, {id: parte mostrada})
A_MANO = {'a3': (70811, {'b': 38801, 'c': 32010}), 'a4': (1500, {'b': 1000, 'c': 500}), 'p2': (1000, {'b': 1000})}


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
    """extra_pass_n con {parts} = wi_part unidas con list_and (6aa.1), cada monto ya entero; con una sola otra deuda, extra_pass con {next}."""
    if len(partes) == 1:
        tpl = await tx(pg, 'extra_pass', lang)
        return norm(tpl.replace('{name}', nombre).replace('{balance}', saldo).replace('{rest}', money(rest_t)).replace('{next}', partes[0][0]))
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
        for v in ('p3', 'p4', 'p4z', 'a3', 'a4', 'p2'):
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
            for i, _ in (P6 if len(P6) > 1 else []):
                wi = (await tx(pg, 'wi_part', lang)).replace('{name}', nombres[i])
                pre, post = wi.split('{amount}')
                j = h['t'].find(post) if post else -1
                k = h['t'].rfind('₡', 0, j) if j >= 0 else -1
                vistos.append(cifra(h['t'][k:j]) if k >= 0 else None)
            if len(P6) == 1:
                vistos = [cifra(h['t'][h['t'].find(money(rest_t)):])] if money(rest_t) in h['t'] else [None]
            ok(R, f'partes_suman_rest_{tg}', None not in vistos and sum(vistos) == rest_t and money(rest_t) in h['t'], {'partes': vistos, 'rest': rest_t})
            enteras = [(i, x) for x, (i, k) in zip(vistos, P6) if cts(k) % 100 == 0 and x != round(k)]
            ok(R, f'parte_entera_dice_su_monto_{tg}', not enteras, {'distintas': enteras, 'partes_exactas': P6})
            if v in A_MANO:
                rt, por = A_MANO[v]
                ok(R, f'como_dice_el_spec_{tg}', rest_t == rt and dict(zip([i for i, _ in P6], vistos)) == por, {'rest': rest_t, 'partes': dict(zip([i for i, _ in P6], vistos)), 'spec': A_MANO[v], 'aviso': h['t']})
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


async def c_k038(S, R):
    """K038 salió de la v7.104 (6bd.3) y vuelve con la propuesta 6bg: la hoja «Pagos de este mes» sigue igual a la v7.103, letra por letra; Tu mes
    parte «Tus deudas» con los dos números de la hoja («Pagado ✓» = «Pagaste», «Por pagar» = «Por pagar»). Sin céntimos («kn»), Tu mes también igual
    a la v7.103. (Antes de 6bg este caso pedía Tu mes igual a la v7.103 también con céntimos; 6bg lo cambia a propósito.)"""
    hoja_k = ('big', 'lineas', 'filas', 'pagaste', 'por_pagar')
    for v in ('k', 'k3', 'kn'):
        for lang, tema in (('es', 'light'), ('en', 'dark'), ('es', 'dark'), ('en', 'light')):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, caso='k038'); pr = await S.pagina(v, lang=lang, tema=tema, ref=True, caso='k038')
            m, mr = await leer_mes(pg, lang), await leer_mes(pr, lang)
            ok(R, f'control_filas_{tg}', len(m['filas']) >= 3 and any(f['done'] for f in m['filas']) and any(not f['done'] for f in m['filas']) and m['tu_mes'], m)
            ok(R, f'hoja_igual_a_v7103_{tg}', {k: m[k] for k in hoja_k} == {k: mr[k] for k in hoja_k}, {'v7104': m, 'v7103': mr})
            tm = [abs(cifra(x['amt'])) for x in m['tu_mes']]
            ok(R, f'tu_mes_igual_a_la_hoja_{tg}', tm == [m['pagaste'], m['por_pagar']], {'tu_mes': m['tu_mes'], 'hoja': [m['pagaste'], m['por_pagar']]})
            if v == 'kn':
                ok(R, f'tu_mes_igual_a_v7103_sin_centimos_{tg}', m['tu_mes'] == mr['tu_mes'], {'v7104': m['tu_mes'], 'v7103': mr['tu_mes']})
            if lang == 'es' and tema == 'light':
                R[f'visto_{v}'] = {'pagaste': m['pagaste'], 'por_pagar': m['por_pagar'], 'filas': [(f['id'], f['amt']) for f in m['filas']], 'tu_mes': m['tu_mes']}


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
