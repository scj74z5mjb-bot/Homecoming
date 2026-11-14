"""bu_todo.py · v7.116, spec 6bu.9 (b2-7): lo de más que paga todo de una vez se recorta a «lo que se debe», con `wz_budget_all`. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.9 y 6bu.15 (puntos 15, 16, 21 y 22). Reloj fijo: 13 nov
2026, 10:00 de Costa Rica. Los montos se escriben (fill). «Lo que se debe» sale de `modelo()` (abajo), escrito desde 6bu.9 sin leer el código:
  por deuda con saldo: interés = cents(saldo × tasa ÷ 1200), o el ya anotado este mes si es mayor; suma exacta (al céntimo) de póliza + cents(saldo +
  interés); una sola vez hacia arriba al colón. Una compra a cuotas con más de una cuota por pagar → no hay «lo que se debe» (no avisa, no recorta);
  en su última cuota cuenta su saldo. En Armá tu plan los saldos son los de wizAll() (los de hoy).

Casos (SOLO=caso):
 Fallan con la v7.115:
  t15_paso2     el ejemplo de dos deudas de 6bu.9 (Tarjeta Roja ₡400,000 al 36% mín. ₡20,000; Préstamo del banco ₡720,000 al 24% con póliza
                ₡5,000, cuota ₡36,000): ₡5,000,000 de más en el paso 2 → `wz_budget_all` en wBudgetR, «Siguiente» avanza, al volver al paso 2 el
                campo dice 1,095,400, y al terminar S.budget = ₡1,151,400 (la v7.115 deja ₡5,056,000).
  t15_more5     lo mismo en la fila «Lo de más» del paso 5 (Enter) → toast `wz_budget_all` y wiz.more = 1,095,400.
  t15_bAmt      lo mismo en «Cuánto pago al mes» → toast `wz_budget_all` y S.budget = ₡1,151,400.
  t15_centimos  ₡100,000 y ₡200,000 al 10% y ₡300,001 al 7%: el pago queda en ₡604,252.
  t16_azar      N escenarios al azar (N=400 por defecto; semilla fija): de 1 a 5 deudas, pólizas, céntimos, compras a cuotas (en su última cuota y
                con varias), bola de nieve y avalancha, y a veces un pago ya anotado este mes. «Lo que se debe» es, por definición (6bu.9, 116-Q38),
                el monto entero más chico con el que simulate termina en el mes 1, y se busca con el motor de la app (MINIMO_SIM): en el paso 2 con
                simulate(wizAll()); en «Cuánto pago al mes» con simulate(monthBase(S.debts), X, S.method, {int1: recInt(S.debts)}) (los saldos de
                inicio de mes con el interés ya anotado, 8e.5). En TODOS los escenarios, con ₡40,000,000 de más: si hay monto, la app avisa y deja
                ese monto (entero; con él simulate termina en el mes 1 y con ₡1 menos no); si no, no avisa ni recorta. En la cuarta parte, además,
                lo que se debe − ₡1 no avisa ni recorta (punto 20). bAmt se prueba en la mitad de los escenarios y en todos los que tienen un pago.
                Lleva dos controles adentro, que pasan con la v7.115 y validan el modelo de Python (regla 10): sin pago anotado, modelo() = la
                búsqueda con wizAll(); y modelo_mes() (saldo + capital de lo pagado este mes, el interés anotado si es mayor) = la búsqueda con
                monthBase, con y sin pago.
 Controles (pasan con la v7.115 y con la v7.116):
  t15_simulate  simulate con ₡1,151,400 termina en 1 mes y con ₡1,151,399 no; con ₡604,252 en 1 mes y con ₡604,251 en 2 (el modelo y el motor
                dicen lo mismo, así que las cifras de arriba son las del motor).
  t20_menos_1   ₡1,095,399 de más en el paso 2 (₡1 por debajo) → sin aviso, wiz.more = 1,095,399, y el plan no termina en el mes 1.
  t21_cuotas    Tarjeta ₡400,000 al 36% y una compra ₡300,000 con cuota ₡50,000: ₡5,000,000 de más → sin aviso y S.budget = mínimos + 5,000,000.
                Mutante: recortar también con cuotas.
  t22_sin_tocar S.budget ₡520,000 con una sola deuda que debe ₡100,000: pasar por el paso 2 sin tocar el campo → el pago sigue en ₡520,000, sin aviso.
                Mutante: recortar aunque el campo no se tocó.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_todo.py   (APPDIR=copia; V115=carpeta; N=400)
"""
import math, os, random, sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

