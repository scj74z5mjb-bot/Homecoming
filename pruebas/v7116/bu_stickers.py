"""bu_stickers.py · v7.116, spec 6bu.20 (b2-12): los stickers que dio un error de dedo se quitan al corregirlo (7 días o menos). Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.20. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica; los días
de después se simulan abriendo la app otra vez con el mismo localStorage y el reloj corrido. Los montos se escriben (fill).

Estado (el ejemplo de 6bu.20): salario ₡1,000,000, 173 h al mes y ₡430,000 de capital pagado (un pago del 2 nov a la «Tarjeta Roja») → 74 h en casa,
h8 y h40 ganados. Error: «10000» en «Lo que te llega al mes» → 7,439 h y entran h173, h346, h519, h1038 y h2076 (CINCO).

Casos (SOLO=caso):
 Fallan con la v7.115:
  k1_horas      después del error S.earned tiene los 7; al corregir a ₡1,000,000 el mismo día salen los 5 y se quedan h8 y h40; después de corregir
                no sale ningún «Logro nuevo» (control: con la v7.115 tampoco sale en este recorrido, así que no prueba lo de «la fila»; ver el
                informe). El álbum sale de S.earned: la cajita de h173 se mira por S.earned (no se abre el álbum).
  k2_basico     lo básico ₡650,000 y ₡700,000 de ahorro (fund1 ganado): guardar 65,000 da fund2 y fund3; corregir a 650,000 al día siguiente
                los quita y fund1 se queda.
  k3_semana     con el salario bien, las horas a la semana de 40 a 112 dan stickers en ese guardado; volver a 40 al día siguiente los quita.
  k4a_dos_116   A y B en la v7.116: error y corrección en A; B, después de juntar, no tiene los 5.
  k4b_dos_115   A en la v7.116 y B en la v7.115: A guarda el error, B junta y sube su plan (sin `fix`), A junta → S.fix sigue en A; A corrige →
                salen los 5 en A, y en B también al juntar.
  k5_dia_7      corregir el día 7 (20 nov) quita los 5.
 Controles (pasan con la v7.115 y con la v7.116):
  k5_dia_8      corregir el día 8 (21 nov) no quita nada.                                   Mutante: sin plazo.
  k6_de_verdad  ₡700,000 pagados, salario 1,000,000 → 600,000 (entra h173) y seis meses después 900,000 → h173 se queda.   Mutante: sin plazo.
  k7_pago       «10000» sin nada pagado (no da stickers) y después un pago de ₡5,000 (h8 y h40); corregir el salario → h8 y h40 se quedan.
                Mutante: quitar también lo que dieron los pagos.
  k8_archivos   un archivo con `fix` roto (fecha futura, ids de otro grupo) y uno sin `fix` se restauran sin quitar nada.   Mutante: rechazar el archivo.
  k9_deshacer   después de corregir, «Deshacer» del último pago quita lo que ese pago dio, como hoy, sin errores.     Mutante: Deshacer no quita stickers.
 Los mutantes de 6bu.20 que se refieren a `S.fix` (quitar todo el grupo sin mirar done(), el día 7 fuera, applyShared que borra fix) solo
 existen en la v7.116: los atrapan k1, k5_dia_7 y k4b, que fallan con la v7.115.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_stickers.py   (APPDIR=copia; V115=carpeta)
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402
import _sync116 as Y  # noqa: E402

CINCO = ['h173', 'h346', 'h519', 'h1038', 'h2076']
DIA = {0: '2026-11-13', 1: '2026-11-14', 7: '2026-11-20', 8: '2026-11-21', 183: '2027-05-15'}


def reloj(d):
    return DIA[d] + 'T10:00:00-06:00'


def est(pagado=430000, salario=1000000, **k):
    pays = [C.pago('p1', 'a', '2026-11-02', pagado)] if pagado else []
    e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 2000000 - pagado, 60000, 5, apr=0), C.deuda('o', 'Préstamo Grande', 'loan', 3000000, 90000, 20, apr=24)],
                 pays, budget=300000, salary=salario, essentials=400000)
    e.update(k)
    return e


EARNED = "()=>(S.earned||[]).slice().sort()"


async def ganados(pg):
    await C.esperar(pg, 700)
    return await pg.evaluate(EARNED)


async def salario(pg, v):
    await K.ev(pg, "()=>{closeSheet(true);shIng(true)}", 550)
    await pg.fill('#sSal', v)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=ing-save]', 700)
    return t0


async def campo(pg, k, sel, v):
    await K.ev(pg, f"()=>{{closeSheet(true);shSetField('{k}')}}", 450)
    await pg.fill(sel, v)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=set-save]', 600)
    return t0


async def estado_de(pg):
    return json.loads(await pg.evaluate(f"()=>localStorage.getItem('{C.KEY}')"))


async def otro_dia(b, pg, ctx, dias, carpeta=None):
    e = await estado_de(pg)
    await ctx.close()
    return await C.abrir(b, e, reloj=reloj(dias), carpeta=carpeta)


async def c_horas(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    e0 = await ganados(pg)
    C.ok(R, 'control_antes_h8_y_h40_sin_h173', 'h8' in e0 and 'h40' in e0 and 'h173' not in e0, e0)
    await salario(pg, '10,000')
    e1 = await ganados(pg)
    C.ok(R, 'control_el_error_da_los_7', all(x in e1 for x in ['h8', 'h40'] + CINCO), e1)
    t0 = await salario(pg, '1,000,000')
    await C.esperar(pg, 6000)
    e2 = await ganados(pg); av = await C.toasts(pg, t0)
    C.ok(R, 'al_corregir_salen_los_5', not (set(CINCO) & set(e2)), e2)
    C.ok(R, 'control_se_quedan_h8_y_h40', 'h8' in e2 and 'h40' in e2, e2)
    C.ok(R, 'control_despues_de_corregir_ningun_logro_nuevo', not any('Logro nuevo' in (a or '') for a in av), av)
    R['errores'] = errs; await ctx.close()
    return R


async def c_basico(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est(essentials=650000, fund={'balance': 700000, 'monthly': 0}))
    e0 = await ganados(pg)
    C.ok(R, 'control_antes_fund1_sin_fund2', 'fund1' in e0 and 'fund2' not in e0, e0)
    await campo(pg, 'ess', '#sEss', '65,000')
    e1 = await ganados(pg)
    C.ok(R, 'control_el_error_da_fund2_y_fund3', 'fund2' in e1 and 'fund3' in e1, e1)
    ctx, pg, errs2 = await otro_dia(b, pg, ctx, 1)
    await campo(pg, 'ess', '#sEss', '650,000')
    e2 = await ganados(pg)
    C.ok(R, 'al_dia_siguiente_corregir_quita_fund2_y_fund3', 'fund2' not in e2 and 'fund3' not in e2, e2)
    C.ok(R, 'control_fund1_se_queda', 'fund1' in e2, e2)
    R['errores'] = errs + errs2; await ctx.close()
    return R


async def c_semana(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    e0 = await ganados(pg)
    await campo(pg, 'hrs', '#sHrs', '112')
    e1 = await ganados(pg)
    nuevos = sorted(set(e1) - set(e0))
    R['info_nuevos_con_112'] = nuevos
    C.ok(R, 'control_112_da_stickers', bool(nuevos), {'antes': e0, 'despues': e1})
    ctx, pg, errs2 = await otro_dia(b, pg, ctx, 1)
    await campo(pg, 'hrs', '#sHrs', '40')
    e2 = await ganados(pg)
    C.ok(R, 'volver_a_40_al_dia_siguiente_los_quita', not (set(nuevos) & set(e2)), e2)
    R['errores'] = errs + errs2; await ctx.close()
    return R


async def dos(b, carpeta_b, R):
    with Y.Servidor() as api:
        ca, A, ea = await Y.tel(b, api, est())
        code = await Y.activar(A)
        cb, Bp, eb = await Y.tel(b, api, None, carpeta=carpeta_b)
        C.ok(R, 'control_B_conectado', await Y.unir(Bp, code))
        await salario(A, '10,000'); await ganados(A)
        await Y.juntar(A, Bp)
        await Bp.evaluate("()=>{S.essentials=410000;save(true)}")
        await Y.juntar(Bp, A)
        fix = await A.evaluate("()=>S.fix===undefined?'undef':S.fix")
        R['info_fix_en_A_tras_juntar'] = fix
        await salario(A, '1,000,000'); ea2 = await ganados(A)
        await Y.juntar(A, Bp, A, Bp)
        eb2 = await ganados(Bp)
        await ca.close(); await cb.close()
    # el 404 del primer GET a la bóveda (todavía no existe) es lo normal del respaldo (spec 6j): pasa solo ese, ver Y.sin_el_404_de_la_boveda
    return fix, ea2, eb2, Y.sin_el_404_de_la_boveda(R, (A, ea), (Bp, eb))


async def c_dos_116(b):
    R = {}
    fix, ea2, eb2, errs = await dos(b, C.APPDIR, R)
    C.ok(R, 'A_sin_los_5', not (set(CINCO) & set(ea2)), ea2)
    C.ok(R, 'B_sin_los_5', not (set(CINCO) & set(eb2)), eb2)
    R['errores'] = errs
    return R


async def c_dos_115(b):
    R = {}
    fix, ea2, eb2, errs = await dos(b, C.v115(), R)
    C.ok(R, 'S_fix_sigue_en_A', isinstance(fix, dict) and isinstance(fix.get('sal'), dict), fix)
    C.ok(R, 'A_sin_los_5', not (set(CINCO) & set(ea2)), ea2)
    C.ok(R, 'B_v115_sin_los_5', not (set(CINCO) & set(eb2)), eb2)
    R['errores'] = errs
    return R


async def plazo(b, dias):
    ctx, pg, errs = await C.abrir(b, est())
    await ganados(pg)
    await salario(pg, '10,000'); e1 = await ganados(pg)
    ctx, pg, errs2 = await otro_dia(b, pg, ctx, dias)
    await salario(pg, '1,000,000'); e2 = await ganados(pg)
    await ctx.close()
    return e1, e2, errs + errs2


async def c_dia_7(b):
    R = {}
    e1, e2, errs = await plazo(b, 7)
    C.ok(R, 'control_el_error_da_los_5', all(x in e1 for x in CINCO), e1)
    C.ok(R, 'dia_7_quita_los_5', not (set(CINCO) & set(e2)), e2)
    R['errores'] = errs
    return R


async def c_dia_8(b):
    R = {}
    e1, e2, errs = await plazo(b, 8)
    C.ok(R, 'control_dia_8_se_quedan_los_5', all(x in e2 for x in CINCO), e2)
    R['errores'] = errs
    return R


async def c_verdad(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est(pagado=700000))
    e0 = await ganados(pg)
    await salario(pg, '600,000'); e1 = await ganados(pg)
    C.ok(R, 'control_600000_da_h173', 'h173' in e1 and 'h173' not in e0, {'antes': e0, 'despues': e1})
    ctx, pg, errs2 = await otro_dia(b, pg, ctx, 183)
    await salario(pg, '900,000'); e2 = await ganados(pg)
    C.ok(R, 'control_seis_meses_despues_h173_se_queda', 'h173' in e2, e2)
    R['errores'] = errs + errs2; await ctx.close()
    return R


async def c_pago(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est(pagado=0))
    await salario(pg, '10,000'); e1 = await ganados(pg)
    C.ok(R, 'control_10000_sin_pagos_no_da_horas', not ({'h8', 'h40'} & set(e1)), e1)
    await K.ev(pg, "()=>{closeSheet(true);shExtra();const s=$('xDebt');if(s){s.value='a';s.dispatchEvent(new Event('change',{bubbles:true}))}}", 600)
    await pg.fill('#xAmt', '5,000'); await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}"); await K.clic(pg, '#sheet [data-action=extra-confirm]', 800)  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
    e2 = await ganados(pg)
    C.ok(R, 'control_el_pago_da_h8_y_h40', 'h8' in e2 and 'h40' in e2, e2)
    await salario(pg, '1,000,000'); e3 = await ganados(pg)
    C.ok(R, 'control_corregir_deja_h8_y_h40', 'h8' in e3 and 'h40' in e3, e3)
    R['errores'] = errs; await ctx.close()
    return R


async def restaurar(pg, d):
    await pg.evaluate("(t)=>restoreFromFile(new File([t],'homecoming.json',{type:'application/json'}))", json.dumps(d, ensure_ascii=False))
    await C.esperar(pg, 600)
    if await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')"):
        await K.clic(pg, '#confirmYes', 900)


async def c_archivos(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    base = await ganados(pg)
    d = await estado_de(pg)
    d['earned'] = sorted(set(base) | set(CINCO))
    for nm, fix in (('fecha_futura', {'sal': {'at': '2027-01-01', 'ids': CINCO}}), ('ids_de_otro_grupo', {'sal': {'at': '2026-11-13', 'ids': ['fund1', 'pay1']}}),
                    ('texto', 'roto'), ('sin_fix', None)):
        f = dict(d)
        if fix is None:
            f.pop('fix', None)
        else:
            f['fix'] = fix
        await restaurar(pg, f)
        e = await ganados(pg)
        C.ok(R, f'control_{nm}_se_restaura_sin_quitar_nada', all(x in e for x in CINCO) and len(await pg.evaluate("()=>S.payments")) == 1, e)
        await salario(pg, '1,000,000'); e2 = await ganados(pg)
        C.ok(R, f'control_{nm}_guardar_el_salario_no_quita_nada', all(x in e2 for x in CINCO), e2)
    R['errores'] = errs; await ctx.close()
    return R


async def c_deshacer(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est(pagado=0))
    await salario(pg, '10,000'); await ganados(pg)
    await salario(pg, '1,000,000'); await ganados(pg)
    await K.ev(pg, "()=>{closeSheet(true);shPay('a')}", 600)
    await pg.fill('#pTotal', '60,000'); await K.pagar_y_contestar(pg)
    e1 = await ganados(pg)
    dio = sorted({'pay1'} & set(e1))
    C.ok(R, 'control_el_pago_da_pay1', dio == ['pay1'], e1)
    await pg.evaluate("()=>{const x=document.createElement('button');x.dataset.action='undo-pay';x.id='__undo';document.body.appendChild(x)}")
    await pg.evaluate("()=>document.getElementById('__undo').click()"); await C.esperar(pg, 600)
    if await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')"):
        await K.clic(pg, '#confirmYes', 800)
    e2 = await ganados(pg)
    C.ok(R, 'control_deshacer_quita_lo_que_dio_el_pago', 'pay1' not in e2 and await pg.evaluate("()=>S.payments.length") == 0, e2)
    C.ok(R, 'control_sin_errores', not errs, errs)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('k1_horas', c_horas), ('k2_basico', c_basico), ('k3_semana', c_semana), ('k4a_dos_116', c_dos_116), ('k4b_dos_115', c_dos_115),
         ('k5_dia_7', c_dia_7), ('k5_dia_8', c_dia_8), ('k6_de_verdad', c_verdad), ('k7_pago', c_pago), ('k8_archivos', c_archivos), ('k9_deshacer', c_deshacer)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_stickers.py (spec 6bu.20)')
