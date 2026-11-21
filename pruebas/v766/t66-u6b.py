"""t66-u6b · spec 6o.3 y U6 «La pantalla», «Los dos avisos» y «Pasos y datos»: la pregunta de horas de la bienvenida. Pruebas 3–7, 9, 10b, 15, 16 y
17 de U6 (la 17 sin la mitad de U5: C29).

Qué mide (390, español salvo donde se dice; reloj fijo):
  3. «No sé» guarda 173 y la revelación dice ob_reveal_hint_h; la tarjeta de 40 también guarda 173 pero dice la frase de siempre; volver y escribir
     50 apaga «No sé» (sale la frase de siempre).
  4. «Otro número»: vacío, 0, 113, 1000 y «abc» dan ob_h_err y no avanzan (la app sigue sin terminar la bienvenida); 1, 112, «40 horas», «37,5» (→ 38)
     y «-5» (→ 5) pasan y guardan round(h × 52 ÷ 12).
     v7.116 · 6bu.2 d: «-5» ya no pasa: da ob_h_err y no avanza; «40 horas» sigue pasando como 40.
  5. Avisos: (a) ingreso menor que el pago avisa en el paso 3 de plata con ob_warn_pay (dice «Siguiente») y la segunda vez pasa a las horas;
     (b) ₡120,000 con 40 h no avisa; con 60 h avisa con ₡462, el mismo «por hora» de la revelación; (c) volver, bajar el ingreso a ₡110,000 y avisar
     otra vez con ₡423; (d) con «No sé» también avisa y la segunda vez pasa.
     (e) el borde (N1 de la revisión del 20 oct, los 6 casos de r66_aviso.py): ₡86,500 con «No sé» y ₡104,000 con 48 h dan ₡500 justos la hora y
     no avisan; ₡86,499 y ₡103,999 sí; $173 con «No sé» da $1 justo y no avisa; $172 sí.
  6. Recarga: en las horas con 48 marcada vuelve ahí con 48; en la revelación vuelve a la revelación con las horas de 48 (208); con hw 113, «abc»,
     NaN u objeto en el borrador no pasa de la pregunta de horas.
  7. Cambiar de idioma en las horas conserva lo marcado o lo escrito, y el aviso vuelve a salir (en inglés) en vez de pasar.
  9. Contador: «Paso 1 de 4», «Paso 2 de 4», «Paso 3 de 4» en la plata y «Paso 4 de 4» en las horas.
  10b. «Otro número» no pone coma de miles («1000») y su inputmode es numeric; control: el monto de la pregunta del pago sí («1,000»).
  15. Nada marcado al llegar; marcar una desmarca las demás (aria-pressed); el botón sin elegir dice ob_h_pick y no avanza; «Otro número» abre el campo
     y desmarca las tarjetas; recargar con el campo abierto vuelve con el campo y su número.
  16. Atrás desde la revelación vuelve a las horas con lo contestado; con «No sé», sin nada marcado; el atrás del navegador hace lo mismo.
  17. Contestar 48, entrar, «Borrar todo»: al volver a la pregunta de horas no hay nada marcado, el campo está vacío y no hay aviso; recargar ahí no
     salta a la revelación.
Con la v7.65 falla: después del ingreso viene la revelación (no hay pregunta de horas) y el contador dice «de 3».
Mutantes: el aviso con 173; el tope del borrador sin las horas; k14 del revisor, el aviso con «<=» (5e).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (V8_ENTRAR, solo_este, esperar, tocar_texto, estado_app, hasta_horas, vista, boton, horas_mes, U6, money, BASE, APP, KEY_POR_DEFECTO,  # noqa: E402
                   abrir_ajustes, cerrar_recorrido, rnd)

from _v766 import plano  # noqa: E402
E = {k: plano(v) for k, v in U6['es'].items()}   # vista() trae los espacios duros como espacios (plano); la prueba del espacio duro es t66-u6c
REV = 'Tu deuda en horas de tu vida'
HINT_V765 = 'Empezamos con un solo total y una tasa de 20% al año. Después lo separás en Deudas.'


async def marcadas(pg):
    """Las tarjetas de la pregunta de horas con aria-pressed: [(texto, true/false)]."""
    return await pg.evaluate("()=>[...document.querySelectorAll('#view [aria-pressed]')].map(b=>[b.innerText.replace(/\\s+/g,' ').trim(),b.getAttribute('aria-pressed')==='true'])")


async def campo(pg):
    """El campo visible de la pantalla: (id, valor, inputmode) o None."""
    return await pg.evaluate("()=>{const i=[...document.querySelectorAll('#view input')].find(i=>i.getClientRects().length);return i?[i.id,i.value,i.getAttribute('inputmode')]:null}")


async def tarjeta(pg, frase):
    return await tocar_texto(pg, frase, 'igual', 'view', 400)


async def en_rev(pg):
    # el rótulo va en mayúsculas por CSS (innerText lo trae así); con el número detrás, porque la pregunta de horas dice «…medimos tu deuda en horas de tu vida.»
    return bool(re.search(REV + r'\s*[\d,]+\s*h', await vista(pg), re.I))


async def ver(pg):
    await boton(pg, 'Ver mis horas')


async def numero_rev(pg):
    m = re.search(REV + r'\s*([\d,]+)\s*h', await vista(pg), re.I)
    return int(m.group(1).replace(',', '')) if m else None


async def entrar(pg):
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 600); await cerrar_recorrido(pg)  # v8: «Tus horas» en dos páginas


async def caso(nueva):
    R = {}
    # 9 · contador (y llegar a las horas)
    ctx, pg, errs = await nueva(390, 844)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350); await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    pasos = []
    for v in ('1000000', '50000', '650000'):
        pasos.append(re.search(r'Paso \d de \d', await vista(pg), re.I) and re.search(r'Paso \d de \d', await vista(pg), re.I).group(0).capitalize())   # el rótulo va en mayúsculas por CSS
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    pasos.append(re.search(r'Paso \d de \d', await vista(pg), re.I) and re.search(r'Paso \d de \d', await vista(pg), re.I).group(0).capitalize())   # el rótulo va en mayúsculas por CSS
    R['info_9'] = pasos
    R['ok_9_contador'] = pasos == ['Paso 1 de 4', 'Paso 2 de 4', 'Paso 3 de 4', 'Paso 4 de 4']
    txt = await vista(pg)
    R['ok_control_hay_pregunta_de_horas'] = E['ob_h_q'] in txt
    # 15 · nada marcado; marcar una; sin elegir
    m0 = await marcadas(pg)
    R['ok_15_nada_marcado'] = bool(m0) and not any(x[1] for x in m0)
    await ver(pg)
    R['ok_15_sin_elegir_pick'] = E['ob_h_pick'] in await vista(pg) and not await en_rev(pg)
    await tarjeta(pg, E['ob_h_c48'])
    m1 = await marcadas(pg)
    await tarjeta(pg, E['ob_h_c20'])
    m2 = await marcadas(pg)
    R['info_15'] = (m1, m2)
    R['ok_15_una_a_la_vez'] = [x[0].startswith('48 h') for x in m1 if x[1]] == [True] and [x[0].startswith('20 h') for x in m2 if x[1]] == [True]
    await boton(pg, E['ob_h_other'])
    c = await campo(pg)
    m3 = await marcadas(pg)
    R['ok_15_otro_abre_y_desmarca'] = bool(c) and not any(x[1] for x in m3 if not x[0].startswith(E['ob_h_other']))
    # 10b · sin coma de miles
    if c:
        await pg.fill('#' + c[0], ''); await pg.type('#' + c[0], '1000'); await esperar(pg, 200)
    c2 = await campo(pg)
    R['ok_10b_sin_coma'] = bool(c2) and c2[1] == '1000' and c2[2] == 'numeric'
    R['info_10b'] = c2
    # 15 · recargar con el campo abierto
    await pg.fill('#' + c[0], '37') if c else None
    await esperar(pg, 200)
    await pg.reload(); await esperar(pg, 900)
    c3 = await campo(pg)
    R['ok_15_recarga_campo'] = bool(c3) and c3[1] == '37' and E['ob_h_q'] in await vista(pg)
    R['errores_9_15'] = errs; await ctx.close()
    # 10b control: el monto del pago sí lleva coma
    ctx, pg, errs = await nueva(390, 844)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350); await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    await pg.fill('#onbIn', '1000000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.type('#onbIn', '1000'); await esperar(pg, 200)
    R['ok_control_10b_monto_con_coma'] = await pg.input_value('#onbIn') == '1,000'
    R['errores_10c'] = errs; await ctx.close()
    # 3 · «No sé» y 40
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg)
    await boton(pg, E['ob_h_skip'])
    t3a = await vista(pg)
    R['ok_3_no_se_frase'] = await en_rev(pg) and E['ob_reveal_hint_h'] in t3a
    await boton(pg, '‹ Atrás')
    m = await marcadas(pg)
    R['ok_16_no_se_vuelve_sin_marca'] = E['ob_h_q'] in await vista(pg) and not any(x[1] for x in m)
    await boton(pg, E['ob_h_other']); c = await campo(pg)
    if c:
        await pg.fill('#' + c[0], '50')
    await ver(pg)
    R['ok_3_escribir_50_apaga_no_se'] = await en_rev(pg) and E['ob_reveal_hint_h'] not in await vista(pg) and HINT_V765 in await vista(pg)
    await boton(pg, '‹ Atrás')
    await tarjeta(pg, E['ob_h_c40']); await ver(pg)
    R['ok_3_40_frase_de_siempre'] = await en_rev(pg) and HINT_V765 in await vista(pg)
    # 16 · atrás desde la revelación vuelve con 40 marcada; el atrás del navegador también
    await boton(pg, '‹ Atrás')
    m = await marcadas(pg)
    R['ok_16_atras_con_40'] = [x[0].startswith('40 h') for x in m if x[1]] == [True]
    await ver(pg)
    await pg.go_back(); await esperar(pg, 600)
    m = await marcadas(pg)
    R['ok_16_atras_navegador'] = E['ob_h_q'] in await vista(pg) and [x[0].startswith('40 h') for x in m if x[1]] == [True]
    await ver(pg); await entrar(pg)
    S = await estado_app(pg)
    R['ok_3_40_guarda_173'] = bool(S) and S.get('hours') == 173 and S.get('onboarded') is True
    R['errores_3'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg); await boton(pg, E['ob_h_skip']); await entrar(pg)
    S = await estado_app(pg)
    R['ok_3_no_se_guarda_173'] = bool(S) and S.get('hours') == 173 and S.get('onboarded') is True
    R['errores_3b'] = errs; await ctx.close()
    # 4 · rango
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg)
    await boton(pg, E['ob_h_other'])
    malos = []
    for v in ('', '0', '113', '1000', 'abc', '-5'):   # v7.116 · 6bu.2 d: «-5» ya no pasa como 5 h: no se entiende y dice ob_h_err
        c = await campo(pg)
        if not c:
            malos.append((v, 'sin campo')); break
        await pg.fill('#' + c[0], v); await ver(pg)
        if await en_rev(pg) or E['ob_h_err'] not in await vista(pg):
            malos.append(v)
            if await en_rev(pg):
                await boton(pg, '‹ Atrás'); await boton(pg, E['ob_h_other'])
    S = await estado_app(pg)
    R['ok_4_fuera_de_rango_no_avanza'] = not malos and not (S and S.get('onboarded'))
    R['info_4_malos'] = malos
    R['errores_4'] = errs; await ctx.close()
    malos = []
    for v, h in (('1', 1), ('112', 112), ('40 horas', 40), ('37,5', 38)):   # v7.116 · 6bu.2 d: «40 horas» sigue en 40; «-5» pasó a la lista de arriba
        ctx, pg, errs = await nueva(390, 844)
        await hasta_horas(pg, '1000000', '50000', '1450000')
        await boton(pg, E['ob_h_other']); c = await campo(pg)
        if c:
            await pg.fill('#' + c[0], v)
        await ver(pg)
        if not await en_rev(pg):
            await ver(pg)   # el aviso «por hora» (1 h con ₡1,450,000 no avisa; por las dudas)
        ok = await en_rev(pg)
        await entrar(pg)
        S = await estado_app(pg)
        if not (ok and S and S.get('hours') == horas_mes(h)):
            malos.append((v, S and S.get('hours'), horas_mes(h)))
        R[f'errores_4_{v}'] = errs; await ctx.close()
    R['ok_4_en_rango_pasa'] = not malos
    R['info_4_pasan_malos'] = malos
    # 5 · avisos
    ctx, pg, errs = await nueva(390, 844)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350); await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in ('1000000', '90000'):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.fill('#onbIn', '80000'); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    t5 = await vista(pg)
    R['ok_5a_avisa_en_plata'] = E['ob_warn_pay'] in t5 and E['ob_h_q'] not in t5
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    R['ok_5a_segunda_pasa'] = E['ob_h_q'] in await vista(pg)
    R['errores_5a'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg, '1000000', '50000', '120000')
    await tarjeta(pg, E['ob_h_c40']); await ver(pg)
    R['ok_5b_40_no_avisa'] = await en_rev(pg)
    await boton(pg, '‹ Atrás'); await tarjeta(pg, E['ob_h_c60']); await ver(pg)
    t5b = await vista(pg)
    w462 = E['ob_warn_low'].replace('{hourly}', money(120000 / 260))
    R['ok_5b_60_avisa_462'] = w462 in t5b and money(120000 / 260) == '₡462'
    await ver(pg)
    R['ok_5b_segunda_pasa'] = await en_rev(pg)
    R['ok_5b_mismo_por_hora_que_la_revelacion'] = '₡462' in await vista(pg)
    # c · volver, bajar el ingreso, avisar otra vez
    await boton(pg, '‹ Atrás'); await boton(pg, '‹ Atrás')
    await pg.fill('#onbIn', '110000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if not (E['ob_h_q'] in await vista(pg)):
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    m = await marcadas(pg)
    if not any(x[1] for x in m):
        await tarjeta(pg, E['ob_h_c60'])
    await ver(pg)
    R['ok_5c_avisa_otra_vez'] = E['ob_warn_low'].replace('{hourly}', money(110000 / 260)) in await vista(pg)
    R['errores_5b'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg, '1000000', '50000', '60000')
    await boton(pg, E['ob_h_skip'])
    R['ok_5d_no_se_avisa'] = E['ob_warn_low'].replace('{hourly}', money(60000 / 173)) in await vista(pg) and not await en_rev(pg)
    await boton(pg, E['ob_h_skip'])
    R['ok_5d_segunda_pasa'] = await en_rev(pg)
    # 7 · idioma: el aviso vuelve a salir en inglés
    await boton(pg, '‹ Atrás'); await tarjeta(pg, E['ob_h_c60']); await ver(pg)
    await pg.click('#langPill'); await esperar(pg, 500)
    m = await marcadas(pg)
    R['ok_7_idioma_conserva'] = [x[0].startswith('60 h') for x in m if x[1]] == [True]
    await boton(pg, 'See my hours')
    R['ok_7_aviso_otra_vez'] = plano(U6['en']['ob_warn_low']).replace('{hourly}', money(60000 / 260)) in await vista(pg) and not await en_rev(pg) and not re.search(r'your debt in hours of your life\s*[\d,]+\s*h', await vista(pg), re.I)
    R['errores_7'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg)
    await boton(pg, E['ob_h_other']); c = await campo(pg)
    if c:
        await pg.fill('#' + c[0], '37')
    await pg.click('#langPill'); await esperar(pg, 500)
    c = await campo(pg)
    R['ok_7_idioma_conserva_campo'] = bool(c) and c[1] == '37'
    R['errores_7b'] = errs; await ctx.close()
    # 6 · recarga
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg); await tarjeta(pg, E['ob_h_c48']); await esperar(pg, 300)
    await pg.reload(); await esperar(pg, 900)
    m = await marcadas(pg)
    R['ok_6_recarga_horas_48'] = E['ob_h_q'] in await vista(pg) and [x[0].startswith('48 h') for x in m if x[1]] == [True]
    await ver(pg); n1 = await numero_rev(pg)
    await pg.reload(); await esperar(pg, 900)
    n2 = await numero_rev(pg)
    R['ok_6_recarga_revelacion_208'] = n1 == n2 == rnd(1000000 / (650000 / 208))
    R['info_6'] = (n1, n2)
    R['errores_6'] = errs; await ctx.close()
    malos = []
    for hw in (113, 'abc', 'NaN', {'a': 1}):
        ctx, pg, errs = await nueva(390, 844)
        await pg.goto(BASE + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k+'.onb',v)}", [KEY_POR_DEFECTO, json.dumps({'s': 6, 'd': {'debt': 1000000, 'pay': 50000, 'sal': 650000, 'name': '', 'hw': hw, 'day': '15'}, 'l': 'es'})])   # v7.114 · spec 6bo.8 a.5: sin día el borrador vuelve a la pregunta del día; con el 15 sigue midiendo las horas raras
        await pg.goto(APP); await esperar(pg, 900)
        if await en_rev(pg) or E['ob_h_q'] not in await vista(pg):
            malos.append(str(hw))
        R[f'errores_6_{hw}'] = errs; await ctx.close()
    R['ok_6_borrador_malo_no_pasa'] = not malos
    R['info_6_malos'] = malos
    # 17 · «Borrar todo»
    ctx, pg, errs = await nueva(390, 844)
    await hasta_horas(pg); await tarjeta(pg, E['ob_h_c48']); await ver(pg); await entrar(pg)
    await abrir_ajustes(pg)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 650)
    await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 500)
    await pg.click('[data-action=confirm-yes]'); await esperar(pg, 800)
    await hasta_horas(pg)
    m = await marcadas(pg); c = await campo(pg)
    t17 = await vista(pg)
    R['ok_17_nada_marcado'] = E['ob_h_q'] in t17 and not any(x[1] for x in m) and (c is None or c[1] == '') and E['ob_warn_low'][:20] not in t17
    await pg.reload(); await esperar(pg, 900)
    R['ok_17_recarga_no_salta'] = not await en_rev(pg) and E['ob_h_q'] in await vista(pg)
    R['errores_17'] = errs; await ctx.close()
    # 5e · el borde del aviso (N1 de la revisión de la matemática del 20 oct; los 6 casos de r66_aviso.py del revisor): «menos de ₡500 (o $1)».
    #      Con la hora justo en ₡500 (o $1) no avisa y pasa a la revelación; con un colón (o un dólar) menos de ingreso, avisa y se queda.
    malos, info = [], {}
    for nom, cur, sal, hw, aviso in (('500_justos_no_se', '₡', 86500, 'nose', False), ('499_99_no_se', '₡', 86499, 'nose', True),
                                     ('500_justos_48h', '₡', 104000, 48, False), ('499_99_48h', '₡', 103999, 48, True),
                                     ('1_dolar_justo', '$', 173, 'nose', False), ('0_99_dolar', '$', 172, 'nose', True)):
        ctx, pg, errs = await nueva(390, 844, reloj='2026-10-20T10:00:00-06:00')
        if cur != '₡':
            await pg.evaluate("([c])=>{S.cur=c;save(true);render(true)}", [cur]); await esperar(pg, 300)
        await hasta_horas(pg, '500000' if cur == '₡' else '1000', '15000' if cur == '₡' else '30', str(sal))
        paso5 = await pg.evaluate("()=>onbStep")
        if hw == 'nose':
            await boton(pg, E['ob_h_skip'])
        else:
            await tarjeta(pg, E[f'ob_h_c{hw}']); await ver(pg)
        await esperar(pg, 300)
        st = await pg.evaluate("()=>({s:onbStep,err:(document.querySelector('#onbErr')||{}).textContent||'',cur:S.cur,sal:onbData.sal,hm:onbHm()})")
        hm = 173 if hw == 'nose' else horas_mes(hw)
        esp = E['ob_warn_low'].replace('{hourly}', money(sal / hm, cur)) if aviso else ''
        txt = await vista(pg)
        info[nom] = {'paso_antes': paso5, 'st': st, 'esperado': esp, 'rev': await en_rev(pg)}
        bien = paso5 == 5 and st['cur'] == cur and st['sal'] == sal and st['hm'] == hm
        if aviso:
            bien = bien and st['s'] == 5 and plano(st['err']) == esp and esp in txt and not await en_rev(pg)
        else:
            bien = bien and st['s'] == 6 and not st['err'] and await en_rev(pg) and E['ob_warn_low'][:20] not in txt
        if not bien:
            malos.append(nom)
        R[f'errores_5e_{nom}'] = errs; await ctx.close()
    R['info_5e'] = info
    R['ok_5e_borde_del_aviso'] = not malos
    R['info_5e_malos'] = malos
    return R


if __name__ == '__main__':
    solo_este('t66-u6b', caso)
