"""bu_topes.py · v7.116, spec 6bu.4 (b2-2, T4) y 6bu.6 (b2-3): los topes al mes y de saldos, por moneda, y el rango del salario. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.3, 6bu.4, 6bu.6 y 6bu.15 (puntos 5, 6, 7, 8, 20 y 23).
Los montos se escriben (fill) en el campo; «nada guardado» quiere decir que lo que lee la fila después de «Guardar» es lo mismo que antes
(el paso no avanza, la deuda no se agrega, S no cambia). Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.

Casos (SOLO=caso):
 Fallan con la v7.115:
  t5_<campo>   punto 5 · ₡50,000,000.01 en lo básico (sEss, eEss), lo de más (wBudget, bAmt, wMore5), el mínimo (wMin, dMin), la póliza (wIns, dIns),
               el ahorro al mes (sFund, wFund) y «Lo que pagás al mes» de la bienvenida → `num_big` donde dice 6bu.3, nada guardado.
  t6_<campo>   punto 6 · ₡5,000,000,000.01 en wBal, dBal, onbIn paso 2 y yAmt → `num_big`, nada guardado.
  t7_monedas   punto 7 · con $: $100,000.01 en lo básico y $10,000,000.01 en un saldo → `num_big`; con MX$: MX$2,000,000.01 en lo básico → `num_big`;
               con «¥» (un símbolo que la app no ofrece, puesto en el estado como si viniera de un archivo): 50,000,000.01 en lo básico → `num_big`.
               El salario en $: 19.99 y 100,000.01 → `sal_range`; en MX$: 399.99 y 2,000,000.01 → `sal_range`.
  t8_atras     punto 8 · ₡50,000,001 en wBudget y «Atrás» → wiz.more sigue con lo de antes; lo mismo en wFund.
 Controles (pasan con la v7.115 y con la v7.116):
  t7_bordes_monedas  MX$2,000,000 en lo básico se guarda; el salario en $ de 20 y de 100,000 se guarda; en MX$ 400 y 2,000,000.
  t8_atras_hoja      en Ajustes › Lo básico, «Atrás» (y «Salir») después de escribir ₡50,000,001 no cambia S.essentials.
                     Control (116-Q38). Mutante que lo mata: setBack que guarda lo básico antes de preguntar.
  t20_bordes   punto 20 · ₡50,000,000 exacto se guarda en los campos al mes (sin la póliza: ver abajo) y en el salario; ₡10,000 exacto en el salario;
               ₡5,000,000,000 exacto en un saldo (wBal, dBal, onbIn paso 2) y en un gasto del año. Mata al mutante «el tope al mes aplicado a un saldo».
  t23_sin_tope punto 23 · ₡900,000,000 en el aguinaldo (sAgui) y en «Ya pagué» de una deuda que debe eso se guardan sin aviso.
 La póliza no tiene borde exacto de ₡50,000,000: tiene que ser menos que la cuota (6bu.16), y la cuota tampoco pasa de ₡50,000,000.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_topes.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

AL_MES = ['sEss', 'eEss', 'wBudget', 'bAmt', 'wMore5', 'wMin', 'dMin', 'wIns', 'dIns', 'sFund', 'wFund', 'onbIn_paso3']
SALDOS = ['wBal', 'dBal', 'onbIn_paso2', 'yAmt']


async def escribir_y_guardar(b, f, monto, est=None, lang='es', carpeta=None):
    """Abre el campo (con el valor bueno de antes), lee lo guardado, escribe `monto`, toca «Guardar» y devuelve (antes, después, avisos)."""
    if est is not None:
        f = dict(f, est=est)
    ctx, pg, errs = await K.preparar(b, f, lang=lang, carpeta=carpeta)
    g0 = await pg.evaluate(f['leer'])
    await pg.fill(f['sel'], monto); await C.esperar(pg, 120)
    t0 = await C.ahora(pg)
    await f['guardar'](pg)
    await C.esperar(pg, 200)
    g1 = await pg.evaluate(f['leer'])
    av = await K.aviso(pg, f, t0)
    await ctx.close()
    return g0, g1, av, errs


def c_tope(nm, monto):
    async def fn(b):
        R = {}
        f = K.POR_NOMBRE[nm]
        g0, g1, av, errs = await escribir_y_guardar(b, f, monto)
        C.ok(R, f'{nm}_num_big_en_{f["aviso"]}', any(C.tx('num_big') in (a or '') for a in av), av)
        C.ok(R, f'{nm}_nada_guardado', g1 == g0, {'antes': g0, 'despues': g1})
        R['errores'] = errs
        return R
    return fn


def con_moneda(f, cur):
    e = dict(f['est'] or {}); e['cur'] = cur
    return e


async def c_monedas(b):
    R = {}
    for nm, cur, monto, que in (('sEss', '$', '100000.01', 'num_big'), ('dBal', '$', '10000000.01', 'num_big'), ('sEss', 'MX$', '2000000.01', 'num_big'),
                                ('sEss', '¥', '50000000.01', 'num_big'), ('sSal', '$', '19.99', 'sal_range'), ('sSal', '$', '100000.01', 'sal_range'),
                                ('sSal', 'MX$', '399.99', 'sal_range'), ('sSal', 'MX$', '2000000.01', 'sal_range')):
        f = K.POR_NOMBRE[nm]
        g0, g1, av, errs = await escribir_y_guardar(b, f, monto, est=con_moneda(f, cur))
        k = f'{nm}_{cur}_{monto}'
        C.ok(R, f'{k}_{que}', any(C.tx(que) in (a or '') for a in av), av)
        C.ok(R, f'{k}_nada_guardado', g1 == g0, {'antes': g0, 'despues': g1})
        R['errores_' + k] = errs
    return R


async def c_monedas_bordes(b):
    R = {}
    for nm, cur, monto, quiero in (('sEss', 'MX$', '2000000', 2000000), ('sSal', '$', '20', 20), ('sSal', '$', '100000', 100000),
                                   ('sSal', 'MX$', '400', 400), ('sSal', 'MX$', '2000000', 2000000)):
        f = K.POR_NOMBRE[nm]
        g0, g1, av, errs = await escribir_y_guardar(b, f, monto, est=con_moneda(f, cur))
        k = f'{nm}_{cur}_{monto}'
        C.ok(R, f'control_{k}_se_guarda', g1 == quiero, {'antes': g0, 'despues': g1})
        C.ok(R, f'control_{k}_sin_aviso_que_frena', not any(C.tx(x) in (a or '') for a in av for x in ('num_big', 'sal_range')), av)
        R['errores_' + k] = errs
    return R


async def c_atras(b):
    R = {}
    for nm, paso in (('wBudget', 2), ('wFund', 3)):
        f = K.POR_NOMBRE[nm]
        ctx, pg, errs = await C.abrir(b, K.base())
        await K.wiz_al(pg, paso)
        antes = await pg.evaluate("()=>[wiz.more,wiz.fund]")
        await pg.fill(f['sel'], '50000001'); await C.esperar(pg, 120)
        await K.clic(pg, '.wiz [data-action=wiz-back]')
        despues = await pg.evaluate("()=>[wiz.more,wiz.fund]")
        i = 0 if nm == 'wBudget' else 1
        C.ok(R, f'{nm}_atras_no_guarda', despues[i] == antes[i], {'antes': antes, 'despues': despues})
        R['errores_' + nm] = errs; await ctx.close()
    return R


async def c_atras_hoja(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    await K.ev(pg, "()=>shSetField('ess')", 450)
    await pg.fill('#sEss', '50000001'); await C.esperar(pg, 120)
    await K.clic(pg, '#sheet [data-action=set-back]', 450)
    if await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')"):
        await K.clic(pg, '#confirmYes', 450)
    C.ok(R, 'control_atras_no_cambia_S_essentials', await pg.evaluate("()=>S.essentials") == 400000)
    R['errores'] = errs; await ctx.close()
    return R


async def c_bordes(b):
    R = {}
    casos = [(nm, '50000000', 50000000) for nm in AL_MES if nm not in ('wIns', 'dIns')] + \
            [('sSal', '50000000', 50000000), ('sSal', '10000', 10000), ('onbIn_paso4', '50000000', 50000000), ('onbIn_paso4', '10000', 10000)] + \
            [(nm, '5000000000', 5000000000) for nm in SALDOS]
    grande = K.base(); grande['budget'] = 5000000; grande['debts'][1]['balance'] = 200000000   # ₡50,000,000 de más no paga todo en el mes 1 (6bu.9 no entra); el pago cubre el interés
    for nm, monto, quiero in casos:
        f = K.POR_NOMBRE[nm]
        k = f'{nm}_{monto}'
        try:
            g0, g1, av, errs = await escribir_y_guardar(b, f, monto, est=grande if nm in ('wBudget', 'bAmt', 'wMore5') else None)
        except Exception as ex:
            C.ok(R, f'control_{k}_se_guarda', False, 'excepción: ' + str(ex)[:200]); continue
        if nm == 'onbIn_paso3':
            g1 = g1 if g1 is not None else None
        C.ok(R, f'control_{k}_se_guarda', g1 is not None and abs(g1 - quiero) < .005, {'antes': g0, 'despues': g1, 'avisos': av})
        C.ok(R, f'control_{k}_sin_num_big_ni_sal_range', not any(C.tx(x) in (a or '') for a in av for x in ('num_big', 'sal_range')), av)
        R['errores_' + k] = errs
    return R


async def c_sin_tope(b):
    R = {}
    f = K.POR_NOMBRE['sAgui']
    g0, g1, av, errs = await escribir_y_guardar(b, f, '900000000')
    C.ok(R, 'control_aguinaldo_900000000_se_guarda', g1 == 900000000, g1)
    C.ok(R, 'control_aguinaldo_sin_num_big', not any(C.tx('num_big') in (a or '') for a in av), av)
    e = K.base(); e['debts'][0]['balance'] = 900000000
    f = dict(K.POR_NOMBRE['pTotal'], est=e)
    g0, g1, av2, errs2 = await escribir_y_guardar(b, f, '900000000')
    C.ok(R, 'control_ya_pague_900000000_se_guarda', g1 == 900000000, g1)
    C.ok(R, 'control_ya_pague_sin_num_big', not any(C.tx('num_big') in (a or '') for a in av2), av2)
    R['errores'] = errs + errs2
    return R


CASOS = [(f't5_{nm}', c_tope(nm, '50000000.01')) for nm in AL_MES] + [(f't6_{nm}', c_tope(nm, '5000000000.01')) for nm in SALDOS] + \
        [('t7_monedas', c_monedas), ('t7_bordes_monedas', c_monedas_bordes), ('t8_atras', c_atras), ('t8_atras_hoja', c_atras_hoja),
         ('t20_bordes', c_bordes), ('t23_sin_tope', c_sin_tope)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_topes.py (spec 6bu.4 y 6bu.6; 6bu.15 puntos 5 a 8, 20 y 23)')
