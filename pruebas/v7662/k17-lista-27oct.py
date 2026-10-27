"""k17-lista-27oct · spec 6r.12 (v7.66.6; Wilmer, 27 oct 06:30:39Z, audio con capturas).

Qué mide, a 440 × 956, 390 × 844 y 320 × 568, de día y de noche, con los datos de ejemplo:
  a · en «Lo que debés, deuda por deuda» (shTotal), el punto de color de cada % queda a 14 px o más del borde de afuera del aro
      (antes, 9 px: «Está muy pegado»). Se mide del centro del aro al borde del punto, menos el radio de afuera.
  b · en la hoja de una deuda con pagos (shHist), «Pagos anotados» lleva raya abajo (borde de 1 px o más, color --hair) y la primera fila
      de pagos empieza debajo de esa raya.
  c · los títulos (h1 del paso «Deuda 4» de Armá tu plan) usan primero la letra «HC cifras», y esa letra existe en la hoja de estilos solo para
      los números 0–9 (unicode-range), en 400 y 700. El dibujo no se puede medir aquí: el contenedor no tiene Georgia ni Palatino.
Controles: hay % en el aro (2 o más), la hoja tiene pagos (1 o más filas), el título dice «Deuda 4».
Con la v7.66.5 (02cf5d9) falla a, b y c. Escrita por quien construye (regla 12): lo esperado sale del spec 6r.12.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402

PREP = "()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab='today';render()}"
ARO = r"""()=>{const s=document.querySelector('#sheet svg.ring');if(!s)return null;const c=s.querySelector('#ringC'),cx=+c.dataset.cx,cy=+c.dataset.cy,seg=s.querySelector('.ring-seg'),
 R=+seg.getAttribute('r'),sw=+seg.getAttribute('stroke-width'),ro=R+sw/2;
 return [...s.querySelectorAll('.ring-lab circle')].map(k=>{const x=+k.getAttribute('cx'),y=+k.getAttribute('cy'),r=+k.getAttribute('r');return Math.round((Math.hypot(x-cx,y-cy)-r-ro)*10)/10})}"""
RUNS = r"""()=>{const r=document.querySelector('#sheet .dh-runs'),f=document.querySelector('#dhList .row-btn');if(!r||!f)return null;const q=getComputedStyle(r),
 d=document.createElement('div');d.style.borderTop='1px solid var(--hair)';document.body.appendChild(d);const hair=getComputedStyle(d).borderTopColor;d.remove();
 return {ancho:parseFloat(q.borderBottomWidth),estilo:q.borderBottomStyle,color_hair:q.borderBottomColor===hair,abajo:r.getBoundingClientRect().bottom,fila:f.getBoundingClientRect().top}}"""
LETRA = r"""()=>{const h=document.querySelector('.onb-q');const caras=[];for(const ss of document.styleSheets){let rs;try{rs=ss.cssRules}catch(e){continue}
 for(const x of rs)if(x instanceof CSSFontFaceRule&&/HC cifras/.test(x.style.getPropertyValue('font-family')))caras.push({peso:x.style.getPropertyValue('font-weight'),rango:x.style.getPropertyValue('unicode-range')})}
 return {titulo:h?h.textContent:'',familia:h?getComputedStyle(h).fontFamily:'',caras}}"""


async def caso(nueva):
    R = {}
    for W, H in ((440, 956), (390, 844), (320, 568)):
        for tema in ('light', 'dark'):
            k = f'{W}x{H}_{tema}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
            await pg.evaluate(PREP); await esperar(pg, 600)
            await pg.evaluate("()=>{tab='debts';render();shTotal()}"); await esperar(pg, 1800)
            d = await pg.evaluate(ARO)
            R[f'info_{k}_aro_px'] = d
            R[f'ok_control_{k}_hay_porcentajes'] = bool(d) and len(d) >= 2
            if d: R[f'ok_{k}_a_el_porcentaje_a_14_px_o_mas'] = min(d) >= 14
            await pg.evaluate("()=>{closeSheet()}"); await esperar(pg, 500)
            await pg.evaluate("()=>shHist('d1')"); await esperar(pg, 900)
            m = await pg.evaluate(RUNS)
            R[f'info_{k}_pagos_anotados'] = m
            R[f'ok_control_{k}_hay_pagos'] = m is not None
            if m: R[f'ok_{k}_b_raya_bajo_pagos_anotados'] = m['ancho'] >= 1 and m['estilo'] == 'solid' and m['color_hair'] and m['fila'] >= m['abajo'] - .5
            await pg.evaluate("()=>{closeSheet()}"); await esperar(pg, 500)
            await pg.evaluate("()=>{wizOpen()}"); await esperar(pg, 900)
            for _ in range(6):
                l = await pg.evaluate(LETRA)
                if 'Deuda' in l['titulo'] or 'Debt' in l['titulo']: break
                await pg.evaluate("()=>{const b=[...document.querySelectorAll('#view button')].find(b=>/Siguiente|Empezar|Seguir|Next/.test(b.textContent));b&&b.click()}"); await esperar(pg, 700)
            R[f'info_{k}_titulo'] = l
            R[f'ok_control_{k}_titulo_deuda_4'] = l['titulo'].strip() == 'Deuda 4'
            pesos = sorted(c['peso'] for c in l['caras'])
            R[f'ok_{k}_c_titulo_con_hc_cifras_primero'] = l['familia'].replace('"', "'").startswith("'HC cifras'")
            R[f'ok_{k}_c_hc_cifras_solo_numeros_400_y_700'] = pesos == ['400', '700'] and all(c['rango'].replace(' ', '').lower() in ('u+30-39', 'u+0030-0039') for c in l['caras'])
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k17-lista-27oct', caso)
