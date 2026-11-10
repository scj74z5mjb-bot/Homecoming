"""v7112/por_que_paso4.py · punto 9 de la sección 3 de la Revisión del inventario K063 (7 nov): Armá tu plan, paso 4, el monto de la línea
del porqué (`.wz-why`) no tenía una prueba en verde que pudiera fallar (el mutante M27, «+₡1» en `wz4_why_then_aval`, vivía en k063test).

Lo que dice el spec:
  · F4 (Camino C): el paso 4 propone una deuda «con una línea de porqué en plata y comparada» («Te ahorra ₡404,354 de intereses frente a
    empezar por la más pequeña»); nunca dice un ahorro que no existe. Cuando los dos órdenes empiezan por la misma deuda y se separan
    después (6l, frases «Después de {prev}…» y «Con los meses otra queda más pequeña…»), el monto es lo mismo: lo que cambian los intereses
    de todo el plan entre seguir un orden y el otro. «Casi igual»: menos de una hora de tu trabajo (sin salario, menos de ₡1,000).
  · La regla de las 40 horas (6e7 B): con salario, si la diferencia es de menos de 40 horas de trabajo, la frase de la bola de nieve dice
    «menos de una semana de tu trabajo».
  · 6l T6: todo monto con money() (unidades enteras, mitades hacia arriba, «,» de miles), también en dólares.
Lo esperado: el texto entero de `.wz-why` = la frase del diccionario (texto; si los dos empiezan por la misma, precedida de
`wz4_why_first`, «Es la más pequeña y la que cobra más intereses.», 6l) con {prev}, {next}, {m} y {amount}, donde amount =
money(|intereses con la bola de nieve − intereses con la avalancha|) y m = los meses hasta que la primera queda en cero, los dos calculados
con _motor_propio.py (el motor escrito desde el spec §3, en céntimos). Qué frase toca se fija en cada caso (por diseño) y un control con
el mismo motor comprueba la premisa: por qué deuda empieza cada orden, cuál sigue, el signo de la diferencia y las horas.
El orden que se mira es el que ya tenías (S.method, con el plan armado: 6e7 A).

Casos (SOLO=id,id):
  then_aval_crc   ES, día, 390, avalancha, ₡: las dos empiezan por «Tarjeta chica» (la más pequeña y la más cara); después la avalancha
                  sigue por «Préstamo grande» → wz4_why_then_aval («Después de {prev}, seguir por {next} te ahorra {amount}…»)
  then_aval_usd   EN, noche, 320, avalancha, $: lo mismo en dólares; la diferencia es de $194.89 → «$195» (hacia abajo sería $194)
  then_snow       ES, noche, 440, bola de nieve, salario 900,000: 18 h → wz4_why_then_snow (con «menos de una semana de tu trabajo»)
  then_snow_costs EN, día, 390, bola de nieve, salario 300,000: 53 h → wz4_why_then_snow_costs
  aval            ES, día, 390, avalancha: empiezan distinto («Tarjeta cara» y «Préstamo chico») → wz4_why_aval con {apr} y {amount}
  snow            EN, noche, 320, bola de nieve, el mismo estado → wz4_why_snow con {m} (meses hasta la primera en cero) y {amount}
  gen_aval        ES, día, 390, avalancha: empiezan por la misma y se separan con ella viva → wz4_why_gen_aval
  gen_snow        EN, día, 440, bola de nieve, el mismo estado → wz4_why_gen_snow
No encontré (6,000 estados al azar con 3 deudas) uno donde los dos empiecen igual y la bola de nieve sea la más barata
(wz4_why_then_snow_cheaper): no se prueba.

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 240984a6, Chromium 1243):
  | mutante (antes → después)                                                                         | resultado (claves en false)        |
  | M27: `t('wz4_why_then_aval',{prev:p,next,amount:money(diff)})` → `money(diff+1)`                  | then_aval_crc, then_aval_usd       |
  | M27b: `rest=t('wz4_why_then_snow',{prev:p,amount:money(diff)})` → `money(diff+1)`                 | then_snow                          |
  | M27c: el mismo de M27 con `money(Math.floor(diff))` (hacia abajo)                                  | then_aval_usd ($194.89 → «$194»)   |
  | M27d: `const amount=money(Math.abs(diff))` → `money(Math.abs(diff)+1)` (frases «Con los meses…») | gen_aval, gen_snow                 |
  | M27f: `t(K('wz4_why_snow'),{m,amount:money(diff)})` → `money(diff-1)`                             | snow                               |
  | M27g: `t(KA('wz4_why_aval'),{apr,amount:money(diff)})` → `money(diff+1)`                          | aval                               |
  | M27h: `rest=t('wz4_why_then_snow_costs',{prev:p,amount:money(diff)})` → `money(diff+1)`           | then_snow_costs                    |
  | v7.113 (6bl.3): `calN(p)` → `calN(p)+1` en `wizWhy` (un mes de más) o la v7.112 (N = meses del plan)       | snow                               |
  Cada mutante deja en verde los demás casos (y el control).
Con la v7.112 sin cambio pasa. Solo Chromium; no comprobado en iPhone.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/por_que_paso4.py          APP=/ruta/copia/index.html python v7112/por_que_paso4.py          SOLO=then_aval_usd
"""
import asyncio, os, sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k063cifras import (deuda, estado, c, money, hacia_arriba, norm, ok, llenar, I18N, JS_PASO, correr)  # noqa: E402
from _motor_propio import plan  # noqa: E402

