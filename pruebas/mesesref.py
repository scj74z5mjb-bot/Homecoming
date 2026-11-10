# mesesref.py · los meses de «Terminás todo en unos {n} meses» (Tu plan, Deudas) según el modelo independiente fechaquieta_ref.py (escrito solo desde el spec,
# con Decimal), para que las pruebas no lean el número de la propia app. v7.61 (spec cierre de v7.60, puntos 6, 7 y 9): la base es el 1.º del mes y N cuenta este mes.
# Uso: from mesesref import meses, fin_tu_plan
#   meses(debts, budget, method='snowball', hoy='2026-10-03', payments=())    # debts y payments con la forma que guarda la app (balance, apr, min, ins, type; debt, date, total…)
#   fin_tu_plan(debts, budget, method, ...) -> 'Terminás todo en unos N meses.' / 'Everything is paid in about N months.' (N de calendario, 6bl.3: «este mes» si N es 0, «en 1 mes» si N es 1)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fechaquieta_ref as FQ


def meses(debts, budget, method='snowball', hoy='2026-10-03', payments=()):
    rh = [FQ.deuda(d['id'], d['balance'], d['apr'], d['min'], ins=d.get('ins', 0), cuota=d['type'] == 'cuotas') for d in debts if d['balance'] > 0.005]
    rp = [FQ.pago_normal(q['debt'], q['date'], q['total'], q.get('interest', 0), q.get('ins', 0), bool(q.get('extra'))) for q in payments]
    return FQ.n_calendario(FQ.terminas(rh, rp, hoy, budget, method))   # v7.113 · 6bl.3: meses de calendario (antes ['N'], los meses del plan)


def fin_tu_plan(debts, budget, method='snowball', lang='es', hoy='2026-10-03', payments=()):
    n = meses(debts, budget, method, hoy, payments)
    # v7.113 · spec 6bl.3 (opción A): N = 0 «este mes», N = 1 «en 1 mes»
    if lang == 'es': return 'Terminás todo este mes.' if n == 0 else 'Terminás todo en 1 mes.' if n == 1 else f'Terminás todo en unos {n} meses.'
    return 'Everything is paid this month.' if n == 0 else 'Everything is paid in 1 month.' if n == 1 else f'Everything is paid in about {n} months.'


def fin_estado(S, lang='es', hoy='2026-10-03'):
    """Lo mismo, con las deudas, el pago, el camino y los pagos como los dejó la app en `S` (la deuda de la bienvenida, «Faltan de anotar», se ajusta sola al agregar otras: no vale el número que escribió la prueba)."""
    return fin_tu_plan(S['debts'], S['budget'], S['method'], lang, hoy, S.get('payments', ()))


NOTA_CUOTAS = {'es': 'Tus compras a cuotas no cobran intereses: se terminan solas, con su cuota.',
               'en': 'Your installment purchases charge no interest: they end on their own, with their installment.'}


def linea_plan(debts, budget, lang, va=None, cuotas=True, S=None, hoy='2026-10-03'):
    """Lo que dice #planOrder en Deudas › Tu plan (spec cierre de v7.60, punto 9): «Lo de más va a {va}. » (solo con lo de más, varias deudas y no solo compras a cuotas; `va` es el nombre o «A y B»)
    + «Terminás todo en unos {n} meses.» (n del modelo independiente; con `S` toma las deudas como las dejó la app) + la nota de las compras a cuotas, si hay."""
    fin = fin_estado(S, lang, hoy) if S else fin_tu_plan(debts, budget, 'snowball', lang, hoy)
    return ((f'Lo de más va a {va}. ' if lang == 'es' else f'What you add on top goes to {va}. ') if va else '') + fin + ((' ' + NOTA_CUOTAS[lang]) if cuotas else '')
