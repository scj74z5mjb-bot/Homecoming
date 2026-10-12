# S1b · «Por día»: la cuenta, escrita aparte en Python desde los datos guardados (S), contra lo que muestra la pantalla (la cajita y las tres filas de su hoja).
# Lo que te queda = salario − lo básico − (lo del plan si hay deudas vivas; si no, lo pagado desde el último día de pago) − ahorro al mes − gastos del año ÷ 12 (cada uno con Math.round);
# días = de un día de pago al siguiente (el ciclo, nunca los que faltan); por día = ⌊lo que te queda ÷ días⌋; la cajita: hacia abajo a la centena en colones, a la unidad en dólares; sin cajita si da 0.
# Los 7 ejemplos de la maqueta (base, cards, small, house, tight, split, cuotas) + base en dólares + base con poco (menos de ₡100 por día) + base con día de pago 1 y 5 (ciclos de 31 días; el 5 es hoy).
# Uso: APP=O python3 o4-pordia.py [--romper]    --romper cambia en la página los días del ciclo por los que faltan (el error de O2c): tiene que fallar.
import sys, os, asyncio, json, math, calendar, re
from datetime import date, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O'); ROMPER = '--romper' in sys.argv
HOY = datetime(2026, 10, 5, 15, 0, 0)
def jround(x):
    try: x = float(x)
    except (TypeError, ValueError): return 0
    return 0 if math.isnan(x) else math.floor(x + 0.5)
def mk(y, m, P):
    while m < 0: y -= 1; m += 12
    while m > 11: y += 1; m -= 12
    return date(y, m + 1, min(P, calendar.monthrange(y, m + 1)[1]))
def ciclo(S):
    try: P = int(float(S.get('payday') or 1)) or 1
    except ValueError: P = 1
    P = max(1, min(31, P))
    last = mk(HOY.year, HOY.month - 1, P)
    if last > HOY.date(): last = mk(HOY.year, HOY.month - 2, P)
    nxt = mk(last.year, last.month, P)   # el mes siguiente (month es 1..12, mk usa 0..11)
    return last, nxt, max(1, round((nxt - last).days))
def cuenta(S):
    last, nxt, dias = ciclo(S)
    live = any((d.get('balance') or 0) > .005 for d in S['debts'])
    since, now = last.isoformat(), HOY.date().isoformat()
    paid = jround(sum(float(p.get('total') or 0) for p in S['payments'] if not p.get('extra') and since <= p['date'] <= now))
    plan = jround(S.get('budget'))
    yr = sum(0 if (y.get('once') and y.get('paid')) else jround(float(y['amount']) / 12) for y in S['yearly'])
    free = jround(S.get('salary')) - jround(S.get('essentials')) - (plan if live else paid) - jround(S['fund'].get('monthly')) - yr
    st = 100 if (S.get('cur') or '₡') == '₡' else 1
    pdia = math.floor(free / dias) if free > 0 else 0
    return {'free': free, 'dias': dias, 'pdia': pdia, 'caja': (pdia // st) * st if free > 0 else 0}
def n(s): return int(re.sub(r'[^\d]', '', s)) if s and re.search(r'\d', s) else None
CASOS = [(d, '') for d in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas')] + [('base', "S.cur='$';"), ('base', 'S.salary=S.salary-freeCash()+2999;'), ('base', 'S.payday=1;'), ('base', 'S.payday=5;')]
async def main(b):
    mal = []; filas = []
    ctx, pg = await abrir(b, APP, 390, 844, 'light')
    for dem, ex in CASOS:
        await pg.evaluate(f"closeSheet(true);loadDemo('{dem}');S.toured=true;S.tips={{debts:1,progress:1,money:1}};{ex}save();tab='savings';render()"); await pg.wait_for_timeout(700)
        if ROMPER: await pg.evaluate("dayAmount=function(){const free=freeCash(),st=(S.cur||'₡')==='₡'?100:1;return free>0?Math.floor(Math.floor(free/daysToPay())/st)*st:0;};render()"); await pg.wait_for_timeout(400)
        S = json.loads(await pg.evaluate('JSON.stringify(S)'))
        e = cuenta(S)
        caja = await pg.evaluate("(()=>{const b=document.querySelector('#wkMini');return b?b.querySelector('.num').textContent:null})()")
        hoja = None
        if caja is not None:
            await pg.click('#wkMini'); await pg.wait_for_timeout(500)
            hoja = await pg.evaluate("[...document.querySelectorAll('#sheet .px-calc .runway')].map(r=>[...r.children].map(c=>c.textContent))")
        vista = {'caja': n(caja), 'free': n(hoja[0][1]) if hoja else None, 'dias': n(hoja[1][0]) if hoja else None, 'pdia': n(hoja[1][1]) if hoja else None, 'red': n(hoja[2][1]) if hoja else None}
        esp = {'caja': e['caja'] or None, 'free': e['free'] if e['caja'] else None, 'dias': e['dias'] if e['caja'] else None, 'pdia': e['pdia'] if e['caja'] else None, 'red': e['caja'] or None}
        nom = dem + (' $' if '$' in ex else ' poco' if '2999' in ex else ' pago el 1' if 'payday=1;' in ex else ' pago el 5' if 'payday=5;' in ex else '')
        ok = vista == esp and (caja is None or caja.startswith('unos ' + ('$' if '$' in ex else '₡')))
        filas.append((nom, e['free'], e['dias'], e['pdia'], e['caja'], caja, 'igual' if ok else 'DISTINTO'))
        if not ok: mal.append(f'{nom}: python {esp} · pantalla {vista} ({caja!r})')
    if pg.errs: mal.append(f'consola {pg.errs[:2]}')
    await ctx.close()
    print('copia:', APP, '| romper:', ROMPER)
    print('  ejemplo        lo que te queda  días  por día  cajita(py)  pantalla')
    for f in filas: print('  %-14s %15s %5s %8s %10s   %-14s %s' % f)
    print('casos:', len(filas), '| distintos:', len(mal))
    for x in mal: print('  ', x)
    print('OK' if not mal else 'FALLA')
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
