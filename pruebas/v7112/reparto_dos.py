"""v7112/reparto_dos.py · punto 10 de la sección 3 de la Revisión del inventario K063 (7 nov): el reparto del mes cuando DOS filas reciben
lo de más el mismo mes (la meta queda en cero y lo que sobra pasa a la siguiente). El mutante M17 (`Math.floor(x+1e-9)` → `Math.round(x)` en
las partes de monthSplit) vivía; la Revisión lo llamó «casi equivalente».

Lo que dice el spec:
  · 151 (invariante 1): en pantalla, unidades enteras y la suma exacta: cada fila es su parte hacia abajo y las unidades que faltan para
    llegar al pago del mes van a las de mayor resto (las de más céntimos).
  · 157 y 166: lo de más va a la meta y, si queda en cero, a la siguiente en el mismo mes.
  · 6bh.3 (K064, v7.109): ninguna fila baja de lo que cobra el banco (c: póliza y mínimo, sin pasar de lo que se debe; con el interés del
    mes) redondeado hacia arriba; una deuda que termina este mes nunca baja de lo que falta para terminarla, hacia arriba. El colón que
    falta sale de la que recibe lo de más y no termina (la de más «lo de más» primero); si no hay, el total sube.
Lo esperado: reparto() de aquí, con el mes 1 de _motor_propio.py (spec §3, en céntimos). Se mira en tres lugares que muestran esas partes:
«Pagos de este mes» (#payList, por deuda), las filas del paso 5 de Armá tu plan (.wz-rows) y el monto grande de «Tu próximo pago» en Hoy
(la deuda con el día de pago más cercano desde hoy, 28 oct).

Casos (SOLO=id,id):
  colones1   ES, día, 390: la meta (Préstamo chico, 18 %) termina con ₡144,130.76; lo que sobra va a Tarjeta (₡95,831.77); los dos con
             .76/.77 de céntimos; el Préstamo grande paga su mínimo ₡16,320.47
  dolares    EN, noche, 320, $: tres préstamos al 24 %; las TRES reciben lo de más: terminan «Small loan» ($96.50) y «Mid loan»
             ($612.68) y lo que sobra va a «Big loan» ($634.82)
  colones2   ES, noche, 440: termina «Préstamo carro» (₡333,000.67) y lo que sobra va al Préstamo casa (36 %, ₡287,091.73);
             la tarjeta paga su mínimo ₡288,800.60
  equivalencia  M17 frente a la app (ver abajo): 3,000 estados al azar, sin diferencias; y el control de que la comparación sí ve una
             diferencia cuando hay una (con la regla de la que termina quitada, M17 cambia el reparto)

Por qué M17 no cambia nada que se vea (equivalencia demostrada):
  En el mes 1 el motor da lo de más a la meta hasta dejarla en cero y sigue con la siguiente; se detiene cuando se acaba. Entonces a lo
  sumo UNA fila recibe lo de más sin terminar este mes. Las demás filas tienen su piso igual a su parte hacia arriba: la que termina, por
  6bh.3 (lo que falta para terminarla, hacia arriba, lo[i] = ceil(a[i])); la que solo paga lo que cobra el banco, porque su parte es c
  (lo[i] = ceil(c[i]) = ceil(a[i])). Para esas, max(floor(a), lo) = max(round(a), lo) = ceil(a): M17 no las toca. Queda una sola fila
  libre, que en los dos casos termina en max(su piso, round(Σa) − Σ las demás), porque el ajuste (left > 0 o left < 0) solo puede moverla
  a ella: con floor le suma a lo sumo 1 (round(Σa) − Σceil − floor(a_libre) ≤ 1) y con round le resta lo que sobra hasta su piso. Sin esa
  fila libre, todas están en su piso y tampoco cambia. Todos los lugares que muestran partes (Hoy, «Pagos de este mes», Tu plan, paso 4
  y 5, Tu mes, quincena) las toman de monthSplit, donde vive la única copia de esa línea. Por eso ningún estado visible distingue M17,
  y ninguna prueba de cifras puede matarlo sin mirar adentro. El caso «equivalencia» lo comprueba con 3,000 estados al azar (colones y
  dólares, céntimos, tarjetas, préstamos, compras a cuotas, póliza, la deuda de la bienvenida, interés anotado del mes, los dos órdenes):
  monthSplit da las mismas partes con la app y con M17. Si un cambio futuro deja dos filas libres, ese caso se pone rojo y avisa.

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 240984a6, Chromium 1243):
  | mutante (antes → después)                                                                   | resultado (claves en false)                  |
  | M17: `r=a.map((x,i)=>Math.max(Math.floor(x+1e-9),lo[i]))` → `Math.round(x)`                | pasa todo: equivalente (arriba el porqué; 0 diferencias en 3,000 estados, 572 con dos filas o más de lo de más) |
  | M17b: `cl[i]?Math.ceil(a[i]-1e-9):0` → `0` (la que termina puede bajar de lo que falta)     | falla: colones1, dolares, colones2 (Hoy, «Pagos de este mes», paso 5) y equivalencia (139 diferencias) |
  | M17c: M17b y M17 juntos (sin esa regla, redondear sí se ve)                                 | falla: lo mismo que M17b                      |
  | M17d: `lo=c.map((x,i)=>Math.max(Math.ceil(x-1e-9),` → `Math.max(Math.floor(x+1e-9),`        | falla: colones1, colones2 (la fila del mínimo con céntimos) y equivalencia (306) |
Con la v7.112 sin cambio pasa. Solo Chromium; no comprobado en iPhone.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/reparto_dos.py          APP=/ruta/copia/index.html python v7112/reparto_dos.py          SOLO=equivalencia   EQ_N=3000
"""
import asyncio, json, os, random, sys, tempfile, shutil, atexit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _k063cifras as K  # noqa: E402
from _k063cifras import (deuda, estado, c, unidades, money, hacia_arriba, norm, ok, hoja, JS_PASO, correr)  # noqa: E402
from _motor_propio import plan  # noqa: E402

