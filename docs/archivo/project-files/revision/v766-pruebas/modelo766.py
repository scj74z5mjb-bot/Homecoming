# Modelo del revisor para la v7.66 «Tu mes» (19 oct). Escrito desde el texto: spec 6e7 (el período), 6l R («La cuenta cuadra siempre»),
# U6 («Cálculo» y «Ajustes») y el borrador de convenciones (N1, N2, N4d, C1–C5, C15). Aritmética exacta (enteros y Fraction), sin el JS de la app.
from fractions import Fraction as Fr
from datetime import date, timedelta
import calendar, math

def jround(x):
    """Math.round de JS: la mitad sube (hacia +∞). Exacto con Fraction."""
    x = Fr(x); return math.floor(x + Fr(1, 2))

def ultimo_dia(y, m): return calendar.monthrange(y, m)[1]

def dia_de_pago(y, m, P):
    """el día de pago de ese mes; si no existe (31 en noviembre), el último día del mes (spec 6e7, borrador §0)"""
    while m < 1: m += 12; y -= 1
    while m > 12: m -= 12; y += 1
    return date(y, m, min(P, ultimo_dia(y, m)))

def periodo(hoy, payday):
    """del último día de pago (incluido) al siguiente; days = largo del período (28 a 31)"""
    P = max(1, min(31, int(payday or 1)))
    last = dia_de_pago(hoy.year, hoy.month, P)
    if last > hoy: last = dia_de_pago(hoy.year, hoy.month - 1, P)
    nxt = dia_de_pago(last.year, last.month + 1, P)
    return last, nxt, (nxt - last).days

def dias_al_pago(hoy, payday):
    """la cajita de los días: de hoy al siguiente día de pago; el día de pago cuenta el siguiente período; nunca menos de 1"""
    last, nxt, _ = periodo(hoy, payday); return max(1, (nxt - hoy).days)

def partes(S, hoy):
    """6l R: cada parte redondeada como se muestra; lo que te queda = ingreso − lo básico − deudas − ahorro − gastos del año.
    Deudas (R6 a): con deudas con saldo, el pago al mes; sin deudas con saldo, lo pagado (pagos que no son extra) desde el último día de pago hasta hoy."""
    last, _, _ = periodo(hoy, S['payday'])
    live = any(Fr(str(d['balance'])) > Fr(5, 1000) for d in S['debts'])
    plan = jround(Fr(str(S['budget'])))
    paid = jround(sum((Fr(str(p['total'])) for p in S['payments'] if not p.get('extra') and last.isoformat() <= p['date'] <= hoy.isoformat()), Fr(0)))
    yr = sum(0 if (y.get('once') and y.get('paid')) else jround(Fr(str(y['amount'])) / 12) for y in S['yearly'])
    p = dict(inc=jround(Fr(str(S['salary']))), ess=jround(Fr(str(S['essentials']))), debt=plan if live else paid, fund=jround(Fr(str(S['fund']['monthly']))), yr=yr, live=live)
    p['free'] = p['inc'] - p['ess'] - p['debt'] - p['fund'] - p['yr']; return p

def por_dia(free, days, cur):
    """N1: hacia abajo, a la centena en colones y a la unidad en otra moneda; 0 si no queda nada (C2, C5)"""
    st = 100 if cur == '₡' else 1
    if free <= 0: return 0
    return (free // days) // st * st

def division_hoja(free, days):
    """N2 fila 2 con C4 (A): hacia abajo a la unidad"""
    return free // days

def sale_cajita(S, free, a):
    """C5 (A): sin cajita sin lo básico, con lo que te queda en 0 o menos, o con la cuenta en 0"""
    return Fr(str(S['essentials'])) > 0 and free > 0 and a > 0

# ---- C15: la sugerencia del aguinaldo en filas ----
def agui_hoy(ag, f, ess, saldo_meta):
    """la cuenta de hoy (aguiPlanText): devuelve los montos sin redondear y los que se muestran"""
    ag, f, ess = Fr(str(ag)), Fr(str(f)), Fr(str(ess)); goal = 3 * ess
    to_fund = min(max(Fr(0), goal - f), Fr(jround(ag * Fr(1, 2))))
    to_debt = min(Fr(str(saldo_meta)), Fr(jround((ag - to_fund) * Fr(7, 10)))) if saldo_meta is not None else Fr(0)
    you = ag - to_fund - to_debt
    return dict(ag=jround(ag), fondo=jround(to_fund), meta=jround(to_debt), vos=jround(you), vos_crudo=you)

def agui_c15(ag, f, ess, saldo_meta):
    """C15 tal como lo escribe el borrador: «Para vos» = aguinaldo redondeado − las otras dos filas ya redondeadas (las otras dos, como hoy)"""
    h = agui_hoy(ag, f, ess, saldo_meta); h = dict(h); h['vos'] = h['ag'] - h['fondo'] - h['meta']; return h

def agui_redondeo_primero(ag, f, ess, saldo_meta):
    """otro orden (propuesta del revisor): se redondean el aguinaldo y el ahorro antes de calcular la meta; «Para vos» es lo que queda"""
    agr = jround(Fr(str(ag))); goal = 3 * Fr(str(ess))
    fondo = jround(min(max(Fr(0), goal - Fr(str(f))), Fr(jround(Fr(agr, 1) * Fr(1, 2)))))
    meta = min(jround(Fr(str(saldo_meta))), jround(Fr(agr - fondo) * Fr(7, 10))) if saldo_meta is not None else 0
    return dict(ag=agr, fondo=fondo, meta=meta, vos=agr - fondo - meta)

# ---- U6: las horas ----
def horas_mes(x):
    """U6 «Cálculo»: h = Math.round(lo escrito) (num() ya lo leyó); válido 1–112; S.hours = Math.round(h × 52 ÷ 12). None si no es válido"""
    h = jround(Fr(str(x)))
    if not (1 <= h <= 112): return None
    return jround(Fr(h * 52, 12))

def horas_semana(S_hours):
    """U6 «Ajustes»: la fila y la hoja muestran round(S.hours × 12 ÷ 52)"""
    return jround(Fr(str(S_hours)) * 12 / 52)

def revelacion(deuda, sal, S_hours):
    """U6 cálculo 6 y 6e: horas = round(deuda ÷ (salario ÷ S.hours)); por hora = salario ÷ S.hours"""
    hr = Fr(str(sal)) / S_hours
    return jround(Fr(str(deuda)) / hr), hr

def avisa_por_hora(sal, S_hours, cur='₡'):
    return Fr(str(sal)) / S_hours < (500 if cur == '₡' else 1)
