"""_v770.py · lo que comparten las pruebas de la v7.70 «PRO» (spec 6q). No es una prueba.

Puesta al día con el spec «6u, v7.80» (la v7.80 cambió el PRO a grupos con cajitas): `gasto` ya no lleva `g` (B3), `est_pro` guarda los grupos (`grp`, B1),
LEER lee `bgState()` (6u.6) y `dayAmount()` (B7), y el azar trae grupos buenos, que no suman y sin guardar (B0). Lo que 6u.3 retiró (proBox, proWeek,
proBars, proSpent) ya no se lee.

Se apoya en v766/_v766.py (y por él en v765 y v764): Playwright, reloj fijo, el estado escrito a mano, un JSON por caso, claves «ok_*» que deben
ser verdaderas, «ok_control_*» que demuestran que el caso mide algo, «info_*» que solo se leen, «errores*» vacíos, assert al final.

Ojo (regla 12): estas pruebas las escribió el mismo que construye la v7.70 (no había otro agente para escribirlas en esta sesión). Para que
puedan fallar de verdad:
  - los números esperados salen de pro_ref.py (escrito desde el spec 6q) o de los casos fijos del spec, nunca de la pantalla;
  - de la app se leen las cinco partes de monthParts() y las filas de monthPayments() (lo que ya prueban otras pruebas) y lo que se quiere medir;
  - cada prueba se vio fallar con la v7.66 (ab39654: no hay PRO) y con su mutante (mutantes.py).
Las de la cuenta (B) leen las funciones de la app (proBox, proQuin…); las de pantallas (C) leen lo que se ve.
"""
import datetime, json, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
sys.path.insert(0, AQUI)
from _v766 import (correr_casos, solo_este, js, a_pestana, abrir_ajustes, texto_hoja, titulo_hoja, tocar_marcado, tocar_texto, cargar_ejemplo,  # noqa: E402,F401
                   estado, deuda, pago, esperar, cerrar_hoja, ir, ANCHOS, CAJITA_JS, estado_app, abierta, confirmacion_abierta, marcar, numero,
                   BASE, APP, KEY_POR_DEFECTO, cerrar_recorrido, poner, cajita, caj_hoja, boton_hoja, vista, plano, rnd, money, fecha, reloj_de,
                   HOJA_CAJ_JS, campos_hoja)
import pro_ref as M  # noqa: E402

TIPS = {'today': True, 'debts': True, 'money': True, 'pro': True, 'savings': True, 'progress': True, 'progress2': True}


def pro(g=(), on=True, q=None):
    return {'on': on, 'g': list(g), 'q': q or {'on': False, 'a': 0}}


def gasto(i, d, a, k='otros', m='', src='pegado'):
    """Un gasto de la v7.80 (6u.2 B3): k ∈ casa, comida, pasajes, familia, gustos u otros; g ya no se usa."""
    return {'id': f'g{i}', 'd': d, 'a': a, 'k': k, 'm': m, 'src': src}


def est_pro(g=(), on=True, q=None, debts=(), payments=(), grp=None, **k):
    """grp: None (sin grupos guardados, B0), 'auto' (los 5 grupos con Σ a = lo básico, M.repartir) o la lista que se quiera guardar (B1)."""
    base = dict(salary=1450000, essentials=800000, budget=0, payday=30, fund={'balance': 0, 'monthly': 0, 'log': []}, yearly=[], name='Ana',
                tips=dict(TIPS), toured=True)
    base.update(k)
    e = estado(list(debts), list(payments), **base)
    e['pro'] = pro(g, on, q)
    if grp == 'auto':
        grp = M.repartir(round(e['essentials']))
    if grp is not None:
        e['pro']['grp'] = [dict(x) for x in grp]
    return e


# lo que se lee de la app: las cinco partes (las mismas de monthParts, que ya prueban otras) y lo del PRO de 6u.6 (bgState) y B7 (dayAmount)
LEER = r"""()=>{const p=monthParts(),f=freeCash(),has=typeof proQuin==='function',hb=typeof bgState==='function';
  return {parts:{inc:p.inc,ess:p.ess,debt:p.debt,fund:p.fund,yr:p.yr,live:p.live,free:f},has,hb,bg:hb?bgState():null,day:typeof dayAmount==='function'?dayAmount():null,
    quin:has?proQuin():null,list:typeof proList==='function'?proList().length:null,
    rows:(p.debt>0?monthPayments():[]).map(x=>({due:dueThisMonth(x.d),gone:!!x.d.gone,plan:x.plan,paidTotal:x.paidTotal||0,part:x.part||0,paid:!!x.paid,all:!!x.all /* v7.94 · spec 6ak.1: la marca («Sí, era todo» o terminada) */}))}}"""


async def leer_con(pg, est, hoy, hora=None):
    """Pone el estado en S (sin recargar) con el reloj en hoy a las 10:00 (o a la hora «HH:MM» que se pida) y lee todo."""
    await pg.clock.set_fixed_time(reloj_de(hoy) if not hora else reloj_de(hoy).replace('T10:00', 'T' + hora))
    return await pg.evaluate("(st)=>{S=Object.assign(sample(),JSON.parse(st));return (" + LEER + ")();}", json.dumps(est))


