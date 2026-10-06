"""u18 · T5, hallazgo del adversario de interfaz (v7.57, 717332f): volver de «Ya pagué» al paso 3 del recorrido dejaba el paso «pegado» (toda la pantalla
oscura, sin marco ni hueco; la pestaña «Deudas» sin iluminar) en cerca de la mitad de las veces en Chromium con dedo.
Escena: Hoy → recorrido (paso 1) → «Siguiente» (paso 2) → toque en «Ya pagué» (abre la hoja y cierra el recorrido) → atrás del navegador (vuelve al paso 3
con el viaje largo de 650 ms) → se espera 1,5 s. 8 veces seguidas; en cada una el paso 3 tiene que quedar encendido: #tourVeil en 0, todas las piezas del
marco en 1, el hueco puesto, la tarjeta visible y ninguna animación pendiente.
CONTROL: en las 8 el recorrido vuelve al paso 3 (tourI = 2) con el candado puesto (pasa con 717332f).
Falla con 717332f: veil en 1 y piezas en 0 en 3 de 7 a 6 de 12 veces (se vio 4 de 7)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

S = """()=>{const L=document.getElementById('tourLayer'),V=document.getElementById('tourVeil'),c=document.getElementById('tour'),h=document.getElementById('tourHole');
 const P=[...L.querySelectorAll('.tour-c,.tour-e')].map(e=>+getComputedStyle(e).opacity);
 return {ti:tourI,pos:getComputedStyle(document.body).position,veil:+getComputedStyle(V).opacity,pmin:Math.min(...P),pmax:Math.max(...P),
  cardVisible:!c.hidden&&+getComputedStyle(c).opacity===1,holeHidden:h.hidden,layerHidden:L.hidden,anim:document.getAnimations().length}}"""


async def caso(nueva, motor):
    R = {}
    malas = []
    vueltas = int(os.environ.get('VUELTAS') or 8)
    for rep in range(vueltas):
        ctx, pg, errs = await nueva()
        await inyectar(pg, estado(tres_deudas(), toured=False, tips={}))
        await pg.evaluate("()=>{try{startTour('today',0)}catch(e){}}"); await esperar(pg, 1200)
        await pg.tap('#tourNext'); await esperar(pg, 1700)
        await pg.tap('#view [data-action=pay]'); await esperar(pg, 900)
        await pg.go_back(); await pg.wait_for_timeout(1100)
        for _ in range(40):
            if (await pg.evaluate("()=>tourI")) >= 0: break
            await pg.wait_for_timeout(50)
        await pg.wait_for_timeout(1500)
        e = await pg.evaluate(S)
        e['errores'] = errs
        R['rep%d' % rep] = e
        if not (e['ti'] == 2 and e['veil'] == 0 and e['pmin'] == 1 and e['pmax'] == 1 and e['cardVisible'] and not e['holeHidden'] and not e['layerHidden'] and e['anim'] == 0):
            malas.append(rep)
        await ctx.close()
    R['ok_control_vuelve_al_paso_3_con_el_candado'] = all(R['rep%d' % i]['ti'] == 2 and R['rep%d' % i]['pos'] == 'fixed' for i in range(vueltas))
    R['info_veces_pegado'] = malas
    R['ok_el_paso_3_queda_encendido_las_%d_veces' % vueltas] = not malas
    R['errores'] = [x for i in range(vueltas) for x in R['rep%d' % i]['errores']]
    return R

if __name__ == '__main__':
    correr('u18', caso, motores=('chromium', 'webkit'))
