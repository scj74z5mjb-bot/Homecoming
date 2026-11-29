"""k063test.py · cifras que se ven y que ninguna prueba cubría (huecos de la auditoría K063, /mnt/project-files/app/k063-inventario.md).

Regla de Wilmer: toda cifra que la app enseña tiene una prueba que la cubre y que puede fallar. La auditoría K063 halló cifras con
pruebas que siguen verdes con la cifra mala. Esta prueba cierra los huecos 1 a 7 y el 10.

Regla 12: la escribió un agente que no construyó esas pantallas. Cada número esperado sale del spec (docs/HOMECOMING-v7-SPEC.md) o de
una cuenta en Python escrita aquí desde el spec. De la app solo se usa lo que hace falta para LLEGAR (el estado en localStorage, las
pestañas, shMonth, shAhorrar, shSettings, wizOpen/wizNext para Armá tu plan) y para LEER el texto (el DOM y las frases de I18N, que son
texto y no números). Ningún número esperado se lee de una función de la app.

Las cuentas de aquí (todas en céntimos enteros, sin coma flotante):
  money()      Math.round a colones (las mitades suben), con «,» de miles (spec 6l T6: todo monto se muestra con money()).
  minimo()     spec C4 y 6e5 B: el mínimo que se cobra, hacia arriba a colones enteros (₡96,859.45 cuenta como ₡96,860).
  reparto()    spec 151 (invariante 1), C4 y 6bh.3 (v7.109: ninguna fila bajo lo que cobra el banco, c, hacia arriba; piso_del_banco()):
               en el mes 1 cada deuda recibe su mínimo con los céntimos que se escribieron (o lo que debe,
               si es menos); lo que sobra del pago al mes va a la meta (bola de nieve: la de menos saldo) y, si esa queda en cero, a la
               siguiente en el mismo mes. En pantalla, colones enteros y «la suma es exacta»: cada fila es su parte hacia abajo y los
               colones que faltan para llegar al pago al mes van a las de mayor resto (las de más céntimos). Todas las deudas son al 0 %
               para que la cuenta del mes sea exacta sin el motor de intereses.
  meses()      el mismo reparto mes a mes hasta que todo queda en cero: «Terminás unos {n} meses antes» = meses(solo mínimos) − meses(con lo de más).
  pasan_a()    spec 157: «el pago del mes menos los mínimos de las otras deudas con saldo que no quedan en cero antes que ella».
  horas        spec 160: las horas de cada pago se reparten en orden de fecha: piso(capital acumulado ÷ hora) menos el piso de antes
               (capital = total − intereses − póliza; hora = salario ÷ horas al mes).
  meses_txt    spec 169: meses de ahorro con un decimal hacia abajo (2.25 → 2.2); menos de 1, «menos de un mes»; 1, «1 mes».
  pct          spec 2390 (Revisión 1): capital pagado ÷ (eso + saldo), hacia abajo, con tope de 99 % mientras queda saldo.

Casos (SOLO=id,id corre esos; un SOLO que no nombra ningún caso FALLA, no pasa en verde):
  k1-proximo   Hoy › «Tu próximo pago», el monto grande = la parte de esa deuda en reparto() (con céntimos; y con la primera ya pagada)
  k2-ahorrar   hoja 6bz, fila 1 = money(S.fund.monthly) = Ajustes › «Ahorro al mes» = Tu mes › ahorro (₡37,550, ₡999, ₡37,550.60);
               con ₡0.40 la fila sale con «₡0» (no es 0, spec 6bz.2) y con ₡0 es la puerta azul sin número. Ojo: con ₡0.40, Tu mes cuenta
               el ahorro redondeado (₡0) y deja la columna vacía, así que ahí no hay número que comparar (solo se anota en info_).
               Ajustes guarda el ahorro redondeado a colones, así que ₡0.40 solo llega de un archivo o de otro teléfono.
  k3-historial Progreso › «Historial de pagos»: monto y horas de los 3 últimos pagos (con céntimos e intereses)
  k4-meses     Progreso › tarjeta del ahorro (#fundProg), el saldo y «{n} de lo básico» (2.29 → 2.2, 2.5999 → 2.5, 1.05 → 1 mes, 0.97 → menos de
               un mes, 3 → 3 meses); y Hoy ya no trae la cajita del ahorro (#fundMini). v7.114 · spec 6bq.5b 2 (M2): «Se quitan "Ahorro de
               emergencia" y "Se va primero"… Las cifras quitadas siguen en Progreso». Antes se leía de la cajita de Hoy.
  k5-pct       Deudas › cada deuda › «Color ›» (tarjeta de muestra; v7.114 · 6bq.5b 1: ya no hay carrusel), «{pct}% pagado» (37.6 → 37, 12.5 → 12, 0.6 → 0, 99.7 → 99)
  k6-armar     Armá tu plan: paso 2 «Terminás unos {n} meses antes que pagando solo {mins}»; paso 5 «Tus pagos», «Lo de más», «{min} pasan a {next}»
  k7-centimos  «Pagos de este mes» y las filas del paso 5: el reparto con céntimos (hacia abajo + mayor resto, suma exacta) y los mínimos hacia arriba
               (desde la v7.109, spec 6bh.3: ninguna fila bajo su c hacia arriba; el colón sale de la que recibe lo de más)
  k8-texto     en cada pantalla que se visita (4 pestañas, Ajustes y las hojas de arriba) no hay «NaN», «undefined», «/*», «${» ni «Infinity»
  k10-*        hueco 10 (cifras que solo se comparaban con la v7.100), en k063/hueco10.py, con su tabla de mutantes:
               k10-siguiente «Siguiente paso» del ahorro y su hoja; k10-camino «% del camino» (Hoy, Progreso, hoja), «{paid} pagados de {total}»
               y «Semanas con pagos»; k10-porpagar «Por pagar» y «Pagaste» de «Pagos de este mes»; k10-historial el Historial de pagos
               (fila de Progreso y la hoja: filas con nombre, fecha, monto y horas, y lo de arriba)
  (más) consola: ningún error de consola ni de página en todo lo que se corrió

Anchos: 320, 390 y 440; español e inglés; día y noche. Reloj fijo: 28 oct 2026, 10:00 en Costa Rica. Sin azar (no hay semilla que fijar).

Puesta al día con la v7.109 (spec 6bh.3, K064): reparto() lleva piso_del_banco(); con la v7.107 (K063_HTML=copia) fallan k1 (proximo_C ×2) y
k7 (pagos_del_mes y paso5_filas ×2), porque ahí el Préstamo C pide ₡30,000 de un c de ₡30,000.50. La tabla de abajo se midió antes, con la v7.107.

Prueba de que puede fallar (mutantes de app/index.html en una copia: un cambio que sale UNA vez, K063_HTML=copia; 6 nov 2026, v7.107 2302b53d,
Chromium 1243, letra del contenedor). «falla» = la prueba se pone roja con el mutante y en esas claves; con la app sin cambio, verde:
  | # | mutante (antes → después)                                                        | resultado (claves en false)                        |
  |---|----------------------------------------------------------------------------------|----------------------------------------------------|
  | 1 | Hoy: `<div class="big">${money(next.amount)}` → `money(next.amount+1)`            | falla k1: proximo_* (3 de 3)                       |
  | 2a| 6bz fila 1: `r('cah_1','cah_1s',money(m))` → `money(Math.round(m/1000)*1000)`      | falla k2: fila1 con 37,550 (×2), 999 y 37,550.60   |
  | 2b| 6bz umbral: `S.fund.monthly>0?S.fund.monthly:0` → `S.fund.monthly>=1?...`          | falla k2: fila1 con ₡0.40                          |
  | 2c| Tu mes: `fm>0?neg(fm):''` → `fm>0?neg(fm+1):''`                                   | falla k2: tu_mes_* (4 de 4)                         |
  | 2d| Ajustes: `k==='fund'?money(S.fund.monthly)` → `money(S.fund.monthly+1)`            | falla k2: ajustes_* (6 de 6)                        |
  | 3a| historial: `<div class="amt">${money(p.total)}<small>` → `money(p.total+1)`       | falla k3: monto_* (6 de 6)                          |
  | 3b| historial: `hrs(PH[p.id]||0)` → `hrs((PH[p.id]||0)+1)`                            | falla k3: horas_* (6 de 6)                          |
  | 4 | Hoy: `{months:monthsText(f/e)}):'')` → `monthsText(f/e+0.1)` (la cajita de Hoy)    | falla k4: meses_* (7 de 7)                          |
  | 4b| monthsText: `Math.floor(m*10+1e-9)/10` → `Math.round(m*10)/10`                     | falla k4: 2.29, 2.5999 y 1.05 (5 de 7)              |
  |   | v7.114 · spec 6bq.5b 2 y 7: k4 se lee en Progreso (#fundProg); el 4 de arriba ya no existe. Mutantes del 12 nov 2026 (4292b214):  |
  | 4c| Hoy: vuelve la cajita de la v7.113, `${until}` → `${until}${cajita('fundMini',…)}`   | falla k4: hoy_sin_fundMini_* (7 de 7)               |
  | 4d| monthsText: `Math.floor(m*10+1e-9)/10` → `+m.toFixed(1)`                           | falla k4: meses_* con 2.29, 2.5999 y 1.05 (5 de 7)  |
  | 4e| Progreso: `t('sav_months',{months:monthsText(months)})` → `monthsText(months+0.1)` | falla k4: meses_* (7 de 7)                          |
  | 4f| Progreso: `<div class="big">${money(f)}</div><p class="money">` → `money(f+1)`     | falla k4: saldo_* (7 de 7)                          |
  | 5 | `Math.min(99,Math.floor(p/tt*100))` → `Math.min(99,Math.round(p/tt*100))`          | falla k5: 37.6, 12.5 y 0.6 (6 de 8; 99.7 no cambia) |
  | 6a| paso 2: `const n=R0.months-R.months;` → `const n=R0.months-R.months+1;`            | falla k6: paso2_* (2 de 2)                          |
  | 6b| paso 5: `t('wz5_moves',{min:money(fPay5)` → `money(fPay5+1)`                       | falla k6: pasan_a_* (2 de 2)                        |
  | 6c| paso 5, «Lo de más»: `money(Math.max(0,wiz.budget-wizMins(W)))` → `…+1`            | falla k6: lo_de_mas_* (2 de 2)                      |
  | 7a| reparto: `r=a.map(x=>Math.floor(x+1e-9))` → `r=a.map(x=>Math.round(x))`           | falla k1 (proximo_C ×2) y k7 (pagos_del_mes, paso5_filas, ×2) |
  | 7b| dueMin: `Math.ceil(Math.min(d.min,` → `Math.round(Math.min(d.min,`                  | falla k6: paso2, tus_pagos, lo_de_mas y pasan_a (×2) |
  | 8 | Hoy: `${t('eb_next')}</div><div class="big">` → `${t('eb_next')}NaN</div>…`        | falla k1, k4, k7 y k8: texto_* (y rotulo_*)         |
Con la v7.107 sin cambio (2302b53d) pasa toda, con la letra del contenedor y con la angosta (letra-angosta.conf).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python k063test.py                               (la app de ../app)
  K063_HTML=/ruta/index.html python k063test.py    (otra versión; o el primer argumento)
  SOLO=k2-ahorrar,k6-armar python k063test.py
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python k063test.py
Imprime un JSON por caso (ok_* tienen que ser verdaderos; info_* es lo que se vio) y un resumen; termina con assert. Solo Chromium.
No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, atexit, functools, json, os, random, re, shutil, socket, sys, tempfile, threading, traceback
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('K063_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
KEY = 'homecoming.v7.proto'
LETRA = os.environ.get('FONTCONFIG_FILE', 'la del contenedor')
ERRS = []      # (caso, página, error)
BASURA = ['NaN', 'undefined', '/*', '${', 'Infinity']
TEXTO = []     # (caso, dónde, basura encontrada, pedazo)


# ---------------------------------------------------------------- servir la app (index.html cambiado; el resto de app/ igual)
def _puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try:
                s.bind(('127.0.0.1', p)); return p
            except OSError:
                continue
    raise RuntimeError('sin puerto libre')


def servir_html(html):
    d = tempfile.mkdtemp(prefix='k063-'); atexit.register(shutil.rmtree, d, True)
    app = os.path.join(REPO, 'app')
    for n in os.listdir(app):
        if n != 'index.html':
            os.symlink(os.path.join(app, n), os.path.join(d, n))
    shutil.copyfile(html, os.path.join(d, 'index.html'))

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


# ---------------------------------------------------------------- cuentas propias (desde el spec; en céntimos enteros)
def c(x):
    """colones (con céntimos escritos) → céntimos enteros."""
    return int(round(x * 100))


def colones_redondo(cent):
    """Math.round(cent/100): las mitades suben (también en negativos, como JS)."""
    q, r = divmod(cent, 100)
    return q + (1 if r >= 50 else 0)


def money(x):
    """money() del spec: colones enteros, mitades hacia arriba, «,» de miles. x en colones (puede traer céntimos)."""
    n = colones_redondo(c(x))
    return '₡' + f'{n:,}'


def minimo(d):
    """spec C4 / 6e5 B: lo que se cobra este mes, hacia arriba a colones enteros. Al 0 %: mín(mínimo, saldo)."""
    m = min(c(d['min']), c(d['balance']))
    return -(-m // 100)


def orden(saldos, metodo):
    """la meta y las que siguen: bola de nieve = de menos saldo a más (empate: la de antes en la lista)."""
    assert metodo == 'snowball'
    return sorted([i for i, s in enumerate(saldos) if s > 0], key=lambda i: (saldos[i], i))


def mes_de(saldos, mins, pago, metodo):
    """un mes al 0 %: cada deuda con saldo recibe mín(su mínimo con céntimos, lo que debe); lo que sobra va a la meta y, si queda en
    cero, a la siguiente en el mismo mes (spec 151). Todo en céntimos. Devuelve lo que recibe cada una."""
    a = [min(mins[i], s) if s > 0 else 0 for i, s in enumerate(saldos)]
    resto = pago - sum(a)
    assert resto >= 0, 'el pago no alcanza los mínimos'
    for i in orden(saldos, metodo):
        if resto <= 0:
            break
        x = min(resto, saldos[i] - a[i]); a[i] += x; resto -= x
    return a


def enteros(a_cent, total_colones):
    """colones enteros con la suma exacta (spec 151): hacia abajo y lo que falta, de a un colón, a las de mayor resto."""
    r = [x // 100 for x in a_cent]
    falta = total_colones - sum(r)
    resto = sorted([i for i in range(len(a_cent)) if a_cent[i] > 0], key=lambda i: (-(a_cent[i] % 100), i))
    assert falta <= 0 or falta >= len(resto) or a_cent[resto[falta - 1]] % 100 != a_cent[resto[falta]] % 100, 'empate de restos: el caso no decide'
    for i in resto[:falta]:
        r[i] += 1
    return r


def piso_del_banco(debts, a_cent, r):
    """spec 6bh.3 (K064, v7.109; 88dd1e5e, 8d6e0ab8): «La parte que se muestra de cada deuda nunca es menor que c redondeado hacia arriba al
    colón» (c = lo que el banco cobra este mes: la póliza y el mínimo, sin pasar de lo que se debe; aquí al 0 % y sin póliza, mín(mínimo, saldo)),
    y una que termina este mes nunca baja de lo que falta para terminarla, hacia arriba. «El colón que hace falta sale de la deuda que recibe lo
    de más (la de más "lo de más" primero)», que no termina este mes y sin bajar de su propio piso; «si no hay, el total sube».
    a_cent: lo que recibe cada una (céntimos); r: las filas de enteros(). Devuelve las filas con la regla."""
    r = list(r)
    cc = [min(c(d['min']), c(d['balance'])) for d in debts]
    termina = [a_cent[i] > 0 and a_cent[i] >= c(d['balance']) for i, d in enumerate(debts)]
    piso = [-(-(a_cent[i] if termina[i] else cc[i]) // 100) if a_cent[i] > 0 else 0 for i in range(len(debts))]
    for i in range(len(debts)):
        while r[i] < piso[i]:
            r[i] += 1
            dan = sorted([j for j in range(len(debts)) if j != i and not termina[j] and a_cent[j] - cc[j] > 0 and r[j] - 1 >= piso[j]],
                         key=lambda j: (-(a_cent[j] - cc[j]), j))
            if dan:
                r[dan[0]] -= 1
    return r


def reparto(debts, pago_colones, metodo='snowball'):
    """las filas del mes 1 en colones enteros (sin pagos este mes): spec 151 (suma exacta) y, desde la v7.109, 6bh.3 (ninguna bajo c hacia arriba)."""
    a = mes_de([c(d['balance']) for d in debts], [c(d['min']) for d in debts], c(pago_colones), metodo)
    return piso_del_banco(debts, a, enteros(a, colones_redondo(sum(a))))


def enteros_v7108():
    """control: la regla de antes (solo spec 151) en el caso C, para que la prueba vea que 6bh.3 cambia algo."""
    a = mes_de([c(d['balance']) for d in DEUDAS_C], [c(d['min']) for d in DEUDAS_C], c(PAGO_C), 'snowball')
    return enteros(a, colones_redondo(sum(a)))


def meses(debts, pago_colones, metodo='snowball'):
    s = [c(d['balance']) for d in debts]; mins = [c(d['min']) for d in debts]; n = 0
    while any(x > 0 for x in s):
        a = mes_de(s, mins, c(pago_colones), metodo)
        s = [x - y for x, y in zip(s, a)]; n += 1
        assert n < 600
    return n


def pasan_a(debts, pago_colones, metodo='snowball'):
    """spec 157 y 166: la primera en caer, «su pago» (el pago del mes menos los mínimos C4 de las otras con saldo que no quedan en cero
    antes que ella) y la que recibe lo de más el mes en que cae (la siguiente del orden con lo que queda)."""
    s = [c(d['balance']) for d in debts]; mins = [c(d['min']) for d in debts]; fin = [None] * len(debts); n = 0
    while any(x > 0 for x in s):
        n += 1; a = mes_de(s, mins, c(pago_colones), metodo)
        s = [x - y for x, y in zip(s, a)]
        for i, x in enumerate(s):
            if x <= 0 and fin[i] is None:
                fin[i] = n
    f = min(range(len(debts)), key=lambda i: (fin[i], i))
    assert sum(1 for x in fin if x == fin[f]) == 1, 'dos caen el mismo mes: el caso no decide'
    pago = pago_colones - sum(minimo(debts[i]) for i in range(len(debts)) if i != f and not fin[i] < fin[f])
    # la que sigue: con los saldos del mes en que cae f, la siguiente del orden (bola de nieve: la de menos saldo que queda)
    s = [c(d['balance']) for d in debts]
    for _ in range(fin[f]):
        s = [x - y for x, y in zip(s, mes_de(s, mins, c(pago_colones), metodo))]
    sig = orden(s, metodo)[0]
    return f, pago, sig


def horas_de_pagos(pagos, salario, horas):
    """spec 160: en orden de fecha (empate: el que se anotó antes), piso del capital acumulado ÷ hora, menos el piso de antes.
    hora = salario ÷ horas, comparado en enteros: piso(cap/hora) = piso(cap_cent × horas ÷ (salario_cent))."""
    o = sorted(range(len(pagos)), key=lambda i: (pagos[i]['date'], i))
    acu, prev, out = 0, 0, {}
    for i in o:
        p = pagos[i]
        acu += max(0, c(p['total']) - c(p['interest']) - c(p['ins']))
        f = (acu * horas) // c(salario)
        out[p['id']] = f - prev; prev = f
    return out


def meses_txt(f, e, I):
    """spec 169: un decimal hacia abajo; menos de 1 → less_month; 1 → one_month. Las frases salen de I18N (texto)."""
    if f * 1000 < e * 1000:          # f/e < 1
        return I['less_month']
    d = (c(f) * 10) // c(e)           # piso(f/e × 10), en enteros
    if d == 10:
        return I['one_month']
    n = str(d // 10) if d % 10 == 0 else f'{d // 10}.{d % 10}'
    return I['n_months'].replace('{n}', n)


def pct(capital, saldo):
    """spec 2390: capital ÷ (capital + saldo), hacia abajo, con tope de 99 % si queda saldo."""
    if saldo <= 0:
        return 100
    return min(99, (c(capital) * 100) // (c(capital) + c(saldo)))


# ---------------------------------------------------------------- estados
def deuda(id, name, balance, mn, due, type='card', apr=0, **k):
    d = {'id': id, 'onb': False, 'name': name, 'type': type, 'balance': balance, 'apr': apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(id, debt, date, total, interest=0, ins=0, **k):
    p = {'id': id, 'debt': debt, 'date': date, 'total': total, 'interest': interest, 'ins': ins}
    p.update(k); return p


# C: tres deudas al 0 % con mínimos con céntimos. Mínimos C4: 10,001 + 20,001 + 30,001 = 60,003. Pago al mes 70,003.
# Mes 1: Tarjeta A (la meta, menos saldo) 10,000.10 + 10,001.70 = 20,001.80; B 20,000.70; C 30,000.50 → restos .80/.70/.50, suma 2:
# filas 20,002 / 20,001 / 30,000 (con Math.round darían 20,002 / 20,001 / 30,001 = 70,004).
# Desde la v7.109 (spec 6bh.3, K064): C no puede pedir menos que su c hacia arriba (₡30,000.50 → ₡30,001); el colón sale de A, la que recibe
# lo de más (₡10,001.70): filas 20,001 / 20,001 / 30,001 = 70,003.
DEUDAS_C = [deuda('a', 'Tarjeta A', 50000, 10000.10, 12), deuda('b', 'Tarjeta B', 400000, 20000.70, 20),
            deuda('k', 'Préstamo C', 900000, 30000.50, 3, type='loan')]
PAGO_C = 70003
# I: dos deudas enteras; la A ya se pagó este mes (₡45,000 el 10 de octubre), la que sigue es la B.
DEUDAS_I = [deuda('a', 'Tarjeta A', 155000, 15000, 10), deuda('b', 'Préstamo B', 600000, 25000, 20, type='loan')]
BASE_I = [deuda('a', 'Tarjeta A', 200000, 15000, 10), deuda('b', 'Préstamo B', 600000, 25000, 20, type='loan')]
PAGO_I = 70000
PAGOS_I = [pago('pi1', 'a', '2026-10-10', 45000)]
# H: historial con céntimos, intereses y póliza (salario 900,000, 173 h).
PAGOS_H = [pago('h1', 'a', '2026-08-14', 30000.50, 9500), pago('h2', 'b', '2026-09-05', 45250.40, 9000.20),
           pago('h3', 'a', '2026-09-25', 50000, extra=True), pago('h4', 'k', '2026-10-06', 65000.60, 12000, 5000),
           pago('h5', 'b', '2026-10-12', 8000.49)]
# P: el % pagado del carrusel. capital = total − intereses − póliza.
DEUDAS_P = [deuda('p1', 'Visa', 62400, 5000, 5), deuda('p2', 'Master', 87500, 5000, 8), deuda('p3', 'Tienda', 99400, 5000, 11),
            deuda('p4', 'Casi', 300, 5000, 14)]
PAGOS_P = [pago('q1', 'p1', '2026-09-10', 40000, 2400), pago('q2', 'p2', '2026-09-12', 12500), pago('q3', 'p3', '2026-09-14', 600),
           pago('q4', 'p4', '2026-09-16', 60000, 300), pago('q5', 'p4', '2026-09-30', 40000)]
CAPITAL_P = {'p1': 37600, 'p2': 12500, 'p3': 600, 'p4': 99700}


def estado(lang='es', tema='light', debts=None, budget=PAGO_C, payments=None, fund=None, essentials=400000):
    return {'lang': lang, 'theme': tema, 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': essentials, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True,
            'debts': [dict(d) for d in (DEUDAS_C if debts is None else debts)], 'fund': dict(fund or {'balance': 80000, 'monthly': 50000}),
            'yearly': [], 'aguinaldo': 0, 'aguiYear': 2026, 'payments': [dict(p) for p in (payments or [])], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


def norm(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


def ok(R, k, cond, info=None):
    R['ok_' + k] = bool(cond)
    if not cond and info is not None:
        R['info_' + k] = info


# ---------------------------------------------------------------- páginas
class Nav:
    def __init__(self, b, base):
        self.b, self.base, self.ctxs = b, base, []

    async def abrir(self, e, W=390, H=844, caso=''):
        lang, tema = e['lang'], e['theme']
        ctx = await self.b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                       locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                                       reduced_motion='reduce', color_scheme=tema)
        ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(90000)
        self.ctxs.append(ctx)
        pg = await ctx.new_page(); et = f'{caso} {W} {lang} {tema}'
        pg.on('pageerror', lambda x: ERRS.append((et, 'pageerror: ' + str(x)[:200])))
        pg.on('console', lambda m: ERRS.append((et, 'console: ' + m.text[:200])) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('/favicon.ico') else None)
        await pg.clock.set_fixed_time(RELOJ)
        await pg.goto(self.base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(e, ensure_ascii=False)])
        await pg.goto(self.base + '/index.html')
        await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
        await pg.wait_for_timeout(500)
        sk = pg.locator('#tourSkip')
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await pg.wait_for_timeout(300)
        pg._k063 = (caso, W, lang, tema)
        return pg

    async def cerrar(self):
        for ctx in self.ctxs:
            await ctx.close()
        self.ctxs = []


async def texto_limpio(pg, R, donde):
    """k8: el texto visible de toda la página (pestaña y hoja abierta) sin basura de código."""
    t = await pg.evaluate("()=>document.body.innerText")
    malos = [b for b in BASURA if b in t]
    caso, W, lang, tema = pg._k063
    k = f'texto_{donde}_{W}_{lang}_{tema}'
    ok(R, k, not malos, {'basura': malos, 'cerca': [t[max(0, t.find(b) - 40):t.find(b) + 40] for b in malos]})
    if malos:
        TEXTO.append((caso, donde, malos))


async def tab(pg, nombre):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.click(f'.tabs [data-tab={nombre}]'); await pg.wait_for_timeout(450)


async def hoja(pg, js, espera=450):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{%s}" % js); await pg.wait_for_timeout(espera)
    abierta = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")
    if not abierta:
        raise AssertionError('la hoja no se abrió: ' + js)


async def I18N(pg, lang):
    return await pg.evaluate("l=>I18N[l]", lang)


def sin_tags(s):
    return norm(re.sub(r'<[^>]+>', '', s))


JS_PASO = ("n=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<n;k++){const s=wiz.step;if(s===4){const c=document.querySelector("
           "'.wiz [data-action=wiz-choose][data-m='+S.method+']')||document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}"
           "else wizNext();if(!wiz||wiz.step===s)break;}return wiz&&wiz.step}")


# ---------------------------------------------------------------- casos
async def c_proximo(N, R):
    """Hoy › «Tu próximo pago»: el monto grande es la parte del mes de la primera deuda sin pagar (por día de pago)."""
    esp_c = reparto(DEUDAS_C, PAGO_C)                       # [20001, 20001, 30001] (6bh.3; hasta la v7.108, [20002, 20001, 30000])
    sig_c = min(range(3), key=lambda i: DEUDAS_C[i]['due'])  # el Préstamo C (día 3)
    esp_i = reparto(BASE_I, PAGO_I)                         # [45000, 25000]; la A ya se pagó con 45,000
    casos = [('C', estado('es', 'light'), 390, DEUDAS_C[sig_c]['name'], esp_c[sig_c]),
             ('C', estado('en', 'dark'), 320, DEUDAS_C[sig_c]['name'], esp_c[sig_c]),
             ('I', estado('es', 'light', DEUDAS_I, PAGO_I, PAGOS_I), 440, 'Préstamo B', esp_i[1])]
    for v, e, W, nombre, monto in casos:
        pg = await N.abrir(e, W, caso='k1-proximo'); tg = f'{v}_{W}_{e["lang"]}'
        I = await I18N(pg, e['lang'])
        x = await pg.evaluate("()=>{const f=document.querySelector('.focus-card');if(!f)return null;const b=f.querySelector('.big'),eb=f.querySelector('.eyebrow'),l=f.querySelector('.linea');"
                              "return {eb:eb&&eb.innerText,big:b&&b.innerText,linea:l&&l.innerText}}")
        # la v8 pone el rótulo en mayúsculas con CSS (innerText da «TU PRÓXIMO PAGO»): se compara sin mayúsculas
        ok(R, f'rotulo_{tg}', x and norm(x['eb']).casefold() == norm(I['eb_next']).casefold(), x)
        ok(R, f'proximo_{tg}', x and norm(x['big']) == money(monto) and nombre in norm(x['linea']), {'visto': x, 'esperado': money(monto), 'deuda': nombre})
        await texto_limpio(pg, R, 'hoy')


async def c_ahorrar(N, R):
    """6bz.2 fila 1 = money(S.fund.monthly) = Ajustes › «Ahorro al mes» = Tu mes › ahorro; con 0, la puerta."""
    casos = [(37550, 'es', 'light', 390), (37550, 'en', 'dark', 440), (999, 'es', 'dark', 320), (37550.60, 'es', 'light', 390),
             (0.40, 'en', 'light', 390), (0, 'es', 'light', 440)]
    for m, lang, tema, W in casos:
        e = estado(lang, tema, fund={'balance': 80000, 'monthly': m})
        pg = await N.abrir(e, W, caso='k2-ahorrar'); tg = f'{str(m).replace(".", "_")}_{W}_{lang}_{tema}'
        I = await I18N(pg, lang)
        await tab(pg, 'progress')
        await texto_limpio(pg, R, 'progreso')
        await pg.locator('#cahDoor').scroll_into_view_if_needed(); await pg.click('#cahDoor'); await pg.wait_for_timeout(500)
        f1 = await pg.evaluate("()=>{const r=document.querySelector('#cahRows');if(!r)return null;const x=r.firstElementChild;if(!x)return null;"
                               "const s=x.querySelector('span'),st=x.querySelector('strong');const sp=s?s.cloneNode(true):null;if(sp)sp.querySelectorAll('small').forEach(q=>q.remove());"
                               "return {cls:x.className,lab:sp?sp.innerText:'',num:st?st.innerText:null,door:x.classList.contains('cah-door'),txt:x.innerText}}")
        await texto_limpio(pg, R, 'hoja_ahorrar')
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
        await pg.evaluate("()=>shSettings()"); await pg.wait_for_timeout(500)
        aj = await pg.evaluate("()=>{const d=document.querySelector('[data-action=set-f][data-k=fund]');if(!d)return null;const v=d.querySelector('.val');return v?v.innerText:''}")
        await texto_limpio(pg, R, 'ajustes')
        await pg.goto(pg.url); await pg.wait_for_timeout(600)   # salir de Ajustes como cuando se vuelve a abrir la app
        await tab(pg, 'savings')
        tm = await pg.evaluate("()=>{const r=document.querySelector('#payOrder [data-scroll=fundProg]');if(!r)return null;return {amt:r.querySelector('.amt').innerText}}")
        await texto_limpio(pg, R, 'tu_plata')
        if c(m) > 0:
            ok(R, f'fila1_es_numero_{tg}', f1 and not f1['door'] and norm(f1['lab']) == norm(I['cah_1']), f1)
            ok(R, f'fila1_{tg}', f1 and norm(f1['num'] or '') == money(m), {'fila': f1, 'esperado': money(m)})
            ok(R, f'ajustes_{tg}', aj is not None and norm(aj) == money(m), {'ajustes': aj, 'esperado': money(m)})
            if colones_redondo(c(m)) > 0:
                ok(R, f'tu_mes_{tg}', tm and norm(tm['amt']) == '−' + money(m), {'tu_mes': tm, 'esperado': '−' + money(m)})
            else:   # ₡0.40: Tu mes cuenta el ahorro redondeado (₡0) y deja la columna vacía (spec 6q.8 13 A). No se compara: ver informe.
                R['info_tu_mes_040_' + tg] = tm
        else:
            ok(R, f'fila1_puerta_{tg}', f1 and f1['door'] and norm(I['cah_1']) in norm(f1['txt']) and norm(I['cah_1z']) in norm(f1['txt']) and '₡' not in f1['txt'], f1)
            ok(R, f'ajustes_{tg}', aj is not None and norm(aj) == money(0), {'ajustes': aj})
            ok(R, f'tu_mes_sin_monto_{tg}', tm and '₡' not in tm['amt'], tm)


async def c_historial(N, R):
    """Progreso › «Historial de pagos»: los 3 últimos pagos, monto money(total) y horas (spec 160)."""
    ho = horas_de_pagos(PAGOS_H, 900000, 173)
    ult = sorted(range(len(PAGOS_H)), key=lambda i: (PAGOS_H[i]['date'], i), reverse=True)[:3]
    for lang, tema, W in (('es', 'light', 320), ('en', 'dark', 440)):
        pg = await N.abrir(estado(lang, tema, payments=PAGOS_H), W, caso='k3-historial'); tg = f'{W}_{lang}_{tema}'
        await tab(pg, 'progress')
        # v7.111 · spec 6cb, 7: la tarjeta del historial pasa a una fila que abre la hoja de todos los pagos (shPays); los 3 últimos son las 3
        # primeras filas de esa hoja. Si la tarjeta sigue en Progreso (versiones de antes), se lee ahí
        filas = await pg.evaluate("()=>{let rs=[...document.querySelectorAll('#paysCard .row-btn')];if(!rs.length){const h=document.querySelector('#view [data-action=pays]');"
                                  "if(h){h.click();rs=[...document.querySelectorAll('#sheetBody [data-action=dhist]')].slice(0,3);}}"
                                  "const o=rs.map(r=>{const a=r.querySelector('.amt'),cl=a.cloneNode(true),s=cl.querySelector('small');"
                                  "const h=s?s.innerText:'';if(s)s.remove();return {id:r.dataset.p,amt:cl.textContent,h}});try{closeSheet(true)}catch(e){}return o;}")
        ok(R, f'tres_filas_{tg}', len(filas) == 3 and [f['id'] for f in filas] == [PAGOS_H[i]['id'] for i in ult], filas)
        for k, i in enumerate(ult):
            p = PAGOS_H[i]; f = filas[k] if k < len(filas) else None
            ok(R, f'monto_{p["id"]}_{tg}', f and norm(f['amt']) == money(p['total']), {'visto': f, 'esperado': money(p['total'])})
            ok(R, f'horas_{p["id"]}_{tg}', f and norm(f['h']) == f'{ho[p["id"]]:,} h', {'visto': f, 'esperado': f'{ho[p["id"]]} h'})
        await texto_limpio(pg, R, 'progreso')


async def c_meses(N, R):
    """Progreso › tarjeta del ahorro (#fundProg): el saldo y «{n} de lo básico», un decimal hacia abajo (spec 169).
    v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): «Hoy con 2 cajitas. Se quitan "Ahorro de emergencia" y "Se va primero" (o "Tu camino",
    que sale en su lugar)… Las cifras quitadas siguen en Progreso». Y 6bq.5b 7: «Las pruebas viejas que buscan lo quitado se actualizan citando
    esta regla». La cajita de Hoy (#fundMini) ya no está: los mismos montos y el mismo redondeo se miden donde la cifra sigue, y se comprueba que
    Hoy no la trae (ni el id ni el rótulo «Ahorro de emergencia», eb_fund)."""
    e_ = 400000
    casos = [(916000, 'es', 'light', 390), (1039960, 'es', 'dark', 390), (420000, 'es', 'light', 440), (388000, 'es', 'light', 320),
             (1200000, 'es', 'light', 390), (916000, 'en', 'dark', 320), (420000, 'en', 'light', 440)]
    for f, lang, tema, W in casos:
        pg = await N.abrir(estado(lang, tema, fund={'balance': f, 'monthly': 50000}, essentials=e_), W, caso='k4-meses'); tg = f'{f}_{W}_{lang}_{tema}'
        I = await I18N(pg, lang)
        # v7.114 · spec 6bq.5b 2 (M2): Hoy sin la cajita del ahorro. Se pide que Hoy esté pintado (#untilCard, «Hasta tu día de pago», que queda)
        # para que un Hoy vacío no pase por «no está»
        h = await pg.evaluate("()=>{const v=document.getElementById('view');return {hoy:!!v.querySelector('#untilCard'),mini:!!document.getElementById('fundMini'),"
                              "ebs:[...v.querySelectorAll('.eyebrow,.mx-lab')].map(x=>x.innerText)}}")
        ok(R, f'hoy_sin_fundMini_{tg}', h['hoy'] and not h['mini'] and not any(norm(x).lower() == norm(I['eb_fund']).lower() for x in h['ebs']), h)
        await texto_limpio(pg, R, 'hoy')
        # v7.114 · spec 6bq.5b 2: «Las cifras quitadas siguen en Progreso» → la tarjeta del ahorro (spec 6w.7): .big = el saldo, p.money = «{n} de lo básico»
        await tab(pg, 'progress')
        x = await pg.evaluate("()=>{const c=document.querySelector('#view #fundProg #fundTop');if(!c)return null;const n=c.querySelector('.big'),s=c.querySelector('p.money');return {num:n&&n.innerText,sub:s&&s.innerText}}")
        esp = I['sav_months'].replace('{months}', meses_txt(f, e_, I))
        ok(R, f'saldo_{tg}', x and norm(x['num'] or '') == money(f), {'visto': x, 'esperado': money(f)})
        ok(R, f'meses_{tg}', x and norm(x['sub'] or '') == norm(esp), {'visto': x, 'esperado': esp})
        R[f'info_visto_{tg}'] = {'progreso': x, 'esperado': [money(f), esp], 'hoy_rotulos': h['ebs']}   # para leer los valores, no solo el verde
        await texto_limpio(pg, R, 'progreso')


SOLO_LISTA_JS = "()=>!!document.querySelector('#view #dList')&&!document.querySelector('#view #dcar,#view .dcar-card,#view .dcar-pct,#view [data-action=dmode]')"


async def pct_muestra(pg, did):
    """v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista; se quitaron el carrusel y su barrita con «% pagado». El «{pct}% pagado» de una
    deuda sigue en la tarjeta de muestra de la hoja «Color de {debt}» (spec 6bp.1 regla 11): Deudas › la fila de la deuda › «Color ›». Devuelve ese
    texto, o None si la fila, «Color ›» o la muestra no están. (Antes se leía de la tarjeta del carrusel, '.dcar-card .dcar-pct'.)"""
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(250)
    f = pg.locator(f'#view #dList .row-btn[data-action=dhist][data-id="{did}"]')
    if not await f.count():
        return None
    await f.first.click(); await pg.wait_for_timeout(600)
    c = pg.locator('#sheet [data-action=dcol]')
    if not await c.count():
        return None
    await c.first.click(); await pg.wait_for_timeout(600)
    x = await pg.evaluate("()=>{const c=document.querySelector('#sheet .dc-prev .dcar-card .dcar-pct');return c&&c.innerText}")
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(250)
    return x


async def c_pct(N, R):
    """Deudas › cada deuda › «Color ›», tarjeta de muestra: «{pct}% pagado», hacia abajo y con tope de 99 (spec 2390). v7.114 · spec 6bq.5b 1 (M1): ya no hay carrusel en Deudas."""
    for lang, tema, W in (('es', 'light', 390), ('en', 'dark', 440)):
        e = estado(lang, tema, DEUDAS_P, 40000, PAGOS_P)
        pg = await N.abrir(e, W, caso='k5-pct'); tg = f'{W}_{lang}_{tema}'
        I = await I18N(pg, lang)
        await tab(pg, 'debts')
        ok(R, f'deudas_solo_lista_6bq5b_{tg}', await pg.evaluate(SOLO_LISTA_JS))   # v7.114 · spec 6bq.5b 1 (M1)
        vistos = {}
        for d in DEUDAS_P:
            x = await pct_muestra(pg, d['id'])
            if x is not None:
                vistos[d['id']] = norm(x)
        for d in DEUDAS_P:
            esp = I['e3_pct'].replace('{pct}', str(pct(CAPITAL_P[d['id']], d['balance'])))
            ok(R, f'pct_{d["id"]}_{tg}', vistos.get(d['id']) == norm(esp), {'visto': vistos.get(d['id']), 'esperado': esp})
        await texto_limpio(pg, R, 'deudas')


async def c_armar(N, R):
    """Armá tu plan: paso 2 «unos {n} meses antes … {mins}»; paso 5 «Tus pagos», «Lo de más», «{min} pasan a {next}»."""
    mins = sum(minimo(d) for d in DEUDAS_C)                          # 60,003
    mas = 30000
    n = meses(DEUDAS_C, mins) - meses(DEUDAS_C, mins + mas)          # 23 − 15 = 8
    f, pago5, sig = pasan_a(DEUDAS_C, PAGO_C)                        # Tarjeta A; 70,003 − 20,001 − 30,001 = 20,001; Tarjeta B
    for lang, tema, W in (('es', 'light', 390), ('en', 'dark', 320)):
        pg = await N.abrir(estado(lang, tema), W, caso='k6-armar'); tg = f'{W}_{lang}_{tema}'
        I = await I18N(pg, lang)
        st = await pg.evaluate(JS_PASO, 2); await pg.wait_for_timeout(350)
        await pg.fill('#wBudget', str(mas)); await pg.wait_for_timeout(350)
        t2 = await pg.evaluate("()=>document.getElementById('wBudgetR').innerText")
        esp2 = I['wz2_sooner'].replace('{n}', str(n)).replace('{mins}', money(mins))
        ok(R, f'paso2_{tg}', st == 2 and norm(t2) == norm(esp2), {'paso': st, 'visto': t2, 'esperado': esp2})
        await texto_limpio(pg, R, 'paso2')
        st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(450)
        x = await pg.evaluate("()=>({al:(document.querySelector('.wz-top .wz-stat .wz-v')||{}).innerText,"
                              "sum:Array.from(document.querySelectorAll('#wSum .brk-row')).map(r=>({l:r.querySelector('span').innerText,v:(r.querySelector('strong')||{}).innerText})),"
                              "mv:(document.querySelector('.wz-moves')||{}).innerText})")
        sm = {norm(r['l']): norm(r['v'] or '') for r in x['sum']}
        ok(R, f'paso5_al_mes_{tg}', st == 5 and norm(x['al']) == money(PAGO_C), x['al'])
        ok(R, f'tus_pagos_{tg}', sm.get(norm(I['wz5_row_mins'])) == money(mins), {'visto': sm, 'esperado': money(mins)})
        ok(R, f'lo_de_mas_{tg}', sm.get(norm(I['row_more'])) == money(PAGO_C - mins), {'visto': sm, 'esperado': money(PAGO_C - mins)})
        esp5 = sin_tags(I['wz5_moves'].replace('{min}', money(pago5)).replace('{next}', DEUDAS_C[sig]['name']))
        ok(R, f'pasan_a_{tg}', norm(x['mv'] or '') == esp5, {'visto': x['mv'], 'esperado': esp5, 'cae_primero': DEUDAS_C[f]['name']})
        await texto_limpio(pg, R, 'paso5')


async def c_centimos(N, R):
    """El reparto con céntimos (hacia abajo + mayor resto, suma exacta; piso del banco de 6bh.3) en «Pagos de este mes» y en las filas del paso 5."""
    esp = reparto(DEUDAS_C, PAGO_C)
    # 6bh.3 (K064, v7.109): C sube a su c hacia arriba (30,001) y A, la que recibe lo de más, da el colón; hasta la v7.108, [20002, 20001, 30000]
    ok(R, 'modelo_suma_exacta', sum(esp) == PAGO_C and esp == [20001, 20001, 30001] and enteros_v7108() == [20002, 20001, 30000], esp)
    porid = {d['id']: money(esp[i]) for i, d in enumerate(DEUDAS_C)}
    for lang, tema, W in (('es', 'light', 390), ('en', 'dark', 440)):
        pg = await N.abrir(estado(lang, tema), W, caso='k7-centimos'); tg = f'{W}_{lang}_{tema}'
        await hoja(pg, 'shMonth()')
        filas = await pg.evaluate("()=>Array.from(document.querySelectorAll('#payList .mp-row')).map(r=>({id:r.dataset.id,amt:r.querySelector('.amt').innerText}))")
        vistos = {f['id']: norm(f['amt']) for f in filas}
        ok(R, f'pagos_del_mes_{tg}', vistos == porid, {'visto': vistos, 'esperado': porid})
        await texto_limpio(pg, R, 'pagos_del_mes')
        st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(450)
        w = await pg.evaluate("()=>Array.from(document.querySelectorAll('.wz-rows .wz-row')).map(r=>({id:r.dataset.id||null,n:r.querySelector('span').childNodes[0].textContent,v:r.querySelector('strong').innerText}))")
        pornombre = {d['name']: money(esp[i]) for i, d in enumerate(DEUDAS_C)}
        vw = {norm(r['n']): norm(r['v']) for r in w}
        ok(R, f'paso5_filas_{tg}', st == 5 and vw == pornombre, {'visto': vw, 'esperado': pornombre})


async def c_texto(N, R):
    """k8: las cuatro pestañas y Ajustes, con céntimos y con historial, a 320 en inglés y a 440 en español."""
    for e, W in ((estado('en', 'dark', payments=PAGOS_H), 320), (estado('es', 'light', DEUDAS_P, 40000, PAGOS_P), 440)):
        pg = await N.abrir(e, W, caso='k8-texto')
        await texto_limpio(pg, R, 'hoy')
        for t_ in ('debts', 'savings', 'progress'):
            await tab(pg, t_); await texto_limpio(pg, R, t_)
        await hoja(pg, 'shMonth()'); await texto_limpio(pg, R, 'pagos_del_mes')
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
        await pg.evaluate("()=>shSettings()"); await pg.wait_for_timeout(500); await texto_limpio(pg, R, 'ajustes')


CASOS = [('k1-proximo', c_proximo), ('k2-ahorrar', c_ahorrar), ('k3-historial', c_historial), ('k4-meses', c_meses), ('k5-pct', c_pct),
         ('k6-armar', c_armar), ('k7-centimos', c_centimos), ('k8-texto', c_texto)]
# hueco 10 (las cifras que solo se comparaban con la v7.100): sus casos viven en k063/hueco10.py y usan las ayudas de aquí
from k063 import hueco10 as _h10
_h10.K = sys.modules[__name__]
CASOS += _h10.CASOS


async def main():
    if SOLO and not [n for n, _ in CASOS if n in SOLO]:
        print(json.dumps({'error': 'SOLO no nombra ningún caso', 'SOLO': SOLO, 'casos': [n for n, _ in CASOS]}, ensure_ascii=False))
        raise SystemExit(2)
    base = servir_html(HTML)
    malos, res = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME) if CHROME else await p.chromium.launch()
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            N = Nav(b, base); R = {}
            n0 = len(ERRS)
            try:
                await fn(N, R)
            except Exception as ex:
                R['ok_sin_excepcion'] = False; R['info_excepcion'] = traceback.format_exc()[-800:]
            finally:
                await N.cerrar()
            e = ERRS[n0:]
            R['ok_consola'] = not e
            if e:
                R['info_consola'] = e[:5]
            bad = [k for k, v in R.items() if k.startswith('ok_') and not v]
            res[nombre] = {'ok': not bad, 'malos': bad}
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False))
            if bad:
                malos.append((nombre, bad))
        await b.close()
    print(json.dumps({'resumen': res, 'html': HTML, 'letra': LETRA, 'reloj': RELOJ}, ensure_ascii=False))
    assert not malos, 'fallan: ' + json.dumps(malos, ensure_ascii=False)
    print('k063test: todo bien')


if __name__ == '__main__':
    asyncio.run(main())