EQ_N = int(os.environ.get('EQ_N', '3000'))
M17_ANTES = 'r=a.map((x,i)=>Math.max(Math.floor(x+1e-9),lo[i]))'
M17_DESPUES = 'r=a.map((x,i)=>Math.max(Math.round(x),lo[i]))'
SIN_CL_ANTES = 'cl[i]?Math.ceil(a[i]-1e-9):0'
SIN_CL_DESPUES = '0'


def reparto(debts, pago, metodo='snowball'):
    """las filas del mes en unidades enteras: spec 151 (hacia abajo + mayor resto, suma exacta) y 6bh.3 (pisos y de dónde sale el colón)."""
    P = plan(debts, pago, metodo); a, cc = P['a'], P['cc']; n = len(a)
    termina = [a[i] > 0 and P['fin'].get(debts[i]['id']) == 1 for i in range(n)]
    total = unidades(sum(a))
    r = [x // 100 for x in a]
    falta = total - sum(r)
    o = sorted([i for i in range(n) if a[i] > 0], key=lambda i: (-(a[i] % 100), i))
    assert not (0 < falta < len(o)) or a[o[falta - 1]] % 100 != a[o[falta]] % 100, 'empate de restos: el caso no decide'
    for i in o[:falta]:
        r[i] += 1
    piso = [hacia_arriba(a[i] if termina[i] else cc[i]) if a[i] > 0 else 0 for i in range(n)]
    for i in range(n):
        while r[i] < piso[i]:
            r[i] += 1
            dan = sorted([j for j in range(n) if j != i and not termina[j] and a[j] - cc[j] > 0 and r[j] - 1 >= piso[j]],
                         key=lambda j: (-(a[j] - cc[j]), j))
            if dan:
                r[dan[0]] -= 1
    return r, P


#        id           deudas                                                                                     pago     cur  lang  tema   W
COLONES1 = [deuda('t', 'Tarjeta', 254000.82, 12700.33, 30), deuda('p', 'Préstamo chico', 142000.75, 4260.22, 5, type='loan', apr=18),
            deuda('g', 'Préstamo grande', 544000.11, 16320.47, 12, type='loan', apr=24)]
DOLARES = [deuda('b', 'Big loan', 5434.98, 544.02, 3, type='loan', apr=24), deuda('m', 'Mid loan', 600.67, 30.31, 8, type='loan', apr=24),
           deuda('s', 'Small loan', 94.61, 9.64, 15, type='loan', apr=24)]
COLONES2 = [deuda('t', 'Tarjeta', 2888000.91, 288800.60, 2), deuda('c', 'Préstamo carro', 333000.67, 9990.38, 9, type='loan'),
            deuda('h', 'Préstamo casa', 2171000.69, 217100.58, 30, type='loan', apr=36)]
CASOS_R = [('colones1', COLONES1, 256283, '₡', 'es', 'light', 390), ('dolares', DOLARES, 1344, '$', 'en', 'dark', 320),
           ('colones2', COLONES2, 908893, '₡', 'es', 'dark', 440)]


def proxima(debts):
    """«Tu próximo pago» (Hoy A, como k063test k1): la primera deuda sin pagar este mes por día de pago (aunque el día ya pasó)."""
    return min([d for d in debts if d['balance'] > 0], key=lambda d: d['due'])


async def un_caso(N, R, caso):
    tg, debts, pago, cur, lang, tema, W = caso
    esp, P = reparto(debts, pago)
    a, cc = P['a'], P['cc']
    mas = [i for i in range(len(a)) if a[i] > cc[i]]
    # la premisa: dos filas o más reciben lo de más, alguna termina este mes, y todas esas traen .50 o más de céntimos (lo que pidió la Revisión)
    ok(R, f'{tg}_premisa', len(mas) >= 2 and any(P['fin'].get(debts[i]['id']) == 1 for i in mas) and all(a[i] % 100 >= 50 for i in mas),
       {'a': a, 'c': cc, 'fin': P['fin']})
    pg = await N.abrir(estado(debts, pago, lang, tema, cur), W, caso=tg)
    # Hoy › «Tu próximo pago»
    nx = proxima(debts)
    x = await pg.evaluate("()=>{const f=document.querySelector('.focus-card');if(!f)return null;const b=f.querySelector('.big'),l=f.querySelector('.linea');"
                          "return {big:b&&b.innerText,linea:l&&l.innerText}}")
    e_nx = money(100 * esp[debts.index(nx)], cur)
    ok(R, f'{tg}_hoy_proximo', x and norm(x['big']) == e_nx and nx['name'] in norm(x['linea']), {'visto': x, 'esperado': e_nx, 'deuda': nx['name']})
    # «Pagos de este mes»
    await hoja(pg, 'shMonth()')
    filas = await pg.evaluate("()=>Array.from(document.querySelectorAll('#payList .mp-row')).map(r=>({id:r.dataset.id,amt:r.querySelector('.amt').innerText}))")
    vistos = {f['id']: norm(f['amt']) for f in filas}
    porid = {d['id']: money(100 * esp[i], cur) for i, d in enumerate(debts)}
    ok(R, f'{tg}_pagos_del_mes', vistos == porid, {'visto': vistos, 'esperado': porid})
    # Armá tu plan › paso 5
    st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(450)
    w = await pg.evaluate("()=>Array.from(document.querySelectorAll('.wz-rows .wz-row')).map(r=>({n:r.querySelector('span').childNodes[0].textContent,v:r.querySelector('strong').innerText}))")
    vw = {norm(r['n']): norm(r['v']) for r in w}
    pornombre = {d['name']: money(100 * esp[i], cur) for i, d in enumerate(debts)}
    ok(R, f'{tg}_paso5', st == 5 and vw == pornombre, {'paso': st, 'visto': vw, 'esperado': pornombre})


def _hace(caso):
    async def f(N, R):
        await un_caso(N, R, caso)
    return f


# ---------------------------------------------------------------- equivalencia de M17
def estados_al_azar(n, semilla=7112):
    rnd = random.Random(semilla); out = []
    while len(out) < n:
        cur = rnd.choice(['₡', '$']); s = 1 if cur == '₡' else 0.002
        k = rnd.choice([1, 2, 3, 3, 4, 5]); ds = []
        for i in range(k):
            t = rnd.choice(['card', 'loan', 'loan', 'cuotas'])
            b = round(rnd.choice([0, 1, 1, 1, 1]) * (rnd.randint(1, 3000) * 1000 * s + rnd.randint(0, 99) / 100), 2)
            mn = round(max(0.01, b * rnd.choice([.02, .03, .05, .1, .5, 1.2]) + rnd.randint(0, 99) / 100), 2) if b else round(rnd.randint(1, 50) * 1000 * s, 2)
            d = {'id': f'e{i}', 'name': f'D{i}', 'type': t, 'balance': b, 'min': mn, 'apr': 0 if t == 'cuotas' else rnd.choice([0, 12, 18, 24, 36, 51.51]),
                 'ins': round(rnd.choice([0, 0, 0, rnd.randint(1, 20) * 100 * s + rnd.randint(0, 99) / 100]), 2) if t == 'loan' else 0,
                 'due': rnd.randint(1, 31), 'onb': (i == 0 and rnd.random() < .1)}
            ds.append(d)
        extra = rnd.choice([0, rnd.randint(1, 50), rnd.randint(1, 500) * 100 * s, rnd.randint(1, 5000) * 100 * s, rnd.randint(1, 5000) * 100 * s])
        if extra > 1 and rnd.random() < .6:   # la mitad de las veces una deuda más pequeña que lo de más: la meta termina y lo que sobra pasa a otra
            j = rnd.randrange(k); ds[j]['balance'] = round(extra * rnd.uniform(.1, .95) + rnd.randint(0, 99) / 100, 2)
            ds[j]['min'] = round(min(ds[j]['min'], ds[j]['balance'] * rnd.choice([.05, .1, .3])) + .01, 2)
        mins = sum(hacia_arriba(c(d['min'])) + hacia_arriba(c(d['ins'])) for d in ds if d['balance'] > 0)
        pago = mins + extra + rnd.choice([0, 0, rnd.randint(1, 99) / 100])
        int1 = [round(rnd.randint(0, 9000) * s + rnd.randint(0, 99) / 100, 2) for _ in ds] if rnd.random() < .3 else None
        out.append({'debts': ds, 'budget': round(pago, 2), 'method': rnd.choice(['snowball', 'avalanche']), 'int1': int1})
    return out


def copia(html_txt, cambios):
    for a, b in cambios:
        if html_txt.count(a) != 1:
            return None
        html_txt = html_txt.replace(a, b)
    d = tempfile.mkdtemp(prefix='v7112m-'); atexit.register(shutil.rmtree, d, True)
    p = os.path.join(d, 'index.html'); open(p, 'w', encoding='utf-8').write(html_txt)
    return p


JS_PARTES = ("E=>E.map(e=>{const r=monthSplit(e.debts.map(d=>({...d})),e.budget,e.method,e.int1||undefined);"
             "return {a:r.amount.map(x=>+x),dos:r.short?0:r.x.filter((x,i)=>x>r.c[i]+.005).length}})")


async def partes(b, html, E):
    base = K.servir(html)
    ctx = await b.new_context(service_workers='block', timezone_id='America/Costa_Rica')
    pg = await ctx.new_page()
    await pg.clock.set_fixed_time(K.RELOJ)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [K.KEY, json.dumps(estado(COLONES1, 256283), ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>typeof monthSplit==='function'")
    out = []
    for i in range(0, len(E), 500):
        out += await pg.evaluate(JS_PARTES, E[i:i + 500])
    await ctx.close()
    return out


async def c_equivalencia(N, R):
    txt = open(K.HTML, encoding='utf-8').read()
    # la otra versión: la app con M17; si la app ya es M17 (APP=copia con M17), la otra es la de antes: así también se ve que M17 pasa todo
    m17 = copia(txt, [(M17_ANTES, M17_DESPUES)]) if txt.count(M17_ANTES) == 1 else copia(txt, [(M17_DESPUES, M17_ANTES)])
    ok(R, 'equivalencia_linea_esta', m17 is not None, 'la línea de M17 ya no está (o está dos veces): hay que volver a mirar la equivalencia')
    if not m17:
        return
    E = estados_al_azar(EQ_N)
    A = await partes(N.b, K.HTML, E)
    B = await partes(N.b, m17, E)
    dif = [i for i in range(len(E)) if A[i]['a'] != B[i]['a']]
    dos = sum(1 for x in A if x['dos'] >= 2)
    R['info_equivalencia'] = {'estados': len(E), 'con_dos_filas_de_lo_de_mas': dos, 'diferencias': len(dif)}
    ok(R, 'equivalencia_sin_diferencias', not dif, [{'estado': E[i], 'app': A[i]['a'], 'm17': B[i]['a']} for i in dif[:3]])
    ok(R, 'equivalencia_hay_dos_filas', dos >= 300, dos)
    # control: la comparación ve una diferencia cuando la hay (sin la regla de la que termina, M17 sí cambia partes)
    sc = copia(txt, [(SIN_CL_ANTES, SIN_CL_DESPUES)])
    scm = copia(txt, [(SIN_CL_ANTES, SIN_CL_DESPUES), (M17_ANTES, M17_DESPUES)])
    if sc and scm:
        X = await partes(N.b, sc, E[:1000]); Y = await partes(N.b, scm, E[:1000])
        nd = sum(1 for i in range(len(X)) if X[i]['a'] != Y[i]['a'])
        R['info_control_sensible'] = nd
        ok(R, 'equivalencia_control_sensible', nd > 0, nd)


def _control(R):
    """el modelo con las cuentas a mano del caso colones1 (todo en céntimos; el préstamo chico cobra 18 %: 142,000.75 × 1.5 % = 2,130.01):
    mínimos 12,700.33 + 4,260.22 + 16,320.47 = 33,281.02; quedan 223,001.98; la meta (Préstamo chico, 139,870.54 después de su mínimo)
    termina: 144,130.76; los 83,131.44 que sobran van a la Tarjeta: 95,831.77. Hacia abajo 95,831 + 144,130 + 16,320 = 256,281;
    faltan 2 → .77 (Tarjeta) y .76 (Préstamo chico): 95,832 / 144,131 / 16,320. 6bh.3: el Préstamo grande no baja de ⌈16,320.47⌉ = 16,321;
    el colón sale de la Tarjeta (recibe lo de más y no termina): 95,831 / 144,131 / 16,321 = 256,283."""
    r, P = reparto(COLONES1, 256283)
    ok(R, 'control_modelo', P['a'] == [9583177, 14413076, 1632047] and r == [95831, 144131, 16321], {'a': P['a'], 'r': r})


async def c_control(N, R):
    _control(R)


CASOS = [('control', c_control)] + [(x[0], _hace(x)) for x in CASOS_R] + [('equivalencia', c_equivalencia)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'reparto_dos'))