# las tres de siempre: la primera es la más pequeña y la más cara; después, la bola de nieve sigue por la media y la avalancha por la grande
TRES = [deuda('a', 'Tarjeta chica', 150000.40, 7500.35, 10, apr=52), deuda('b', 'Tarjeta media', 400000.60, 16000.45, 15, apr=18),
        deuda('k', 'Préstamo grande', 1800000.25, 54000.30, 20, type='loan', apr=36)]
TRES_USD = [deuda('a', 'Visa', 300.40, 15.35, 10, apr=52), deuda('b', 'Master', 800.60, 32.45, 15, apr=18),
            deuda('k', 'Car loan', 3600.25, 108.30, 20, type='loan', apr=36)]
# empiezan distinto: la más pequeña (Préstamo chico, 24 %) no es la más cara (Tarjeta cara, 45 %)
DIST = [deuda('m', 'Préstamo moto', 1370000.83, 27400.70, 5, type='loan', apr=0), deuda('p', 'Préstamo chico', 280000.64, 5600.12, 12, type='loan', apr=24),
        deuda('t', 'Tarjeta cara', 310000.11, 6200.72, 18, apr=45)]
# empiezan por la misma (Tarjeta cara: la más pequeña y la más cara) y se separan con ella viva (otra queda más pequeña)
GEN = [deuda('s', 'Tarjeta sin interés', 840000.13, 42000.82, 6, apr=0), deuda('h', 'Préstamo casa', 1960000.65, 58801.00, 14, type='loan', apr=36),
       deuda('t', 'Tarjeta cara', 550000.97, 16500.95, 22, apr=45)]


def mins(debts):
    return sum(hacia_arriba(c(d['min'])) for d in debts)


#        id                 deudas     pago al mes            orden        salario  cur  lang  tema    W    frase esperada
CASOS_P4 = [
    ('then_aval_crc',   TRES,     mins(TRES) + 60000,     'avalanche', 900000, '₡', 'es', 'light', 390, 'wz4_why_then_aval'),
    ('then_aval_usd',   TRES_USD, mins(TRES_USD) + 60,    'avalanche', 2000,   '$', 'en', 'dark',  320, 'wz4_why_then_aval'),
    ('then_snow',       TRES,     mins(TRES) + 60000,     'snowball',  900000, '₡', 'es', 'dark',  440, 'wz4_why_then_snow'),
    ('then_snow_costs', TRES,     mins(TRES) + 60000,     'snowball',  300000, '₡', 'en', 'light', 390, 'wz4_why_then_snow_costs'),
    ('aval',            DIST,     69203,                  'avalanche', 900000, '₡', 'es', 'light', 390, 'wz4_why_aval'),
    ('snow',            DIST,     69203,                  'snowball',  900000, '₡', 'en', 'dark',  320, 'wz4_why_snow'),
    ('gen_aval',        GEN,      127303,                 'avalanche', 900000, '₡', 'es', 'light', 390, 'wz4_why_gen_aval'),
    ('gen_snow',        GEN,      127303,                 'snowball',  900000, '₡', 'en', 'light', 440, 'wz4_why_gen_snow'),
]


