"""v799/aw-b-quieto.py · spec 6aw.2 b (revisor 2, 4 nov): un aviso de visualViewport sin cambio de campo no mueve la hoja.

Desde el texto de 6aw.2 b: «Un aviso de visualViewport sin cambio de campo no mueve la hoja, para que la persona pueda subirla y ver otra
cosa». Teclado simulado como en aw-b. «Ya pagué» con «Cambiar intereses o fecha» abierto (así la hoja no cabe y se desliza por dentro), el foco en
el monto (#pTotal), teclado abierto. La persona sube la hoja con el dedo (#sheet.scrollTop baja 100 px, o hasta 0) y llega otro 'resize' del
visualViewport con el mismo alto (iOS los manda al mover lo visible o la barra de arriba del teclado):
  · ok_*_no_salta               el scrollTop de #sheet queda donde la persona lo dejó (± 2 px), 600 ms después del aviso, y después de un segundo aviso
  · ok_control_*                la hoja se desliza por dentro (scrollHeight > clientHeight + 100) y el scrollTop que se puso se quedó antes del aviso
A 390 × 844 y 440 × 956 (y 320 × 568), de día y de noche, ES y EN. Uso: python v799/aw-b-quieto.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (TECLADO, nueva, abrir_hoja, esperar, ok, correr_uno, TEMAS, IDIOMAS)  # noqa: E402

CAMBIAR = """()=>{const k=Object.keys(I18N.es).find(x=>I18N.es[x]==='Cambiar intereses o fecha');if(!k)return 'sin_clave';const txt=t(k).trim();
  const b=[...document.querySelectorAll('#sheet button,#sheet [data-action],#sheet summary,#sheet a')].find(e=>e.textContent.trim().includes(txt)&&e.getBoundingClientRect().height>0);
  if(!b)return 'sin_boton:'+txt;b.click();return 'ok'}"""
DESL = "()=>{const s=document.getElementById('sheet');return {st:Math.round(s.scrollTop),sh:s.scrollHeight,ch:s.clientHeight}}"


async def caso(b):
    R = {'errores': []}
    for W, H in ((320, 568), (390, 844), (440, 956)):
        for tema in TEMAS:
            for lang in IDIOMAS:
                k = f'{W}_{tema}_{lang}'
                kb = TECLADO[W]
                ctx, pg, errs = await nueva(b, W, H, tema, lang, teclado=True)
                try:
                    await abrir_hoja(pg, "()=>{tab='today';render(true);shPay('d1')}")
                    r = await pg.evaluate(CAMBIAR); await esperar(pg, 500)
                    await pg.click('#pTotal'); await esperar(pg, 250)
                    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 700)
                    d0 = await pg.evaluate(DESL)
                    ok(R, f'control_{k}_se_desliza', r == 'ok' and d0['sh'] > d0['ch'] + 100, {'cambiar': r, **d0})
                    # la persona la sube con el dedo: 100 px hacia arriba (o hasta 0); si ya estaba arriba, la baja 100
                    nuevo = d0['st'] - 100 if d0['st'] >= 100 else min(d0['st'] + 100, d0['sh'] - d0['ch'])
                    await pg.evaluate("(v)=>{document.getElementById('sheet').scrollTop=v}", nuevo); await esperar(pg, 300)
                    d1 = await pg.evaluate(DESL)
                    ok(R, f'control_{k}_se_movio_a_mano', abs(d1['st'] - nuevo) <= 2, {'pedido': nuevo, **d1})
                    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
                    d2 = await pg.evaluate(DESL)
                    await pg.evaluate("(px)=>__teclado(px)", kb); await esperar(pg, 600)
                    d3 = await pg.evaluate(DESL)
                    foco = await pg.evaluate("()=>document.activeElement&&document.activeElement.id")
                    ok(R, f'{k}_no_salta', abs(d2['st'] - d1['st']) <= 2 and abs(d3['st'] - d1['st']) <= 2 and foco == 'pTotal',
                       {'a_mano': d1['st'], 'tras_aviso': d2['st'], 'tras_otro_aviso': d3['st'], 'foco': foco, 'al_abrir': d0['st']})
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-b-quieto', caso)
