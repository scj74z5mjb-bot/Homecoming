"""q14 · 6m.5 b, c y d (LENGUAJE 5, 9 y 22; D026; P3 aprobado: «En la v7.64»): la dona de «Lo que debés, deuda por deuda».

Qué mide en la hoja (se abre con «Ver deuda por deuda» de Deudas), con EST (tres deudas: ₡310,000, ₡900,000 y ₡150,000), a 390 y 320 en español,
440×956 en inglés y 390 de noche:
  - 6m.5 c: no hay «Debés en total» (eb_total) arriba del título tot_title;
  - 6m.5 d: no está la fila «Total: {amount}» (tot_total);
  - el centro del aro dice el total (₡1,360,000), tot_center y «{hours} h de trabajo» (tot_center_h) con las horas de todo: 1,360,000 ÷
    (900,000 ÷ 173) = 261;
  - 6m.5 b: el aro mide entre el 62 % y el 82 % («cerca del 72 %») del ancho de la pantalla o del contenido de la hoja; los % de los pedazos
    van afuera del aro (el centro de cada «NN%» está más lejos del centro que el borde de afuera del aro);
  - tocar un pedazo (no el más grande) cambia el centro a esa deuda: «{pct} de lo que debés» (tot_center_pct) con su % (resto mayor, como la
    tabla: 23 %, 66 %, 11 %) y «{hours} h de trabajo» con sus horas (59 o 60, 173, 29); tocarlo otra vez vuelve al total; tocar un pedazo y
    después el centro vuelve al total; tocar un pedazo y después fuera del aro (el título) vuelve al total.
Control: la hoja se abre, tiene un svg con trazos de color y al menos un «NN%».
Con la v7.63 falla: «DEBÉS EN TOTAL» va arriba del título, está la fila «Total: …», el centro no dice las horas y tocar el aro no hace nada.

Supuestos (el spec no los fija):
  - El aro son los trazos (circle o path con stroke y sin relleno) del svg más grande de la hoja; su borde de afuera es la mitad del ancho de la
    unión de sus cajas. Los pedazos se encuentran tocando puntos del aro (elementFromPoint) en la mitad de su grosor.
  - «El centro» = los textos cuyo centro está a menos de 0,6 radios del centro del aro.
  - {pct} se escribe «66%» (como la tabla de la hoja); las horas de una deuda pueden salir redondeadas sola (60) o repartidas por resto mayor (59).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, abierta, esperar, horas_de, horas_txt, js, money, solo_este, t, tocar_texto, tx  # noqa: E402

ARO_JS = r"""
const s=document.getElementById('sheet');const svgs=[...s.querySelectorAll('svg')].filter(vis).sort((a,b)=>{const p=a.getBoundingClientRect(),q=b.getBoundingClientRect();return q.width*q.height-p.width*p.height});
const g=svgs[0];if(!g)return null;const tr=[...g.querySelectorAll('circle,path,ellipse')].filter(x=>{const q=getComputedStyle(x);return q.stroke&&q.stroke!=='none'&&(q.fill==='none'||q.fill==='rgba(0, 0, 0, 0)')});
if(!tr.length)return {svg:true,trazos:0};const rs=tr.map(x=>x.getBoundingClientRect());const L=Math.min(...rs.map(r=>r.left)),T=Math.min(...rs.map(r=>r.top)),Rr=Math.max(...rs.map(r=>r.right)),B=Math.max(...rs.map(r=>r.bottom));
const cx=(L+Rr)/2,cy=(T+B)/2;const sw=parseFloat(getComputedStyle(tr[0]).strokeWidth)*(g.getBoundingClientRect().width/(g.viewBox&&g.viewBox.baseVal&&g.viewBox.baseVal.width||g.getBoundingClientRect().width));
const Rout=(Rr-L)/2+sw/2;const rmid=Rout-sw/2;
const body=document.getElementById('sheetBody')||s;const q=getComputedStyle(body);const cw=body.clientWidth-parseFloat(q.paddingLeft)-parseFloat(q.paddingRight);
const textos=[];const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let tn;while(tn=w.nextNode()){const v=n(tn.textContent);if(!v)continue;const p=tn.parentElement;if(!vis(p))continue;const rg=document.createRange();rg.selectNodeContents(tn);const r=rg.getBoundingClientRect();if(r.width<0.5)continue;
  textos.push({t:v,d:Math.hypot((r.left+r.right)/2-cx,(r.top+r.bottom)/2-cy)})}
