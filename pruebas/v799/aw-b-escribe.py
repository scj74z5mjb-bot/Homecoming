"""v799/aw-b-escribe.py · spec 6aw.2 b (revisor 2, 4 nov): el campo con el foco vuelve a la vista al escribir.

Desde el texto de 6aw.2 b: «el campo con el foco queda a la vista, entre el título y esa fila: al abrir el teclado, al pasar a otro campo y al
escribir (si algo de arriba lo empujó, como el aviso de intereses en «Ya pagué»)». Teclado simulado como en aw-b. «Ya pagué» de un préstamo
(d2) con «Cambiar intereses o fecha» abierto, el foco en el campo de intereses (#pInt), y se escribe 25000:
  · ok_*_al_abrir_a_la_vista     con el teclado recién abierto, el campo entero entre el borde de arriba (0 y el de la hoja) y la fila del botón
  · ok_*_al_escribir_a_la_vista  después de escribir, igual: entero, arriba de la fila del botón pegada, y lo que se ve en su centro es el campo
  · ok_control_*                 la hoja termina encima del teclado y el botón principal se ve entero (lo de aw-b)
A 390 × 844 y 440 × 956, de día y de noche, ES y EN. Uso: python v799/aw-b-escribe.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (TECLADO, BOTON, CAMPO, nueva, leer, abrir_hoja, esperar, ok, cerca, correr_uno, TEMAS, IDIOMAS)  # noqa: E402

CAMBIAR = """()=>{const k=Object.keys(I18N.es).find(x=>I18N.es[x]==='Cambiar intereses o fecha');if(!k)return 'sin_clave';const txt=t(k).trim();
  const b=[...document.querySelectorAll('#sheet button,#sheet [data-action],#sheet summary,#sheet a')].find(e=>e.textContent.trim().includes(txt)&&e.getBoundingClientRect().height>0);
  if(!b)return 'sin_boton:'+txt;b.click();return 'ok'}"""


def a_la_vista(c, bt, h):
    return bool(c) and bool(bt) and c['foco'] and c['top'] >= max(0, h['top']) - 0.5 and c['bottom'] <= bt['fila_top'] + 0.5 and c['encima'] == 'el_campo'


async def caso(b):
    R = {'errores': []}
    for W, H in ((390, 844), (440, 956)):
        for tema in TEMAS:
            for lang in IDIOMAS:
                k = f'{W}_{tema}_{lang}'
                kb = TECLADO[W]; vis = H - kb
                ctx, pg, errs = await nueva(b, W, H, tema, lang, teclado=True)
                try:
                    await abrir_hoja(pg, "()=>{tab='today';render(true);shPay('d2')}")
                    r = await pg.evaluate(CAMBIAR); await esperar(pg, 500)
                    ok(R, f'control_{k}_cambiar_intereses_abre', r == 'ok' and await pg.locator('#pInt').is_visible(), r)
                    await pg.click('#pInt'); await esperar(pg, 250)
                    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
                    h1 = await leer(pg); bt = await pg.evaluate(BOTON); c = await pg.evaluate(CAMPO, '#pInt')
                    ok(R, f'control_{k}_hoja_encima_del_teclado', cerca(h1['bottom'], vis, 1) and bool(bt) and bt['bottom'] <= vis + 0.5 and bt['top'] >= -0.5, {'hoja': h1, 'boton': bt})
                    ok(R, f'{k}_al_abrir_a_la_vista', a_la_vista(c, bt, h1), {'campo': c, 'boton': bt, 'hoja': h1})
                    await pg.evaluate("()=>document.getElementById('pInt').select()")
                    await pg.keyboard.type('25000'); await esperar(pg, 700)
                    h2 = await leer(pg); bt2 = await pg.evaluate(BOTON); c2 = await pg.evaluate(CAMPO, '#pInt')
                    ok(R, f'{k}_al_escribir_a_la_vista', a_la_vista(c2, bt2, h2), {'campo': c2, 'boton': bt2, 'hoja': h2})
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-b-escribe', caso)
