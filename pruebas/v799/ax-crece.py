"""v799/ax-crece.py · spec 6ax y el arreglo del revisor 2 (6aw.2 d, «Arreglo que va con esto», 4 nov): si el texto de la bienvenida crece
después de medir, no se corta la primera línea por arriba, y la escena se vuelve a medir.

Desde el texto del spec: «Si el texto crecía después (por ejemplo, cuando la letra del teléfono llega tarde), se cortaba la primera línea por
arriba … Ahora el texto se centra con margen automático, así que si crece se corta abajo y no arriba, y un ResizeObserver vuelve a medir la
escena cuando el texto cambia de alto». Página nueva (la bienvenida, paso 0), a 440 × 956, 390 × 844 y 375 × 812, de día y de noche, ES y EN.
Cuando se asienta (2,5 s), se le agregan 30 px arriba a .lead (padding-top, con un <style> de la prueba) y se esperan 500 ms:
  · ok_*_h1_no_se_corta_arriba   el borde de arriba del h1 de .bz-texto queda en el de .bz-calle o más abajo (antes y después de crecer)
  · ok_*_la_escena_se_volvio_a_medir   500 ms después, .bz-escena ya bajó (1 px o más) y mide lo mismo (± 1 px) que si se la mide otra vez con
                                 bzMide() (6ax: «la escena toma el alto que queda (6p Q, bzMide)»). Con la letra del contenedor baja lo que creció
                                 el texto (30 px); con la letra angosta a 440, donde quedaba holgura debajo del texto, baja menos (5 px), y está bien:
                                 se anota en info_*_se_achico_menos_que_el_texto. En e2f8e539 no baja nada (336 → 336 a 375).
  · ok_control_*                 es la bienvenida; .bz-texto creció de verdad (25 px o más); sin crecer, el h1 no se corta
Uso: python v799/ax-crece.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (TEMAS, esperar, ok, correr_uno)  # noqa: E402
from _v790 import base_de, vigilar  # noqa: E402
from _v780 import RELOJ  # noqa: E402

TAM = [(440, 956), (390, 844), (375, 812)]
MIDE = """()=>{const q=s=>document.querySelector('#view '+s);const c=q('.bz-calle'),tx=q('.bz-texto'),h=q('.bz-texto h1'),e=q('.bz-escena');
  const R=x=>x?x.getBoundingClientRect():null;const rc=R(c),rt=R(tx),rh=R(h),re=R(e);
  return {onb:typeof onb==='function'?onb():null,paso:typeof onbStep!=='undefined'?onbStep:null,lang:S.lang,
    calle_top:rc&&rc.top,texto_alto:rt&&rt.height,h1_top:rh&&rh.top,escena_alto:re&&re.height,calle_st:c?c.scrollTop:null}}"""
CRECE = """()=>{const s=document.createElement('style');s.id='__v799crece';s.textContent='#view .bz-texto .lead{padding-top:30px!important}';document.head.appendChild(s)}"""


async def caso(b):
    R = {'errores': []}
    base = base_de(None)
    for W, H in TAM:
        for tema in TEMAS:
            for lang in ('es', 'en'):
                k = f'{W}_{tema}_{lang}'
                ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='es-CR',
                                          timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', color_scheme=tema)
                pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                try:
                    await pg.clock.set_fixed_time(RELOJ)
                    await pg.goto(base + '/index.html')
                    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                    if lang == 'en':
                        await esperar(pg, 800); await pg.click('#langPill')
                    await esperar(pg, 2500)
                    a = await pg.evaluate(MIDE)
                    ok(R, f'control_{k}_bienvenida', a['onb'] and a['paso'] == 0 and a['lang'] == lang and a['h1_top'] is not None and a['escena_alto'], a)
                    ok(R, f'control_{k}_h1_entero_antes', a['h1_top'] is not None and a['h1_top'] >= a['calle_top'] - 0.5, a)
                    await pg.evaluate(CRECE); await esperar(pg, 500)
                    d = await pg.evaluate(MIDE)
                    crecio = (d['texto_alto'] or 0) - (a['texto_alto'] or 0)
                    bajo = (a['escena_alto'] or 0) - (d['escena_alto'] or 0)
                    info = {'antes': a, 'despues': d, 'texto_crecio': round(crecio, 1), 'escena_bajo': round(bajo, 1)}
                    ok(R, f'control_{k}_el_texto_crecio', crecio >= 25, info)
                    ok(R, f'{k}_h1_no_se_corta_arriba', d['h1_top'] is not None and d['h1_top'] >= d['calle_top'] - 0.5, info)
                    # lo que la escena mediría si se midiera ahora (bzMide, la medida de 6p Q que nombra 6ax): tiene que ser lo que ya mide
                    re_ = await pg.evaluate("()=>{try{bzMide()}catch(e){return null}const e=document.querySelector('#view .bz-escena');return e?e.getBoundingClientRect().height:null}")
                    await esperar(pg, 200)
                    info['escena_medida_de_nuevo'] = re_
                    ok(R, f'{k}_la_escena_se_volvio_a_medir', re_ is not None and abs((d['escena_alto'] or 0) - re_) <= 1 and bajo >= 1, info)
                    if abs(bajo - crecio) > 6:
                        R[f'info_{k}_se_achico_menos_que_el_texto'] = info   # con holgura debajo del texto no hace falta achicarla todo (letra angosta a 440)
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('ax-crece', caso)
