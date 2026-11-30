"""t11 · 6bo.13 punto 11 · «¿TE PAGAN EL 30?» (6bo.8 b, D5 «1 B2»).

Solo con el PRO prendido; en Hoy y en Tu plata (arriba de la cajita); una sola respuesta para las dos. Sale a quien tiene el 30 y no contestó (`S.diaOk !== true`). Botones:
«Sí» (se queda con el 30) y «Cambiar» (`r_change`, abre «Día de pago»). Guardar el 30 sin cambiarlo cuenta como respuesta. Mientras está, «¿Ya pagaste?» espera. `S.diaOk` va en `S` y en
`SH_KEYS` (viaja por archivo y por el respaldo); contestada = `=== true`; otro valor cuenta como sin contestar y se limpia en `normPlan`.

Casos: pro_apagado, pro_prendido (ambas pestañas, «Ya pagaste» espera, «Sí» quita las dos, Tu plata primero, queda marcado), cambiar_guarda_el_30, cambiar_a_15, otro_dia_no_sale (día 15 con
el PRO: no sale), diaok_raro (`'sí'`, 1, 'true', {}, [] cuentan como sin contestar y se limpian), shkeys (`diaOk` está en la lista de claves que viajan).
Mutantes: sale sin el PRO (`pro_apagado`); una respuesta por pestaña (`pro_prendido`: el «Sí» en Hoy no quita la de Tu plata); «Sí» no guarda `diaOk` (la tarjeta vuelve al recargar);
`!== true` leído como «falsy» (diaok_raro: 1 o 'sí' contarían como contestada); «¿Ya pagaste?» sale a la vez que «¿Te pagan el 30?» (`pro_prendido`).
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403

PRO = {'on': True, 'g': [], 'q': {'on': False, 'a': 0}}


def base(**k):
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o2', 'v', '2026-10-20'), pago_mes('o3', 'c', '2026-10-25')]
    e = est(D3(), pagos, payday=k.pop('payday', 30), **k)
    e['tips'] = dict(HOY_TIPS, pro=True)
    return e


LEER_D30 = "()=>{" + JS_N + JS_VIS + r"""
 const c=[...document.querySelectorAll('#view #pd30Card, #view .card.nudge')].filter(vis).find(x=>x.id==='pd30Card');
 if(!c)return null;
 const t=c.querySelector('[data-yp-t]')||c.querySelector('.nudge-q');
 return {title:t?n(t.innerText):n(c.innerText),buttons:[...c.querySelectorAll('button')].filter(vis).map(b=>n(b.innerText))}}"""


async def d30(pg):
    return await pg.evaluate(LEER_D30)


async def en_pestana(pg, tab):
    await ir(pg, tab); await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 600)


async def pro_apagado(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')     # sin `pro`, `diaOk` ausente: el 30 viejo
    s = await estado_guardado(pg); s.pop('diaOk', None)
    await pg.evaluate("([k,v])=>{localStorage.setItem(k,JSON.stringify(v))}", [KEY_POR_DEFECTO, s]); await recargar(pg)
    R = {}
    R['ok_hoy_sin_te_pagan'] = (await d30(pg)) is None
    await en_pestana(pg, 'savings')
    R['ok_tu_plata_sin_te_pagan'] = (await d30(pg)) is None
    await en_pestana(pg, 'today')
    # «¿Ya pagaste?» sale igual (con el 30 viejo: costo ya aceptado, 6bo.8 b regla 5)
    Rv, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(Rv)
    R['ok_a_modelo_sale'] = forma == 'primera'
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def pro_prendido(nueva):
    e = base(pro=dict(PRO))
    s0 = dict(e); s0.pop('diaOk', None)
    ctx, pg, errs = await abrir(nueva, s0, '2026-10-30')
    R = {}
    q = (await textos_app(pg, 'pd30_q'))[0]
    R['ok_texto_es'] = q == '¿Te pagan el 30?'
    h = await d30(pg)
    R['ok_hoy_trae_te_pagan'] = h is not None and h['title'] == (q or '?')
    R['ok_hoy_botones_si_y_cambiar'] = h is not None and sorted(h['buttons']) == sorted(['Sí', 'Cambiar'])
    R['ok_hoy_ya_pagaste_espera'] = (await tarjeta(pg)) is None
    Rv, c, forma, t = await verificar(pg, None, 'espera_', nudge={})
    R['ok_modelo_dice_espera'] = forma is None            # te_pagan=True en el modelo (PRO, día 30, sin `diaOk`)
    await en_pestana(pg, 'savings')
    h2 = await d30(pg)
    R['ok_tu_plata_trae_te_pagan'] = h2 is not None and h2['title'] == (q or '?')
    await en_pestana(pg, 'today')
    # «Sí» en Hoy: se van las dos, queda `diaOk` y sale «¿Ya pagaste?»
    loc = pg.locator('#view #pd30Card').get_by_role('button', name='Sí', exact=False)
    if await loc.count():
        await loc.first.click(); await esperar(pg, 700)
    s = await estado_app(pg)
    R['ok_si_guarda_diaOk_true'] = s.get('diaOk') is True and s.get('payday') == 30
    R['ok_si_quita_la_de_hoy'] = (await d30(pg)) is None
    await en_pestana(pg, 'savings')
    R['ok_una_respuesta_para_las_dos'] = (await d30(pg)) is None
    await en_pestana(pg, 'today')
    R2, c2, f2, t2 = await verificar(pg, None, 'despues_', nudge={})
    R.update(R2)
    R['ok_despues_modelo_sale'] = f2 == 'primera'
    await recargar(pg)
    R['ok_recargar_no_vuelve'] = (await d30(pg)) is None
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def contestar_en_tu_plata(nueva):
    e = base(pro=dict(PRO)); e.pop('diaOk', None)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    await en_pestana(pg, 'savings')
    R['ok_hay_en_tu_plata'] = (await d30(pg)) is not None
    loc = pg.locator('#view #pd30Card').get_by_role('button', name='Sí', exact=False)
    if await loc.count():
        await loc.first.click(); await esperar(pg, 700)
    await en_pestana(pg, 'today')
    R['ok_hoy_tambien_se_fue'] = (await d30(pg)) is None and (await estado_app(pg)).get('diaOk') is True
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def cambiar(nueva, nuevo):
    e = base(pro=dict(PRO)); e.pop('diaOk', None)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    loc = pg.locator('#view #pd30Card').get_by_role('button', name='Cambiar', exact=False)
    R['ok_hay_cambiar'] = await loc.count() > 0
    if await loc.count():
        await loc.first.click(); await esperar(pg, 700)
    # la hoja «Día de pago»: el campo con el rótulo `f_payday`
    hay = await pg.evaluate("""()=>{const L=(S&&S.lang)||'es';const T=((I18N[L]||{}).f_payday||'').trim();const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;
      for(const l of s.querySelectorAll('label')){if(l.textContent.replace(/\\u00a0/g,' ').trim()===T){const e=document.getElementById(l.getAttribute('for'));if(e){e.setAttribute('data-p006-dia','1');return e.value}}}return null}""")
    R['ok_abre_dia_de_pago'] = hay is not None
    if hay is not None:
        if nuevo is not None:
            dia = pg.locator('[data-p006-dia="1"]')
            if await dia.evaluate("e=>e.tagName==='SELECT'"):
                await dia.select_option(str(nuevo))
            else:
                await dia.fill(str(nuevo))
        # «Guardar»: el botón principal de la hoja (texto `save`)
        sv = (await textos_app(pg, 'save'))[0] or 'Guardar'
        b = pg.locator('#sheet').get_by_role('button', name=sv, exact=True)
        if await b.count():
            await b.first.click(); await esperar(pg, 800)
        await cerrar(pg)
    s = await estado_app(pg)
    R['ok_guardo_diaOk_true'] = s.get('diaOk') is True
    R['ok_dia_guardado'] = s.get('payday') == (nuevo if nuevo is not None else 30)
    R['ok_la_tarjeta_se_fue'] = (await d30(pg)) is None
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def cambiar_guarda_el_30(nueva):
    return await cambiar(nueva, None)      # guardar el 30 sin tocarlo cuenta como respuesta


async def cambiar_a_15(nueva):
    return await cambiar(nueva, 15)


async def otro_dia_no_sale(nueva):
    e = base(pro=dict(PRO), payday=15)
    e.pop('diaOk', None)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-15')
    R = {}
    R['ok_con_el_15_no_sale'] = (await d30(pg)) is None
    await en_pestana(pg, 'savings')
    R['ok_con_el_15_no_sale_en_tu_plata'] = (await d30(pg)) is None
    await ctx.close()
    # gemelo: el mismo estado con el día 30 SÍ la trae (así «no sale con el 15» no pasa con cualquier app sin la tarjeta)
    e2 = base(pro=dict(PRO)); e2.pop('diaOk', None)
    ctx2, pg2, errs2 = await abrir(nueva, e2, '2026-10-30')
    R['ok_gemelo_con_el_30_si_sale'] = (await d30(pg2)) is not None
    R['errores'] = sin_errores(errs) + sin_errores(errs2)
    await ctx2.close()
    return R


async def diaok_raro(nueva):
    R = {}
    for k, v in enumerate(['sí', 1, 'true', {}, [], 0, None, 'false']):
        e = base(pro=dict(PRO)); e['diaOk'] = v
        ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
        R[f'ok_{k}_cuenta_como_sin_contestar'] = (await d30(pg)) is not None
        s = await estado_app(pg)
        R[f'ok_{k}_se_limpia_en_normPlan'] = 'diaOk' not in s            # normPlan lo borra (no queda `1`, `'sí'`, `{}`…)
        await ctx.close()
    return R


async def shkeys(nueva):
    """`S.diaOk` va en SH_KEYS (6bo.8 b regla 4): viaja con lo compartido. (Lo que ya existía es la lista; lo nuevo, la clave.)"""
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    ok = await pg.evaluate("()=>{try{return SH_KEYS.includes('diaOk')}catch(e){return false}}")
    await ctx.close()
    return {'ok_diaOk_en_SH_KEYS': ok, 'errores': sin_errores(errs)}


CASOS = [('pro_apagado', pro_apagado), ('pro_prendido', pro_prendido), ('contestar_en_tu_plata', contestar_en_tu_plata), ('cambiar_guarda_el_30', cambiar_guarda_el_30),
         ('cambiar_a_15', cambiar_a_15), ('otro_dia_no_sale', otro_dia_no_sale), ('diaok_raro', diaok_raro), ('shkeys', shkeys)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't11_te_pagan'))
