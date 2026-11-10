"""q20 · L32 12b-a, 14b-a y 14b-b (LENGUAJE 23; 6e8 C): Progreso con la barra de 18 px dentro de la fila «Cuánto del camino llevás › {pct}%», y
«Deshacer el último pago» al final de la tarjeta de pagos, como fila, con la misma confirmación; el paso 2 del recorrido lo sigue iluminando.
Desde la v7.111 (spec 6cb, 6cb.3 y 6cb.4): la tarjeta de pagos pasó a la fila «Historial de pagos ›»; «Deshacer» va al final de esa hoja, con la misma
confirmación (lo que se mide abajo es lo mismo, en la hoja); en Progreso ya no está, y el último paso del recorrido (5 de 5) es «Tu álbum».

Qué mide, con EST (dos pagos de septiembre; el último anotado es el del Préstamo, ₡45,000), a 390 y 320 en español, 375 y 440×956 en inglés,
390 de noche:
  - la fila de eb_way (botón) trae way_pct con el % de mi modelo (2 % desde la v7.113, spec 6bl.2: 2.94 % hacia abajo; antes 3 %) y, dentro, una barra de 17 a 19 px de alto y de la mitad del ancho de la
    fila o más, debajo del texto del rótulo; tocarla abre su hoja (título eb_way);
  - en la tarjeta de pagos (título history), «Deshacer el último pago» (undo_pay) es lo último de la tarjeta (ningún botón de la tarjeta queda
    más abajo) y es una fila: el 70 % del ancho de la tarjeta o más;
  - tocarlo pregunta lo mismo que la v7.63 (undo_confirm con el monto del último pago anotado, ₡45,000); «no» no cambia nada; «sí» quita ese pago;
  - el recorrido de Progreso («¿Cómo funciona esta pantalla?»), en su paso 2, ilumina «Deshacer el último pago» en su lugar nuevo: la caja
    iluminada (#tourHole) contiene el botón (±12 px).
Control: la fila de eb_way y la tarjeta de pagos se encuentran; el recorrido abre.
Con la v7.63 falla: la barra está en la hoja, no en la fila, y «Deshacer» es un botón chico arriba de los pagos. El paso 2 del recorrido ya
ilumina «Deshacer» en la v7.63 (pasa: se pide que siga así).

Supuestos: la barra es un elemento sin texto con ese alto; la caja del recorrido es #tourHole, como en la v7.63 (el spec dice que no cambia).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST, a_pestana, abierta, cerrar_hoja, confirmacion_abierta, esperar, estado_app, js, money, pct_camino_entero, solo_este, t,  # noqa: E402
                   titulo_hoja, tocar_marcado)

FILA_JS = r"""
const [eb,wp]=arg;const L=busca(view(),eb,'empieza');const e=L.find(x=>botonDe(x));if(!e)return null;const b=botonDe(e);const br=b.getBoundingClientRect();
const barras=[...b.querySelectorAll('*')].filter(x=>{if(!vis(x))return false;const r=x.getBoundingClientRect();return r.height>=17&&r.height<=19&&r.width>=br.width*.5&&!n(x.textContent)}).map(R);
b.setAttribute('data-q20','way');return {texto:n(b.textContent),rotulo:R(e),barras,trae_pct:lo(b.textContent).includes(lo(wp))}"""

# v7.111 · spec 6cb (Y): la tarjeta del historial de Progreso pasa a una fila «Historial de pagos ›» que abre la hoja de todos los pagos (shPays), y
# «Deshacer el último pago» pasa «al final de la hoja "Historial de pagos", debajo de la lista, con el mismo botón y la misma confirmación».
# FILA_HIST_JS: la fila en Progreso (botón que empieza con history) y que «Deshacer» ya no esté en Progreso.
FILA_HIST_JS = r"""
const [h,u]=arg;const e=busca(view(),h,'empieza').find(x=>botonDe(x));const b=e&&botonDe(e);if(b)b.setAttribute('data-q20','hist');
return {fila:b?n(b.textContent):null,deshacer_en_progreso:busca(view(),u,'igual').length}"""
# PAGOS_JS: en la hoja abierta, «Deshacer» es lo último (ningún botón de la hoja queda más abajo) y es una fila (70 % del ancho de la hoja o más)
PAGOS_JS = r"""
const [h,u]=arg;const card=document.getElementById('sheet');if(!card||!hojaAbierta())return null;const cr=card.getBoundingClientRect();
const ue=busca(card,u,'igual')[0];const ub=ue&&(botonDe(ue)||ue);if(ub){ub.setAttribute('data-q20','undo');ub.scrollIntoView({block:'center'})}
const bts=[...card.querySelectorAll('button,[role=button],a[href]')].filter(x=>vis(x)&&x!==ub&&!(ub&&ub.contains(x))&&!x.closest('.sheet-top,.grab'));
const ur=ub?ub.getBoundingClientRect():null;
return {card:R(card),undo:ub?R(ub):null,ancho:ur?Math.round(ur.width/cr.width*100)/100:null,despues:ur?bts.filter(x=>x.getBoundingClientRect().bottom>ur.bottom+1).map(x=>n(x.textContent).slice(0,30)):null,n:bts.length}"""


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        est = EST(lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        await a_pestana(pg, 'progress')
        wp = await t(pg, 'way_pct', pct=pct_camino_entero(est))   # v7.113 · spec 6bl.2: hacia abajo (antes round(): 2.94 % daba 3)
        f = await pg.evaluate(js(FILA_JS), [await t(pg, 'eb_way'), wp])
        R[f'info_{k}_fila'] = f
        R[f'ok_control_{k}_fila_del_camino'] = f is not None
        if f:
            R[f'ok_{k}_fila_trae_el_pct'] = f['trae_pct']
            R[f'ok_{k}_barra_dentro_de_la_fila'] = bool(f['barras'])
            R[f'ok_{k}_barra_debajo_del_texto'] = bool(f['barras']) and f['barras'][0][1] >= f['rotulo'][3] - 1
            await tocar_marcado(pg, "return document.querySelector('#view [data-q20=way]')")
            R[f'ok_{k}_abre_su_hoja'] = await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'eb_way')
            await cerrar_hoja(pg)
        fh = await pg.evaluate(js(FILA_HIST_JS), [await t(pg, 'history'), await t(pg, 'undo_pay')])
        R[f'info_{k}_fila_historial'] = fh
        R[f'ok_{k}_deshacer_no_esta_en_progreso'] = fh['deshacer_en_progreso'] == 0
        R[f'ok_control_{k}_fila_historial'] = bool(fh['fila'])
        await tocar_marcado(pg, "return document.querySelector('#view [data-q20=hist]')")
        R[f'ok_{k}_fila_abre_el_historial'] = await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'history')
        d = await pg.evaluate(js(PAGOS_JS), [await t(pg, 'history'), await t(pg, 'undo_pay')])
        R[f'info_{k}_pagos'] = d
        R[f'ok_control_{k}_tarjeta_de_pagos'] = bool(d and d['n'] >= 2)
        R[f'ok_{k}_deshacer_al_final'] = bool(d and d['undo']) and d['despues'] == []
        R[f'ok_{k}_deshacer_es_fila'] = bool(d and d['ancho']) and d['ancho'] >= 0.7
        if d and d['undo']:
            n0 = len((await estado_app(pg))['payments'])
            await tocar_marcado(pg, "return document.querySelector('#sheet [data-q20=undo]')", espera=500)
            txt = await pg.evaluate("()=>{const c=document.getElementById('confirmText');return c?c.textContent:''}")
            R[f'info_{k}_pregunta'] = txt
            R[f'ok_{k}_misma_confirmacion'] = await confirmacion_abierta(pg) and txt == await t(pg, 'undo_confirm', amount=money(45000))
            await pg.click('[data-action=confirm-no]'); await esperar(pg, 500)
            R[f'ok_{k}_no_no_cambia_nada'] = len((await estado_app(pg))['payments']) == n0
            await pg.evaluate(js(PAGOS_JS), [await t(pg, 'history'), await t(pg, 'undo_pay')])
            await tocar_marcado(pg, "return document.querySelector('#sheet [data-q20=undo]')", espera=500)
            if await confirmacion_abierta(pg):
                await pg.click('[data-action=confirm-yes]'); await esperar(pg, 800)
            ps = (await estado_app(pg))['payments']
            R[f'ok_{k}_si_quita_el_ultimo'] = len(ps) == n0 - 1 and all(p['id'] != 'p0' for p in ps)
        R[f'errores_{k}'] = errs; await ctx.close()
        # el recorrido
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        await a_pestana(pg, 'progress')
        abre = await tocar_marcado(pg, "const L=busca(view(),arg,'igual');for(const e of L){const b=botonDe(e);if(b)return b}return null", await t(pg, 'ct_help'), espera=900)
        vis = await pg.evaluate("()=>{const c=document.getElementById('tour');return !!c&&!c.hidden}")
        R[f'ok_control_{k}_recorrido_abre'] = abre and vis
        if vis:
            # v7.100 (spec 6az.3): «Deshacer el último pago» es el último paso del recorrido de Progreso (antes el 2). Puesto al día por el hilo de App
            for _ in range(6):
                nn = await pg.evaluate("()=>{const m=((document.getElementById('tourN')||{}).textContent||'').match(/(\\d+)\\D+(\\d+)/);return m?[+m[1],+m[2]]:null}")
                if not nn or nn[0] >= nn[1]:
                    break
                await pg.click('#tourNext'); await esperar(pg, 1100)
            R[f'info_{k}_paso_final'] = nn
            # v7.111 · spec 6cb.3 y 6cb.4: «Deshacer» ya no está en Progreso, así que el último paso es siempre «Tu álbum» (ct_prog2b_t) e ilumina la fila
            # «Tus logros» (ach_row); Progreso queda con 5 pasos (horas, intereses, Tu lista, ahorro, álbum; con EST hay deudas, así que salen los 5)
            m = await pg.evaluate(js("""const h=document.getElementById('tourHole');const u=busca(view(),arg[0],'empieza').find(x=>botonDe(x));const b=u&&botonDe(u);
              const tt=n((document.getElementById('tourT')||{}).textContent||'');if(!h||h.hidden||!b)return {hoyo:h&&!h.hidden?R(h):null,boton:b?R(b):null,titulo:tt};return {hoyo:R(h),boton:R(b),titulo:tt}"""),
                                  [await t(pg, 'ach_row')])
            R[f'info_{k}_recorrido'] = m
            ho, bo = m.get('hoyo'), m.get('boton')
            R[f'ok_{k}_ultimo_paso_ilumina_el_album'] = bool(ho and bo) and ho[0] <= bo[0] + 1 and ho[1] <= bo[1] + 1 and ho[2] >= bo[2] - 1 and ho[3] >= bo[3] - 1 and \
                (bo[0] - ho[0]) <= 12 and (bo[1] - ho[1]) <= 12 and (ho[2] - bo[2]) <= 12 and (ho[3] - bo[3]) <= 12 and m.get('titulo') == await t(pg, 'ct_prog2b_t') and nn == [5, 5]
        R[f'errores_{k}_recorrido'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q20', caso)
