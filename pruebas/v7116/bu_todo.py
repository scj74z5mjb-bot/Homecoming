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
                con varias), bola de nieve y avalancha, y a veces un pago ya anotado este mes (con interés anotado a veces mayor que el pago).
                Puesta al día el 16 nov, spec 116-Q56 y 116-Q57 (6bu.9, commit edeccd52): «lo que se debe» es el monto entero más chico X con el
                que, en la pantalla, Tu plan dice «Terminás todo este mes.» (el mismo cálculo de «Terminás») Y cada fila no quitada de «Cuánto va a
                cada deuda este mes» queda en cero, está pagada o no tiene saldo. Se llama «cumple» (f). Las filas se leen en la pantalla
                (#splitCard: «con esto queda en cero» o «pagado el …»; 16 nov, tanda t2); con una sola deuda con saldo la tarjeta no sale
                y se sigue con monthPayments (clears, paid, saldo), el mismo dato del código: ahí las filas no se comprueban por su cuenta.
                Cómo se mide, sin buscar con el motor: con S.budget = mínimos + ₡40,000,000 se mira si cumple. En TODOS los escenarios, con
                ₡40,000,000 de más en el paso 2 (S.budget = mínimos + lo de más que deja wiz) y en «Cuánto pago al mes» (S.budget guardado):
                · si con mínimos + ₡40,000,000 no cumple: no avisa y no recorta;
                · si cumple: avisa, el monto B es entero, con B cumple y con B − ₡1 no (salvo que B sea los mínimos, que no se recortan más).
                En la cuarta parte, además, B − ₡1 escrito en el paso 2 no avisa ni recorta (punto 20). bAmt en la mitad y en todos los que
                tienen un pago. Las claves se separan en escenarios con pago este mes y sin él (09759673 falla en los que tienen pago).
                Mutante: la opción A del constructor (pide solo «Terminás este mes», sin las filas) falla.
                Los dos controles del modelo de Python contra simulate (regla 10) siguen: sin pago, modelo() = la búsqueda con simulate(wizAll());
                y modelo_mes() = la búsqueda con simulate(monthBase). Validan el modelo, no lo que la app guarda.
                Cuenta (16 nov, tanda t2): cuántos escenarios leyeron las filas en la pantalla (filas_de_la_pantalla) y cuántos con
                monthPayments (filas_de_monthPayments), por la lectura con mínimos + ₡40,000,000 del paso 2; los imprime y exige (assert) que
                al menos la mitad de los N sean de la pantalla, para que la comprobación de 116-Q57 no quede casi toda en el dato del código.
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
import json, math, os, random, sys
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


def busqueda():
    return C.estado([C.deuda('d0', 'Deuda 0', 'card', 2074146, 62224.38, 7, apr=51.51)],
                    [C.pago('p0', 'd0', '2026-11-10', 62224.38, interest=0)],
                    budget=62224, salary=1500000, essentials=400000, method='avalanche', planDone=True)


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


async def c_busqueda(b):
    R = {}
    e = busqueda()
    primera = modelo(e['debts'], e['payments'])
    C.ok(R, 'la_primera_suma_es_2163179_y_no_basta', primera == 2163179, primera)
    ctx, pg, errs = await C.abrir(b, e)
    await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
    await pg.fill('#bAmt', '40,000,000')
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=budget-save]', 600)
    av = await C.toasts(pg, t0)
    bud = await pg.evaluate('()=>S.budget')
    C.ok(R, 'bAmt_guarda_2228075', TODO in av and bud == 2228075, {'avisos': av, 'budget': bud})
    R['errores_bAmt'] = errs
    await ctx.close()
    ctx, pg, errs = await C.abrir(b, e)
    res, r = await paso2(pg, '40,000,000')
    bud = await terminar(pg)
    C.ok(R, 'paso2_busca_y_guarda_2228075', TODO in res and bud == 2228075, {'wBudgetR': res, 'wiz': r, 'budget': bud})
    R['errores_paso2'] = errs
    await ctx.close()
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


# Para los controles del modelo de Python (regla 10): el monto entero más chico con el que simulate termina en el mes 1 (la definición de
# 116-Q38, antes de 116-Q56). Ya no es lo que la app tiene que guardar (eso lo mide cumple(), abajo).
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


