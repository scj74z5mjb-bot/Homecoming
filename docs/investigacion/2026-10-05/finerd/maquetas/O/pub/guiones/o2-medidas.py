# Medidas de los arreglos de la revisión (9 oct): 1 pagos alineados, 2 doble raya, 3 «faltan · fecha», 4 tamaño de «unos ₡». Cada una se vio fallar antes del arreglo.
# Uso: python o2-medidas.py [1 2 3 4]   (sin argumentos corre las cuatro). No lee ni imprime la línea const WEBP=.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
ANCHOS = (320, 360, 384, 390, 414)
J_PAY = """()=>{const s=$('sheet'),h=s.querySelector('h3').getBoundingClientRect(),ya=$('mYa')?$('mYa').getBoundingClientRect():null;let dl=0,dr=0,n=0;
for(const r of s.querySelectorAll('#payList .prow')){n++;const a=r.querySelector('.pnw').getBoundingClientRect(),m=r.querySelector('.pamt').getBoundingClientRect();dl=Math.max(dl,Math.abs(a.left-h.left));if(ya)dr=Math.max(dr,Math.abs(m.right-ya.right));}
return {n,dl:Math.round(dl*10)/10,dr:Math.round(dr*10)/10,sel:[...s.querySelectorAll('#payList .prow')].findIndex(r=>r.classList.contains('sel'))}}"""
J_RAYAS = """(sel)=>{const root=document.querySelector(sel);if(!root)return {no:sel};const L=[];for(const e of root.querySelectorAll('*')){const cs=getComputedStyle(e),b=e.getBoundingClientRect();if(b.width<50||b.height<1)continue;
for(const side of ['Top','Bottom']){const w=parseFloat(cs['border'+side+'Width']);if(w>0&&cs['border'+side+'Style']!=='none'&&cs['border'+side+'Color']!=='rgba(0, 0, 0, 0)')L.push({e,y:side==='Top'?b.top:b.bottom-1})}}
L.sort((a,b)=>a.y-b.y);let min=1e9,par=null;for(let i=1;i<L.length;i++){if(L[i].e===L[i-1].e)continue;const d=L[i].y-L[i-1].y;if(d<min){min=d;par=(L[i].e.className||L[i].e.tagName).toString().slice(0,30)}}
return {lineas:L.length,minGap:Math.round(min*10)/10,par}}"""
J_PUERTAS = """()=>{const out=[];for(const d of document.querySelectorAll('#view .doors .door')){const b=d.getBoundingClientRect();if(b.width<50)continue;const root=d.parentElement;let top=0;
const cs=getComputedStyle(d);const prev=d.previousElementSibling;const pb=prev?getComputedStyle(prev):null;
const tieneArriba=(parseFloat(cs.borderTopWidth)>0)||(prev?parseFloat(pb.borderBottomWidth)>0:parseFloat(getComputedStyle(root).borderTopWidth)>0);out.push(tieneArriba)}return {n:out.length,sinRaya:out.filter(x=>!x).length}}"""
J_FALTAN = """()=>{const c=$('goalMini');if(!c)return {no:1};const sb=c.querySelector('.sub'),cr=c.getBoundingClientRect();
const tw=document.createTreeWalker(sb,NodeFilter.SHOW_TEXT);const ch=[];let n;while(n=tw.nextNode()){for(let i=0;i<n.data.length;i++){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const q=r.getClientRects();if(!q.length)continue;ch.push({c:n.data[i],t:Math.round(q[0].top),r:q[0].right})}}
const vis=ch.filter(x=>x.c.trim());let cuelga=false;const k=vis.findIndex(x=>x.c==='\\u00b7');if(k>=0){if((k>0&&vis[k-1].t!==vis[k].t)||(k<vis.length-1&&vis[k+1].t!==vis[k].t)||k===0||k===vis.length-1)cuelga=true}
const lineas=new Set(vis.map(x=>x.t)).size;let fuera=false;for(const e of c.querySelectorAll('*')){const b=e.getBoundingClientRect();if(b.width&&b.right>cr.right+.5)fuera=true}
if(sb.scrollWidth>sb.clientWidth+1)fuera=true;return {txt:sb.innerText.replace(/\\s+/g,' '),lineas,punto:k>=0,cuelga,fuera,dos:!!c.querySelector('.px-mw.px-two')}}"""
J_TAM = """()=>{const o={};for(const id of ['wkMini','dayMini']){const c=$(id);if(!c){continue}const n=c.querySelector('.num'),cr=c.getBoundingClientRect();o[id]={fs:getComputedStyle(n).fontSize,txt:n.textContent,fuera:n.scrollWidth>n.clientWidth+1||n.getBoundingClientRect().right>cr.right+.5}}return o}"""