def cuentas(debts, pago, metodo, salario, horas=173):
    """del motor propio: los dos planes, la diferencia de intereses (céntimos), las horas (al entero, mitades hacia arriba), por cuál
    empieza cada orden, el primer mes en que lo de más va distinto y a qué deuda va ese mes con cada orden."""
    A, S = plan(debts, pago, 'avalanche'), plan(debts, pago, 'snowball')
    diff = S['interes'] - A['interes']
    dh = int((Fraction(abs(diff), 100) / (Fraction(salario) / horas) + Fraction(1, 2)) // 1) * (1 if diff >= 0 else -1)
    mio, otro = (A, S) if metodo == 'avalanche' else (S, A)
    g = lambda h, j: h[j] if j < len(h) else []
    d = next((j for j in range(max(len(A['hits']), len(S['hits']))) if g(A['hits'], j) != g(S['hits'], j)), None)
    return {'A': A, 'S': S, 'mio': mio, 'diff': diff, 'dh': dh, 'pri_mio': mio['hits'][0][0], 'pri_otro': otro['hits'][0][0], 'sep': d,
            'sig_mio': g(mio['hits'], d), 'sig_otro': g(otro['hits'], d)}


def esperado(I, clave, debts, K, cur):
    me = debts[K['pri_mio']]
    amount = money(abs(K['diff']), cur)
    v = {'amount': amount}
    if clave.startswith('wz4_why_then'):
        P = K['sig_mio']; O = K['sig_otro']
        n = 0
        while n < min(len(P), len(O)) and P[n] == O[n]:
            n += 1
        v['prev'] = debts[P[n - 1]]['name'] if n else me['name']
        v['next'] = debts[P[n]]['name']
    if clave in ('wz4_why_aval',):
        v['apr'] = str(me['apr'])
    if clave in ('wz4_why_snow', 'wz4_why_snow_costs'):
        # v7.113 · spec 6bl.3: «la ves en cero {m}» con {m} = meses de calendario hasta esa fecha (N = meses del plan − 1, sin pagos este mes):
        # «este mes» con 0, «en 1 mes» con 1 y «en N meses» con 2 o más. Antes (v7.112) era «{n} meses» con N = meses del plan.
        n = max(K['mio']['fin'][me['id']] - 1, 0)
        v['m'] = I['tl_now'] if n == 0 else llenar(I['tl_in'], time=I['month_one'] if n == 1 else llenar(I['wi_months'], n=n))
    rest = llenar(I[clave], **v)
    if clave.startswith(('wz4_why_then', 'wz4_why_gen')):
        # 6l: cuando los dos órdenes empiezan por la misma deuda van dos frases enteras del diccionario: la primera dice por qué es ella
        # (aquí, a la vista la más pequeña y la más cara: wz4_why_first) y la segunda qué pasa después
        return I['wz4_why_first'] + ' ' + rest
    return rest


def premisa(clave, K):
    """lo que tiene que pasar en el motor propio para que esa frase sea la que corresponde (spec F4 y 6l)."""
    igual = K['pri_mio'] == K['pri_otro']
    if clave in ('wz4_why_aval', 'wz4_why_snow'):
        return not igual and K['diff'] > 0 and 1 <= K['dh'] < 40
    me_id = K['_debts'][K['pri_mio']]['id']
    en_cero = K['sep'] is not None and K['A']['fin'][me_id] <= K['sep'] + 1 and K['S']['fin'][me_id] <= K['sep'] + 1   # con los dos, al separarse
    if clave.startswith('wz4_why_then'):
        base = igual and en_cero and K['diff'] > 0 and K['dh'] >= 1
        return base and (K['dh'] >= 40 if clave.endswith('_costs') else (K['dh'] < 40 if clave == 'wz4_why_then_snow' else True))
    if clave.startswith('wz4_why_gen'):
        return igual and K['sep'] is not None and not en_cero and K['diff'] > 0 and 1 <= K['dh'] < 40
    return False


async def un_caso(N, R, caso):
    tg, debts, pago, metodo, salario, cur, lang, tema, W, clave = caso
    K = cuentas(debts, pago, metodo, salario); K['_debts'] = debts
    ok(R, f'{tg}_premisa', premisa(clave, K), {'diff': K['diff'], 'dh': K['dh'], 'empieza': [K['pri_mio'], K['pri_otro']], 'sep': K['sep'],
                                               'sig': [K['sig_mio'], K['sig_otro']]})
    e = estado(debts, pago, lang, tema, cur, method=metodo, salary=salario)
    pg = await N.abrir(e, W, caso=tg)
    I = await I18N(pg, lang)
    st = await pg.evaluate(JS_PASO, 4); await pg.wait_for_timeout(450)
    x = await pg.evaluate("()=>{const w=document.querySelector('.wiz .wz-why');return w?w.innerText:null}")
    esp = esperado(I, clave, debts, K, cur)
    ok(R, f'{tg}_por_que', st == 4 and norm(x) == norm(esp), {'paso': st, 'visto': x, 'esperado': esp, 'diferencia_centimos': K['diff']})


def _hace(caso):
    async def f(N, R):
        await un_caso(N, R, caso)
    return f


async def c_control(N, R):
    """el motor propio (spec §3) en un caso de una deuda que se cuenta a mano: ₡100,000 al 12 % (1 % al mes) pagando ₡60,000:
    mes 1, interés ₡1,000 (queda ₡41,000); mes 2, interés ₡410 y la paga (₡41,410): intereses ₡1,410, 2 meses."""
    p = plan([deuda('x', 'X', 100000, 1000, 1, apr=12)], 60000, 'snowball')
    ok(R, 'control_motor', p['ok'] and p['interes'] == 141000 and p['meses'] == 2, p)
    ok(R, 'control_money', money(19489, '$') == '$195' and money(9145717) == '₡91,457' and money(50) == '₡1', None)


CASOS = [('control', c_control)] + [(x[0], _hace(x)) for x in CASOS_P4]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'por_que_paso4'))
