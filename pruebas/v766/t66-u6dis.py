"""t66-u6dis · spec 6o.3 y la prueba 10 de U6: la pregunta de horas en pantalla, en español y en inglés, a 320, 360 y 390, de día y de noche.

Qué mide, con las tarjetas y con «Otro número» abierto:
  - sin desborde de lado (la página no es más ancha que la pantalla);
  - botones y tarjetas de 44 px de alto o más; las cuatro tarjetas en dos columnas del mismo ancho (±1 px) y «Otro número» del ancho de las dos;
  - ningún texto cortado (scrollWidth ≤ clientWidth + 1 en cada elemento con texto) y ninguna tarjeta fuera de la pantalla de lado;
  - el botón «Ver mis horas» se alcanza al bajar (después de scrollIntoView queda dentro de la pantalla).
Con la v7.65 falla: no hay pregunta de horas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import solo_este, hasta_horas, boton, U6, js, esperar  # noqa: E402

MEDIR = r"""
const V=document.getElementById('view');const W=innerWidth;
const cards=arg.frases.map(f=>{for(const b of V.querySelectorAll('button')){if(n(b.innerText).includes(f))return b}return null});
const otro=[...V.querySelectorAll('button')].find(b=>n(b.innerText)===arg.otro)||null;
const btns=[...V.querySelectorAll('button,input')].filter(vis);
const bajos=btns.filter(b=>b.getBoundingClientRect().height<44-.5&&!b.classList.contains('onb-back')).map(b=>n(b.innerText||b.id).slice(0,30)+' '+b.getBoundingClientRect().height.toFixed(1));
const cortados=[...V.querySelectorAll('*')].filter(e=>vis(e)&&e.children.length===0&&n(e.textContent)&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible').map(e=>n(e.textContent).slice(0,30));
const fuera=[...V.querySelectorAll('*')].filter(e=>vis(e)&&(e.getBoundingClientRect().right>W+.5||e.getBoundingClientRect().left<-.5)).map(e=>(e.id||e.tagName)+':'+n(e.textContent).slice(0,20));
const rc=cards.map(c=>c&&R(c));
let rejilla=cards.every(Boolean);
if(rejilla){const w=x=>x[2]-x[0];rejilla=Math.abs(w(rc[0])-w(rc[1]))<=1&&Math.abs(w(rc[2])-w(rc[3]))<=1&&Math.abs(rc[0][1]-rc[1][1])<=1&&Math.abs(rc[2][1]-rc[3][1])<=1&&rc[2][1]>=rc[0][3]-1;
  if(otro){const o=R(otro);rejilla=rejilla&&Math.abs(o[0]-rc[0][0])<=1&&Math.abs(o[2]-rc[1][2])<=1}}
// v8 (spec 6v8.1 fila 16, bienvenida en Vidrio, aprobada): las cuatro van en una lista, una debajo de otra, del mismo ancho, y «Otro número» al final del mismo ancho
if(document.documentElement.classList.contains('mq-corredor')&&cards.every(Boolean)){const w=x=>x[2]-x[0];rejilla=rc.every(x=>Math.abs(x[0]-rc[0][0])<=1&&Math.abs(w(x)-w(rc[0]))<=1)&&rc.every((x,i)=>!i||x[1]>=rc[i-1][3]-1);
  if(otro){const o=R(otro);rejilla=rejilla&&Math.abs(o[0]-rc[0][0])<=1&&Math.abs(w(o)-w(rc[0]))<=1&&o[1]>=rc[3][3]-1}
  /* y la lista va de borde a borde de su bloque (la maqueta aprobada): filas de ancho fijo dejan un hueco a la derecha */
  const g=cards[0].parentElement,gs=getComputedStyle(g),gw=g.getBoundingClientRect().width-parseFloat(gs.paddingLeft)-parseFloat(gs.paddingRight);rejilla=rejilla&&w(rc[0])>=gw-1}
const ver=[...V.querySelectorAll('button')].find(b=>n(b.innerText)===arg.ver);let alcanza=false;if(ver){ver.scrollIntoView({block:'center'});const r=ver.getBoundingClientRect();alcanza=r.top>=0&&r.bottom<=innerHeight;}
return {desborde:desbordaPagina(),bajos,cortados:cortados.slice(0,5),fuera:fuera.slice(0,5),rejilla,rc,alcanza,hay_otro:!!otro};
"""


async def caso(nueva):
    R = {}
    for L in ('es', 'en'):
        D = U6[L]
        frases = [D['ob_h_c20'], D['ob_h_c40'], D['ob_h_c48'], D['ob_h_c60']]
        ver = 'Ver mis horas' if L == 'es' else 'See my hours'
        for W, H in ((320, 568), (360, 740), (390, 844)):
            for tema in ('light', 'dark'):
                ctx, pg, errs = await nueva(W, H, tema=tema)
                await hasta_horas(pg, ingles=(L == 'en'))
                for modo in ('tarjetas', 'otro'):
                    if modo == 'otro':
                        await boton(pg, D['ob_h_other']); await esperar(pg, 250)
                    await pg.evaluate("()=>window.scrollTo(0,0)")
                    m = await pg.evaluate(js(MEDIR), {'frases': frases, 'otro': D['ob_h_other'], 'ver': ver})
                    k = f'{L}_{W}_{tema}_{modo}'
                    R[f'ok_{k}'] = (not m['desborde'] and not m['bajos'] and not m['cortados'] and not m['fuera'] and m['rejilla'] and m['alcanza'] and m['hay_otro'])
                    if not R[f'ok_{k}']:
                        R[f'info_{k}'] = m
                R[f'errores_{L}_{W}_{tema}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-u6dis', caso)
