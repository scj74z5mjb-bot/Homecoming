"""u08 · T4c: el candado tiene un seguro en visibilitychange/pageshow (y un try/catch). Si al volver a la página (visibilitychange, pageshow) no hay nada
abierto pero la página quedó fija, se suelta y vuelve a Y. Si sí hay algo abierto, sigue fija.
Cómo se simula «se perdió el cierre»: con la hoja abierta, se le quita la clase open a #sheet y #shade sin pasar por closeSheet() (como si un error a
medias hubiera cortado el cierre), y después se manda visibilitychange y pageshow (persisted).
Regla que salió al escribir la prueba: el seguro mira lo que de verdad está abierto (hoja, confirmación o recorrido), no solo el contador.
Chromium con dedo y WebKit.
CONTROL: con la hoja abierta, mandar visibilitychange y pageshow no la cierra (pasa con 1ab6204).
Falla con 1ab6204: la página nunca se fija (no hay candado que soltar)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

Y = 250
SEÑALES = """()=>{document.dispatchEvent(new Event('visibilitychange'));let e;try{e=new PageTransitionEvent('pageshow',{persisted:true});}catch(x){e=new Event('pageshow');}window.dispatchEvent(e);}"""


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await pg.evaluate("(y)=>window.scrollTo({top:y,behavior:'instant'})", Y); await esperar(pg, 400)
    await tocar(pg, '#view [data-action=month]', 700)
    c1 = await candado(pg)
    await pg.evaluate(SEÑALES); await esperar(pg, 500)
    c2 = await candado(pg); abierta = await hoja_abierta(pg)
    R['ok_control_senales_no_cierran_la_hoja'] = abierta
    R['ok_fija_con_la_hoja'] = fijo_en(c1, Y)
    R['ok_con_la_hoja_abierta_sigue_fija_tras_las_senales'] = fijo_en(c2, Y)
    await pg.evaluate("()=>{['sheet','shade'].forEach(i=>{const e=document.getElementById(i);if(e)e.classList.remove('open')});}"); await esperar(pg, 300)
    c3 = await candado(pg)
    await pg.evaluate(SEÑALES); await esperar(pg, 600)
    c4 = await candado(pg)
    R['candados'] = dict(abierta=c1, abierta_senales=c2, cierre_perdido=c3, tras_senales=c4)
    R['ok_seguro_suelta_en_Y'] = fijo_en(c1, Y) and suelto_en(c4, Y)
    R['errores'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u08', caso, motores=('chromium', 'webkit'))
