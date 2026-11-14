"""bu_poliza.py · v7.116, spec 6bu.16 (b2-5): en un préstamo, la póliza tiene que ser menos que la cuota; si no, no se guarda y sale `ins_bad`. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.16. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.
Cuota ₡215,000 en los dos lugares: Armá tu plan (wMin/wIns, «Agregar», wizRead) y la hoja del «Préstamo del banco» (dMin/dIns, debtSave).

Casos (SOLO=caso):
 Fallan con la v7.115:
  i_plan        póliza ₡300,000 y ₡215,000 con cuota ₡215,000 → `ins_bad` en wErr, la deuda no se agrega, el foco en wIns (la v7.115 guarda 215,000).
  i_hoja        lo mismo en la hoja → `ins_bad` en dErr, S.debts igual, foco en dIns.
  i_bajar_cuota préstamo con póliza ₡210,000 guardada: bajar la cuota a ₡200,000 → `ins_bad` y S.debts igual.
  i_sin_tocar   un préstamo con póliza ₡250,000 ≥ cuota ₡215,000 puesto por código: guardar la hoja sin tocar nada → S.debts igual, sin aviso.
                (6bu.16 lo llama control, pero la v7.115 recorta la póliza a la cuota al guardar: con la v7.115 falla; ver el informe.)
 Controles (pasan con la v7.115 y con la v7.116):
  i_214999      póliza ₡214,999 con cuota ₡215,000 se guarda, en Armá tu plan y en la hoja.   Mutante: rechazar póliza ≥ cuota − 1.
  i_pIns        la póliza de «Ya pagué» (pIns) no cambia: ₡300,000 de póliza en un pago de ₡600,000 se anota.   Mutante: pIns < cuota.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_poliza.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

DEBTS = "()=>JSON.stringify(S.debts)"


async def plan(pg, ins):
    await K.wiz_paso1(pg)
    await pg.fill('#wMin', '215,000'); await pg.fill('#wIns', ins)
    await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    r = await pg.evaluate("()=>({paso:wiz.step,n:wiz.debts.filter(d=>d.name==='Préstamo Nuevo').map(d=>[d.min,d.ins]),foco:document.activeElement&&document.activeElement.id})")
    r['wErr'] = await C.linea(pg, 'wErr')
    return r


async def hoja(pg, cuota, ins, id_='b'):
    await K.ev(pg, f"()=>{{closeSheet(true);shDebt('{id_}')}}", 550)
    if cuota is not None:
        await pg.fill('#dMin', cuota)
    if ins is not None:
        await pg.fill('#dIns', ins)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=debt-save]', 600)
    r = await pg.evaluate("()=>({foco:document.activeElement&&document.activeElement.id,abierta:!!document.getElementById('dIns')})")
    r['dErr'] = await C.linea(pg, 'dErr'); r['toasts'] = await C.toasts(pg, t0)
    return r


async def c_plan(b):
    R = {}
    for x in ('300,000', '215,000'):
        ctx, pg, errs = await C.abrir(b, K.base())
        r = await plan(pg, x)
        C.ok(R, f'{x}_no_se_agrega', r['n'] == [] and r['paso'] == 1, r)
        C.ok(R, f'{x}_ins_bad_en_wErr', r['wErr'] == C.tx('ins_bad'), r['wErr'])
        C.ok(R, f'{x}_foco_en_wIns', r['foco'] == 'wIns', r['foco'])
        R['errores_' + x] = errs; await ctx.close()
    return R


async def c_hoja(b):
    R = {}
    for x in ('300,000', '215,000'):
        ctx, pg, errs = await C.abrir(b, K.base())
        s0 = await pg.evaluate(DEBTS)
        r = await hoja(pg, '215,000', x)
        s1 = await pg.evaluate(DEBTS)
        C.ok(R, f'{x}_S_debts_igual', s1 == s0, {'ins_guardada': await pg.evaluate("()=>S.debts.find(d=>d.id==='b').ins")})
        C.ok(R, f'{x}_ins_bad_en_dErr', r['dErr'] == C.tx('ins_bad'), r['dErr'])
        C.ok(R, f'{x}_foco_en_dIns', r['foco'] == 'dIns', r['foco'])
        R['errores_' + x] = errs; await ctx.close()
    return R


async def c_bajar(b):
    R = {}
    e = K.base(); e['debts'][1]['ins'] = 210000
    ctx, pg, errs = await C.abrir(b, e)
    s0 = await pg.evaluate(DEBTS)
    r = await hoja(pg, '200,000', None)
    C.ok(R, 'S_debts_igual', await pg.evaluate(DEBTS) == s0, await pg.evaluate("()=>S.debts.find(d=>d.id==='b')"))
    C.ok(R, 'ins_bad_en_dErr', r['dErr'] == C.tx('ins_bad'), r['dErr'])
    R['errores'] = errs; await ctx.close()
    return R


async def c_sin_tocar(b):
    R = {}
    e = K.base(); e['debts'][1]['min'] = 215000; e['debts'][1]['ins'] = 250000
    ctx, pg, errs = await C.abrir(b, e)
    s0 = await pg.evaluate(DEBTS)
    r = await hoja(pg, None, None)
    C.ok(R, 'sin_tocar_S_debts_igual', await pg.evaluate(DEBTS) == s0, await pg.evaluate("()=>S.debts.find(d=>d.id==='b')"))
    C.ok(R, 'sin_tocar_sin_aviso', not r['dErr'] and C.tx('ins_bad') not in r['toasts'], r)
    R['errores'] = errs; await ctx.close()
    return R


async def c_214999(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    r = await plan(pg, '214,999')
    C.ok(R, 'control_plan_se_agrega_con_214999', r['n'] == [[215000, 214999]], r)
    await ctx.close()
    ctx, pg, errs2 = await C.abrir(b, K.base())
    r = await hoja(pg, '215,000', '214,999')
    d = await pg.evaluate("()=>{const d=S.debts.find(d=>d.id==='b');return [d.min,d.ins]}")
    C.ok(R, 'control_hoja_se_guarda_214999', d == [215000, 214999], {'deuda': d, 'hoja': r})
    R['errores'] = errs + errs2; await ctx.close()
    return R


async def c_pins(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    await K.ev(pg, "()=>{closeSheet(true);shPay('b');const d=document.querySelector('#sheet details.yp-more');if(d)d.open=true}", 600)
    await pg.fill('#pTotal', '600,000'); await pg.fill('#pIns', '300,000')
    await K.clic(pg, '#sheet [data-action=pay-confirm]', 800)
    if await pg.locator('#sheet [data-action=pay-all]').count():
        await pg.locator('#sheet [data-action=pay-all]').nth(1).click(); await C.esperar(pg, 800)
    p = await pg.evaluate("()=>{const p=S.payments.filter(x=>x.debt==='b');return p.length?[p[p.length-1].total,p[p.length-1].ins]:null}")
    C.ok(R, 'control_pIns_300000_se_anota', p == [600000, 300000], p)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('i_plan', c_plan), ('i_hoja', c_hoja), ('i_bajar_cuota', c_bajar), ('i_sin_tocar', c_sin_tocar), ('i_214999', c_214999), ('i_pIns', c_pins)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_poliza.py (spec 6bu.16)')