TU_PLAN_AHORA = 'Terminás todo este mes.'   # plan_end_now


async def cumple(pg, x):
    """116-Q56 y 116-Q57, en la pantalla: con S.budget = x (sin guardar), Tu plan dice «Terminás todo este mes.» y cada fila no quitada de «Cuánto
    va» queda en cero, está pagada o no tiene saldo, leído en la pantalla. Devuelve (cumple, tu_plan_este_mes, filas_en_cero, de_dónde_las_filas)."""
    await pg.evaluate("(x)=>{try{closeSheet(true)}catch(e){};wiz=null;S.budget=x;render(true)}", x)
    await C.ir(pg, 'debts')
    v = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    a = TU_PLAN_AHORA in v
    # las filas, en la pantalla (#splitCard); con una sola deuda con saldo la tarjeta no sale y se sigue con monthPayments (C.filas_cuanto_va)
    f, _, fuente = await C.filas_cuanto_va(pg)
    return a and f, a, f, fuente


async def revisar(pg, e, aviso, B, M, caso):
    """Lo que la app guardó (B) contra la regla, en la pantalla. M: los mínimos. Devuelve bien."""
    H = M + 40000000
    await C.poner_estado(pg, e)
    r40 = await cumple(pg, H)
    hay = r40[0]
    caso['cumple_con_40M'] = hay
    caso['fuente_filas'] = r40[3]   # de dónde salieron las filas con mínimos + ₡40,000,000: 'pantalla' (#splitCard) o 'monthPayments…'
    if not hay:
        return (not aviso) and abs(B - H) < .005
    cb = await cumple(pg, B); cm = await cumple(pg, B - 1) if B - 1 >= M - .005 else (False, None, None, None)
    caso['con_B'] = cb; caso['con_B_menos_1'] = cm
    return aviso and entero(B) and cb[0] and not cm[0]


