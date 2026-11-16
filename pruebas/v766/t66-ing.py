"""t66-ing · spec 6o.2 a, b y d (C11–C14, C32, 66-Q4–66-Q6), K2 del borrador: la hoja «Lo que te llega al mes» con tres cajitas y «Cambiar».

Qué mide:
  A. Los 7 «Datos de ejemplo» (Ajustes › Más), a 390 en español: «Cada mes» de la hoja = «Te llega al mes» de «Tu mes» = la fila de Ajustes =
     money(S.salary) del estado guardado (C12); las tres cajitas («Cada mes» y «Día de pago» lado a lado, «Aguinaldo» ancha abajo, del ancho de las
     dos; C14); «Día de pago» = el día escrito; «llega en diciembre»; la línea de la quincena; «Cambiar» arriba de las cajitas, de 44 px de alto o más
     (66-Q6); sin «Salario escolar» ni las horas; sin los textos que salen (C11): «mes flojo», «negocio», «Diciembre también es para vivir»,
     «Llega a más tardar el 20 de diciembre».
  B. Con céntimos (₡452,317.48 → ₡452,317) y con 8 cifras (₡12,345,678.50 → ₡12,345,679): los tres lugares dicen lo mismo. En inglés, los rótulos de 6o.7.
  C. C13: día 31, en noviembre y en febrero: la cajita dice 31; Tu plata dice «hasta el 30» y «hasta el 28».
  D. C32: aguinaldo de ₡650,000 guardado en 2026, visto el 14 oct 2027: la cajita «Aguinaldo» dice «—» y no hay sugerencia; control: guardado en 2027.
  E. «Cambiar»: abre «Lo que te llega al mes», «Día de pago» y «Monto del aguinaldo»; «Guardar» vuelve a las cajitas (la hoja sigue abierta) con lo
     nuevo y lo guarda en S; «Atrás» con un cambio pregunta «¿Salir sin guardar?»; sin cambio vuelve a las cajitas. Con el aguinaldo de otro año,
     el campo sale vacío (66-Q5).
  F. 66-Q4: el paso «Tu aguinaldo» de Hoy abre la hoja con los campos abiertos y el foco en «Monto del aguinaldo».
  G. A 320 (menos de 360 px) las tres cajitas van en columna, del mismo ancho.
  H. C8 (P1 de la revisión del 20 oct): con un aguinaldo de este año (₡650,000, 208 horas al mes), en octubre y en diciembre, lo que te queda,
     «Por día», la hora, las horas y «Te llega al mes» son iguales con el aguinaldo y con el aguinaldo en 0 (en la página, la comparación de
     r66_ing.py del revisor; en pantalla, la cajita «Por día» de Tu plata y la de las horas de Hoy).
Con la v7.65 falla: no hay cajitas («Lo que te llega al mes» es un campo con el aguinaldo debajo).
Mutantes: el aguinaldo sin mirar aguiYear (D); el salario + 1 al guardar (E); k05 y k06 del revisor, el aguinaldo ÷ 12 en «Por día» o en la hora (H).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (solo_este, estado, deuda, poner, a_pestana, tx, money, esperar, plano, texto_hoja, cerrar_hoja, cargar_ejemplo, estado_app,  # noqa: E402
                   abrir_ajustes, fila_hoja, boton_hoja, abrir_ingreso_desde_tu_mes, campos_hoja, llenar_campo, tocar_texto, confirmacion_abierta, abierta, reloj_de,
                   fecha, cajita, dia_txt)
from _v764 import cajitas_hoy  # noqa: E402

DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
FUERA = ['mes flojo', 'negocio', 'Diciembre también es para vivir', 'Llega a más tardar el 20 de diciembre', 'Salario escolar', 'Horas']


def est(**k):
    e = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], salary=650000, essentials=200000, budget=60000, payday=30, name='Ana',
               tips=dict(TIPS), toured=True)
    e.update(k)
    return e


async def fila_ajustes(pg, lang='es'):
    """El valor de la fila «Lo que te llega al mes» de Ajustes (la pantalla de Ajustes de la v7.57)."""
    await abrir_ajustes(pg)
    v = await pg.evaluate("(L)=>{for(const b of document.querySelectorAll('#view button')){const t=b.innerText.replace(/[\\u00a0\\u202f]/g,' ');if(t.startsWith(L))return t.slice(L.length).replace('›','').trim()}return null}", tx(lang, 'f_salary'))
    await pg.click('#view [data-action=set-close]'); await esperar(pg, 400)
    return v


async def fila_tu_mes(pg, lang='es'):
    await a_pestana(pg, 'savings')
    return await pg.evaluate("(L)=>{for(const b of document.querySelectorAll('#view button')){const t=b.innerText.replace(/[\\u00a0\\u202f]/g,' ');if(t.startsWith(L))return t.slice(L.length).replace('›','').trim().split('\\n')[0].trim()}return null}", tx(lang, 'brk_income'))   # v8 fila 35: debajo del monto va su porcentaje («100 %»)


def forma(c, W):
    """v7.101 · spec 6ba.9 1 d: las tres filas («Cada mes», «Día de pago», «Aguinaldo»), una debajo de otra, del mismo ancho y a cualquier ancho (antes: tres cajitas, dos lado a lado y la tercera ancha desde 360, y en columna debajo)."""
    a, b, g = (c.get(k) for k in ('m', 'p', 'g'))
    if not (a and b and g):
        return False
    w = lambda x: x['rect'][2] - x['rect'][0]
    return (a['rect'][3] <= b['rect'][1] + 1 and b['rect'][3] <= g['rect'][1] + 1 and abs(w(a) - w(b)) <= 1 and abs(w(b) - w(g)) <= 1
            and abs(a['rect'][0] - b['rect'][0]) <= 1 and abs(b['rect'][0] - g['rect'][0]) <= 1)


async def leer_hoja(pg, L):
    c = await fila_hoja(pg, [tx(L, 'ing_month'), tx(L, 'f_payday'), tx(L, 'ing_agui')])
    return {'m': c[tx(L, 'ing_month')], 'p': c[tx(L, 'f_payday')], 'g': c[tx(L, 'ing_agui')], 'txt': plano(await texto_hoja(pg)),
            'cambiar': await boton_hoja(pg, tx(L, 'r_change'))}


async def caso(nueva):
    R = {}
    # A · los 7 ejemplos
    ctx, pg, errs = await nueva(390, 844, est=est())
    for k in DEMOS:
        await cargar_ejemplo(pg, k)
        S = await estado_app(pg)
        esp = money(S['salary'])
        aj = await fila_ajustes(pg)
        tm = await fila_tu_mes(pg)
        await abrir_ingreso_desde_tu_mes(pg)
        h = await leer_hoja(pg, 'es')
        await cerrar_hoja(pg)
        R[f'info_{k}'] = {'esperado': esp, 'ajustes': aj, 'tu_mes': tm, 'cada_mes': h['m'] and h['m']['texto'], 'dia': h['p'] and h['p']['texto'],
                          'agui': h['g'] and h['g']['texto']}
        R[f'ok_{k}_cada_mes_igual'] = aj == esp and tm == esp and bool(h['m']) and h['m']['texto'] == tx('es', 'ing_month') + ' ' + esp
        R[f'ok_{k}_dia_escrito'] = bool(h['p']) and h['p']['texto'] == tx('es', 'f_payday') + ' ' + str(max(1, min(31, round(S['payday']))))
        R[f'ok_{k}_tres_cajitas'] = forma(h, 390)   # v7.101: el nombre de la clave se queda; ahora son tres filas
        R[f'ok_{k}_agui_cuando'] = bool(h['g']) and tx('es', 'ing_agui_when') in h['g']['texto']   # v7.101 · 6ba.9 1 d: «llega en diciembre» va debajo del rótulo, antes del monto
        R[f'ok_{k}_quincena'] = tx('es', 'ing_quin') in h['txt']
        R[f'ok_{k}_cambiar'] = bool(h['cambiar']) and h['m'] is not None and h['cambiar'][3] <= h['m']['rect'][1] + 1 and h['cambiar'][3] - h['cambiar'][1] >= 44 - .5
        R[f'ok_{k}_sin_lo_que_sale'] = not [x for x in FUERA if x in h['txt']]
        if k == 'base':
            R['info_base_texto'] = h['txt'][:400]
    R['errores_A'] = errs; await ctx.close()
    # B · céntimos, 8 cifras, inglés
    for nom, sal, L in (('cent', 452317.48, 'es'), ('ocho', 12345678.5, 'es'), ('en', 452317.48, 'en')):
        ctx, pg, errs = await nueva(390, 844, est=est(salary=sal, lang=L))
        esp = money(sal)
        aj = await fila_ajustes(pg, L); tm = await fila_tu_mes(pg, L)
        await abrir_ingreso_desde_tu_mes(pg, L)
        h = await leer_hoja(pg, L)
        R[f'info_B_{nom}'] = {'esperado': esp, 'ajustes': aj, 'tu_mes': tm, 'cada_mes': h['m'] and h['m']['texto']}
        R[f'ok_B_{nom}'] = aj == esp and tm == esp and bool(h['m']) and h['m']['texto'] == tx(L, 'ing_month') + ' ' + esp and forma(h, 390)
        R[f'errores_B_{nom}'] = errs; await ctx.close()
    # C · C13
    for nom, hoy, ult in (('nov', '2026-11-05', 30), ('feb', '2027-02-10', 28)):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(hoy)))
        await poner(pg, est(payday=31))
        await a_pestana(pg, 'savings')
        dd = await cajita(pg, tx('es', 'eb_until'))
        await abrir_ingreso_desde_tu_mes(pg)
        h = await leer_hoja(pg, 'es')
        R[f'info_C_{nom}'] = {'dias': dd and dd['texto'], 'dia': h['p'] and h['p']['texto']}
        R[f'ok_C_{nom}_dice_31'] = bool(h['p']) and h['p']['texto'] == tx('es', 'f_payday') + ' 31'
        R[f'ok_control_C_{nom}_tu_plata_hasta_el_{ult}'] = bool(dd) and f'hasta el {ult}' in plano(dd['texto'])
        R[f'errores_C_{nom}'] = errs; await ctx.close()
    # D · C32 (y 66-Q5 en E)
    for nom, anio in (('otro_anio', 2026), ('este_anio', 2027)):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2027-10-14')))
        await poner(pg, est(aguinaldo=650000, aguiYear=anio))
        await abrir_ingreso_desde_tu_mes(pg)
        h = await leer_hoja(pg, 'es')
        R[f'info_D_{nom}'] = {'agui': h['g'] and h['g']['texto'], 'txt': h['txt'][:300]}
        if anio == 2026:
            R['ok_D_otro_anio_vacia'] = bool(h['g']) and '650,000' not in h['g']['texto'] and '—' in h['g']['texto']
            R['ok_D_otro_anio_sin_sugerencia'] = tx('es', 'ing_sug_h') not in h['txt']
            await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
            cs = await campos_hoja(pg)
            ag = [c for c in cs if c['rotulo'] == tx('es', 'agui_amount')]
            R['info_D_campos'] = cs
            R['ok_D_otro_anio_campo_vacio'] = bool(ag) and ag[0]['valor'] == ''
        else:
            R['ok_control_D_este_anio'] = bool(h['g']) and h['g']['texto'].startswith(tx('es', 'ing_agui')) and '₡650,000' in h['g']['texto'] and tx('es', 'ing_sug_h') in h['txt']
        R[f'errores_D_{nom}'] = errs; await ctx.close()
    # E · «Cambiar», «Guardar», «Atrás»
    ctx, pg, errs = await nueva(390, 844, est=est(aguinaldo=0))
    await abrir_ingreso_desde_tu_mes(pg)
    await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
    cs = await campos_hoja(pg)
    rot = [c['rotulo'] for c in cs]
    R['info_E_campos'] = cs
    R['ok_E_tres_campos'] = all(x in rot for x in (tx('es', 'f_salary'), tx('es', 'f_payday'), tx('es', 'agui_amount')))
    ids = {c['rotulo']: c['id'] for c in cs}
    if R['ok_E_tres_campos']:
        await pg.fill('#' + ids[tx('es', 'f_salary')], '700000')
        await llenar_campo(pg, [c for c in cs if c['rotulo'] == tx('es', 'f_payday')][0], '15')   # v8 · 6v8.23: la lista del día
        await pg.fill('#' + ids[tx('es', 'agui_amount')], '500000')
        await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        S = await estado_app(pg)
        h = await leer_hoja(pg, 'es')
        R['info_E_despues'] = {'S': {k: S.get(k) for k in ('salary', 'payday', 'aguinaldo', 'aguiYear')}, 'm': h['m'] and h['m']['texto'], 'abierta': await abierta(pg)}
        R['ok_E_guardo'] = S.get('salary') == 700000 and S.get('payday') == 15 and S.get('aguinaldo') == 500000 and S.get('aguiYear') == 2026
        R['ok_E_vuelve_a_las_cajitas'] = await abierta(pg) and bool(h['m']) and h['m']['texto'] == tx('es', 'ing_month') + ' ₡700,000' and bool(h['g']) and '₡500,000' in h['g']['texto']
        # Atrás con un cambio: pregunta
        await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
        await pg.fill('#' + ids[tx('es', 'f_salary')], '710000')
        await tocar_texto(pg, 'Atrás', 'igual', 'raiz', 600)
        R['ok_E_atras_pregunta'] = await confirmacion_abierta(pg)
        if R['ok_E_atras_pregunta']:
            await pg.click('[data-action=confirm-yes]'); await esperar(pg, 600)
        h2 = await leer_hoja(pg, 'es')
        S2 = await estado_app(pg)
        R['ok_E_salir_no_guarda'] = S2.get('salary') == 700000 and bool(h2['m']) and h2['m']['texto'] == tx('es', 'ing_month') + ' ₡700,000'
        # Atrás sin cambio: vuelve a las cajitas
        await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
        await tocar_texto(pg, 'Atrás', 'igual', 'raiz', 600)
        h3 = await leer_hoja(pg, 'es')
        R['ok_E_atras_sin_cambio_a_cajitas'] = not await confirmacion_abierta(pg) and await abierta(pg) and bool(h3['m'])
    R['errores_E'] = errs; await ctx.close()
    # F · 66-Q4: el paso «Tu aguinaldo» de Hoy
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-11-05')))
    await poner(pg, est(aguinaldo=0, planDone=True, fund={'balance': 50000, 'monthly': 0}, yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 120000, 'month': 12}]))  # sin otros pasos antes: Hoy muestra uno solo
    ok = await tocar_texto(pg, 'Tu aguinaldo', 'empieza', 'view', 800)
    R['ok_control_F_hay_paso'] = ok
    foco = await pg.evaluate("()=>{const a=document.activeElement;if(!a||a.tagName!=='INPUT')return null;const l=document.querySelector('label[for=\"'+a.id+'\"]');return l?l.textContent.trim():''}")
    R['info_F_foco'] = foco
    R['ok_F_foco_en_el_aguinaldo'] = foco == tx('es', 'agui_amount') and await abierta(pg)
    R['errores_F'] = errs; await ctx.close()
    # G · 320
    ctx, pg, errs = await nueva(320, 568, est=est(aguinaldo=650000, aguiYear=2026))
    await abrir_ingreso_desde_tu_mes(pg)
    h = await leer_hoja(pg, 'es')
    R['ok_G_320_en_columna'] = forma(h, 320)
    R['info_G'] = {k: h[k] and h[k]['rect'] for k in ('m', 'p', 'g')}
    R['errores_G'] = errs; await ctx.close()
    # H · C8 (P1 de la revisión de la matemática del 20 oct): el aguinaldo de este año no cambia lo que te queda, «Por día», la hora, las horas
    #     ni «Te llega al mes», en octubre ni en diciembre. La comparación del lado de la página es la de r66_ing.py (función C8) del revisor;
    #     además se compara lo que se ve: la cajita «Por día» de Tu plata y la de las horas de Hoy, con el aguinaldo y con el aguinaldo en 0.
    for nom, hoy in (('oct', '2026-10-20'), ('dic', '2026-12-10')):
        vis_ = {}
        for ag in (650000, 0):
            ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha(hoy)))
            await poner(pg, est(aguinaldo=ag, aguiYear=2026, hours=208))
            if ag:
                c8 = await pg.evaluate("()=>{const C8=()=>({free:freeCash(),dy:dayAmount(),hr:hourly(),hf:hoursFloor(),inc:monthParts().inc});"
                                       "const ok=aguiOk(),a=C8(),ag=S.aguinaldo,ay=S.aguiYear;S.aguinaldo=0;const b=C8();S.aguinaldo=ag;S.aguiYear=ay;return {ok,a,b}}")
                R[f'info_H_{nom}_c8'] = c8
                R[f'ok_control_H_{nom}_el_aguinaldo_cuenta'] = c8['ok'] is True
                R[f'ok_H_{nom}_C8_pagina'] = c8['a'] == c8['b']
            await a_pestana(pg, 'savings')
            dy = await cajita(pg, tx('es', 'day_eb'))
            await a_pestana(pg, 'today')
            hh = await cajitas_hoy(pg)
            vis_[ag] = {'por_dia': dy and plano(dy['texto']), 'horas': hh.get('eb_hours') and plano(hh['eb_hours']['texto'])}
            R[f'errores_H_{nom}_{ag}'] = errs; await ctx.close()
        R[f'info_H_{nom}_pantalla'] = vis_
        R[f'ok_control_H_{nom}_hay_por_dia_y_horas'] = all(v['por_dia'] and v['horas'] for v in vis_.values())
        R[f'ok_H_{nom}_C8_pantalla'] = vis_[650000] == vis_[0]
    return R


if __name__ == '__main__':
    solo_este('t66-ing', caso)
