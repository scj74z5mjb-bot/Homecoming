"""v799/aw-d-largo.py · spec 6aw.2 d (revisor 2, 4 nov): «Si el nombre no cabe (30 letras a 320), termina en «…» hasta que se toca».

Desde el texto de 6aw.2 d. A 320 × 568, de día y de noche, ES y EN: en «Cuánto va a cada grupo» se escribe un nombre de 30 letras en Casa y se
guarda («Guardar», como hoy); al volver a abrir, sin foco:
  · ok_*_termina_en_puntos     el campo tiene text-overflow «ellipsis» y el texto no cabe (scrollWidth > clientWidth: los «…» se ven)
  · ok_*_no_pasa_su_fila       el campo no es más ancho que su fila (el elemento que lo contiene) ni pasa el borde derecho de la hoja
  · ok_control_*               el nombre de 30 letras se guardó entero
Uso: python v799/aw-d-largo.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (nueva, abrir_hoja, esperar, ok, correr_uno, TEMAS, IDIOMAS)  # noqa: E402

ABRIR = "()=>{tab='savings';render(true);shBgSplit()}"
NOMBRE = 'Supermercado y feria del barri'   # 30 letras
MIDE = """()=>{const e=document.getElementById('bgN_casa');if(!e)return null;e.scrollIntoView({block:'center'});const q=getComputedStyle(e),r=e.getBoundingClientRect();
  const p=e.parentElement.getBoundingClientRect(),b=document.getElementById('sheetBody').getBoundingClientRect();
  return {valor:e.value,foco:document.activeElement===e,to:q.textOverflow,ov:q.overflowX,sw:e.scrollWidth,cw:e.clientWidth,
    left:r.left,right:r.right,ancho:r.width,fila:[p.left,p.right,p.width],fila_tag:e.parentElement.tagName+'.'+e.parentElement.className,hoja_der:b.right,W:innerWidth}}"""


async def caso(b):
    R = {'errores': []}
    assert len(NOMBRE) == 30
    for tema in TEMAS:
        for lang in IDIOMAS:
            k = f'320_{tema}_{lang}'
            ctx, pg, errs = await nueva(b, 320, 568, tema, lang)
            try:
                await abrir_hoja(pg, ABRIR)
                await pg.click('#bgN_casa'); await pg.evaluate("()=>document.getElementById('bgN_casa').select()")
                await pg.keyboard.type(NOMBRE); await esperar(pg, 150)
                await pg.click('#sheet [data-action=bg-save]'); await esperar(pg, 700)
                n = await pg.evaluate("()=>{const g=(S.pro.grp||[]).find(x=>x.id==='casa');return g?g.n:null}")
                ok(R, f'control_{k}_se_guardo', n == NOMBRE, n)
                await abrir_hoja(pg, ABRIR)
                await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 300)
                m = await pg.evaluate(MIDE); await esperar(pg, 150)
                m = await pg.evaluate(MIDE)
                ok(R, f'{k}_termina_en_puntos', bool(m) and m['valor'] == NOMBRE and not m['foco'] and m['to'] == 'ellipsis' and m['sw'] > m['cw'], m)
                ok(R, f'{k}_no_pasa_su_fila', bool(m) and m['left'] >= m['fila'][0] - 0.5 and m['right'] <= m['fila'][1] + 0.5 and m['right'] <= m['hoja_der'] + 0.5
                   and m['right'] <= m['W'], m)
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('aw-d-largo', caso)