async def c_azar(b):
    R = {}
    rng = random.Random(7116)
    ctx, pg, errs = await C.abrir(b, None)
    malos = {True: [], False: []}; malos_b = {True: [], False: []}; motor_mal, motor_mal_b = [], []
    n_monto, n_sin, n_pago, n_b = 0, 0, 0, 0
    fuentes = {'pantalla': 0, 'monthPayments_una_deuda': 0, 'monthPayments_sin_tarjeta': 0, 'sin_leer': 0}   # por escenario, la lectura del paso 2
    for i in range(N):
        if i % 25 == 0:
            print(json.dumps({'t16_progreso': i, 'de': N}), flush=True)
        e = escenario(rng, i)
        pago = bool(e['payments'])
        n_pago += pago
        q = modelo(e['debts'], e['payments'])
        await C.poner_estado(pg, e)
        try:
            res, r = await paso2(pg, '40,000,000')
            qs = await pg.evaluate(MINIMO_SIM, 'wiz')
        except Exception as ex:
            malos[pago].append({'i': i, 'exc': str(ex)[:200]}); continue
        caso = {'i': i, 'pago_este_mes': pago, 'modelo': q, 'simulate': qs, 'wiz': r, 'aviso': TODO in res}
        if not pago and q != qs:   # regla 10: el modelo de Python contra el motor (la definición de 116-Q38)
            motor_mal.append({'i': i, 'modelo': q, 'simulate': qs, 'debts': [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']]})
        M = r['mins'] or 0
        B = M + (r['more'] or 0)
        caso['app'] = B
        try:
            bien = await revisar(pg, e, TODO in res, B, M, caso)
        except Exception as ex:
            bien = False; caso['exc'] = str(ex)[:200]
        fz = caso.get('fuente_filas')
        fuentes['pantalla' if fz == 'pantalla' else 'monthPayments_una_deuda' if fz == 'monthPayments' else
                'monthPayments_sin_tarjeta' if isinstance(fz, str) and fz.startswith('monthPayments') else 'sin_leer'] += 1
        if caso.get('cumple_con_40M'):
            n_monto += 1
        else:
            n_sin += 1
        if bien and caso.get('cumple_con_40M') and i % 4 == 0 and B - M - 1 >= 0:   # punto 20: B − ₡1 no avisa ni recorta
            await C.poner_estado(pg, e)
            res2, r2 = await paso2(pg, f'{B - M - 1:,.2f}'.rstrip('0').rstrip('.'))
            caso['menos_1'] = {'aviso': TODO in res2, 'wiz': r2}
            bien = (TODO not in res2) and abs((r2['more'] or 0) - (B - M - 1)) < .01
        if not bien:
            caso['debts'] = [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']]
            caso['payments'] = e['payments']
            malos[pago].append(caso)
        # «Cuánto pago al mes» (bAmt), en la mitad de los escenarios y en todos los que tienen un pago anotado
        if i % 2 == 0 or pago:
            n_b += 1
            cb = {'i': i, 'pago_este_mes': pago}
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
                cb.update(app=sb, aviso=TODO in av)
                ok_b = await revisar(pg, e, TODO in av, sb['budget'], sb['mins'], cb)
            except Exception as ex:
                ok_b = False; cb['exc'] = str(ex)[:200]
            if not ok_b:
                cb['debts'] = [{k: d[k] for k in ('type', 'balance', 'min', 'apr', 'ins')} for d in e['debts']]; cb['payments'] = e['payments']
                malos_b[pago].append(cb)
    R['info_escenarios'] = {'N': N, 'con_monto': n_monto, 'sin_monto': n_sin, 'con_pago_este_mes': n_pago, 'bAmt': n_b}
    # cuántos escenarios leyeron las filas de «Cuánto va» en la pantalla (#splitCard) y cuántos con monthPayments (sin la tarjeta: una sola deuda
    # con saldo, o varias sin tarjeta); la comprobación de 116-Q57 solo es independiente del código en los de la pantalla
    R['filas_de_la_pantalla'] = fuentes['pantalla']
    R['filas_de_monthPayments'] = fuentes['monthPayments_una_deuda'] + fuentes['monthPayments_sin_tarjeta']
    R['info_fuentes'] = fuentes
    print(json.dumps({'t16_filas_de_la_pantalla': R['filas_de_la_pantalla'], 't16_filas_de_monthPayments': R['filas_de_monthPayments'], **fuentes}), flush=True)
    C.ok(R, 'azar_filas_leidas_en_la_pantalla_al_menos_la_mitad', fuentes['pantalla'] >= N // 2, fuentes)
    assert fuentes['pantalla'] >= N // 2, 't16_azar: menos de la mitad de los escenarios leyó las filas en la pantalla: %s' % fuentes
    R['info_mal'] = {'paso2_con_pago': [x['i'] for x in malos[True]], 'paso2_sin_pago': [x['i'] for x in malos[False]],
                     'bAmt_con_pago': [x['i'] for x in malos_b[True]], 'bAmt_sin_pago': [x['i'] for x in malos_b[False]]}
    for pg_, nom in ((True, 'con_pago'), (False, 'sin_pago')):
        C.ok(R, f'azar_paso2_{nom}_116Q56_Q57', not malos[pg_], {'cuantos_mal': len(malos[pg_]), 'primeros': malos[pg_][:3]})
        C.ok(R, f'azar_bAmt_{nom}_116Q56_Q57', not malos_b[pg_], {'cuantos_mal': len(malos_b[pg_]), 'primeros': malos_b[pg_][:3]})
    C.ok(R, 'control_azar_el_modelo_cuadra_con_simulate_wizAll', not motor_mal, {'cuantos_mal': len(motor_mal), 'primeros': motor_mal[:4]})
    C.ok(R, 'control_azar_el_modelo_mes_cuadra_con_simulate_monthBase', not motor_mal_b, {'cuantos_mal': len(motor_mal_b), 'primeros': motor_mal_b[:4]})
    C.ok(R, 'azar_hay_de_los_tres_tipos', n_monto > N // 4 and n_sin > N // 20 and n_pago > N // 20, R['info_escenarios'])
    R['errores'] = errs[:5]; await ctx.close()
    return R


CASOS = [('t15_paso2', c_paso2), ('t15_more5', c_more5), ('t15_bAmt', c_bamt), ('t15_centimos', c_centimos), ('t16_busqueda', c_busqueda),
         ('t16_azar', c_azar), ('t15_simulate', c_simulate), ('t20_menos_1', c_menos_1), ('t21_cuotas', c_cuotas), ('t22_sin_tocar', c_sin_tocar)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_todo.py (spec 6bu.9; 6bu.15 puntos 15, 16, 20, 21 y 22)')
