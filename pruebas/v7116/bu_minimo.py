"""bu_minimo.py · v7.116, spec 6bu.7 (b2-14): corregir un mínimo mal escrito devuelve el pago al mes (fórmula B, «vuelve a lo de antes»). Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.7 y 6bu.15 (puntos 12 y 13). Reloj fijo: 13 nov 2026,
10:00 de Costa Rica. Los mínimos se escriben (fill) en la hoja de la deuda (dMin, «Guardar») o en el paso 1 de Armá tu plan.

Estado (el ejemplo de 6bu.7): «Préstamo del banco» ₡6,000,000 al 18% con mínimo ₡215,000 y «Tarjeta Roja» ₡1,500,000 al 30% con mínimo
₡90,500; pago al mes ₡520,000. Cada `m` se lee de mins() en la página después de guardar (no se copia de la tabla); la tabla queda en info_.
Error de partida: el mínimo del préstamo pasa a 2,150,000 → pago = m, budUp = {b0: 520000, b1: m}.

Casos (SOLO=caso):
 Fallan con la v7.115:
  m12_<renglón>  cada renglón de la tabla de 6bu.7, en la hoja: el pago y budUp después de cada «Guardar», y el aviso «Tu pago al mes pasa a
                 {pago}.» en dBudNote (antes de guardar) y en el toast (al guardar) cuando el punto es 2 o 3 y el pago cambia; en el punto 1, sin ese
                 aviso. Renglones: r225 (→225,000), r700, r3150 (→3,150,000→215,000), r700_600, r1150 (→1,150,000→215,000; b0 sigue en
                 520,000), r21500 (→21,500→215,000: 520,000 y se queda).
  m12_plan       la misma corrección en el paso 1 de Armá tu plan (→225,000 y →700,000), sin tocar lo de más: al terminar el plan el pago
                 es el de la hoja, con el toast.
  m13_budUp_null_tras_cambiar_el_pago  «Cuánto pago al mes» entre el error y la corrección → budUp queda en null (la llave está).
  m13_dos_telefonos  A y B conectados: el error en A lleva budUp a B; la corrección en A deja budUp:null en B (la llave está) y el mismo pago.
 Controles (pasan con la v7.115 y con la v7.116):
  m13_pago_cambiado  ese mismo caso: corregir no toca el pago que la persona puso.        Mutante: bajar el pago aunque S.budget ≠ b1.
  m13_deuda_nueva    una deuda nueva («Agregar una deuda») con un mínimo mal escrito sube el pago (D8: en la v7.115, pago + su mínimo);
                     corregirla no lo baja (límite conocido).
                     Mutante: guardar budUp también en una deuda nueva.
  m13_punto1         el error y otro más grande: el pago sube a los mínimos nuevos y no sale «Tu pago al mes pasa a…» (la v7.115 tampoco).
                     Mutante: avisar también en el punto 1.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_minimo.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402
import _sync116 as Y  # noqa: E402

B0 = 520000


def est():
    return C.estado([C.deuda('p', 'Préstamo del banco', 'loan', 6000000, 215000, 20, apr=18),
                     C.deuda('r', 'Tarjeta Roja', 'card', 1500000, 90500, 5, apr=30)],
                    budget=B0, salary=1500000, essentials=400000, aguinaldo=0)


LEER = "()=>{const d=S.debts.find(x=>x.id==='p');return {budget:S.budget,m:mins(),tiene:d?('budUp' in d):false,budUp:d?(d.budUp===undefined?'undef':d.budUp):'sin deuda'}}"


async def guardar_min(pg, v, id_='p'):
    """Hoja de la deuda → mínimo v → lee dBudNote → «Guardar» → devuelve lo guardado, la línea y los toasts."""
    await K.ev(pg, f"()=>{{closeSheet(true);shDebt('{id_}')}}", 550)
    await pg.fill('#dMin', f'{v:,}'); await C.esperar(pg, 250)
    nota = await pg.evaluate("()=>{const e=document.getElementById('dBudNote');return e&&e.offsetParent!==null?e.innerText.trim():''}")
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=debt-save]', 700)
    r = await pg.evaluate(LEER)
    r['nota'] = nota; r['toasts'] = await C.toasts(pg, t0)
    return r


def aviso(pago):
    return C.tx('sh_debt_budget_up', amount=C.plata(pago))


def tiene_aviso(r, pago=None):
    base = C.tx('sh_debt_budget_up', amount='\x00').split('\x00')[0]
    if pago is None:
        return any(base in (a or '') for a in r['toasts'] + [r['nota']])
    return aviso(pago) in r['toasts'] and aviso(pago) in r['nota']


# Cada renglón: [(mínimo nuevo, punto, m de la tabla)]; el pago y budUp se deducen de la regla con el m leído de la app.
RENGLONES = {
    'r225': [(225000, 3, 315500)],
    'r700': [(700000, 2, 790500)],
    'r3150': [(3150000, 1, 3240500), (215000, 3, 305500)],
    'r700_600': [(700000, 2, 790500), (600000, 2, 690500)],
    'r1150': [(1150000, 2, 1240500), (215000, 3, 305500)],
    'r21500': [(21500, 3, 112000), (215000, None, 305500)],
}


async def error_inicial(pg, R):
    r = await guardar_min(pg, 2150000)
    R['info_error'] = r
    C.ok(R, 'error_sube_el_pago_a_m', abs(r['budget'] - r['m']) < .005, r)
    C.ok(R, 'error_m_como_la_tabla_2240500', abs(r['m'] - 2240500) < .005, r['m'])
    C.ok(R, 'error_guarda_budUp_b0_520000_b1_m', isinstance(r['budUp'], dict) and abs(r['budUp'].get('b0', -1) - B0) < .005
         and abs(r['budUp'].get('b1', -1) - r['m']) < .005, r['budUp'])
    return r


def chequear(R, k, r, punto, m_tabla, pago_antes, b1_antes):
    m = r['m']
    C.ok(R, f'{k}_m_como_la_tabla', abs(m - m_tabla) < .005, {'m_app': m, 'm_tabla': m_tabla})
    if punto in (1, 2):
        quiero, b1 = m, m
        C.ok(R, f'{k}_punto{punto}_pago_es_m', abs(r['budget'] - quiero) < .005, r)
        C.ok(R, f'{k}_punto{punto}_budUp_b0_sigue_520000_y_b1_es_m', isinstance(r['budUp'], dict) and abs(r['budUp'].get('b0', -1) - B0) < .005
             and abs(r['budUp'].get('b1', -1) - b1) < .005, r['budUp'])
    elif punto == 3:
        quiero = B0
        C.ok(R, f'{k}_punto3_pago_vuelve_a_520000', abs(r['budget'] - B0) < .005, r)
        C.ok(R, f'{k}_punto3_budUp_null_con_la_llave', r['tiene'] and r['budUp'] is None, r)
    else:   # sin budUp: no se toca
        quiero = pago_antes
        C.ok(R, f'{k}_sin_budUp_el_pago_se_queda_en_520000', abs(r['budget'] - B0) < .005, r)
        C.ok(R, f'{k}_sin_budUp_budUp_sigue_null', r['budUp'] is None or r['budUp'] == 'undef', r)
    cambio = abs(quiero - pago_antes) >= .005
    if punto in (2, 3) and cambio:
        C.ok(R, f'{k}_aviso_en_dBudNote_y_toast_{int(quiero)}', tiene_aviso(r, quiero), {'nota': r['nota'], 'toasts': r['toasts'], 'quiero': aviso(quiero)})
    elif punto == 1:
        C.ok(R, f'{k}_punto1_sin_aviso_tu_pago_pasa_a', not tiene_aviso(r), {'nota': r['nota'], 'toasts': r['toasts']})
    return quiero


def c_renglon(nm):
    async def fn(b):
        R = {}
        ctx, pg, errs = await C.abrir(b, est())
        r0 = await error_inicial(pg, R)
        pago, b1 = r0['budget'], r0['m']
        for i, (v, punto, mt) in enumerate(RENGLONES[nm]):
            r = await guardar_min(pg, v)
            R[f'info_{i}_{v}'] = r
            pago = chequear(R, f'{nm}_{i}_{v}', r, punto, mt, pago, b1)
        R['errores'] = errs; await ctx.close()
        return R
    return fn


async def plan_corregir(pg, v):
    """Armá tu plan: paso 1, editar el préstamo, mínimo v, guardar la deuda, y seguir sin tocar nada hasta terminar."""
    await K.wiz_al(pg, 1)
    i = await pg.evaluate("()=>wiz.debts.findIndex(d=>d.name==='Préstamo del banco')")
    await K.clic(pg, f'.wiz [data-action=wiz-edit][data-i="{i}"]', 450)
    await pg.fill('#wMin', f'{v:,}'); await C.esperar(pg, 200)
    await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    t0 = await C.ahora(pg)
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    r = await pg.evaluate(LEER); r['toasts'] = await C.toasts(pg, t0); r['wiz'] = await pg.evaluate("()=>!!wiz")
    return r


async def c_plan(b):
    R = {}
    for v, quiero in ((225000, B0), (700000, None)):
        ctx, pg, errs = await C.abrir(b, est())
        await error_inicial(pg, R)
        r = await plan_corregir(pg, v)
        R[f'info_plan_{v}'] = r
        q = quiero if quiero is not None else r['m']
        C.ok(R, f'plan_{v}_el_plan_termino', not r['wiz'], r)
        C.ok(R, f'plan_{v}_pago_{"520000" if quiero else "m"}_como_en_la_hoja', abs(r['budget'] - q) < .005, r)
        C.ok(R, f'plan_{v}_toast_tu_pago_pasa_a', aviso(q) in r['toasts'], {'toasts': r['toasts'], 'quiero': aviso(q)})
        R['errores_' + str(v)] = errs; await ctx.close()
    return R


async def pago_cambiado(b):
    ctx, pg, errs = await C.abrir(b, est())
    R = {}
    await error_inicial(pg, R)
    await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
    await pg.fill('#bAmt', '600,000'); await K.clic(pg, '#sheet [data-action=budget-save]', 600)
    antes = await pg.evaluate("()=>S.budget")
    r = await guardar_min(pg, 225000)
    await ctx.close()
    return antes, r, errs


async def c_pago_cambiado(b):
    R = {}
    antes, r, errs = await pago_cambiado(b)
    R['info'] = {'pago_puesto': antes, 'despues': r}
    C.ok(R, 'control_corregir_no_toca_el_pago_que_puso', abs(r['budget'] - antes) < .005 and abs(antes - 2240500) >= .005, {'antes': antes, 'despues': r['budget']})
    R['errores'] = errs
    return R


async def c_budup_null(b):
    R = {}
    antes, r, errs = await pago_cambiado(b)
    C.ok(R, 'budUp_null_con_la_llave', r['tiene'] and r['budUp'] is None, r)
    R['errores'] = errs
    return R


async def c_deuda_nueva(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    await K.ev(pg, "()=>{closeSheet(true);shDebt('')}", 550)
    await pg.fill('#dName', 'Préstamo Nuevo')
    tb = pg.locator('#dType [data-v=loan]')
    if await tb.count():
        await tb.click(); await C.esperar(pg, 200)
    await pg.fill('#dBal', '6,000,000'); await pg.fill('#dApr', '18'); await pg.fill('#dMin', '2,150,000')
    if await pg.evaluate("()=>document.querySelector('#dDue').tagName==='SELECT'"):
        await pg.select_option('#dDue', '20')
    else:
        await pg.fill('#dDue', '20')
    await K.clic(pg, '#sheet [data-action=debt-save]', 700)
    nueva = await pg.evaluate("()=>{const d=S.debts.find(x=>x.name==='Préstamo Nuevo');return d?{id:d.id,budget:S.budget,m:mins()}:null}")
    R['info_nueva'] = nueva
    C.ok(R, 'control_la_deuda_nueva_sube_el_pago_D8', nueva is not None and nueva['budget'] >= nueva['m'] - .005 and nueva['budget'] > B0, nueva)
    if nueva:
        r = await guardar_min(pg, 215000, nueva['id'])
        R['info_corregida'] = r
        C.ok(R, 'control_corregirla_no_baja_el_pago', abs(r['budget'] - nueva['budget']) < .005, r)
    R['errores'] = errs; await ctx.close()
    return R


async def c_punto1(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    r0 = await guardar_min(pg, 2150000)
    r = await guardar_min(pg, 3150000)
    R['info'] = {'error': r0, 'otro': r}
    C.ok(R, 'control_el_error_sube_el_pago_a_m', abs(r0['budget'] - r0['m']) < .005, r0)
    C.ok(R, 'control_otro_mas_grande_sube_a_m', abs(r['budget'] - r['m']) < .005, r)
    C.ok(R, 'control_sin_aviso_tu_pago_pasa_a_en_el_punto_1', not tiene_aviso(r), {'nota': r['nota'], 'toasts': r['toasts']})
    R['errores'] = errs; await ctx.close()
    return R


async def c_dos(b):
    R = {}
    with Y.Servidor() as api:
        ca, A, ea = await Y.tel(b, api, est())
        code = await Y.activar(A)
        cb, Bp, eb = await Y.tel(b, api, None)
        C.ok(R, 'B_conectado', await Y.unir(Bp, code))
        await guardar_min(A, 2150000)
        await Y.juntar(A, Bp, A)
        rb = await Bp.evaluate(LEER)
        R['info_B_tras_el_error'] = rb
        C.ok(R, 'B_recibe_budUp', isinstance(rb['budUp'], dict) and abs(rb['budUp'].get('b0', -1) - B0) < .005, rb)
        ra = await guardar_min(A, 225000)
        await Y.juntar(A, Bp, A)
        rb = await Bp.evaluate(LEER)
        R['info_A_tras_corregir'] = ra; R['info_B_tras_corregir'] = rb
        C.ok(R, 'B_budUp_null_con_la_llave', rb['tiene'] and rb['budUp'] is None, rb)
        C.ok(R, 'B_mismo_pago_que_A_520000', abs(rb['budget'] - ra['budget']) < .005 and abs(rb['budget'] - B0) < .005, {'A': ra['budget'], 'B': rb['budget']})
        # el 404 del primer GET a la bóveda (todavía no existe) es lo normal del respaldo (spec 6j): pasa solo ese, ver Y.sin_el_404_de_la_boveda
        R['errores'] = Y.sin_el_404_de_la_boveda(R, (A, ea), (Bp, eb))
        await ca.close(); await cb.close()
    return R


CASOS = [(f'm12_{k}', c_renglon(k)) for k in RENGLONES] + [('m12_plan', c_plan), ('m13_budUp_null_tras_cambiar_el_pago', c_budup_null),
                                                           ('m13_dos_telefonos', c_dos), ('m13_pago_cambiado', c_pago_cambiado),
                                                           ('m13_deuda_nueva', c_deuda_nueva), ('m13_punto1', c_punto1)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_minimo.py (spec 6bu.7; 6bu.15 puntos 12 y 13)')
