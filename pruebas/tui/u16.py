"""u16 · T8 E01 (error 15 de las maquetas: 15-error-hoy-encima-de-la-hoja.png): transition() no anima con una hoja, una confirmación o el recorrido
abiertos. Sin cambio visible. Hoy no se dibuja encima de la hoja «Pagos de este mes» después de «Anotar el pago» (las tarjetas con view-transition-name
iban en la capa de la transición, por encima de la hoja).
Cómo se mide: un guion de inicio envuelve document.startViewTransition y anota, en cada llamada, si en ese momento había hoja (#sheet.open),
confirmación (#confirm.open) o recorrido (tourI ≥ 0). Escena: Hoy → «Ver los 3 pagos del mes» → «Ya pagué» de una fila → «Anotar el pago» → vuelve a la
hoja del mes; se espera 1,5 s.
Chromium con dedo y WebKit.
CONTROL: «Ya pagué» desde Hoy (la hoja se cierra del todo): desde la v7.91 (spec 6ai.2.2) ninguna llamada a startViewTransition y sale la copia de la tarjeta pagada hacia la derecha (antes, al menos una llamada, todas sin nada abierto, con 1ab6204).
Falla con 1ab6204: payConfirm() llama transition() a los 260 ms con la hoja del mes abierta (startViewTransition con hoja = true)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

ESPIA = """(()=>{window.__vt=[];const f=document.startViewTransition;if(!f)return;document.startViewTransition=function(){try{const s=document.getElementById('sheet'),c=document.getElementById('confirm');
  window.__vt.push({hoja:!!s&&s.classList.contains('open'),confirm:!!c&&c.classList.contains('open'),recorrido:typeof tourI!=='undefined'&&tourI>=0});}catch(e){}return f.apply(document,arguments);};})();"""


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva(init=ESPIA)
    await inyectar(pg, estado(tres_deudas()))
    R['info_hay_startViewTransition'] = await pg.evaluate("()=>!!document.startViewTransition")
    # escena: desde la hoja del mes
    await tocar(pg, '#view [data-action=month]', 700)
    await tocar(pg, '#sheet [data-action=pay]', 700)
    await pg.evaluate("()=>{window.__vt=[]}")
    await tocar(pg, '#sheet [data-action=pay-confirm]', 1500)
    V = await pg.evaluate("()=>window.__vt||[]")
    R['desde_la_hoja'] = dict(llamadas=V, hoja_abierta_al_final=await hoja_abierta(pg), pagos=await pg.evaluate("()=>S.payments.length"))
    R['ok_precondicion_pago_anotado_y_vuelve_a_la_hoja_del_mes'] = R['desde_la_hoja']['pagos'] == 1 and R['desde_la_hoja']['hoja_abierta_al_final']
    R['ok_no_anima_con_algo_abierto'] = R['ok_precondicion_pago_anotado_y_vuelve_a_la_hoja_del_mes'] and not any(v['hoja'] or v['confirm'] or v['recorrido'] for v in V)
    await cerrar_hoja(pg)
    # CONTROL: desde Hoy
    await pg.evaluate("()=>{window.__vt=[]}")
    await tocar(pg, '#view [data-action=pay]', 700)
    # v7.91 · spec 6ai.2.2: el redibujo de la pila no lleva el fundido de transition(); la tarjeta pagada sale como una copia quieta (.pila-out) hacia la
    # derecha. El control ahora pide lo contrario: ninguna startViewTransition y la copia que sale (a los 350 ms su borde izquierdo ya va corrido a la derecha).
    await pg.evaluate("()=>{const c=document.querySelector('#view .pila .focus-card');window.__izq0=c?c.getBoundingClientRect().left:null}")
    await tocar(pg, '#sheet [data-action=pay-confirm]', 350)
    sale = await pg.evaluate("()=>{const o=document.querySelector('#view .pila-out');return o?{izq:Math.round(o.getBoundingClientRect().left*10)/10,izq0:window.__izq0,aria:o.getAttribute('aria-hidden')}:null}")
    await esperar(pg, 1200)
    V2 = await pg.evaluate("()=>window.__vt||[]")
    R['desde_hoy'] = dict(llamadas=V2, copia_que_sale=sale)
    R['ok_control_desde_hoy_sin_fundido_y_sale_la_copia_a_la_derecha'] = len(V2) == 0 and bool(sale) and sale['aria'] == 'true' and sale['izq'] > sale['izq0']
    R['errores'] = errs; await ctx.close()
    # crítica: GUARDA del recorrido (T8 E01 dice «o el recorrido abiertos»). Recorrido de Hoy, paso 2 → «Ya pagué» → «Anotar el pago». Con 1ab6204
    # openSheet() termina el recorrido y tourBack() lo vuelve a abrir después, así que transition() corre con tourI=-1 y esto PASA; con T4c el
    # recorrido puede seguir abierto detrás de la hoja (el contador existe «porque el paso 2 abre “Ya pagué” con el recorrido abierto») y entonces
    # transition() no puede animar. Se vio fallar en una copia de 1ab6204 sin el endTour() de openSheet() (critica/CRITICA.md).
    ctx, pg, errs = await nueva(init=ESPIA)
    await inyectar(pg, estado(tres_deudas()))
    await recorrido_hoy(pg); await esperar(pg, 800)
    await tocar(pg, '#tourNext', 1600)
    paso = await tour_paso(pg)
    await tocar(pg, '#view [data-action=pay]', 800)
    abrio = await hoja_abierta(pg)
    await pg.evaluate("()=>{window.__vt=[]}")
    await tocar(pg, '#sheet [data-action=pay-confirm]', 2500)
    V3 = await pg.evaluate("()=>window.__vt||[]")
    R['desde_el_recorrido'] = dict(paso=paso, hoja=abrio, llamadas=V3, pagos=await pg.evaluate("()=>S.payments.length"))
    R['ok_precondicion_recorrido_paso_2_y_pago'] = paso == 1 and abrio and R['desde_el_recorrido']['pagos'] == 1
    R['ok_guarda_no_anima_con_el_recorrido_abierto'] = R['ok_precondicion_recorrido_paso_2_y_pago'] and not any(v['hoja'] or v['confirm'] or v['recorrido'] for v in V3)
    R['errores_recorrido'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u16', caso, motores=('chromium', 'webkit'))
