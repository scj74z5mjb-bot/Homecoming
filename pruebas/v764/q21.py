"""q21 · L32 13b-a y 13b-b (O3c; O10 «A»; 6l S 4; PM15; C21): la tira de stickers de Progreso se desliza de lado con los 26.

Qué mide (390 de día y de noche, 320 y 375 en español, 375 y 440×956 en inglés; el ejemplo «base» de Ajustes a 390):
  - en la tarjeta de los stickers (título milestones) hay una tira que se desliza de lado (overflow-x auto o scroll, más ancha por dentro);
  - trae 26 stickers; primero los ganados, con el último ganado al final de ellos; después los que siguen (los dos primeros, los de hoy);
    después el resto de los no ganados que no son sorpresa; al final las 3 sorpresas sin ganar, sin nombre ni avance (sin su nombre y sin
    números fuera de «No. NN»);
  - al abrir se ven enteros los mismos tres que la v7.63 (EST: Primer ahorro, Una jornada completa, Un mes de ahorro; el ejemplo: Una semana de
    trabajo, Tres meses de ahorro, Un mes de trabajo), en ese orden, y nada más entero;
  - a 390 el cuarto asoma 10 px (±2) (lo que se ve de él dentro de la tira y de la pantalla); en los otros anchos se informa;
  - al abrir no hay animación: con movimiento, la posición de la tira no cambia en los primeros 700 ms después de tocar la pestaña;
  - la página no se mueve de lado: ni al abrir ni con la tira al final (window.scrollX 0 y nada más ancho que la pantalla);
  - el sticker que cae (un logro que se cumple y no estaba anotado: Primer ahorro) cae en una cajita que se ve entera.
Los ganados y los tres de hoy se escriben aquí desde una corrida de la v7.63 (19 oct, d36e0d2: achievements() y la tarjeta stkCard); los
nombres, también (ES y EN), para buscarlos por su texto.
Control: la tarjeta de los stickers se encuentra; en la v7.63 sus tres nombres son los de arriba (info_*_v763).
Con la v7.63 falla: no hay tira que se deslice (son tres stickers fijos).

Supuestos: cada sticker es un hijo de la tira (o de su único hijo); su nombre es el texto que trae; el que cae es el que tiene una animación
corriendo (getAnimations) o la clase «drop», como en la v7.63; «entero» = el 90 % de su ancho a la vista.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, cargar_ejemplo, esperar, js, solo_este, t  # noqa: E402

NOMBRES = {  # id: (es, en, sorpresa)
    'plan': ('Tu plan armado', 'Your plan built', 0), 'ess': ('Tus gastos en orden', 'Essentials in order', 0),
    'pay1': ('Primer pago anotado', 'First payment recorded', 0), 'ontime1': ('Un mes al día', 'One month on time', 0),
    'ontime2': ('Dos meses al día', 'Two months on time', 0), 'ontime3': ('Tres meses al día', 'Three months on time', 0),
    'ontime6': ('Medio año al día', 'Half a year on time', 0), 'ontime12': ('Un año al día', 'A year on time', 0),
    'fund0': ('Primer ahorro', 'First savings', 0), 'fund1': ('Un mes de ahorro', 'One month saved', 0),
    'fund2': ('Dos meses de ahorro', 'Two months saved', 0), 'fund3': ('Tres meses de ahorro', 'Three months saved', 0),
    'extra1': ('Primer pago extra', 'First extra payment', 0), 'extra5': ('Cinco pagos extra', 'Five extra payments', 0),
    'h8': ('Una jornada completa', 'A full day', 0), 'h40': ('Una semana de trabajo', 'A week of work', 0),
    'h173': ('Un mes de trabajo', 'A month of work', 0), 'h346': ('Dos meses', 'Two months', 0), 'h519': ('Un trimestre', 'A quarter', 0),
    'h1038': ('Medio año', 'Half a year', 0), 'h2076': ('Un año entero', 'A whole year', 0), 'debt1': ('Una deuda menos', 'One debt down', 0),
    'debtall': ('Llegaste a casa', 'You came home', 0), 's_early': ('Madrugador', 'Early bird', 1), 's_double': ('Dos de un solo', 'Two in one go', 1),
    's_dec': ('Diciembre con plan', 'December with a plan', 1)}
DATOS = {'est': {'ganados': ['plan', 'ess', 'pay1', 'fund0'], 'tres': ['fund0', 'h8', 'fund1']},
         'base': {'ganados': ['plan', 'ess', 'pay1', 'fund0', 'fund1', 'fund2', 'h8', 'h40'], 'tres': ['h40', 'fund3', 'h173']}}

TIRA_JS = r"""
const [titulo,nombres]=arg;const T=busca(view(),titulo,'igual')[0];const card=T&&tarjetaDe(T);if(!card)return {card:null};
const sc=[...card.querySelectorAll('*')].find(x=>{const q=getComputedStyle(x);return /(auto|scroll)/.test(q.overflowX)&&x.scrollWidth>x.clientWidth+1});
const vistaCard=[...card.querySelectorAll('figure,[data-action=stk-zoom]')].filter(vis).map(x=>n(x.closest('figure')?x.closest('figure').textContent:x.textContent).replace(/­/g,'')).slice(0,6);
if(!sc)return {card:R(card),tira:null,v763:vistaCard};
let box=sc;while([...box.children].filter(vis).length===1&&box.children[0].children.length)box=[...box.children].filter(vis)[0];
const its=[...box.children].filter(x=>x.getBoundingClientRect().width>0);const sr=sc.getBoundingClientRect();const L=Math.max(sr.left,0),Rr=Math.min(sr.right,innerWidth);
const quien=x=>{const s=n(x.textContent).replace(/­/g,'').toLocaleLowerCase();let best=null;for(const [id,nm] of nombres){const v=nm.toLocaleLowerCase();if(s.includes(v)&&(!best||v.length>best[1].length))best=[id,v]}return best?best[0]:null};
const out=its.map((x,i)=>{const r=x.getBoundingClientRect();const vis_=Math.max(0,Math.min(r.right,Rr)-Math.max(r.left,L));const s=n(x.textContent).replace(/­/g,'');
  return {i,id:quien(x),ancho:Math.round(r.width*10)/10,visto:Math.round(vis_*10)/10,entero:vis_>=0.9*r.width,resto_con_numeros:/\d/.test(s.replace(/homecoming/ig,'').replace(/No\.?\s*\d+/ig,'')),
    cae:x.classList.contains('drop')||!!x.querySelector('.drop')||(x.getAnimations?x.getAnimations({subtree:true}).some(a=>a.playState==='running'):false)}});
