"""v799/aw-b.py · spec 6aw.2 b y c, 6aw.5 b: con el teclado abierto, la hoja termina encima del teclado.

Desde el texto de 6aw (sin leer el código nuevo). El teclado es un visualViewport falso puesto antes de cargar la página (_v799.TECLADO_INIT):
un EventTarget con height, width, offsetTop 0, offsetLeft 0, scale y pageTop 0; abrir el teclado es poner height = innerHeight − teclado y
despachar 'resize'. Primero se toca el campo (foco) y después sube el teclado, como en el teléfono. Teclado de 378 px a 440 × 956 (el del spec),
336 a 390 × 844 y 260 a 320 × 568 (el spec no da número para esos dos).
En «Ya pagué», «Ya pagué» con «Cambiar intereses o fecha» abierto (foco en el campo que aparece), «Anotar un pago extra», «Gasto del año» y la
hoja de Casa del PRO:
  · ok_*_abajo_en_el_teclado     el borde de abajo de #sheet a H − teclado ± 1
  · ok_*_arriba_no_pasa_de_0     su borde de arriba ≥ 0
  · ok_*_boton_entero            el botón principal (primera fila .btnrow con un .btn que no es .soft) entero entre 0 y H − teclado, y lo que
                                 se ve en su centro es el botón (nada lo tapa)
  · ok_*_campo_a_la_vista        el campo con el foco sigue con el foco, entre 0 (y el borde de arriba de la hoja) y la fila del botón, sin tapar
  · ok_*_sin_teclado_vuelve      al quitar el teclado (height = innerHeight, 'resize'), la hoja termina otra vez abajo (H ± 1) y arriba donde estaba (± 1)
  · ok_*_zoom_no_mueve           con scale 2 (acercar con dos dedos: lo visible mide la mitad) y el foco en el campo, la hoja no se mueve (± 1)
  · ok_pantalla_deuda_*          6aw.2 c: una pantalla (la de una deuda) también termina encima del teclado, y al quitarlo vuelve
  · ok_*_corrido_100_*           a 390 y 440, con lo visible corrido (offsetTop 100, alto H − teclado): la hoja termina en 100 + alto ± 1, su borde de
                                 arriba no queda arriba de 100 y el botón principal entero entre 100 y 100 + alto («Ya pagué», «Anotar un pago extra», Casa)
  · ok_control_*                 el visualViewport falso está puesto, la hoja abre sin teclado de borde a borde abajo, el campo recibe el foco
A 320, 390 y 440, de día y de noche, ES y EN. Uso: python v799/aw-b.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (HOJAS, TECLADO, BOTON, CAMPO, nueva, leer, abrir_hoja, esperar, ok, combos, cerca, correr_uno)  # noqa: E402

CAMBIAR = """()=>{const k=Object.keys(I18N.es).find(x=>I18N.es[x]==='Cambiar intereses o fecha');if(!k)return 'sin_clave';const txt=t(k).trim();
  const b=[...document.querySelectorAll('#sheet button,#sheet [data-action],#sheet summary,#sheet a')].find(e=>e.textContent.trim().includes(txt)&&e.getBoundingClientRect().height>0);
  if(!b)return 'sin_boton:'+txt;b.click();return 'ok'}"""


async def medir(pg, R, t, W, H, kb, sel, es_pantalla=False):
    h0 = await leer(pg)
    ok(R, f'control_{t}_abre_sin_teclado_hasta_abajo', h0['abierta'] and cerca(h0['bottom'], H, 1) and h0['full'] == es_pantalla, h0)
    if not await pg.locator(sel).count():
        ok(R, f'control_{t}_hay_campo', False, {'campo': sel, 'hoja': h0}); return
    await pg.locator(sel).first.click(); await esperar(pg, 250)
    foco = await pg.evaluate(CAMPO, None)
    ok(R, f'control_{t}_campo_con_foco', bool(foco) and foco['id'] == (await pg.locator(sel).first.get_attribute('id')), foco)
    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
    h1 = await leer(pg)
    vis = H - kb
    ok(R, f'{t}_abajo_en_el_teclado', h1['abierta'] and cerca(h1['bottom'], vis, 1), {'esperado': vis, 'hoja': h1})
    ok(R, f'{t}_arriba_no_pasa_de_0', h1['top'] >= -0.5, h1)
    if not es_pantalla:
        bt = await pg.evaluate(BOTON)
        ok(R, f'{t}_boton_entero', bool(bt) and bt['top'] >= -0.5 and bt['bottom'] <= vis + 0.5 and bt['encima'] == 'el_boton', {'boton': bt, 'visible_hasta': vis})
        c = await pg.evaluate(CAMPO, None)
        arriba = max(0, h1['top'])
        ok(R, f'{t}_campo_a_la_vista', bool(c) and bool(bt) and c['foco'] and c['top'] >= arriba - 0.5 and c['bottom'] <= bt['fila_top'] + 0.5 and c['encima'] == 'el_campo',
           {'campo': c, 'boton': bt, 'hoja_top': h1['top']})
    await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 600)
    h2 = await leer(pg)
    ok(R, f'{t}_sin_teclado_vuelve', h2['abierta'] and cerca(h2['bottom'], H, 1) and cerca(h2['top'], h0['top'], 1), {'antes': h0, 'despues': h2})
    # acercar con dos dedos: nada se mueve
    await pg.locator(sel).first.click(); await esperar(pg, 200)
    h3a = await leer(pg)
    await pg.evaluate("()=>__zoom(2)"); await esperar(pg, 600)
    h3 = await leer(pg)
    ok(R, f'{t}_zoom_no_mueve', h3['abierta'] and cerca(h3['top'], h3a['top'], 1) and cerca(h3['bottom'], h3a['bottom'], 1), {'antes': h3a, 'con_zoom': h3})
    await pg.evaluate("()=>__zoom(1)"); await esperar(pg, 400)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")


async def medir_corrido(pg, R, t, H, kb, sel, off):
    await pg.locator(sel).first.click(); await esperar(pg, 250)
    await pg.evaluate("([px,o])=>__teclado(px,o)", [kb, off]); await esperar(pg, 600)
    h = await leer(pg); bt = await pg.evaluate(BOTON)
    arriba, abajo = off, off + (H - kb)
    ok(R, f'{t}_abajo_en_el_teclado', h['abierta'] and cerca(h['bottom'], abajo, 1), {'esperado': abajo, 'hoja': h, 'offsetTop': off})
    ok(R, f'{t}_arriba_a_la_vista', h['top'] >= arriba - 0.5, {'desde': arriba, 'hoja': h})
    ok(R, f'{t}_boton_entero', bool(bt) and bt['top'] >= arriba - 0.5 and bt['bottom'] <= abajo + 0.5, {'boton': bt, 'visible': [arriba, abajo]})
    await pg.evaluate("()=>__teclado(0)"); await esperar(pg, 500)
    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        kb = TECLADO[W]
        ctx, pg, errs = await nueva(b, W, H, tema, lang, teclado=True)
        try:
            ok(R, f'control_{k}_visualviewport_falso', await pg.evaluate("()=>!!window.__vv_falso&&__vv_falso()&&Math.abs(visualViewport.height-innerHeight)<1"))
            for nom, (js, sel, _m) in HOJAS.items():
                await abrir_hoja(pg, js)
                await medir(pg, R, f'{k}_{nom}', W, H, kb, sel)
            # «Ya pagué» con «Cambiar intereses o fecha» abierto; el foco en el campo de intereses
            await abrir_hoja(pg, HOJAS['ya_pague'][0])
            r = await pg.evaluate(CAMBIAR); await esperar(pg, 500)
            ok(R, f'control_{k}_cambiar_intereses_abre', r == 'ok' and await pg.locator('#pInt').is_visible(), r)
            await medir(pg, R, f'{k}_ya_pague_cambiar', W, H, kb, '#pInt')
            # lo visible corrido hacia abajo (offsetTop 100, como cuando Safari corre lo visible al tocar un campo): la hoja termina donde empieza
            # el teclado (offsetTop + alto) y el botón principal queda entero en [offsetTop, offsetTop + alto]
            if W in (390, 440):
                for nom in ('ya_pague', 'pago_extra', 'grupo_casa'):
                    js, sel, _m = HOJAS[nom]
                    await abrir_hoja(pg, js)
                    await medir_corrido(pg, R, f'{k}_{nom}_corrido_100', H, kb, sel, 100)
            # una pantalla con campos (6aw.2 c)
            await abrir_hoja(pg, "()=>{tab='debts';render(true);shDebt('d1')}")
            await medir(pg, R, f'{k}_pantalla_deuda', W, H, kb, '#dBal', es_pantalla=True)
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-b', caso)