N = int(os.environ.get('N', '400'))
HOY = '2026-11'


def cents(x):
    return float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def modelo(debts, payments=()):
    """«Lo que se debe» (6bu.9) o None. debts: dicts del estado; payments: los del estado (cuenta el interés ya anotado este mes)."""
    tot = Decimal('0')
    for d in debts:
        b = d['balance']
        if not b > .005:
            continue
        if d['type'] == 'cuotas':
            if b > d['min'] + .005:   # más de una cuota por pagar
                return None
            tot += Decimal(str(cents(b)))
            continue
        i = cents(b * (d.get('apr') or 0) / 1200)
        an = sum(p.get('interest', 0) for p in payments if p['debt'] == d['id'] and p['date'][:7] == HOY and not p.get('extra'))
        i = max(i, an)
        ins = d.get('ins', 0) if d['type'] == 'loan' else 0
        tot += Decimal(str(ins)) + Decimal(str(cents(b + i)))
    return int(math.ceil(float(tot) - 1e-9))


assert modelo([C.deuda('a', 'T', 'card', 400000, 20000, 5, apr=36), C.deuda('b', 'P', 'loan', 720000, 36000, 20, apr=24, ins=5000)]) == 1151400
assert modelo([C.deuda('a', 'A', 'card', 100000, 5000, 5, apr=10), C.deuda('b', 'B', 'card', 200000, 5000, 5, apr=10),
               C.deuda('c', 'C', 'card', 300001, 5000, 5, apr=7)]) == 604252
assert modelo([C.deuda('a', 'T', 'card', 400000, 20000, 5, apr=36), C.deuda('c', 'Compra', 'cuotas', 300000, 50000, 10, apr=0)]) is None


def dos():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36),
                     C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)],
                    budget=100000, salary=1500000, essentials=400000, planDone=True)


def centimos():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 100000, 5000, 5, apr=10), C.deuda('b', 'Tarjeta Azul', 'card', 200000, 5000, 6, apr=10),
                     C.deuda('c', 'Préstamo del banco', 'loan', 300001, 5000, 20, apr=7)], budget=100000, salary=1500000, essentials=400000, planDone=True)


TODO = C.tx('wz_budget_all')


async def paso2(pg, monto):
    """Paso 2 → escribe lo de más → lee wBudgetR → «Siguiente». Devuelve (aviso, paso, wiz.more, wizMins())."""
    await K.wiz_al(pg, 2)
    if monto is not None:
        await pg.fill('#wBudget', monto); await C.esperar(pg, 200)
    res = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    r = await pg.evaluate("()=>({paso:wiz&&wiz.step,more:wiz&&wiz.more,mins:wiz?wizMins():null})")
    return res, r


async def terminar(pg):
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    return await pg.evaluate("()=>S.budget")


async def c_paso2(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, dos())
    res, r = await paso2(pg, '5,000,000')
    R['info'] = {'wBudgetR': res, 'wiz': r}
    C.ok(R, 'sale_wz_budget_all', TODO in res, res)
    C.ok(R, 'siguiente_avanza_al_paso_3', r['paso'] == 3, r)
    C.ok(R, 'lo_de_mas_1095400', r['more'] is not None and abs(r['more'] - 1095400) < .005, r)
    await K.clic(pg, '.wiz [data-action=wiz-back]', 450)
    v = await C.valor(pg, '#wBudget')
    C.ok(R, 'al_volver_el_campo_dice_1095400', v == '1,095,400', v)
    await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    bud = await terminar(pg)
    C.ok(R, 'S_budget_1151400', abs(bud - 1151400) < .005, bud)
    R['errores'] = errs; await ctx.close()
    return R


async def c_more5(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, dos())
    await K.wiz_more5(pg)
    await pg.fill('#wMore5', '5,000,000')
    t0 = await C.ahora(pg)
    await pg.press('#wMore5', 'Enter'); await C.esperar(pg, 600)
    av = await C.toasts(pg, t0); more = await pg.evaluate("()=>wiz&&wiz.more")
    C.ok(R, 'toast_wz_budget_all', TODO in av, av)
    C.ok(R, 'lo_de_mas_1095400', more is not None and abs(more - 1095400) < .005, more)
    R['errores'] = errs; await ctx.close()
    return R


