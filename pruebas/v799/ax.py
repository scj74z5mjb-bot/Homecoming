"""v799/ax.py · spec 6ax: la bienvenida sin «Tu compañero financiero».

Desde el texto de 6ax (sin leer el código nuevo). Página nueva, sin datos (la bienvenida, paso 0), a 320 × 568, 390 × 844 y 440 × 956,
de día y de noche (prefers-color-scheme; se comprueba con isDark()), en español y en inglés (#langPill, como v772test):
  · ok_*_sin_eyebrow            no hay .eyebrow dentro de .bz-texto
  · ok_*_sin_texto_viejo        ni «Tu compañero financiero» ni «Your financial companion» en lo que se ve (innerText de la página)
  · ok_*_titulo_primero         lo primero que se ve con texto en .bz-texto es el título (h1), el de I18N ob_h1
  · ok_*_empezar_entero         «Empezar» ([data-action=onb-next]) entero dentro de la pantalla y de lo que se ve de la calle, sin tapar
  · ok_sin_clave_ob_eyebrow     I18N.es y I18N.en no tienen ob_eyebrow
  · ok_control_*                es la bienvenida (paso 0, .bz-texto), el idioma y el tema son los pedidos
Uso: python v799/ax.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (TAMANOS, TEMAS, esperar, ok, correr_uno, CHROME)  # noqa: E402,F401
import _v799  # noqa: E402
from _v790 import base_de, vigilar  # noqa: E402
from _v780 import RELOJ  # noqa: E402

VIEJOS = ['Tu compañero financiero', 'Your financial companion']
LEE = """(viejos)=>{const tx=document.querySelector('#view .bz-texto');const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0};
  const txt=(document.body.innerText||'').replace(/[\\u00a0\\u202f]/g,' ');
  let primero=null;if(tx){const w=document.createTreeWalker(tx,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const el=n.parentElement;if(!vis(el))continue;
    primero={tag:el.tagName.toLowerCase(),dentro_de_h1:!!el.closest('h1'),texto:n.textContent.trim().slice(0,60)};break}}
  const b=document.querySelector('#view [data-action=onb-next]');let em=null;
  if(b){const r=b.getBoundingClientRect();const c=b.closest('.bz-calle');const cr=c?c.getBoundingClientRect():{top:0,bottom:innerHeight,left:0,right:innerWidth};
    const el=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
    em={top:Math.round(r.top*10)/10,bottom:Math.round(r.bottom*10)/10,left:Math.round(r.left*10)/10,right:Math.round(r.right*10)/10,texto:b.textContent.trim(),
      dentro:r.top>=-0.5&&r.bottom<=innerHeight+0.5&&r.left>=-0.5&&r.right<=innerWidth+0.5&&r.top>=cr.top-0.5&&r.bottom<=cr.bottom+0.5,encima:!!el&&(el===b||b.contains(el))}}
  return {onb:typeof onb==='function'?onb():null,paso:typeof onbStep!=='undefined'?onbStep:null,lang:S.lang,oscuro:typeof isDark==='function'?isDark():null,hay_texto:!!tx,
    eyebrows:tx?tx.querySelectorAll('.eyebrow').length:null,viejos:viejos.filter(v=>txt.includes(v)),primero,h1:t('ob_h1').trim(),empezar:em,t_start:t('ob_start').trim()}}"""


async def caso(b):
    R = {'errores': []}
    elegir = [x for x in os.environ.get('V799_COMBOS', '').split(',') if x]
    base = base_de(None)
    for W, H in TAMANOS:
        for tema in TEMAS:
            for lang in ('es', 'en'):
                k = f'{W}_{tema}_{lang}'
                if elegir and k not in elegir:
                    continue
                ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True, locale='es-CR',
                                          timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', color_scheme=tema)
                pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                try:
                    await pg.clock.set_fixed_time(RELOJ)
                    await pg.goto(base + '/index.html')
                    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg, 1200)
                    if lang == 'en':
                        await pg.click('#langPill'); await esperar(pg, 600)
                    e = await pg.evaluate(LEE, VIEJOS)
                    ok(R, f'control_{k}_bienvenida', e['onb'] and e['paso'] == 0 and e['hay_texto'] and e['lang'] == lang and e['oscuro'] == (tema == 'dark'), e)
                    ok(R, f'{k}_sin_eyebrow', e['eyebrows'] == 0, e['eyebrows'])
                    ok(R, f'{k}_sin_texto_viejo', not e['viejos'], e['viejos'])
                    ok(R, f'{k}_titulo_primero', bool(e['primero']) and e['primero']['dentro_de_h1'] and e['h1'].startswith(e['primero']['texto'][:10]), {'primero': e['primero'], 'h1': e['h1']})
                    ok(R, f'{k}_empezar_entero', bool(e['empezar']) and e['empezar']['dentro'] and e['empezar']['encima'] and e['empezar']['texto'] == e['t_start'], e['empezar'])
                    if k == '440_light_es' or (elegir and k == elegir[0]):
                        d = await pg.evaluate("()=>({es:Object.prototype.hasOwnProperty.call(I18N.es,'ob_eyebrow'),en:Object.prototype.hasOwnProperty.call(I18N.en,'ob_eyebrow'),"
                                              "h1:Object.prototype.hasOwnProperty.call(I18N.es,'ob_h1')&&Object.prototype.hasOwnProperty.call(I18N.en,'ob_h1')})")
                        ok(R, 'control_el_diccionario_se_lee', d['h1'], d)
                        ok(R, 'sin_clave_ob_eyebrow', not d['es'] and not d['en'], d)
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('ax', caso)
