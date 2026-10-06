"""u09 · T4c y T5: el recorrido usa el mismo candado que las hojas: con un paso abierto el body queda fijo (position:fixed); el dedo y la rueda no mueven
lo iluminado; y el candado no se apoya en touchmove+preventDefault (E03: en el iPhone de Wilmer no frenó la página). Al «Saltar», se suelta.
Recorrido de Hoy (4 pasos), paso 1. Chromium con dedo (arrastre por CDP y un touchmove sintético cancelable con un Touch de verdad) y WebKit (rueda;
WebKit de escritorio no deja construir Touch: el touchmove sintético se anota como info).
CONTROL: el dedo y la rueda no mueven lo iluminado (pasa con 1ab6204: tourLock lo frena con preventDefault).
Falla con 1ab6204: el body no se fija y tourTM() llama preventDefault() en touchmove."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

TOUCHMOVE = """()=>{let T;try{T=new Touch({identifier:7,target:document.body,clientX:195,clientY:300});}catch(e){return 'sin Touch: '+e.message;}
  const tgt=document.elementFromPoint(195,300)||document.body;tgt.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,cancelable:true,touches:[T],targetTouches:[T],changedTouches:[T]}));
  const T2=new Touch({identifier:7,target:tgt,clientX:195,clientY:200});const ev=new TouchEvent('touchmove',{bubbles:true,cancelable:true,touches:[T2],targetTouches:[T2],changedTouches:[T2]});
  tgt.dispatchEvent(ev);tgt.dispatchEvent(new TouchEvent('touchend',{bubbles:true,cancelable:true,touches:[],targetTouches:[],changedTouches:[T2]}));return ev.defaultPrevented}"""


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await recorrido_hoy(pg); await esperar(pg, 600)
    R['paso'] = await tour_paso(pg)
    R['ok_precondicion_recorrido_abierto'] = await recorrido_abierto(pg) and R['paso'] == 0
    c1 = await candado(pg); R['candado_paso1'] = c1
    R['ok_body_fijo_en_el_paso'] = c1['pos'] == 'fixed'
    r0 = (await rect(pg, '#hoursCard'))['top']
    como = await dedo_arrastre(pg, 60, 420, 150)
    r1 = (await rect(pg, '#hoursCard'))['top']
    await rueda(pg, 60, 300, 500)
    r2 = (await rect(pg, '#hoursCard'))['top']
    R['iluminado'] = dict(como=como, antes=r0, tras_dedo=r1, tras_rueda=r2)
    R['ok_control_nada_se_mueve'] = abs(r1 - r0) <= 1 and abs(r2 - r0) <= 1 and await tour_paso(pg) == 0
    tm = await pg.evaluate(TOUCHMOVE)
    R['touchmove_defaultPrevented'] = tm
    if isinstance(tm, bool):
        R['ok_no_usa_touchmove_preventDefault'] = tm is False
    else:
        R['info_touchmove_sintetico'] = tm
    R['ok_sigue_fijo'] = (await candado(pg))['pos'] == 'fixed'
    await tocar(pg, '#tourSkip', 900)
    c2 = await candado(pg); R['candado_tras_saltar'] = c2
    R['ok_saltar_suelta'] = c1['pos'] == 'fixed' and c2['pos'] != 'fixed' and not await recorrido_abierto(pg)
    R['errores'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u09', caso, motores=('chromium', 'webkit'))
