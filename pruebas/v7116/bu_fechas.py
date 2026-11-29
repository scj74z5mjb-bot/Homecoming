"""bu_fechas.py · v7.116, spec 6bu.18 (b2-15): las fechas de «Ya pagué» y «Anotar un pago extra» empiezan en el inicio del plan (S.startAt). Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.18. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica (salvo
donde se dice). Las fechas se escriben por código en el campo (fill de un <input type=date>), como pide la prueba de 6bu.18.

Casos (SOLO=caso):
 Fallan con la v7.115:
  f_min        S.startAt = «2026-10-20», sin pagos: pDate y xDate llevan min="2026-10-01"; «2026-10-25» se guarda en «Ya pagué».
  f_antes      «2026-09-30» y «1900-12-01» en pDate y en xDate: no se anotan (S.payments igual), sale `date_before_start` con «1 de octubre de
               2026» en el toast y no dan s_early ni s_dec (la v7.115 los guarda con esa fecha).
  f_bienvenida terminar la bienvenida deja S.startAt en «2026-11-13».
  f_plan       sin bienvenida (onboarded, sin deudas): anotar la primera deuda en Armá tu plan y terminar → S.startAt «2026-11-13»
               (se escribe al terminar el plan, cuando la deuda entra en S.debts: 116-Q38).
  f_sin_start  sin S.startAt, con un pago del 15 ago 2026 y el reloj en el 30 set 2026 → pDate con min="2026-08-01".
               Caso, no control (6bu.18 y 116-Q38): la v7.115 no pone min.
  f_dos_116    dos teléfonos en la v7.116: S.startAt de A llega a B y se mantiene después de juntar.
 Controles (pasan con la v7.115 y con la v7.116):
  f_adelanto   la fila del mes desde «¿Ya pagaste?» (shPay(id, , mes de hoy), 6bo.6/6bo.7) sigue con su min, igual que la v7.115.  Mutante: sin min en el adelanto.
  f_segunda    con S.startAt «2026-10-20», agregar otra deuda («Agregar una deuda») no la cambia.             Mutante: startAt = hoy en cada deuda.
  f_futura     una fecha futura («2026-12-25») sigue quedando la de hoy.                                       Mutante: guardar la fecha futura.
  f_dos_115    A en la v7.116 y B en la v7.115 (f6078d4d): B junta y sube su plan, A junta otra vez → S.startAt sigue en A.
               Mutante: applyShared que borra startAt.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_fechas.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402
import _sync116 as Y  # noqa: E402

DESDE = C.tx('date_before_start', date='1 de octubre de 2026')


def con_start(**k):
    return K.base(startAt='2026-10-20', **k)


async def pagar(pg, fecha, monto='15,000', id_='a'):
    await K.ev(pg, f"()=>{{closeSheet(true);shPay('{id_}')}}", 600)
    await pg.fill('#pTotal', monto)
    if fecha is not None:
        await pg.evaluate("()=>{const d=document.querySelector('#sheet details.yp-more');if(d)d.open=true}")
        await pg.fill('#pDate', fecha)
    t0 = await C.ahora(pg)
    await K.pagar_y_contestar(pg)
    return await C.toasts(pg, t0)


async def extra(pg, fecha, monto='15,000', id_='a'):
    await K.ev(pg, f"()=>{{closeSheet(true);shExtra();const s=$('xDebt');if(s){{s.value='{id_}';s.dispatchEvent(new Event('change',{{bubbles:true}}))}}}}", 600)
    await pg.fill('#xAmt', monto)
    if fecha is not None:
        await pg.evaluate("()=>document.querySelectorAll('#sheet details').forEach(d=>d.open=true)")
        await pg.fill('#xDate', fecha)
    t0 = await C.ahora(pg)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    await K.clic(pg, '#sheet [data-action=extra-confirm]', 700)
    return await C.toasts(pg, t0)


MINS = "()=>{const r={};for(const [k,f] of [['pDate',()=>shPay('a')],['xDate',()=>shExtra()]]){closeSheet(true);f();const e=document.getElementById(k);r[k]=e?e.getAttribute('min'):'sin campo'}closeSheet(true);return r}"


async def c_min(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, con_start())
    m = await pg.evaluate(MINS)
    C.ok(R, 'pDate_min_2026_10_01', m['pDate'] == '2026-10-01', m)
    C.ok(R, 'xDate_min_2026_10_01', m['xDate'] == '2026-10-01', m)
    await pagar(pg, '2026-10-25')
    p = await pg.evaluate("()=>S.payments.map(p=>p.date)")
    C.ok(R, 'control_2026_10_25_se_guarda', p == ['2026-10-25'], p)
    R['errores'] = errs; await ctx.close()
    return R


async def c_antes(b):
    R = {}
    for donde in ('pDate', 'xDate'):
        for f in ('2026-09-30', '1900-12-01'):
            ctx, pg, errs = await C.abrir(b, con_start())
            await C.esperar(pg, 600)
            e0 = await pg.evaluate("()=>(S.earned||[]).slice()")
            av = await (pagar(pg, f) if donde == 'pDate' else extra(pg, f))
            r = await pg.evaluate("()=>({n:S.payments.length,earned:S.earned||[],abierta:!!document.getElementById('%s'),foco:document.activeElement&&document.activeElement.id})" % donde)
            k = f'{donde}_{f.replace("-", "_")}'
            C.ok(R, f'{k}_no_se_anota', r['n'] == 0, r)
            C.ok(R, f'{k}_toast_date_before_start', DESDE in av, {'toasts': av, 'quiero': DESDE})
            C.ok(R, f'{k}_sin_s_early_ni_s_dec', not ({'s_early', 's_dec'} & (set(r['earned']) - set(e0))), r['earned'])
            C.ok(R, f'{k}_hoja_abierta_foco_en_la_fecha', r['abierta'] and r['foco'] == donde, r)
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


async def terminar_bienvenida(pg):
    for _ in range(12):
        if not await pg.evaluate("()=>onb()"):
            return True
        st = await pg.evaluate("()=>onbStep")
        if st == 1 and await pg.locator('#onbName').count():
            await K.clic(pg, '[data-action=onb-skip]', 350); continue
        if st == 2:
            await pg.fill('#onbIn', '500,000')
        if st == 3:
            await pg.fill('#onbIn', '60,000')
        if st == 4:
            await pg.fill('#onbIn', '900,000')
            if await pg.locator('#onbDay').count():
                if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
                    await pg.select_option('#onbDay', '15')
                else:
                    await pg.fill('#onbDay', '15')
        if st == 5 and await pg.locator('[data-action=onb-hw]').count():
            await pg.locator('[data-action=onb-hw]').nth(1).click(); await C.esperar(pg, 400)   # 40 h; después «Ver mis horas»
        for a in ('th-sig', 'onb-finish', 'onb-next'):
            loc = pg.locator(f'[data-action={a}]')
            if await loc.count() and await loc.first.is_visible():
                await loc.first.click(); await C.esperar(pg, 450); break
    return not await pg.evaluate("()=>onb()")


async def c_bienvenida(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, None, fijo=True)
    fin = await terminar_bienvenida(pg)
    s = await pg.evaluate("()=>S.startAt===undefined?'undef':S.startAt")
    C.ok(R, 'control_la_bienvenida_termina', fin, s)
    C.ok(R, 'startAt_2026_11_13', s == '2026-11-13', s)
    R['errores'] = errs; await ctx.close()
    return R


async def c_plan(b):
    R = {}
    e = C.estado([], budget=0, planDone=False)
    ctx, pg, errs = await C.abrir(b, e, fijo=True)
    await K.wiz_paso1(pg)
    await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    s0 = await pg.evaluate("()=>({start:S.startAt===undefined?'undef':S.startAt,n:S.debts.length})")
    C.ok(R, 'control_con_Agregar_todavia_sin_startAt', s0 == {'start': 'undef', 'n': 0}, s0)   # 116-Q38: se escribe al terminar el plan
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    s = await pg.evaluate("()=>({start:S.startAt===undefined?'undef':S.startAt,n:S.debts.length})")
    C.ok(R, 'control_la_deuda_quedo', s['n'] == 1, s)
    C.ok(R, 'startAt_2026_11_13', s['start'] == '2026-11-13', s)
    R['errores'] = errs; await ctx.close()
    return R


async def c_segunda(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, con_start())
    await K.ev(pg, "()=>{closeSheet(true);shDebt('')}", 550)
    await pg.fill('#dName', 'Préstamo Nuevo'); await pg.fill('#dBal', '500,000'); await pg.fill('#dApr', '18'); await pg.fill('#dMin', '20,000')
    if await pg.evaluate("()=>document.querySelector('#dDue').tagName==='SELECT'"):
        await pg.select_option('#dDue', '10')
    else:
        await pg.fill('#dDue', '10')
    await K.clic(pg, '#sheet [data-action=debt-save]', 700)
    s = await pg.evaluate("()=>({start:S.startAt,n:S.debts.length})")
    C.ok(R, 'control_la_deuda_se_agrego', s['n'] == 3, s)
    C.ok(R, 'control_startAt_sigue_2026_10_20', s['start'] == '2026-10-20', s)
    R['errores'] = errs; await ctx.close()
    return R


async def c_sin_start(b):
    R = {}
    e = K.base(); e['payments'] = [C.pago('v', 'a', '2026-08-15', 15000)]
    ctx, pg, errs = await C.abrir(b, e, reloj='2026-09-30T10:00:00-06:00')
    m = await pg.evaluate(MINS)
    C.ok(R, 'pDate_min_2026_08_01', m['pDate'] == '2026-08-01', m)
    R['errores'] = errs; await ctx.close()
    return R


async def adelanto(b, carpeta):
    e = con_start(); e['payments'] = [C.pago('pa', 'a', '2026-11-05', 15000)]
    ctx, pg, errs = await C.abrir(b, e, carpeta=carpeta)
    m = await pg.evaluate("()=>{closeSheet(true);shPay('a',undefined,'2026-11');const e=document.getElementById('pDate');return e?e.getAttribute('min'):'sin campo'}")
    await ctx.close()
    return m, errs


async def c_adelanto(b):
    R = {}
    ma, ea = await adelanto(b, C.APPDIR)
    mv, ev = await adelanto(b, C.v115())
    C.ok(R, 'control_adelanto_min_igual_a_la_v7115', ma == mv and mv not in (None, 'sin campo'), {'app': ma, 'v115': mv})
    R['errores'] = ea + ev
    return R


async def c_futura(b):
    R = {}
    for donde in ('pDate', 'xDate'):
        ctx, pg, errs = await C.abrir(b, con_start())
        await (pagar(pg, '2026-12-25') if donde == 'pDate' else extra(pg, '2026-12-25'))
        p = await pg.evaluate("()=>S.payments.map(p=>p.date)")
        C.ok(R, f'control_{donde}_futura_queda_hoy', p == ['2026-11-13'], p)
        R['errores_' + donde] = errs; await ctx.close()
    return R


async def dos(b, carpeta_b, R):
    with Y.Servidor() as api:
        ca, A, ea = await Y.tel(b, api, con_start())
        code = await Y.activar(A)
        cb, Bp, eb = await Y.tel(b, api, None, carpeta=carpeta_b)
        unido = await Y.unir(Bp, code)
        await Y.juntar(A, Bp)
        await Bp.evaluate("()=>{S.essentials=410000;save(true)}")   # B cambia algo y sube su plan
        await Y.juntar(Bp, A, Bp, A)
        r = {'unido': unido, 'A': await A.evaluate("()=>S.startAt===undefined?'undef':S.startAt"),
             'B': await Bp.evaluate("()=>S.startAt===undefined?'undef':S.startAt"), 'ess_A': await A.evaluate("()=>S.essentials")}
        await ca.close(); await cb.close()
    # el 404 del primer GET a la bóveda (todavía no existe) es lo normal del respaldo (spec 6j): pasa solo ese, ver Y.sin_el_404_de_la_boveda
    return r, Y.sin_el_404_de_la_boveda(R, (A, ea), (Bp, eb))


async def c_dos_116(b):
    R = {}
    r, errs = await dos(b, C.APPDIR, R)
    C.ok(R, 'control_B_conectado_y_lo_de_B_llega_a_A', r['unido'] and r['ess_A'] == 410000, r)
    C.ok(R, 'B_tiene_startAt_de_A', r['B'] == '2026-10-20', r)
    C.ok(R, 'A_sigue_con_startAt', r['A'] == '2026-10-20', r)
    R['errores'] = errs
    return R


async def c_dos_115(b):
    R = {}
    r, errs = await dos(b, C.v115(), R)
    C.ok(R, 'control_B_conectado_y_lo_de_B_llega_a_A', r['unido'] and r['ess_A'] == 410000, r)
    C.ok(R, 'control_A_sigue_con_startAt', r['A'] == '2026-10-20', r)
    R['errores'] = errs
    return R


CASOS = [('f_min', c_min), ('f_antes', c_antes), ('f_bienvenida', c_bienvenida), ('f_plan', c_plan), ('f_segunda', c_segunda), ('f_sin_start', c_sin_start),
         ('f_dos_116', c_dos_116), ('f_adelanto', c_adelanto), ('f_futura', c_futura), ('f_dos_115', c_dos_115)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_fechas.py (spec 6bu.18)')