def filas_peso(app):
    """Las filas de «Pagos de este mes» con su peso para la quincena (N6, T10 A): con deudas con saldo, v7.94 · spec 6ak.1 (C1 de Revisión, la quincena del PRO) reemplaza 6y.1:
    máx(la parte del plan, lo pagado) en las filas de deudas vivas SIN marca y lo pagado (paidTotal) en las que tienen marca («Sí, era todo» o terminada con menos de su parte)
    y en las quitadas; sin deudas con saldo, lo pagado. Antes (6q K5 / 6y.1): la parte del plan (x.plan) en las vivas, aunque se hubiera pagado de más."""
    live = app['parts']['live']
    def peso(x):
        if live and not x['gone']:
            return x['paidTotal'] if x['all'] else max(x['plan'] or 0, x['paidTotal'])
        return x['paidTotal']
    return [(x['due'], peso(x)) for x in app['rows']]


def dia(s):
    return datetime.date.fromisoformat(s)


def mas(d, n):
    return (d + datetime.timedelta(days=n)).isoformat()


# ---------------------------------------------------------------- escenarios al azar (semilla fija)
def azar(rng, hoy):
    """Un estado al azar con gastos de todo tipo alrededor de hoy (±45 días), algunos rotos, con o sin deudas, ahorro, gastos del año y quincena."""
    sal = rng.choice([0, 350000, 650000, 1000000, 1450000, 2300000, 452317]) + rng.choice([0, 0, 0.48, 0.5])
    ess = rng.choice([0, 200001, 400000, 650000, 800000, 333333.33])
    fm = rng.choice([0, 0, 20000, 60000, 200000])
    yr = [] if rng.random() < .6 else [{'id': 'y1', 'name': 'Marchamo', 'amount': rng.choice([120000, 210001, 15000]), 'month': 12}]
    pd = rng.choice([1, 5, 15, 24, 25, 30, 31])
    debts, pays = [], []
    if rng.random() < .55:
        n = rng.randint(1, 3)
        for i in range(n):
            debts.append(deuda(f'd{i}', f'Deuda {i}', rng.choice(['card', 'loan']), rng.choice([0, 30000, 150000, 900000]), rng.choice([20000, 30000, 50000]),
                               rng.choice([3, 10, 15, 16, 20, 28, 31]), apr=rng.choice([0, 24, 36])))
        for j in range(rng.randint(0, 3)):
            dd = hoy.replace(day=rng.randint(1, hoy.day))
            pays.append(pago(f'p{j}', rng.choice([d['id'] for d in debts] + ['dx']), dd.isoformat(), rng.choice([10000, 20000, 50000, 80000])))
    budget = sum(d['min'] for d in debts) + rng.choice([0, 0, 10000, 50000])
    log = []
    if fm and rng.random() < .7:
        for j in range(rng.randint(1, 3)):
            log.append({'id': f'f{j}', 'date': mas(hoy, -rng.randint(0, 40)), 'amount': rng.choice([10000, 60000, -5000])})
    g = []
    for i in range(rng.randint(0, 12)):
        k = rng.choice(M.GRUPOS)
        a = rng.choice([1, 999, 2500, 6450, 35000, 150000, 400001, 520000])
        x = gasto(i, mas(hoy, rng.randint(-45, 2)), a, k, rng.choice(['', 'SODA', 'AUTOMERCADO']), rng.choice(['pegado', 'mano']))
        if rng.random() < .08:
            x = dict(x, a=rng.choice([0, -5, 6.45, 1e12, 'x']))
        if rng.random() < .05:
            x = dict(x, d='2026-02-30')
        if rng.random() < .05:
            x = dict(x, k='xx')
        if rng.random() < .1:
            x = dict(x, g=rng.choice(['b', 'q', 'zz']))   # g ya no se usa (6u.2 B3): lo que traiga no cambia nada
        g.append(x)
    q = {'on': rng.random() < .8, 'a': rng.choice([1, 300000, 700000, 999999, 2000000, 0])}
    cur = '₡' if rng.random() < .85 else '$'
    # los grupos (6u.2 B0/B1): buenos (Σ a = lo básico), que no suman (B0), con montos en 0 (B1c) o sin guardar
    r = rng.random()
    ei = round(ess)
    if r < .62 and ei > 0:
        grp = M.repartir(ei)
        if rng.random() < .3:   # otro reparto, con un grupo en 0 (a_i = 0, B6)
            grp = [dict(x, a=0) for x in grp]
            grp[rng.randrange(5)]['a'] = ei
            grp[rng.randrange(5)]['c'] = rng.choice(M.COLORES)
    elif r < .72 and ei > 0:
        grp = [dict(x, a=x['a'] + (1000 if x['id'] == 'casa' else 0)) for x in M.repartir(ei)]   # no suman lo básico
    elif r < .8:
        grp = [dict(x, a=0) for x in M.repartir(max(ei, 5))]                                       # todo en 0
    else:
        grp = None
    e = est_pro(g, on=rng.random() < .9, q=q, debts=debts, payments=pays, salary=sal, essentials=ess, budget=budget, payday=pd,
                fund={'balance': rng.choice([0, 50000]), 'monthly': fm, 'log': log}, yearly=yr, cur=cur, grp=grp)
    return e