sc.setAttribute('data-q21','tira');
return {card:R(card),tira:R(sc),scrollLeft:sc.scrollLeft,max:sc.scrollWidth-sc.clientWidth,items:out}"""

PAGINA_JS = "return {sx:window.scrollX,ancho:desbordaPagina()}"


async def medir(pg, R, k, lang, W, cual):
    nombres = [[i, v[0 if lang == 'es' else 1]] for i, v in NOMBRES.items()]
    d = await pg.evaluate(js(TIRA_JS), [await t(pg, 'milestones'), nombres])
    R[f'ok_control_{k}_tarjeta_de_stickers'] = d.get('card') is not None
    R[f'info_{k}_v763'] = d.get('v763')
    R[f'ok_{k}_hay_tira_que_se_desliza'] = d.get('tira') is not None
    if not d.get('tira'):
        return d
    its = d['items']
    R[f'info_{k}_ids'] = [x['id'] for x in its]
    ids = [x['id'] for x in its]
    G, tres = DATOS[cual]['ganados'], DATOS[cual]['tres']
    ng = len(G)
    R[f'ok_{k}_26_stickers'] = len(its) == 26
    R[f'ok_{k}_primero_los_ganados'] = set(ids[:ng]) == set(G) and ids[ng - 1] == tres[0]
    R[f'ok_{k}_despues_los_dos_que_siguen'] = ids[ng:ng + 2] == tres[1:]
    resto = {i for i, v in NOMBRES.items() if not v[2]} - set(G) - set(tres)
    R[f'ok_{k}_despues_el_resto_sin_sorpresas'] = set(ids[ng + 2:23]) == resto
    sorpresas = its[23:]
    R[f'ok_{k}_al_final_tres_sorpresas_sin_nombre_ni_avance'] = len(sorpresas) == 3 and all(x['id'] is None and not x['resto_con_numeros'] for x in sorpresas)
    enteros = [x['id'] for x in its if x['entero']]
    R[f'info_{k}_enteros'] = enteros
    R[f'ok_{k}_al_abrir_los_tres_de_hoy'] = enteros == tres
    pos = next((j for j, x in enumerate(its) if x['id'] == tres[-1]), None)
    cuarto = its[pos + 1] if pos is not None and pos + 1 < len(its) else None
    R[f'info_{k}_cuarto_se_ve'] = cuarto and cuarto['visto']
    if W == 390:
        R[f'ok_{k}_el_cuarto_asoma_10'] = bool(cuarto) and 8 <= cuarto['visto'] <= 12
    p = await pg.evaluate(js(PAGINA_JS))
    R[f'ok_{k}_pagina_quieta_al_abrir'] = p['sx'] == 0 and not p['ancho']
    await pg.evaluate("()=>{const s=document.querySelector('[data-q21=tira]');s.scrollLeft=s.scrollWidth}"); await esperar(pg, 400)
    p = await pg.evaluate(js(PAGINA_JS))
    R[f'ok_{k}_pagina_quieta_con_la_tira_al_final'] = p['sx'] == 0 and not p['ancho']
    return d


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'es', 'light'),
                             (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
        await a_pestana(pg, 'progress')
        await medir(pg, R, k, lang, W, 'est')
        R[f'errores_{k}'] = errs; await ctx.close()
    k = '390_es_ejemplo_base'
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    await cargar_ejemplo(pg, 'base')
    await a_pestana(pg, 'progress')
    await medir(pg, R, k, 'es', 390, 'base')
    R[f'errores_{k}'] = errs; await ctx.close()
    # sin animación al abrir, y el sticker que cae (con movimiento)
    for W, H, lang in ((390, 844, 'es'), (320, 568, 'es')):
        k = f'{W}_{lang}_con_movimiento'
        est = EST(lang=lang, earned=['plan', 'ess', 'pay1'])
        ctx, pg, errs = await nueva(W=W, H=H, est=est, reducir=False)
        await a_pestana(pg, 'today')
        nombres = [[i, v[0 if lang == 'es' else 1]] for i, v in NOMBRES.items()]
        tit = await t(pg, 'milestones')
        m = await pg.evaluate(js(r"""