async def c_bamt(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, dos())
    await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
    await pg.fill('#bAmt', '5,000,000')
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=budget-save]', 600)
    av = await C.toasts(pg, t0); bud = await pg.evaluate("()=>S.budget")
    C.ok(R, 'toast_wz_budget_all', TODO in av, av)
    C.ok(R, 'S_budget_1151400', abs(bud - 1151400) < .005, bud)
    R['errores'] = errs; await ctx.close()
    return R


async def c_centimos(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, centimos())
    res, r = await paso2(pg, '5,000,000')
    bud = await terminar(pg)
    C.ok(R, 'sale_wz_budget_all', TODO in res, res)
    C.ok(R, 'pago_604252', abs(bud - 604252) < .005, {'budget': bud, 'wiz': r})
    R['errores'] = errs; await ctx.close()
    return R


async def c_simulate(b):
    R = {}
    for nm, e, q in (('dos', dos(), 1151400), ('centimos', centimos(), 604252)):
        ctx, pg, errs = await C.abrir(b, e)
        m = await pg.evaluate(f"()=>[simulate(S.debts,{q},S.method).months,simulate(S.debts,{q - 1},S.method).months]")
        C.ok(R, f'control_{nm}_{q}_termina_en_1_mes', m[0] == 1, m)
        C.ok(R, f'control_{nm}_{q - 1}_no_termina_en_1_mes', m[1] is None or m[1] > 1, m)
        if nm == 'centimos':
            C.ok(R, 'control_centimos_604251_termina_en_2', m[1] == 2, m)
        R['errores_' + nm] = errs; await ctx.close()
    return R


async def c_menos_1(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, dos())
    res, r = await paso2(pg, '1,095,399')
    C.ok(R, 'control_sin_wz_budget_all', TODO not in res, res)
    C.ok(R, 'control_lo_de_mas_1095399', r['more'] is not None and abs(r['more'] - 1095399) < .005, r)
    m = await pg.evaluate("()=>simulate(wizAll(),wizMins()+wiz.more,S.method).months")
    C.ok(R, 'control_no_termina_en_el_mes_1', m is None or m > 1, m)
    R['errores'] = errs; await ctx.close()
    return R


async def c_cuotas(b):
    R = {}
    e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36), C.deuda('c', 'Compra de la refri', 'cuotas', 300000, 50000, 10, apr=0)],
                 budget=100000, salary=1500000, essentials=400000, planDone=True)
    ctx, pg, errs = await C.abrir(b, e)
    res, r = await paso2(pg, '5,000,000')
    bud = await terminar(pg)
    R['info'] = {'wBudgetR': res, 'wiz': r, 'budget': bud}
    C.ok(R, 'control_sin_wz_budget_all', TODO not in res, res)
    C.ok(R, 'control_S_budget_minimos_mas_5000000', r['mins'] is not None and abs(bud - (r['mins'] + 5000000)) < .005, {'budget': bud, 'mins': r['mins']})
    R['errores'] = errs; await ctx.close()
    return R