const centro=textos.filter(x=>x.d<0.6*Rout).map(x=>x.t).join(' ');
const pcts=textos.filter(x=>/^(\d+ ?%|menos de 1 ?%|less than 1 ?%)$/.test(x.t)).map(x=>({t:x.t,afuera:x.d>Rout}));
const piezas=new Map();for(let a=0;a<360;a+=3){const rad=a*Math.PI/180;const x=cx+rmid*Math.sin(rad),y=cy-rmid*Math.cos(rad);const e=document.elementFromPoint(x,y);if(e&&tr.includes(e)){if(!piezas.has(e))piezas.set(e,[]);piezas.get(e).push([x,y])}}
const P=[...piezas.values()].map(v=>v[Math.floor(v.length/2)]).map((p,i)=>({p,n:[...piezas.values()][i].length})).sort((a,b)=>b.n-a.n);
return {svg:true,trazos:tr.length,centro,pcts,anchos:[(Rr-L+sw)/innerWidth,(Rr-L+sw)/cw],R:Rout,c:[cx,cy],piezas:P.map(x=>x.p)}"""


def lr(vals):
    tot = round(sum(vals)); r = [math.floor(v + 1e-9) for v in vals]; left = tot - sum(r)
    for i in sorted(range(len(vals)), key=lambda i: -(vals[i] - r[i])):
        if left > 0:
            r[i] += 1; left -= 1
    return r


async def aro(pg):
    return await pg.evaluate(js(ARO_JS))


async def caso(nueva):
    R = {}
    est0 = EST()
    deudas = sorted(est0['debts'], key=lambda d: -d['balance'])
    total = sum(d['balance'] for d in deudas)
    pcts = lr([d['balance'] / total * 100 for d in deudas])
    hl = lr([horas_de(d['balance'], est0) for d in deudas])
    pares = [(f'{p}%', {horas_txt(h), str(x)}) for p, h, x in zip(pcts, [horas_de(d['balance'], est0) for d in deudas], hl)]
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
        await a_pestana(pg, 'debts')
        await tocar_texto(pg, await t(pg, 'tot_open'), donde='view')
        R[f'ok_control_{k}_hoja'] = await abierta(pg)
        arriba = await pg.evaluate(js("const s=document.getElementById('sheet');const h=busca(s,arg[0],'igual')[0];if(!h)return null;const top=h.getBoundingClientRect().top;return busca(s,arg[1],'igual').filter(e=>e.getBoundingClientRect().bottom<=top+1).length"),
                                   [await t(pg, 'tot_title'), await t(pg, 'eb_total')])
        R[f'ok_control_{k}_titulo'] = arriba is not None
        R[f'ok_{k}_sin_debes_en_total_arriba_del_titulo'] = arriba == 0
        R[f'ok_{k}_sin_la_fila_total'] = not await pg.evaluate(js("return busca(document.getElementById('sheet'),arg,'contiene').length>0"), await t(pg, 'tot_total', amount=money(total)))
        a = await aro(pg)
        R[f'info_{k}_aro'] = a and {x: a.get(x) for x in ('trazos', 'centro', 'pcts', 'anchos', 'R')}
        R[f'ok_control_{k}_aro_con_trazos_y_porcentajes'] = bool(a and a.get('trazos') and a.get('pcts'))
        if not (a and a.get('trazos')):
            R[f'errores_{k}'] = errs; await ctx.close(); continue
        hrs_tot = tx(lang, 'tot_center_h', hours=horas_txt(horas_de(total, est0)))
        ctr_tot = await t(pg, 'tot_center')
        en_total = lambda c: money(total) in c and ctr_tot in c and hrs_tot in c
        R[f'ok_{k}_centro_dice_total_y_horas'] = en_total(a['centro'])
        R[f'ok_{k}_aro_cerca_del_72'] = any(0.62 <= x <= 0.82 for x in a['anchos'])
        R[f'ok_{k}_porcentajes_afuera'] = bool(a['pcts']) and all(x['afuera'] for x in a['pcts'])
        pz = a['piezas']
        R[f'ok_{k}_se_encuentran_los_pedazos'] = len(pz) >= 3
        if len(pz) >= 2:
            x, y = pz[1]
            async def centro():
                await esperar(pg, 500); return (await aro(pg))['centro']
            await pg.mouse.click(x, y); c1 = await centro()
            R[f'info_{k}_centro_con_pedazo'] = c1
            deuda_ok = any(tx(lang, 'tot_center_pct', pct=p) in c1 and any(tx(lang, 'tot_center_h', hours=h) in c1 for h in hs) for p, hs in pares)
            R[f'ok_{k}_tocar_un_pedazo_muestra_esa_deuda'] = deuda_ok and not en_total(c1)
            await pg.mouse.click(x, y); c2 = await centro()
            R[f'ok_{k}_tocar_otra_vez_vuelve_al_total'] = en_total(c2)
            await pg.mouse.click(x, y); await esperar(pg, 400); await pg.mouse.click(*a['c']); c3 = await centro()
            R[f'ok_{k}_tocar_el_centro_vuelve_al_total'] = en_total(c3)
            await pg.mouse.click(x, y); await esperar(pg, 400)
            await tocar_texto(pg, await t(pg, 'tot_title'), espera=500); c4 = await centro()
            R[f'ok_{k}_tocar_fuera_vuelve_al_total'] = en_total(c4)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q14', caso)
