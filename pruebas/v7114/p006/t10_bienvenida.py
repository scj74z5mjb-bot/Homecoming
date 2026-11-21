"""t10 · 6bo.13 punto 10 · BIENVENIDA: el campo «Día de pago» (6bo.8 a, D4 «3bA»).

Va en la pantalla «¿Cuánto te llega al mes?», al lado del monto, en una fila de dos campos, con el rótulo `f_payday` («Día de pago» / «Payday»). Vale un número entero de 1 a 31 escrito con
dígitos (`/^[0-9]{1,2}$/`, sin espacios de los lados; «07» vale 7; no se lee con `num()`). Si no vale, la bienvenida no avanza y sale `day_range` («El día de pago va del 1 al 31.»; desde la v7.116,
6bu.19 y 116-Q26: antes era `wz_err_due`, «El día que toca pagar va del 1 al 31.», que queda para el día de una deuda).
Con el monto y el día mal, primero sale el error del monto (`ob_err`). `onbFinish` guarda `payday` con ese día (antes guardaba 30 para todos) y `S.diaOk = true`, y guarda la marca de
«¿Ya pagaste?» con el día nuevo (`yp` = el siguiente día de pago): la tarjeta no sale en ese período (Y15). Recargar en la bienvenida retoma el día; un día raro en el borrador se
descarta y se vuelve a esa pantalla. Desde el primer día «Hasta tu día de pago», «Por día» y la quincena usan ese día (se mira `paydays()`).

Valores: «», «0», «32», «-5», «1e1», «15,5», « 7 », «07» (+ 1, 15, 30, 31 que valen). La expectativa de cada uno sale de `ref_p006.dia_valido` (el regex del spec), aplicada al texto que de verdad quedó
en el campo.
Casos: valores, monto_primero, guarda_el_dia (onbFinish: payday, diaOk, marca, sin tarjeta), recargar_retoma, borrador_raro, ctrl_llega_a_hoy (control: la bienvenida llega a Hoy; no depende de P006).
Mutantes: leer el día con `num()` (-5 → 5, 1e1 → 11 avanzan: `valores` falla en «-5» y «1e1»); no validar el rango (32 avanza); `onbFinish` sigue guardando 30 (`guarda_el_dia`); no guardar `diaOk`;
la marca guardada con el día viejo (30) en vez del nuevo.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

HOY = '2026-11-11'


async def nueva_bienvenida(nueva, lang='es', W=390, H=844):
    e = {'lang': lang, 'theme': 'light'} if lang != 'es' else None
    ctx, pg, errs = await nueva(W=W, H=H, est=None, reloj=reloj(HOY), locale='en-US' if lang == 'en' else 'es-CR')
    NUEVA[0] = nueva
    await pg.evaluate("()=>{try{localStorage.clear()}catch(e){}}")
    await pg.reload(); await esperar(pg, 900)
    if lang == 'en':
        pill = pg.locator('#langPill')
        if await pill.count():
            await pill.click(); await esperar(pg, 400)
    return ctx, pg, errs


async def hasta_sal(pg, debt='100000', pay='50000'):
    """Empezar → (nombre: Saltar) → deuda → pago; queda en el paso de «lo que te llega al mes»."""
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in (debt, pay):
        await pg.fill('#onbIn', v); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)


async def campo_dia(pg):
    """El campo del día de pago en la pantalla del monto: el input al que apunta el `label` con el texto de `f_payday` (ES «Día de pago», EN «Payday»)."""
    return await pg.evaluate("""()=>{const L=(S&&S.lang)||'es';const T=((I18N[L]||{}).f_payday||'').replace(/\\u00a0/g,' ').trim();if(!T)return null;
      for(const l of document.querySelectorAll('#view label')){if(l.textContent.replace(/\\u00a0/g,' ').trim()===T){const id=l.getAttribute('for');const e=id?document.getElementById(id):l.querySelector('input');
        if(e){e.setAttribute('data-p006-dia','1');return {id:e.id,value:e.value,tag:e.tagName,type:e.type,inputmode:e.inputMode}}}}return null}""")


async def llenar_dia(pg, v):
    loc = pg.locator('[data-p006-dia="1"]')
    await loc.fill(v)
    await esperar(pg, 150)
    return await loc.input_value()


async def paso(pg):
    return await pg.evaluate("()=>onbStep")


async def error_visible(pg):
    return await pg.evaluate("()=>{const e=document.getElementById('onbErr');return e?e.innerText.replace(/[\\u00a0\\u202f]/g,' ').trim():''}")


async def valores(nueva):
    R = {}
    malos = []
    casos = ['', '0', '32', '-5', '1e1', '15,5', ' 7 ', '07', '1', '15', '30', '31']
    for v in casos:
        ctx, pg, errs = await nueva_bienvenida(nueva)
        await hasta_sal(pg)
        campo = await campo_dia(pg)
        if campo is None:
            R['ok_hay_campo_dia_de_pago'] = False
            await ctx.close()
            return R
        await pg.fill('#onbIn', '900000')
        real = await llenar_dia(pg, v)
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
        avanzo = (await paso(pg)) != 4
        err = await error_visible(pg)
        esp = REF.dia_valido(real)
        wz = (await textos_app(pg, 'day_range'))[0]   # v7.116 · 6bu.19, 116-Q26: la bienvenida dice `day_range` (la v7.115 decía `wz_err_due`)
        ok = (avanzo == (esp is not None)) and (avanzo or (wz and err == wz.replace(' ', ' ')))
        if not ok:
            malos.append({'valor': v, 'campo_quedo': real, 'esperado_valido': esp, 'avanzo': avanzo, 'error': err})
        R[f'info_{v!r}'] = {'campo': real, 'valido': esp, 'avanzo': avanzo}
        # lo que NO puede hacer el campo: volver válido un valor que no lo es (p. ej. «-5» → «5»)
        if v in ('-5', '1e1', '15,5', ' 7 ', '32', '0', '') and real != v:
            malos.append({'valor': v, 'el_campo_lo_cambio_a': real})
        R[f'errores_{v!r}'] = sin_errores(errs)
        await ctx.close()
    R['ok_campo_dia_de_pago'] = not malos
    if malos:
        R['dif_malos'] = malos
    R['ok_hay_campo_dia_de_pago'] = True
    return R


async def monto_primero(nueva):
    """Con el monto y el día mal, primero el error del monto (`ob_err`), no el del día (`day_range` desde la v7.116; `wz_err_due` antes)."""
    ctx, pg, errs = await nueva_bienvenida(nueva)
    await hasta_sal(pg)
    R = {}
    campo = await campo_dia(pg)
    R['ok_hay_campo_dia_de_pago'] = campo is not None
    if campo is None:
        await ctx.close()
        return R
    await pg.fill('#onbIn', '')
    await llenar_dia(pg, '99')
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
    err = await error_visible(pg)
    ob, wz, dr = await textos_app(pg, 'ob_err', 'wz_err_due', 'day_range')
    R['ok_error_del_monto_primero'] = err == (ob or '?').replace(' ', ' ') and err != (wz or '').replace(' ', ' ') and err != (dr or '').replace(' ', ' ')
    R['ok_no_avanza'] = (await paso(pg)) == 4
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def terminar(pg, dia):
    """Desde el paso del monto, con un día válido, hasta Hoy: monto, día, «Siguiente», «No sé» (horas) y «Entrar»."""
    await pg.fill('#onbIn', '900000')
    await llenar_dia(pg, dia)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)
    if await pg.evaluate("()=>onbStep===5"):
        await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 900)
    await cerrar_recorrido(pg)


async def guarda_el_dia(nueva):
    R = {}
    for dia in ['15', '07', '31']:
        ctx, pg, errs = await nueva_bienvenida(nueva)
        await hasta_sal(pg)
        if await campo_dia(pg) is None:
            R['ok_hay_campo_dia_de_pago'] = False
            await ctx.close()
            return R
        await terminar(pg, dia)
        s = await estado_app(pg)
        P = int(dia)
        R[f'ok_{dia}_payday'] = s.get('payday') == P
        R[f'ok_{dia}_diaOk'] = s.get('diaOk') is True
        esp = REF.tras_bienvenida(fecha(HOY), P)
        R[f'ok_{dia}_marca'] = (s.get('nudge') or {}).get('yp') == esp['yp']
        pd = await pg.evaluate("()=>{const p=paydays();const f=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');return [f(p.last),f(p.next)]}")
        last, nxt = REF.periodo(fecha(HOY), P)
        R[f'ok_{dia}_paydays_usa_el_dia'] = pd == [REF.iso(last), REF.iso(nxt)]
        R[f'ok_{dia}_sin_tarjeta_en_ese_periodo'] = (await tarjeta(pg)) is None
        await recargar(pg)
        R[f'ok_{dia}_sin_tarjeta_al_recargar'] = (await tarjeta(pg)) is None
        R[f'errores_{dia}'] = sin_errores(errs)
        await ctx.close()
    R['ok_hay_campo_dia_de_pago'] = True
    return R


async def recargar_retoma(nueva):
    R = {}
    ctx, pg, errs = await nueva_bienvenida(nueva)
    await hasta_sal(pg)
    if await campo_dia(pg) is None:
        R['ok_hay_campo_dia_de_pago'] = False
        await ctx.close()
        return R
    await pg.fill('#onbIn', '900000')
    await llenar_dia(pg, '15')
    await recargar(pg)
    c1 = await campo_dia(pg)
    R['ok_recargar_en_el_paso_retoma_el_dia'] = c1 is not None and c1['value'] == '15' and (await paso(pg)) == 4
    # avanzar y recargar en las horas; volver con «Atrás»: el día sigue ahí
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
    R['ok_avanzo'] = (await paso(pg)) == 5
    await recargar(pg)
    R['ok_recargar_en_las_horas_sigue_ahi'] = (await paso(pg)) == 5
    await pg.click('[data-action=onb-back]'); await esperar(pg, 500)
    c2 = await campo_dia(pg)
    R['ok_atras_trae_el_dia'] = c2 is not None and c2['value'] == '15'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def borrador_raro(nueva):
    """Un día raro en el borrador (99, -3, «x», 1e9) se descarta y se vuelve a la pantalla del monto, con el campo vacío."""
    R = {}
    for raro in [99, -3, 'x', 1e9, 0, 15.5]:
        ctx, pg, errs = await nueva_bienvenida(nueva)
        await hasta_sal(pg)
        if await campo_dia(pg) is None:
            R['ok_hay_campo_dia_de_pago'] = False
            await ctx.close()
            return R
        await pg.fill('#onbIn', '900000')
        await llenar_dia(pg, '15')
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
        quedo = await pg.evaluate("""([k,raro])=>{const o=JSON.parse(localStorage.getItem(k+'.onb')||'null');if(!o||!o.d)return null;let n=0;for(const f in o.d){if(o.d[f]===15||o.d[f]==='15'){o.d[f]=raro;n++}}
            localStorage.setItem(k+'.onb',JSON.stringify(o));return n}""", [KEY_POR_DEFECTO, raro])
        R[f'ok_{raro!r}_el_borrador_guardaba_el_dia'] = quedo == 1
        await recargar(pg)
        c = await campo_dia(pg)
        R[f'ok_{raro!r}_vuelve_a_la_pantalla_del_monto'] = c is not None and c['value'] == '' and (await paso(pg)) == 4
        R[f'errores_{raro!r}'] = sin_errores(errs)
        await ctx.close()
    return R


async def ctrl_llega_a_hoy(nueva):
    """CONTROL (no depende de P006): la bienvenida de siempre llega a Hoy; con el campo nuevo, el día 30 la deja igual."""
    ctx, pg, errs = await nueva_bienvenida(nueva)
    await hasta_sal(pg)
    R = {}
    if await campo_dia(pg) is not None:
        await terminar(pg, '30')
    else:
        await pg.fill('#onbIn', '900000'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 500)
        await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)
        if await pg.evaluate("()=>onbStep===5"):
            await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)
        await pg.evaluate(V8_ENTRAR); await esperar(pg, 900); await cerrar_recorrido(pg)
    s = await estado_app(pg)
    R['ok_ctrl_termino_la_bienvenida'] = s.get('onboarded') is True and not await pg.evaluate("()=>document.body.classList.contains('onb-mode')")
    R['ok_ctrl_payday_30'] = s.get('payday') == 30
    R['ok_ctrl_hay_deuda_de_la_bienvenida'] = len(s.get('debts', [])) == 1 and s['debts'][0].get('onb') is True
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('valores', valores), ('monto_primero', monto_primero), ('guarda_el_dia', guarda_el_dia), ('recargar_retoma', recargar_retoma),
         ('borrador_raro', borrador_raro), ('ctrl_llega_a_hoy', ctrl_llega_a_hoy)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't10_bienvenida'))