async def c_sin_tocar(b):
    R = {}
    e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 100000, 20000, 5, apr=36)], budget=520000, salary=1500000, essentials=400000, planDone=True)
    ctx, pg, errs = await C.abrir(b, e)
    t0 = await C.ahora(pg)
    res, r = await paso2(pg, None)
    bud = await terminar(pg)
    av = await C.toasts(pg, t0)
    C.ok(R, 'control_sin_aviso', TODO not in res and TODO not in av, {'wBudgetR': res, 'toasts': av})
    C.ok(R, 'control_pago_sigue_520000', abs(bud - 520000) < .005, {'budget': bud, 'wiz': r})
    R['errores'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- 16: al azar
NOMBRES = ['Tarjeta Roja', 'Tarjeta Azul', 'Préstamo del banco', 'Préstamo de la cooperativa', 'Compra de la refri']


def escenario(rng, i):
    n = rng.randint(1, 5)
    ds, ps = [], []
    for j in range(n):
        ty = rng.choice(['card', 'card', 'loan', 'loan', 'cuotas']) if j else rng.choice(['card', 'loan'])   # una al menos no es a cuotas (si no, no hay paso 2)
        did = f'd{j}'
        if ty == 'cuotas':
            cuota = rng.randint(5000, 80000) + rng.choice([0, 0, .5, .37])
            k = rng.choice([1, 1, 2, 6])
            ds.append(C.deuda(did, NOMBRES[4] + f' {j}', 'cuotas', cents(cuota * k), cuota, rng.randint(1, 28), apr=0))
            continue
        bal = rng.randint(1000, 5000000) + rng.choice([0, 0, .01, .5, .99, .37])
        apr = rng.choice([0, 7, 10, 18, 24, 30, 36, 36.48, 51.51, 12.5])
        mn = max(1000, cents(bal * rng.choice([.01, .03, .05])))
        ins = rng.choice([0, 0, 1500, 5000, 2350.5]) if ty == 'loan' else 0
        if ins >= mn:
            ins = 0
        nm = NOMBRES[0 if ty == 'card' else 2] + f' {j}'
        ds.append(C.deuda(did, nm, ty, bal, mn, rng.randint(1, 28), apr=apr, ins=ins))
        if rng.random() < .2:
            an = rng.choice([0, cents(bal * apr / 1200) + 1234.56, 500])
            ps.append(C.pago(f'p{j}', did, '2026-11-0' + str(rng.randint(1, 9)), mn, interest=an))
    e = C.estado(ds, ps, budget=sum(d['min'] for d in ds) + 1000, salary=3000000, essentials=400000, planDone=True,
                 method=rng.choice(['snowball', 'avalanche']))
    return e


# «Lo que se debe» por definición (6bu.9, 116-Q12 y 116-Q38): el monto entero más chico con el que simulate termina en el mes 1.
# En Armá tu plan, con simulate(wizAll()); en «Cuánto pago al mes», con los saldos de inicio de mes y el interés ya anotado (8e.5):
# simulate(monthBase(S.debts), X, S.method, {int1: recInt(S.debts)}). Sin monto que termine con ₡40,000,000 de más → null.
MINIMO_SIM = """(kind)=>{const f=kind==='wiz'?(X=>simulate(wizAll(),X,S.method).months):(X=>simulate(monthBase(S.debts),X,S.method,{int1:recInt(S.debts)}).months);
  let hi=Math.ceil((kind==='wiz'?wizMins():mins())+40000000);if(f(hi)!==1)return null;let lo=0;if(f(lo)===1)return 0;
  while(hi-lo>1){const m=Math.floor((lo+hi)/2);if(f(m)===1)hi=m;else lo=m;}return hi}"""


def modelo_mes(debts, payments):
    """El modelo de 6bu.9 con los saldos de inicio de mes (saldo + capital de los pagos normales de este mes) y el interés anotado si es mayor."""
    ds = []
    for d in debts:
        cap = sum(max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0)) for p in payments
                  if p['debt'] == d['id'] and p['date'][:7] == HOY and not p.get('extra'))
        ds.append(dict(d, balance=cents(d['balance'] + cap)))
    return modelo(ds, payments)


def entero(x):
    return x is not None and abs(x - round(x)) < .005