async def m1(b, res):
    peor = {'dl': 0, 'dr': 0}; casos = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for var in ('base', 'segunda', 'largo'):
                ctx, pg = await abrir(b, 'O', W, 844, tema); await ir(pg, 'savings', 400)
                if var == 'largo': await pg.evaluate("S.debts.forEach(d=>{d.name='Préstamo del banco para el carro de toda la familia grande'});save();render()")
                await pg.evaluate("MSEL=null;shMonth()"); await pg.wait_for_timeout(700)
                if var == 'segunda':
                    await pg.evaluate("{const p=monthPayments().filter(x=>!x.paid);if(p.length>1){pickRow(p[1].d.id)}}"); await pg.wait_for_timeout(300)
                r = await pg.evaluate(J_PAY); casos += 1
                if var == 'segunda' and r['sel'] != 1: res.setdefault('avisos', []).append(f'm1 {W}/{tema}: la segunda fila no quedó elegida (sel={r["sel"]})')
                peor['dl'] = max(peor['dl'], r['dl']); peor['dr'] = max(peor['dr'], r['dr'])
                if r['dl'] >= 1 or r['dr'] >= 1: res.setdefault('m1_fallos', []).append(f'{W}/{tema}/{var}: dl={r["dl"]} dr={r["dr"]}')
                res['errs'] = res.get('errs', []) + pg.errs; await ctx.close()
    res['m1'] = {'casos': casos, 'peor_nombre_izq': peor['dl'], 'peor_monto_der': peor['dr'], 'pasa': not res.get('m1_fallos')}

async def m2(b, res):
    mins = {'plata_tight': 1e9, 'progreso': 1e9}; sin = 0; puertas = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            ctx, pg = await abrir(b, 'O', W, 844, tema, extra="loadDemo('tight');S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()")
            await ir(pg, 'savings', 600); r = await pg.evaluate(J_RAYAS, '#payOrder'); mins['plata_tight'] = min(mins['plata_tight'], r['minGap']); res.setdefault('m2_det', {})[f'{W}/{tema}/plata'] = r
            q = await pg.evaluate(J_PUERTAS); sin += q['sinRaya']; puertas += q['n']
            await ir(pg, 'progress', 600); r = await pg.evaluate(J_RAYAS, '#paysCard'); mins['progreso'] = min(mins['progreso'], r['minGap']); res['m2_det'][f'{W}/{tema}/prog'] = r
            q = await pg.evaluate(J_PUERTAS); sin += q['sinRaya']; puertas += q['n']
            for tb in ('today', 'debts'):
                await ir(pg, tb, 500); q = await pg.evaluate(J_PUERTAS); sin += q['sinRaya']; puertas += q['n']
            await pg.evaluate("loadDemo('base');S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()")
            for tb in ('savings', 'progress'):
                await ir(pg, tb, 500); q = await pg.evaluate(J_PUERTAS); sin += q['sinRaya']; puertas += q['n']
            res['errs'] = res.get('errs', []) + pg.errs; await ctx.close()
    res['m2'] = {'min_gap_plata': mins['plata_tight'], 'min_gap_progreso': mins['progreso'], 'puertas_vistas': puertas, 'puertas_sin_raya_arriba': sin, 'pasa': mins['plata_tight'] >= 16 and mins['progreso'] >= 16 and sin == 0}

async def m3(b, res):
    fallos = []; modos = {}
    for lang in ('es', 'en'):
        for W in ANCHOS:
            for tema in ('light', 'dark'):
                ctx, pg = await abrir(b, 'O', W, 844, tema, lang); await ir(pg, 'savings', 500)
                for ej in ('base', 'tight'):
                    if ej == 'tight':
                        await pg.evaluate("loadDemo('tight');S.lang='%s';S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()" % lang); await ir(pg, 'savings', 500)
                    r = await pg.evaluate(J_FALTAN)
                    if r.get('no'): continue
                    modos[f'{lang}/{W}/{ej}'] = (r['lineas'], r['txt']) if tema == 'light' else modos.get(f'{lang}/{W}/{ej}')
                    if r['cuelga'] or r['fuera']: fallos.append(f'{lang}/{W}/{tema}/{ej}: {r}')
                res['errs'] = res.get('errs', []) + pg.errs; await ctx.close()
    res['m3'] = {'modos(líneas,texto)': modos, 'fallos': fallos, 'pasa': not fallos}

async def m4(b, res):
    fallos = []; tam = {}
    for lang in ('es', 'en'):
        for W in ANCHOS:
            for tema in ('light', 'dark'):
                for sal in (None, 9000000, 60000000):
                    ex = '' if sal is None else f"S.salary={sal};save();render()"
                    ctx, pg = await abrir(b, 'O', W, 844, tema, lang, extra=ex); await ir(pg, 'savings', 500)
                    r = await pg.evaluate(J_TAM); wk = await pg.evaluate("weekAmount()")
                    k = f'{lang}/{W}/{tema}/sal={sal}'; tam[k] = {i: (v['txt'], v['fs']) for i, v in r.items()}; tam[k]['wk'] = round(wk)
                    for i, v in r.items():
                        if v['fuera']: fallos.append(f'{k}: {i} se sale: {v}')
                    if sal is None and 'wkMini' in r and 'dayMini' in r and r['wkMini']['fs'] != r['dayMini']['fs']: fallos.append(f'{k}: tamaños distintos {r["wkMini"]["fs"]} vs {r["dayMini"]["fs"]}')
                    res['errs'] = res.get('errs', []) + pg.errs; await ctx.close()
    res['m4'] = {'fallos': fallos, 'pasa': not fallos, 'muestra': {k: v for k, v in tam.items() if '/390/light' in k or '/320/light' in k}}

async def main(b):
    which = [a for a in sys.argv[1:] if a in '1234'] or ['1', '2', '3', '4']
    res = {}
    for w in which: await {'1': m1, '2': m2, '3': m3, '4': m4}[w](b, res)
    res['errs'] = sorted(set(res.get('errs', [])))[:5]
    print(json.dumps(res, ensure_ascii=False, indent=1)[:9000])
asyncio.run(con_navegador(main))
