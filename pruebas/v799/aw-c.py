"""v799/aw-c.py · spec 6aw.2 c y 6aw.5 c: en «Cuánto va a cada grupo» el total va encima del teclado.

Desde el texto de 6aw (sin leer el código nuevo). Teclado simulado como en aw-b (visualViewport falso; 378 px a 440 × 956, 336 a 390 × 844,
260 a 320 × 568). Se abre la pantalla (shBgSplit), se toca el primer monto (#bgA_casa) y sube el teclado:
  · ok_*_pantalla_encima_del_teclado   la pantalla (#sheet) termina en H − teclado ± 1 (6aw.2 c: las pantallas también)
  · ok_*_total_entero_encima           la fila de #bgSum (su div más cercano, la que dice «Lo básico al mes») entera entre 0 y H − teclado,
                                       pegada al teclado (a 16 px o menos), y lo que se ve en el centro de #bgSum es #bgSum (nada lo tapa)
  · ok_*_campo_a_la_vista              el monto con el foco se ve entero, arriba de la fila del total, sin tapar
  · ok_*_total_cambia_al_escribir      escribir 350000 en Casa: #bgSum dice 850,000 (antes 800,000) y sigue encima del teclado
  · ok_*_sin_teclado_vuelve            al quitar el teclado la pantalla termina otra vez en H ± 1
  · ok_control_*                       el total dice 800,000 al abrir (la suma de la maqueta A) y es pantalla
«Guardar» se queda en su lugar (99-Q2): solo se anota dónde quedó (info_), no se exige.
A 320, 390 y 440, de día y de noche, ES y EN. Uso: python v799/aw-c.py ../app
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (TECLADO, CAMPO, nueva, leer, abrir_hoja, esperar, ok, combos, cerca, correr_uno)  # noqa: E402

TOTAL = """()=>{const s=document.getElementById('bgSum');if(!s)return null;const f=s.closest('div')||s;const r=f.getBoundingClientRect(),q=s.getBoundingClientRect();
  const cx=q.left+q.width/2,cy=q.top+q.height/2;let encima=null;
  if(cy>=0&&cy<innerHeight){const el=document.elementFromPoint(cx,cy);encima=el?(s.contains(el)||el===s?'el_total':(el.id||el.tagName)+'.'+String(el.className).split(' ')[0]):null}
  const g=[...document.querySelectorAll('#sheet [data-action=bg-save]')][0];const gr=g?g.getBoundingClientRect():null;
  return {texto:s.textContent.trim(),cifra:+(s.textContent.replace(/[^0-9]/g,'')||'NaN'),top:Math.round(r.top*10)/10,bottom:Math.round(r.bottom*10)/10,encima,
    guardar:gr?[Math.round(gr.top),Math.round(gr.bottom)]:null}}"""


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        kb = TECLADO[W]; vis = H - kb
        ctx, pg, errs = await nueva(b, W, H, tema, lang, teclado=True)
        try:
            h0 = await abrir_hoja(pg, "()=>{tab='savings';render(true);shBgSplit()}")
            t0 = await pg.evaluate(TOTAL)
            ok(R, f'control_{k}_pantalla_con_total', h0['abierta'] and h0['full'] and bool(t0) and t0['cifra'] == 800000, {'hoja': h0, 'total': t0})
            await pg.click('#bgA_casa'); await esperar(pg, 250)
            await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
            h1 = await leer(pg)
            ok(R, f'{k}_pantalla_encima_del_teclado', cerca(h1['bottom'], vis, 1), {'esperado': vis, 'hoja': h1})
            t1 = await pg.evaluate(TOTAL)
            ok(R, f'{k}_total_entero_encima', bool(t1) and t1['top'] >= -0.5 and t1['bottom'] <= vis + 1 and vis - t1['bottom'] <= 16 and t1['encima'] == 'el_total',
               {'total': t1, 'visible_hasta': vis})
            c = await pg.evaluate(CAMPO, '#bgA_casa')
            ok(R, f'{k}_campo_a_la_vista', bool(c) and bool(t1) and c['foco'] and c['top'] >= -0.5 and c['bottom'] <= t1['top'] + 0.5 and c['encima'] == 'el_campo',
               {'campo': c, 'total': t1})
            R[f'info_{k}_guardar_con_teclado'] = t1 and t1['guardar']
            await pg.evaluate("()=>document.getElementById('bgA_casa').select()")
            await pg.keyboard.type('350000'); await esperar(pg, 400)
            t2 = await pg.evaluate(TOTAL)
            ok(R, f'{k}_total_cambia_al_escribir', bool(t2) and t2['cifra'] == 850000 and t2['bottom'] <= vis + 1 and vis - t2['bottom'] <= 16 and t2['encima'] == 'el_total',
               {'antes': t1, 'despues': t2})
            await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 600)
            h2 = await leer(pg)
            ok(R, f'{k}_sin_teclado_vuelve', h2['abierta'] and cerca(h2['bottom'], H, 1), h2)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-c', caso)