async def c_azar(b):
    R = {}
    rng = random.Random(7116)
    ctx, pg, errs = await C.abrir(b, None)
    malos, malos_b, motor_mal, motor_mal_b, n_monto, n_sin, n_pago, n_b = [], [], [], [], 0, 0, 0, 0
    for i in range(N):
        e = escenario(rng, i)
        pago = bool(e['payments'])
        n_pago += pago
        q = modelo(e['debts'], e['payments'])
        await C.poner_estado(pg, e)
        try:
            res, r = await paso2(pg, '40,000,000')
            qs = await pg.evaluate(MINIMO_SIM, 'wiz')
        except Exception as ex:
            malos.append({'i': i, 'exc': str(ex)[:200]}); continue
        caso = {'i': i, 'pago_este_mes': pago, 'modelo': q, 'simulate': qs, 'wiz': r, 'aviso': TODO in res}
        # el modelo contra la definición: sin pago anotado, el modelo y simulate(wizAll()) dicen lo mismo (regla 10)
        if not pago and q != qs:
            motor_mal.append({'i': i, 'modelo': q, 'simulate': qs, 'debts': [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']]})
        # lo de la app contra la definición, en TODOS los escenarios (también con un pago ya anotado: «simulate manda»)
        if qs is None:
            n_sin += 1
            bien = (TODO not in res) and r['more'] is not None and abs(r['more'] - 40000000) < .005
        else:
            n_monto += 1
            bud = (r['mins'] or 0) + (r['more'] or 0)
            sim = await pg.evaluate(f"()=>[simulate(wizAll(),{bud},S.method).months,simulate(wizAll(),{bud - 1},S.method).months]")
            caso['app'] = bud; caso['sim_app_y_menos_1'] = sim
            bien = (TODO in res) and entero(bud) and abs(bud - qs) < .005 and sim[0] == 1 and (sim[1] is None or sim[1] > 1)
            if bien and i % 4 == 0:   # punto 20: lo que se debe − ₡1 no avisa ni recorta
                await C.poner_estado(pg, e)
                m2 = r['mins']
                res2, r2 = await paso2(pg, f'{qs - m2 - 1:,.2f}'.rstrip('0').rstrip('.'))
                caso['menos_1'] = {'aviso': TODO in res2, 'wiz': r2}
                bien = (TODO not in res2) and abs((r2['more'] or 0) - (qs - m2 - 1)) < .01
        if not bien:
            caso['debts'] = [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']]
            caso['payments'] = e['payments']
            malos.append(caso)
        # «Cuánto pago al mes» (bAmt), en la mitad de los escenarios y en todos los que tienen un pago anotado
        if i % 2 == 0 or pago:
            n_b += 1
            try:
                await C.poner_estado(pg, e)
                qb = await pg.evaluate(MINIMO_SIM, 'mes')
                qm = modelo_mes(e['debts'], e['payments'])
                if qm != qb:
                    motor_mal_b.append({'i': i, 'pago_este_mes': pago, 'modelo_mes': qm, 'simulate': qb,
                                        'debts': [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']], 'payments': e['payments']})
                await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
                await pg.fill('#bAmt', '40,000,000')
                t0 = await C.ahora(pg)
                await K.clic(pg, '#sheet [data-action=budget-save]', 600)
                av = await C.toasts(pg, t0)
                sb = await pg.evaluate("()=>({budget:S.budget,mins:mins()})")
            except Exception as ex:
                malos_b.append({'i': i, 'exc': str(ex)[:200]}); continue
            if qb is None:
                ok_b = TODO not in av and abs(sb['budget'] - (sb['mins'] + 40000000)) < .005
            else:
                ok_b = TODO in av and entero(sb['budget']) and abs(sb['budget'] - qb) < .005
            if not ok_b:
                malos_b.append({'i': i, 'pago_este_mes': pago, 'simulate': qb, 'app': sb, 'toasts': av,
                                'debts': [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']], 'payments': e['payments']})
    R['info_escenarios'] = {'N': N, 'con_monto': n_monto, 'sin_monto': n_sin, 'con_pago_este_mes': n_pago, 'bAmt': n_b}
    C.ok(R, f'azar_{N}_paso2_como_simulate_wizAll', not malos, {'cuantos_mal': len(malos), 'primeros': malos[:4]})
    C.ok(R, f'azar_bAmt_como_simulate_monthBase', not malos_b, {'cuantos_mal': len(malos_b), 'primeros': malos_b[:4]})
    C.ok(R, 'control_azar_el_modelo_cuadra_con_simulate_wizAll', not motor_mal, {'cuantos_mal': len(motor_mal), 'primeros': motor_mal[:4]})
    C.ok(R, 'control_azar_el_modelo_mes_cuadra_con_simulate_monthBase', not motor_mal_b, {'cuantos_mal': len(motor_mal_b), 'primeros': motor_mal_b[:4]})
    C.ok(R, 'azar_hay_de_los_tres_tipos', n_monto > N // 4 and n_sin > N // 20 and n_pago > N // 20, R['info_escenarios'])
    R['errores'] = errs[:5]; await ctx.close()
    return R


CASOS = [('t15_paso2', c_paso2), ('t15_more5', c_more5), ('t15_bAmt', c_bamt), ('t15_centimos', c_centimos), ('t16_azar', c_azar),
         ('t15_simulate', c_simulate), ('t20_menos_1', c_menos_1), ('t21_cuotas', c_cuotas), ('t22_sin_tocar', c_sin_tocar)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_todo.py (spec 6bu.9; 6bu.15 puntos 15, 16, 20, 21 y 22)')
