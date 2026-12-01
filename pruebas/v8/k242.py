"""v8 · spec 6v8.114 (K242; Wil 1 dic 00:46:48Z, «El mes suma el plan»): el pago de la bienvenida con respuesta cuenta dentro del pago al mes.
Caso de Revisión (revision/2026-12-01-k179-k97/k97.py): D0 tarjeta ₡500,000 al 32.96 % (mínimo ₡26,000), D1 tarjeta ₡465,000 al 36 % (mínimo
₡24,000), D2 compra a cuotas ₡114,000 (₡57,000 al mes); ₡203,500 en la bienvenida (2 oct) con respuesta D1; bola de nieve; reloj 3 oct 2026.
  c300           con ₡300,000: D1 pagada con ₡203,500, D0 pide ₡39,500, D2 ₡57,000; el mes (filas) suma ₡300,000; Hoy sin «No alcanza»
  c407           con ₡407,000: D0 pide ₡146,500; el mes suma ₡407,000; Hoy sin «No alcanza»
  control_ya_pague  el mismo ₡203,500 anotado con «Ya pagué» a D1 (pago normal, no de la bienvenida): las filas igual que con K242 apagado
                 (P6 a, F5 A, K039 A: D0 ₡219,000, el mes ₡479,500)
  control_sin_exceso  ₡10,000 en la bienvenida con respuesta D1 (no pasa su parte): igual que con K242 apagado
  tope_bienvenida  punto 5: D0 con «Ya pagué» ₡60,000 y ₡10,000 de la bienvenida a D0: solo cuentan esos ₡10,000; D1 pide ₡207,000
                 (sin el tope, ₡173,000; sin K242, ₡217,000)
Cifras esperadas: las del punto 9 del spec, cuentas a mano desde la regla. Mutante: K242=0 (window.__k242 = false) hace fallar c300 y c407.
Uso (desde pruebas/): CHROME=… python3 v8/k242.py   (APPDIR=copia; SOLO=c300). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RELOJ = '2026-10-03T12:00:00-06:00'
INIT = ('window.__k242=false',) if os.environ.get('K242') == '0' else ()
FILAS = "()=>monthPayments().map(x=>[x.d.id,x.paid?x.paidTotal:x.amount,!!x.paid])"
SIN = "()=>{const k=window.__k242;window.__k242=false;try{return monthPayments().map(x=>[x.d.id,x.paid?x.paidTotal:x.amount,!!x.paid])}finally{window.__k242=k}}"


def deudas():
    return [C.deuda('d0', 'D0', 'card', 500000, 26000, 1, apr=32.96), C.deuda('d1', 'D1', 'card', 465000, 24000, 8, apr=36),
            C.deuda('d2', 'D2', 'cuotas', 114000, 57000, 25, apr=0)]


def bienvenida(total, to='d1'):
    return {'id': 'g1', 'debt': 'gone', 'date': '2026-10-02', 'total': total, 'interest': 0, 'ins': 0, 'pre': 1, 'to': to}


async def leer(b, est):
    ctx, pg, errs = await C.abrir(b, est, reloj=RELOJ, init=INIT)
    d = {'filas': await pg.evaluate(FILAS), 'sin': await pg.evaluate(SIN)}
    d['mes'] = sum(x[1] for x in d['filas'])
    await C.ir(pg, 'today')
    d['hoy_no_alcanza'] = 'No alcanza' in await pg.evaluate("()=>document.getElementById('view').innerText")
    d['errores'] = errs[:3]
    await ctx.close()
    return d


def fila(d, i):
    return next((x for x in d['filas'] if x[0] == i), None)


def caso_plan(bud, d0):
    async def fn(b):
        a = await leer(b, C.estado(deudas(), [bienvenida(203500)], budget=bud, method='snowball'))
        return {'a': a,
                'ok_d1_pagada_con_lo_pagado': fila(a, 'd1') == ['d1', 203500, True],
                'ok_d0_pide': (fila(a, 'd0') or [0, 0])[1] == d0,
                'ok_cuotas': fila(a, 'd2') == ['d2', 57000, False],
                'ok_el_mes_suma_el_plan': a['mes'] == bud,
                'ok_hoy_sin_no_alcanza': not a['hoy_no_alcanza'],
                'errores': a['errores']}
    return fn


async def control_ya_pague(b):
    pago = C.pago('n1', 'd1', '2026-10-02', 203500)
    a = await leer(b, C.estado(deudas(), [pago], budget=300000, method='snowball'))
    return {'a': a, 'ok_control_igual_sin_k242': a['filas'] == a['sin'], 'ok_control_d0_219000': (fila(a, 'd0') or [0, 0])[1] == 219000,
            'ok_control_mes_479500': a['mes'] == 479500, 'errores': a['errores']}


async def control_sin_exceso(b):
    a = await leer(b, C.estado(deudas(), [bienvenida(10000)], budget=300000, method='snowball'))
    return {'a': a, 'ok_control_igual_sin_k242': a['filas'] == a['sin'], 'errores': a['errores']}


async def tope_bienvenida(b):
    # punto 5 (tope del pago de la bienvenida; Revisión 1 dic 01:39Z: el mutante «sin tope» lo agarraba un caso de 307): D0 (parte ₡26,000)
    # con «Ya pagué» ₡60,000 y ₡10,000 de la bienvenida con respuesta D0. Los pagos normales llenan la parte; del exceso de ₡44,000 solo cuentan
    # los ₡10,000 de la bienvenida: D0 cuenta ₡36,000 y D1 pide 300,000 − 36,000 − 57,000 = ₡207,000. Sin tope: ₡173,000. Sin K242: ₡217,000.
    a = await leer(b, C.estado(deudas(), [C.pago('n0', 'd0', '2026-10-02', 60000), bienvenida(10000, 'd0')], budget=300000, method='snowball'))
    return {'a': a, 'ok_d1_pide_207000': (fila(a, 'd1') or [0, 0])[1] == 207000, 'ok_cuotas': fila(a, 'd2') == ['d2', 57000, False],
            'ok_control_sin_k242_217000': next((x[1] for x in a['sin'] if x[0] == 'd1'), None) == 217000, 'errores': a['errores']}


if __name__ == '__main__':
    C.correr([('c300', caso_plan(300000, 39500)), ('c407', caso_plan(407000, 146500)), ('control_ya_pague', control_ya_pague),
              ('control_sin_exceso', control_sin_exceso), ('tope_bienvenida', tope_bienvenida)], 'k242')
