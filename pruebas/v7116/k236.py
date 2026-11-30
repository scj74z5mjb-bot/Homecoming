"""v7.116 · spec 6v8.113 (K236; Wil 30 nov 23:27:37Z, «Sí, antes de la beta»): en el modo «cubierto» de D1 sin deudas cubiertas (A vacía),
«Terminás» sale como en «reparte», no con el arreglo de antes de F2 (convención 2 de 6v8.108).

Casos (reloj 15 nov 2026, préstamo ₡14,776 al 0 %, cuota ₡15,582, día 7; ₡15,748 en la bienvenida a una deuda quitada; ₡7,789 anotados
el 7 nov; es el H1 de Revisión 2, revision/2026-11-30-k207/INFORME.md):
  h1_14776               con ₡14,776 («cubierto», A vacía): Tu plan y el paso 5 NO dicen «este mes»; Tu plan dice lo mismo que con ₡15,749;
                         «Cuánto va a cada deuda» pide lo mismo que con K236 apagado (la fila no cambia)
  control_15749          con ₡15,749 («reparte»): «Terminás todo en 1 mes.», igual con K236 apagado
  control_cubierto_con_A «cubierto» con A no vacía (préstamo sin pagos este mes): planEndQ igual con K236 apagado
  control_sin_bienvenida el H1 sin el pago de la bienvenida: planEndQ igual con K236 apagado
Mutante: K236=0 (window.__k236 = false) hace fallar h1_14776. Con la punta fb8b3237 (app 2bf78288), h1_14776 falla.
Uso (desde pruebas/): CHROME=… python v7116/k236.py   (APPDIR=copia; SOLO=h1_14776). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

RELOJ = '2026-11-15T10:00:00-06:00'
ESTE_MES = 'Terminás todo este mes.'
INIT = ('window.__k236=false',) if os.environ.get('K236') == '0' else ()
LEE = """()=>{const W=S.debts,D=d1State(W,S.budget),mp=monthPayments(),Q=planEndQ(W,S.budget,S.method,simulate(W,S.budget,S.method),mp);
 return {mode:D.mode,A:D.A.length,m:Q.m,q:Q.q,fila:mp.map(x=>[x.d.name,x.amount,x.part])}}"""
SIN = """()=>{const k=window.__k236;window.__k236=false;try{const W=S.debts,mp=monthPayments(),Q=planEndQ(W,S.budget,S.method,simulate(W,S.budget,S.method),mp);
 return {m:Q.m,q:Q.q,fila:mp.map(x=>[x.d.name,x.amount,x.part])}}finally{window.__k236=k}}"""


def h1(budget, bienvenida=True):
    ds = [C.deuda('p', 'Préstamo', 'loan', 14776, 15582, 7, apr=0)]
    pays = ([dict(C.pago('w', 'onb', '2026-11-02', 15748), pre=1)] if bienvenida else []) + [C.pago('a', 'p', '2026-11-07', 7789)]
    return C.estado(ds, pays, budget=budget, salary=900000)


def con_A():
    ds = [C.deuda('p', 'Préstamo', 'loan', 100000, 15582, 7, apr=0)]
    return C.estado(ds, [dict(C.pago('w', 'onb', '2026-11-02', 20000), pre=1)], budget=15582, salary=900000)


async def leer(b, est):
    ctx, pg, errs = await C.abrir(b, est, reloj=RELOJ, init=INIT)
    d = await pg.evaluate(LEE); d['sin'] = await pg.evaluate(SIN)
    await C.ir(pg, 'debts')
    v = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    i = v.find('Terminás todo'); d['tu_plan'] = v[i:i + 40] if i >= 0 else None
    await K.wiz_al(pg, 5)
    w = C.norm(await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:''}"))
    i = w.find('Terminás'); d['paso5'] = w[i:i + 40] if i >= 0 else None
    d['errores'] = errs[:3]
    await ctx.close()
    return d


async def h1_14776(b):
    a = await leer(b, h1(14776)); r = await leer(b, h1(15749))
    return {'a': a, 'ref_15749': r,
            'ok_control_modo_cubierto_sin_A': a['mode'] == 'covered' and a['A'] == 0,
            'ok_tu_plan_no_dice_este_mes': a['tu_plan'] is not None and a['tu_plan'] != ESTE_MES[:len(a['tu_plan'])] and 'este mes' not in a['tu_plan'],
            'ok_paso5_no_dice_este_mes': a['paso5'] is not None and 'este mes' not in a['paso5'],
            'ok_igual_que_15749': a['tu_plan'] is not None and a['tu_plan'] == r['tu_plan'] and a['m'] == r['m'],
            'ok_control_fila_igual': a['fila'] == a['sin']['fila'],
            'errores': a['errores'] + r['errores']}


async def control_15749(b):
    a = await leer(b, h1(15749))
    return {'a': a, 'ok_control_modo_reparte': a['mode'] == 'share',
            'ok_control_en_1_mes': (a['tu_plan'] or '').startswith('Terminás todo en 1 mes.'),
            'ok_control_igual_sin_k236': (a['m'], a['q'], a['fila']) == (a['sin']['m'], a['sin']['q'], a['sin']['fila']), 'errores': a['errores']}


async def control_cubierto_con_A(b):
    a = await leer(b, con_A())
    return {'a': a, 'ok_control_modo_cubierto_con_A': a['mode'] == 'covered' and a['A'] == 1,
            'ok_control_igual_sin_k236': (a['m'], a['q'], a['fila']) == (a['sin']['m'], a['sin']['q'], a['sin']['fila']), 'errores': a['errores']}


async def control_sin_bienvenida(b):
    a = await leer(b, h1(14776, bienvenida=False))
    return {'a': a, 'ok_control_igual_sin_k236': (a['m'], a['q'], a['fila']) == (a['sin']['m'], a['sin']['q'], a['sin']['fila']), 'errores': a['errores']}


if __name__ == '__main__':
    C.correr([('h1_14776', h1_14776), ('control_15749', control_15749), ('control_cubierto_con_A', control_cubierto_con_A),
              ('control_sin_bienvenida', control_sin_bienvenida)], 'k236')
