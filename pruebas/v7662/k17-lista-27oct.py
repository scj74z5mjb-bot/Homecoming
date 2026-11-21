"""k17-lista-27oct · spec 6r.12 (v7.66.6; Wilmer, 27 oct 06:30:39Z, audio con capturas).

Qué mide, a 440 × 956, 390 × 844 y 320 × 568, de día y de noche, con los datos de ejemplo:
  a · en «Lo que debés, deuda por deuda» (shTotal), cada etiqueta (el punto de color y el número) queda a 15 px o más del borde de afuera del aro
      a 440 (el código pide 17 en el radio; en diagonal mide algo menos) y a 8 px o más en pantallas más angostas, donde no cabe más sin achicar el aro; y ninguna etiqueta pasa el
      margen de 16 px de la hoja (≥ 15.5 px de cada borde). Antes, 9 px estimados y ~2 px reales a la izquierda: «Está muy pegado». Se mide lo más cerca del centro que llega el punto o la caja del número, menos el radio de afuera.
      Mide las dos formas: a la derecha el punto va pegado al aro; a la izquierda, el número (revisor, 27 oct: medir solo el punto dejaba pasar
      un arreglo hecho solo a la derecha).
  b · (v7.101, 6ba.8 1 y 6ba.9 2: «Pagos anotados» es una fila .runway del historial y no la línea .dh-runs de antes; se la busca por su rótulo t('pay_count')) en la hoja de una deuda con pagos (shHist), «Pagos anotados» lleva raya abajo (borde de 1 px o más, color --hair) y la primera fila
      de pagos empieza debajo de esa raya.
  c · los títulos (h1 del paso «Deuda 4» de Armá tu plan) usan primero la letra «HC cifras», y esa letra existe en la hoja de estilos solo para
      los números 0–9 (unicode-range), en 400 y 700. El dibujo no se puede medir aquí: el contenedor no tiene Georgia ni Palatino.
  d · en «Pagos de este mes» (shMonth) con 10 deudas: entre dos filas va una raya de 1 px color --hair dentro del hueco entre ellas y alineada
      con el texto (12 px); ninguna arriba de la primera; la fila elegida no lleva raya arriba ni abajo (6p.9: nunca dos rayas seguidas).
      Se mide con la primera fila elegida (la de siempre) y otra vez con una del medio elegida.
Controles: hay % en el aro (2 o más), la hoja tiene pagos (1 o más filas), el título dice «Deuda 4», hay 10 filas en «Pagos de este mes».
Con la v7.66.5 (02cf5d9) falla a, b, c y d; con b95e6f2 falla a y c; con 20745ba falla a (el número de la izquierda a 10 px) y d; con un arreglo solo a la derecha falla a. Escrita por quien construye (regla 12): lo esperado sale del spec 6r.12.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402

PREP = "()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab='today';render()}"
ARO = r"""()=>{const s=document.querySelector('#sheet svg.ring');if(!s)return null;const c=s.querySelector('#ringC'),cx=+c.dataset.cx,cy=+c.dataset.cy,seg=s.querySelector('.ring-seg'),
 R=+seg.getAttribute('r'),sw=+seg.getAttribute('stroke-width'),ro=R+sw/2;
 const cerca=b=>{const nx=Math.max(b.x,Math.min(cx,b.x+b.width)),ny=Math.max(b.y,Math.min(cy,b.y+b.height));return Math.hypot(nx-cx,ny-cy)};
 return [...s.querySelectorAll('.ring-lab')].map(g=>{const k=g.querySelector('circle'),x=+k.getAttribute('cx'),y=+k.getAttribute('cy'),r=+k.getAttribute('r'),tb=g.querySelector('text').getBBox();
  return Math.round(Math.min(Math.hypot(x-cx,y-cy)-r,cerca(tb))*10)/10-Math.round(ro*10)/10})}"""
RUNS = r"""()=>{const r=[...document.querySelectorAll('#sheet .mx-runs .runway')].find(e=>e.firstElementChild.textContent.trim()===t('pay_count')),f=document.querySelector('#dhList .row-btn');if(!r||!f)return null;const q=getComputedStyle(r),
 d=document.createElement('div');d.style.borderTop='1px solid var(--hair)';document.body.appendChild(d);const hair=getComputedStyle(d).borderTopColor;d.remove();
 return {ancho:parseFloat(q.borderBottomWidth),estilo:q.borderBottomStyle,color_hair:q.borderBottomColor===hair,abajo:r.getBoundingClientRect().bottom,fila:f.getBoundingClientRect().top}}"""
LETRA = r"""()=>{const h=document.querySelector('.onb-q');const caras=[];for(const ss of document.styleSheets){let rs;try{rs=ss.cssRules}catch(e){continue}
 for(const x of rs)if(x instanceof CSSFontFaceRule&&/HC cifras/.test(x.style.getPropertyValue('font-family')))caras.push({peso:x.style.getPropertyValue('font-weight'),rango:x.style.getPropertyValue('unicode-range')})}
 return {titulo:h?h.textContent:'',familia:h?getComputedStyle(h).fontFamily:'',caras}}"""
RAYAS = r"""()=>{const rs=[...document.querySelectorAll('#payList .mp-row')];const d=document.createElement('div');d.style.background='var(--hair)';document.body.appendChild(d);
 const hair=getComputedStyle(d).backgroundColor;d.remove();
 return rs.map((r,i)=>{const q=getComputedStyle(r,'::before'),b=r.getBoundingClientRect(),bw=parseFloat(getComputedStyle(r).borderTopWidth),
  ve=q.display!=='none'&&q.content!=='none'&&q.content!=='normal'&&parseFloat(q.height)>0,y=b.top+bw+parseFloat(q.top),pb=i?rs[i-1].getBoundingClientRect().bottom:null,
  tx=r.querySelector('.mp-n').getBoundingClientRect().left;
  return {i,sel:r.classList.contains('sel'),antes_sel:i>0&&rs[i-1].classList.contains('sel'),ve,alto:parseFloat(q.height),hair:q.backgroundColor===hair,
   en_hueco:pb===null?null:(y>=pb-.01&&y+parseFloat(q.height)<=b.top+.01),izq:Math.round((b.left+parseFloat(getComputedStyle(r).borderLeftWidth)+parseFloat(q.left)-tx)*10)/10,
   ve_after:getComputedStyle(r,'::after').content!=='none'&&getComputedStyle(r,'::after').content!=='normal'}})}"""
DIEZ = """()=>{loadDemo('base');const N=['Tarjeta BAC','Préstamo del banco','Carro','Tarjeta Promerica','Préstamo Coopenae','Tarjeta Davivienda','Celular a cuotas','Préstamo del BN','Tarjeta Scotia','Refri a cuotas'];
 const base=S.debts[0];S.debts=N.map((n,i)=>Object.assign({},base,{id:'x'+i,name:n,balance:300000+i*150000,min:20000+i*7000,due:((i*3)%28)+1,type:n.startsWith('Préstamo')?'loan':(n.includes('cuotas')?'cuotas':'card'),apr:n.includes('cuotas')?0:24,ins:0,left:n.includes('cuotas')?6:undefined}));
 const hoy=localISO();S.payments=[0,1,2].map(i=>({id:'pp'+i,debt:'x'+i,date:hoy.slice(0,8)+String(Math.min(27,1+i*3)).padStart(2,'0'),total:20000+i*7000,interest:0,ins:0}));
 S.budget=S.debts.reduce((a,d)=>a+d.min,0)+50000;S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);render()}"""


def rayas_ok(lst):
    bien = True
    for f in lst:
        if f['ve_after']: bien = False
        quiere = f['i'] > 0 and not f['sel'] and not f['antes_sel']
        if quiere != f['ve']: bien = False
        if quiere and not (f['alto'] == 1 and f['hair'] and f['en_hueco'] and abs(f['izq']) <= 1): bien = False
    return bien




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
            if d: R[f'ok_{k}_a_el_porcentaje_lejos_del_aro'] = min(d) >= (15 if W == 440 else 8)
            bo = await pg.evaluate("()=>{const s=document.getElementById('sheet').getBoundingClientRect();return [...document.querySelectorAll('#sheet .ring-lab')].map(g=>{const b=g.getBoundingClientRect();return Math.min(b.left-s.left,s.right-b.right)})}")
            R[f'info_{k}_borde_px'] = bo
            R[f'ok_{k}_a_etiquetas_dentro_del_margen'] = bool(bo) and min(bo) >= 15.5
            await pg.evaluate("()=>{closeSheet()}"); await esperar(pg, 500)
            await pg.evaluate("()=>shHist('d1')"); await esperar(pg, 900)
            m = await pg.evaluate(RUNS)
            R[f'info_{k}_pagos_anotados'] = m
            R[f'ok_control_{k}_hay_pagos'] = m is not None
            if m: R[f'ok_{k}_b_raya_bajo_pagos_anotados'] = m['ancho'] >= 1 and m['estilo'] == 'solid' and m['color_hair'] and m['fila'] >= m['abajo'] - .5
            await pg.evaluate("()=>{closeSheet()}"); await esperar(pg, 500)
            await pg.evaluate(DIEZ); await esperar(pg, 400)
            await pg.evaluate("()=>{tab='today';render();shMonth()}"); await esperar(pg, 900)
            l1 = await pg.evaluate(RAYAS)
            R[f'info_{k}_rayas_mes'] = l1
            R[f'ok_control_{k}_diez_filas'] = len(l1) == 10
            R[f'ok_{k}_d_rayas_entre_filas'] = rayas_ok(l1)
            await pg.evaluate("()=>{const b=document.querySelectorAll('#payList .mp-row:not(.done) .mp-pick');b[3]&&b[3].click()}"); await esperar(pg, 400)
            l2 = await pg.evaluate(RAYAS)
            R[f'info_{k}_rayas_mes_otra'] = [f for f in l2 if f['sel'] or f['antes_sel']]
            R[f'ok_control_{k}_otra_elegida_en_medio'] = any(f['sel'] and 0 < f['i'] < 9 for f in l2)
            R[f'ok_{k}_d_rayas_con_otra_elegida'] = rayas_ok(l2)
            await pg.evaluate("()=>{closeSheet()}"); await esperar(pg, 500)
            await pg.evaluate(PREP); await esperar(pg, 600)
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
