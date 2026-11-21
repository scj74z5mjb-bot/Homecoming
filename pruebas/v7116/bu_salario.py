"""bu_salario.py · v7.116, spec 6bu.6 (b2-3): el salario va de ₡10,000 a ₡50,000,000. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.6 y 6bu.15 (punto 11). Reloj fijo: 13 nov 2026, 10:00 de
Costa Rica. El salario se escribe (fill).

Casos (SOLO=caso):
 Fallan con la v7.115:
  s11_hoja       «650», «9,999.99» y «50,000,000.01» en «Lo que te llega al mes» (sSal, ingSave) → `sal_range` en el toast y nada de la hoja guardado:
                 tampoco el día de pago ni el aguinaldo que se cambiaron a la vez.
  s11_bienvenida lo mismo en el paso 4 de la bienvenida → `sal_range` en onbErr y no avanza.
  s11_ejemplo    con los datos de ejemplo, «650» en sSal: la prueba calcula las horas de Hoy con la fórmula del spec (la deuda ÷ (650 ÷ S.hours));
                 con la v7.115 congelada Hoy las muestra (control: así se sabe que la cuenta es la de la pantalla) y con la app Hoy sigue mostrando
                 las de antes (deuda ÷ (salario de antes ÷ S.hours)).
 Controles: los bordes (₡10,000 y ₡50,000,000) están en bu_topes.py (t20_bordes).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_salario.py   (APPDIR=copia; V115=carpeta)
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

MALOS = ['650', '9,999.99', '50,000,000.01']


async def c_hoja(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base(payday=30))
    for x in MALOS:
        await K.ev(pg, "()=>{closeSheet(true);shIng(true)}", 550)
        s0 = await pg.evaluate("()=>JSON.stringify([S.salary,S.payday,S.aguinaldo])")
        await pg.fill('#sSal', x); await pg.fill('#sAgui', '400,000')
        if await pg.evaluate("()=>document.querySelector('#sPay').tagName==='SELECT'"):
            await pg.select_option('#sPay', '15')
        else:
            await pg.fill('#sPay', '15')
        t0 = await C.ahora(pg)
        await K.clic(pg, '#sheet [data-action=ing-save]', 600)
        av = await C.toasts(pg, t0)
        s1 = await pg.evaluate("()=>JSON.stringify([S.salary,S.payday,S.aguinaldo])")
        C.ok(R, f'{x}_sal_range', C.tx('sal_range') in av, av)
        C.ok(R, f'{x}_nada_guardado_ni_el_dia_ni_el_aguinaldo', s1 == s0, {'antes': s0, 'despues': s1})
    R['errores'] = errs; await ctx.close()
    return R


async def c_onb(b):
    R = {}
    for x in MALOS:
        ctx, pg, errs = await C.abrir(b, None)
        await K.onb_hasta(pg, 4)
        await pg.fill('#onbIn', x)
        if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
            await pg.select_option('#onbDay', '15')
        else:
            await pg.fill('#onbDay', '15')
        await K.clic(pg, '[data-action=onb-next]', 400)
        st = await pg.evaluate("()=>onbStep"); l = await C.linea(pg, 'onbErr')
        C.ok(R, f'{x}_no_avanza', st == 4, st)
        C.ok(R, f'{x}_sal_range_en_onbErr', l == C.tx('sal_range'), l)
        R['errores_' + x] = errs; await ctx.close()
    return R


def horas_txt(h):
    return f'{round(h):,} h'


async def hoy_con_650(b, carpeta):
    ctx, pg, errs = await C.abrir(b, K.base(), carpeta=carpeta)
    await pg.evaluate("()=>{loadDemo('base');S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true)}")
    await C.recargar(pg)
    d = await pg.evaluate("()=>({deuda:S.debts.reduce((a,d)=>a+(d.balance>0?d.balance:0),0),sal:S.salary,horas:S.hours})")
    await K.ev(pg, "()=>{closeSheet(true);shIng(true)}", 550)
    await pg.fill('#sSal', '650')
    await K.clic(pg, '#sheet [data-action=ing-save]', 600)
    await C.ir(pg, 'today')
    v = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    await ctx.close()
    return d, v, errs


async def c_ejemplo(b):
    R = {}
    d, v115, e1 = await hoy_con_650(b, C.v115())
    h650 = horas_txt(d['deuda'] / (650 / d['horas']))
    hantes = horas_txt(d['deuda'] / (d['sal'] / d['horas']))
    R['info_datos'] = d; R['info_horas_con_650'] = h650; R['info_horas_de_antes'] = hantes
    C.ok(R, 'control_la_v7115_muestra_las_horas_de_650', h650 in v115, v115[:300])
    d2, va, e2 = await hoy_con_650(b, C.APPDIR)
    C.ok(R, 'la_app_no_muestra_las_horas_de_650', h650 not in va, va[:300])
    C.ok(R, 'la_app_sigue_mostrando_las_de_antes', hantes in va, va[:300])
    R['errores'] = e1 + e2
    return R


CASOS = [('s11_hoja', c_hoja), ('s11_bienvenida', c_onb), ('s11_ejemplo', c_ejemplo)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_salario.py (spec 6bu.6; 6bu.15 punto 11)')