const [titulo]=arg;const find=()=>{const T=busca(view(),titulo,'igual')[0];const card=T&&tarjetaDe(T);if(!card)return null;return [...card.querySelectorAll('*')].find(x=>{const q=getComputedStyle(x);return /(auto|scroll)/.test(q.overflowX)&&x.scrollWidth>x.clientWidth+1})||null};
document.querySelector('.tabs [data-tab=progress]').click();const v=[];const t0=performance.now();
return new Promise(res=>{const f=()=>{const s=find();v.push(s?Math.round(s.scrollLeft):null);if(performance.now()-t0<700)requestAnimationFrame(f);else res(v)};requestAnimationFrame(f)})"""), [tit])
        vals = [x for x in m if x is not None]
        R[f'info_{k}_posiciones'] = sorted(set(vals)) if vals else None
        R[f'ok_{k}_sin_animacion_al_abrir'] = bool(vals) and len(set(vals)) == 1 and m[-1] is not None
        d = await pg.evaluate(js(TIRA_JS), [tit, nombres])
        cae = [x for x in (d.get('items') or []) if x['cae']]
        R[f'info_{k}_cae'] = cae
        R[f'ok_{k}_el_que_cae_se_ve'] = bool(cae) and all(x['entero'] for x in cae) and any(x['id'] == 'fund0' for x in cae)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q21', caso)
