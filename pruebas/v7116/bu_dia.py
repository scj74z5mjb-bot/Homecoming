"""bu_dia.py · v7.116, spec 6bu.19 (b1-3): el día de pago y el día que toca pagar van del 1 al 31, con 1 o 2 cifras y nada más. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.19. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.
Estado: S.payday = 15 y S.diaOk = false; la Tarjeta Roja vence el 5. Los días se escriben (fill).

Casos (SOLO=caso):
 Fallan con la v7.115:
  d_ajustes    «15 y 30», «32», «0», «a», «15,5» y vacío en Ajustes › Día de pago (sPay, setSave('pay')) → `day_range` en el toast y S.payday
               sigue en 15 (la v7.115 guarda 31, 31, 1, 1, 16 y 1).
  d_ingreso    lo mismo en «Lo que te llega al mes» (sPay, ingSave).
  d_deuda      lo mismo en la hoja de la deuda (dDue, debtSave) → `wz_err_due` en dErr y d.due sigue en 5.
  d_plan       «15,5» en Armá tu plan (wDue) → `wz_err_due` en wErr y la deuda no se agrega.
  d_bienvenida «32» en el día de la bienvenida (onbDay, paso 4) → `day_range` en onbErr (6bu.6, 6bu.19, 116-Q26 y 116-Q38).
 Controles (pasan con la v7.115 y con la v7.116):
  d_validos    «1», «9», «09» y «31» en Ajustes se guardan (1, 9, 9, 31).                     Mutante: «09» rechazado.
  d_sin_tocar  guardar Ajustes › Día de pago sin tocar el campo → S.payday sigue en 15 y S.diaOk queda en true.   Mutante: sin diaOk.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_dia.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

MALOS = ['15 y 30', '32', '0', 'a', '15,5', '']


async def elegir_dia(pg, sel, x):
    """Elige en la lista nativa; devuelve False si el valor no existe y no hay acción que probar."""
    if not await pg.evaluate("(q)=>document.querySelector(q).tagName==='SELECT'", sel):
        await pg.fill(sel, x)
        return True
    vals = await pg.evaluate("(q)=>[...document.querySelector(q).options].map(o=>o.value)", sel)
    if x in vals:
        await pg.select_option(sel, x)
        return True
    if x and x.isdigit() and str(int(x)) in vals:
        await pg.select_option(sel, str(int(x)))
        return True
    return False


def est():
    return K.base(payday=15, diaOk=False)


async def dia_en(pg, donde, x):
    if donde == 'ajustes':
        await K.ev(pg, "()=>{closeSheet(true);shSetField('pay')}", 450)
        boton = '#sheet [data-action=set-save]'
    else:
        await K.ev(pg, "()=>{closeSheet(true);shIng(true)}", 550)
        boton = '#sheet [data-action=ing-save]'
    escrito = True
    if x is not None:
        escrito = await elegir_dia(pg, '#sPay', x)
    t0 = await C.ahora(pg)
    if escrito:
        await K.clic(pg, boton, 550)
    return await pg.evaluate("()=>({payday:S.payday,diaOk:S.diaOk})"), await C.toasts(pg, t0), escrito


def c_malos(donde):
    async def fn(b):
        R = {}
        ctx, pg, errs = await C.abrir(b, est())
        for x in MALOS:
            await pg.evaluate("()=>{S.payday=15;save(true)}")
            r, av, escrito = await dia_en(pg, donde, x)
            k = x.replace(' ', '_') or 'vacio'
            C.ok(R, f'{k}_payday_sigue_15', r['payday'] == 15, r)
            if escrito:
                C.ok(R, f'{k}_sale_day_range', C.tx('day_range') in av, av)
            else:
                C.ok(R, f'{k}_la_lista_no_lo_ofrece', x not in await pg.evaluate("()=>[...document.querySelector('#sPay').options].map(o=>o.value)"))
        R['errores'] = errs; await ctx.close()
        return R
    return fn


async def c_deuda(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    for x in MALOS:
        await K.ev(pg, "()=>{closeSheet(true);shDebt('a')}", 550)
        escrito = await elegir_dia(pg, '#dDue', x)
        if escrito:
            await K.clic(pg, '#sheet [data-action=debt-save]', 600)
        d = await pg.evaluate("()=>S.debts.find(x=>x.id==='a').due"); l = await C.linea(pg, 'dErr')
        k = x.replace(' ', '_') or 'vacio'
        C.ok(R, f'{k}_due_sigue_5', d == 5, d)
        if escrito:
            C.ok(R, f'{k}_sale_wz_err_due', l == C.tx('wz_err_due'), l)
        else:
            C.ok(R, f'{k}_la_lista_no_lo_ofrece', x not in await pg.evaluate("()=>[...document.querySelector('#dDue').options].map(o=>o.value)"))
        await pg.evaluate("()=>{S.debts.find(x=>x.id==='a').due=5;save(true)}")
    R['errores'] = errs; await ctx.close()
    return R


async def c_plan(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    await K.wiz_paso1(pg)
    escrito = await elegir_dia(pg, '#wDue', '15,5')
    if escrito:
        await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    r = await pg.evaluate("()=>({paso:wiz.step,n:wiz.debts.filter(d=>d.name==='Préstamo Nuevo').map(d=>d.due)})")
    l = await C.linea(pg, 'wErr')
    C.ok(R, 'no_se_agrega', r['n'] == [] and r['paso'] == 1, r)
    if escrito:
        C.ok(R, 'sale_wz_err_due', l == C.tx('wz_err_due'), l)
    else:
        C.ok(R, 'la_lista_no_ofrece_15_5', '15,5' not in await pg.evaluate("()=>[...document.querySelector('#wDue').options].map(o=>o.value)"))
    R['errores'] = errs; await ctx.close()
    return R


async def c_bienvenida(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, None)
    await K.onb_hasta(pg, 4)
    await pg.fill('#onbIn', '900,000')
    escrito = await elegir_dia(pg, '#onbDay', '32')
    if escrito:
        await K.clic(pg, '[data-action=onb-next]', 400)
    st = await pg.evaluate("()=>onbStep"); l = await C.linea(pg, 'onbErr')
    C.ok(R, 'control_no_avanza', st == 4, st)
    if escrito:
        C.ok(R, 'sale_day_range_en_onbErr', l == C.tx('day_range'), l)
    else:
        C.ok(R, 'la_lista_no_ofrece_32', '32' not in await pg.evaluate("()=>[...document.querySelector('#onbDay').options].map(o=>o.value)"))
    R['errores'] = errs; await ctx.close()
    return R


async def c_validos(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    for x, q in (('1', 1), ('9', 9), ('09', 9), ('31', 31)):
        await pg.evaluate("()=>{S.payday=15;save(true)}")
        r, av, escrito = await dia_en(pg, 'ajustes', x)
        C.ok(R, f'control_{x}_se_guarda_{q}', r['payday'] == q, r)
        C.ok(R, f'control_{x}_sin_day_range', C.tx('day_range') not in av, av)
    R['errores'] = errs; await ctx.close()
    return R


async def c_sin_tocar(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    r, av, escrito = await dia_en(pg, 'ajustes', None)
    C.ok(R, 'control_payday_sigue_15', r['payday'] == 15, r)
    C.ok(R, 'control_diaOk_true', r['diaOk'] is True, r)
    C.ok(R, 'control_sin_day_range', C.tx('day_range') not in av, av)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('d_ajustes', c_malos('ajustes')), ('d_ingreso', c_malos('ingreso')), ('d_deuda', c_deuda), ('d_plan', c_plan), ('d_bienvenida', c_bienvenida),
         ('d_validos', c_validos), ('d_sin_tocar', c_sin_tocar)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_dia.py (spec 6bu.19)')
