"""t66-sug · spec 6o.2 c (N4d; C15 y C33 [24 h, A]), K2 del borrador: la sugerencia del aguinaldo en filas.

Qué mide (a 390, español, el 5 nov 2026, la hoja abierta desde «Tu mes»):
  - «Con tu aguinaldo, te sugiero» y las filas «A tu ahorro», «A {name}», «Para vos» con los montos del modelo de C15 (sugerencia() de _v766.py,
    con A = round(aguinaldo)); las filas suman exacto money(A); ningún monto negativo;
  - C33: «A {name}» nombra la deuda que la hoja «Anotar un pago extra» trae elegida; con bola de nieve, ₡60,000 al mes, Visa ₡30,000 (mínimo
    ₡5,000) y Banco ₡500,000 (mínimo ₡20,000), es Banco (el plan ya termina Visa este mes);
  - sin deudas con saldo, o con una sola deuda de ₡0,40 y su pago del mes (8e.7, excepción de C33): sin fila «A …»; la misma deuda sin su pago del mes
    sí es la de «Anotar un pago extra» y lleva su fila (₡0);
  - casos: ₡100,000 con la meta en ₡10,000.50 (hoy suma 100,001); ₡2,270,446.61 con la meta en ₡2,805,031.50 (₡1,135,224 y ₡794,656; con la
    mitad del escrito daría ₡1,135,223 y ₡794,657); ₡1,22 con ₡0,50 de ahorro por llenar y la meta en ₡0,50; sin lo básico; ahorro lleno; sin deudas.
Con la v7.65 falla: no hay filas (una frase). v7.114 (6bn.7): el modelo topa la deuda en lo que le falta después de su fila (falla con c9643d7c en meta_50, sin_basico y ahorro_lleno).
Mutantes: «Para vos» como hoy (ag − ahorro − meta, sin redondear: falla con ₡10,000.50); C15 de la versión 3 (la mitad del escrito); «A {name}» con
targetDebt() (falla con Visa y Banco).
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (solo_este, estado, deuda, pago, poner, tx, money, sugerencia, abrir_ingreso_desde_tu_mes, texto_hoja, plano, cerrar_hoja,  # noqa: E402
                   reloj_de, fecha, a_pestana, tocar_texto, esperar)

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def est(ag, ess, fondo, debts, budget, method='snowball', pays=()):
    return estado(debts, list(pays), salary=900000, essentials=ess, budget=budget, payday=30, method=method, fund={'balance': fondo, 'monthly': 0},
                  aguinaldo=ag, aguiYear=2026, name='Ana', tips=dict(TIPS), toured=True)


CASOS = [
    # nombre, estado, saldo de la deuda que nombra (None: sin fila «A …»), nombre esperado
    ('meta_50', est(100000, 800000, 0, [deuda('m', 'Meta', 'card', 10000.5, 5000, 15)], 5000), 10000.5, 'Meta'),
    ('mitad_redondeada', est(2270446.61, 1000000, 0, [deuda('m', 'Préstamo', 'loan', 2805031.5, 60000, 15, apr=20)], 60000), 2805031.5, 'Préstamo'),
    ('chico', est(1.22, 1, 2.5, [deuda('m', 'Meta', 'card', 0.5, 0.5, 15)], 0.5), 'cualquiera', None),
    ('sin_basico', est(650000, 0, 0, [deuda('m', 'Tarjeta', 'card', 300000, 15000, 15)], 60000), 300000, 'Tarjeta'),
    ('ahorro_lleno', est(650000, 100000, 300000, [deuda('m', 'Tarjeta', 'card', 300000, 15000, 15)], 60000), 300000, 'Tarjeta'),
    ('sin_deudas', est(650000, 200000, 0, [deuda('m', 'Tarjeta', 'card', 0, 15000, 15)], 60000), None, None),
    ('c33_banco', est(400000, 100000, 0, [deuda('v', 'Visa', 'card', 30000, 5000, 15), deuda('b', 'Banco', 'loan', 500000, 20000, 20, apr=20)], 60000), 500000, 'Banco'),
    # excepción de C33 (borrador, «una deuda de ₡0,40 y su pago del mes»): con el pago del mes anotado, extraTarget() || targetDebt() no da ninguna
    ('centimos', est(650000, 200000, 0, [deuda('c', 'Centavitos', 'card', 0.4, 0.4, 15)], 0.4, pays=[pago('pc', 'c', '2026-11-03', 15000, 0)]), None, None),
    # control de la excepción: la misma deuda sin su pago del mes sí es la de «Anotar un pago extra», y la fila dice «A Centavitos ₡0» (6o.2 c dice «no da ninguna»;
    # aquí da una). Antes este caso estaba como «centimos» sin el pago y esperaba sin fila: no era el caso del borrador
    # v7.70, spec 6q.8 24 A: con ₡0 para la deuda no hay fila «A {name}»
    ('centimos_sin_pago', est(650000, 200000, 0, [deuda('c', 'Centavitos', 'card', 0.4, 0.4, 15)], 0.4), None, None),
]


def lo_que_falta(saldo, apr, fila):
    """6bn.7 y 6bn.2: lo que le falta a la deuda después de su fila del mes = techo(saldo + interés al céntimo − fila); un resto menor que ₡1 cuenta 0."""
    r = round(saldo + round(saldo * apr / 12 / 100 + 1e-9, 2) - fila, 2)
    return 0 if r < 1 else math.ceil(r - .005)


# v7.114, 6bn.7 «restando»: a la deuda nunca más de lo que le falta. (apr, fila del mes) de cada caso; los demás casos no llegan al tope
FALTA = {'meta_50': (30, 5000), 'sin_basico': (30, 60000), 'ahorro_lleno': (30, 60000), 'mitad_redondeada': (20, 60000)}
assert [lo_que_falta(10000.5, 30, 5000), lo_que_falta(300000, 30, 60000)] == [5251, 247500]


def filas(txt, L='es'):
    """Los montos que siguen a cada rótulo de la sugerencia (texto de la hoja, sin saltos)."""
    i = txt.find(tx(L, 'ing_sug_h'))
    if i < 0:
        return None
    s = txt[i + len(tx(L, 'ing_sug_h')):]
    out = {}
    m = re.search(re.escape(tx(L, 'ing_sug_fund')) + r'\s*(₡-?[\d,]+)', s)
    out['ahorro'] = m and m.group(1)
    m = re.search(r'(?:^|\s)A (?!tu ahorro)(.+?)\s*(₡-?[\d,]+)', s) if L == 'es' else None
    out['deuda'] = m and (m.group(1).strip(), m.group(2))
    m = re.search(re.escape(tx(L, 'ing_sug_you')) + r'\s*(₡-?[\d,]+)', s)
    out['vos'] = m and m.group(1)
    return out


def num(s):
    return int(s.replace('₡', '').replace(',', '')) if s else None


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-11-05')))
    for k, e, saldo, nombre in CASOS:
        await poner(pg, e)
        await abrir_ingreso_desde_tu_mes(pg)
        txt = plano(await texto_hoja(pg))
        f = filas(txt)
        await cerrar_hoja(pg)
        # la deuda que trae elegida «Anotar un pago extra» (lo que ya existía: la hoja de Hoy y su <select>)
        extra = None
        await a_pestana(pg, 'today')
        # v8 · spec 6v8.1 fila 26: el acceso de Hoy sale de la vista; se llega por «Anotar» en la barra › «Anotar un pago extra»
        await pg.click('.tabs [data-lg-anotar]'); await esperar(pg, 500)
        if await pg.locator('#sheet .an-fila[data-an=extra]').count():
            await pg.click('#sheet .an-fila[data-an=extra]'); await esperar(pg, 900)
            extra = await pg.evaluate("()=>{const s=document.querySelector('#sheet select');return s?s.options[s.selectedIndex].textContent.trim():null}")
            await cerrar_hoja(pg)
        R[f'info_{k}'] = {'filas': f, 'extra': extra, 'texto': txt[txt.find('Con tu'):][:200] if 'Con tu' in txt else txt[:160]}
        if f is None:
            R[f'ok_{k}_hay_sugerencia'] = False
            continue
        ag = e['aguinaldo']; A = int(math.floor(ag + .5))
        if saldo == 'cualquiera':
            ah, de, vos = sugerencia(ag, e['essentials'], e['fund']['balance'], None)
            de_p = num(f['deuda'][1]) if f['deuda'] else 0
            R[f'ok_{k}_suma_y_sin_negativos'] = num(f['ahorro']) is not None and num(f['vos']) is not None and num(f['ahorro']) + de_p + num(f['vos']) == A and min(num(f['ahorro']), de_p, num(f['vos'])) >= 0
            R[f'info_{k}_modelo_sin_deuda'] = (ah, de, vos)
            continue
        ah, de, vos = sugerencia(ag, e['essentials'], e['fund']['balance'], saldo, lo_que_falta(saldo, *FALTA[k]) if k in FALTA else None)
        R[f'info_{k}_modelo'] = (ah, de, vos)
        R[f'ok_{k}_ahorro'] = f['ahorro'] == money(ah)
        R[f'ok_{k}_vos'] = f['vos'] == money(vos)
        if nombre:
            R[f'ok_{k}_deuda'] = bool(f['deuda']) and f['deuda'] == (nombre, money(de))
            R[f'ok_{k}_misma_que_pago_extra'] = bool(f['deuda']) and extra == f['deuda'][0]
        else:
            R[f'ok_{k}_sin_fila_deuda'] = not f['deuda']
        tot = (num(f['ahorro']) or 0) + (num(f['deuda'][1]) if f['deuda'] else 0) + (num(f['vos']) or 0)
        R[f'ok_{k}_suma_el_aguinaldo'] = tot == A
    # el modelo da los números del borrador (si no, el modelo está mal)
    R['ok_borrador_mitad'] = sugerencia(2270446.61, 1000000, 0, 2805031.5)[:2] == (1135224, 794656)
    R['ok_borrador_meta_50'] = sugerencia(100000, 800000, 0, 10000.5) == (50000, 10001, 39999)
    R['ok_borrador_chico'] = min(sugerencia(1.22, 1, 2.5, 0.5)) >= 0 and sum(sugerencia(1.22, 1, 2.5, 0.5)) == 1
    R['errores'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-sug', caso)
