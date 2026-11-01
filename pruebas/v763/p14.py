"""p14 · P14 (LENGUAJE 16; spec propuesto 6m.6): en las hojas, el arte va chico y a la derecha, nunca en franja.

Qué mide: a 390×844 y 320×568, de día y de noche, en cada hoja de la lista (HOJAS de _v763.py menos el álbum) y en la hoja «Más» de Ajustes,
cada dibujo que se ve dentro de la hoja abierta (<img>, o un elemento con imagen url() de fondo):
  - chico: 128 px de ancho o menos y 100 de alto o menos;
  - nunca en franja: no ocupa el 60 % o más del ancho de la hoja con una forma de 1,8 veces más ancha que alta;
  - a la derecha: su centro está en la mitad derecha de la hoja.
Control: al menos 6 hojas traen dibujo (con EST, en la v7.62, nueve), y la hoja se abre.

Esto ya se cumple en la v7.62 (el plan, P14: «Es como en la v7.57… queda como regla con su prueba»). Que la prueba puede fallar se muestra con
una copia de la app con el arte de las hojas a lo ancho (ver el informe).

Supuestos (el plan no los fija):
  - «Chico» = el tamaño de hoy con margen (96 × 72 en la v7.62); el plan no da un número.
  - El álbum y la hoja de un sticker no se miden: los stickers son el contenido de esas hojas, no su arte. Un <svg> no cuenta como arte (el
    código no dibuja ilustraciones, regla 8: un svg es un gráfico, como la dona).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, HOJAS, VIS_JS, abrir_ajustes, abrir_hoja, cerrar_hoja, solo_este, tocar  # noqa: E402

ARTE_JS = "()=>{" + VIS_JS + """const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const sr=s.getBoundingClientRect();
 const L=[];for(const e of s.querySelectorAll('*')){if(!vis(e))continue;const img=e.tagName==='IMG'||/url\\(/.test(getComputedStyle(e).backgroundImage);if(!img)continue;
  const r=e.getBoundingClientRect();if(r.width<16||r.height<16)continue;L.push({ancho:Math.round(r.width),alto:Math.round(r.height),centro:Math.round((r.left+r.right)/2),
   franja:r.width>=0.6*sr.width&&r.width/r.height>=1.8,chico:r.width<=128&&r.height<=100,derecha:(r.left+r.right)/2>sr.left+sr.width/2})}
 return {hoja:Math.round(sr.width),arte:L,full:s.classList.contains('full')}}"""


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568)):
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema), tema=tema)
            con_arte = 0
            hojas = [h for h, _, _ in HOJAS if h != 'el_album']
            for h in hojas + ['ajustes_mas']:
                k = f'{W}_{tema}_{h}'
                if h == 'ajustes_mas':
                    await abrir_ajustes(pg); ok = await tocar(pg, '#view [data-action=more]')
                else:
                    ok = await abrir_hoja(pg, h)
                R[f'ok_control_{k}_abre'] = ok
                d = await pg.evaluate(ARTE_JS) if ok else None
                L = (d or {}).get('arte', [])
                if d and d.get('full'):
                    # v7.86 · spec 6af: en una pantalla completa el dibujo de arriba ya no se ve (Wilmer, tarjeta 1 nov 00:17:34Z)
                    R[f'info_{k}_pantalla_completa'] = True
                    R[f'ok_{k}_pantalla_completa_sin_arte'] = not L
                    L = []
                if L:
                    con_arte += 1
                    R[f'info_{k}'] = L
                    R[f'ok_{k}_arte_chico'] = all(a['chico'] for a in L)
                    R[f'ok_{k}_arte_sin_franja'] = all(not a['franja'] for a in L)
                    R[f'ok_{k}_arte_a_la_derecha'] = all(a['derecha'] for a in L)
                await cerrar_hoja(pg)
            R[f'info_{W}_{tema}_hojas_con_arte'] = con_arte
            R[f'ok_control_{W}_{tema}_hay_arte_en_3_hojas'] = con_arte >= 3   # v7.86 · 6af: antes 6; las pantallas completas ya no cuentan
            R[f'errores_{W}_{tema}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p14', caso)
