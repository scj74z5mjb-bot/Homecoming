# O3 (9 oct) · medidas de los arreglos de los comentarios de Wilmer. Cada una falla con la maqueta de antes (se vio fallar) y pasa con la de ahora.
#  lista  · Deudas en lista: en un mismo bloque, la columna de montos del mismo ancho y terminando en la misma x (< 0,5 px), las barritas terminando en la misma x, y las filas con las mismas líneas de texto del mismo alto (< 1 px)
#  orden  · «Cuál va primero»: los dos botones del mismo ancho y alto (< 1 px), dentro de la pantalla y sin texto que se salga
#  runway · «Pagos anotados» (hoja de cada deuda): raya fina (--hair) arriba y abajo de la fila
#  leyenda· «Agregué a mi ahorro» tiene su leyenda, como «Usé mi ahorro»
#  meses  · Gastos del año: el mes de cada fila y de su hoja empieza con mayúscula
# Uso: APP=O python3 o3-medidas.py [lista|orden|runway|leyenda|meses ...]
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
SEL = [a for a in sys.argv[1:] if not a.startswith('-')] or ['lista', 'orden', 'runway', 'leyenda', 'meses']
ANCHOS = (320, 360, 384, 390, 414)
J_LISTA = """()=>{const o=[];document.querySelectorAll('#view .e3-deudas .lst').forEach((l,k)=>{const rows=[...l.querySelectorAll('.lrow')].filter(r=>!r.classList.contains('door-row'));if(rows.length<2)return;
 const lin=e=>{if(!e)return 0;const rg=document.createRange();rg.selectNodeContents(e);return new Set([...rg.getClientRects()].map(q=>Math.round(q.top))).size};
 const a=rows.map(r=>{const e=r.querySelector('.lamt');return e?e.getBoundingClientRect().right:null}).filter(x=>x!=null),b=rows.map(r=>{const e=r.querySelector('.lbar');return e?e.getBoundingClientRect().right:null}).filter(x=>x!=null),w=rows.filter(r=>!r.classList.contains('done')).map(r=>{const e=r.querySelector('.lamt');return e?e.getBoundingClientRect().width:null}).filter(x=>x!=null); /* O4 · W2 b (Wilmer, 10 oct): una deuda en cero ya no toma el ancho del monto más largo (así «Esta deuda ya está en cero.» cabe en una línea); el ancho se compara entre las que tienen saldo y el borde derecho, en todas */
 const g={};rows.forEach(r=>{const key=lin(r.querySelector('.ltt'))+'/'+lin(r.querySelector('.lt small'))+'/'+(r.querySelector('.lbar')?'b':'-');(g[key]=g[key]||[]).push(r.getBoundingClientRect().height)});
 const sp=x=>x.length?Math.max(...x)-Math.min(...x):0,alto=Math.max(...Object.values(g).map(sp));
 o.push({n:rows.length,alto:Math.round(alto*10)/10,monto:Math.round(sp(a)*10)/10,ancho:Math.round(sp(w)*10)/10,barra:Math.round(sp(b)*10)/10})});return o}"""
J_ORDEN = """()=>{const c=[...document.querySelectorAll('#view .chips.order .chip')];if(c.length!==2)return {n:c.length};const r=c.map(x=>x.getBoundingClientRect());
 return {n:2,dW:Math.round(Math.abs(r[0].width-r[1].width)*10)/10,dH:Math.round(Math.abs(r[0].height-r[1].height)*10)/10,fuera:r.some(x=>x.left<-.5||x.right>innerWidth+.5),corta:c.some(x=>x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+1),w:r.map(x=>Math.round(x.width))}}"""
J_RUN = """()=>{const rs=document.querySelectorAll('#sheet .runway'),e=rs[rs.length-1];if(!e)return {falta:true};const cs=getComputedStyle(e),hair=getComputedStyle(document.documentElement).getPropertyValue('--hair').trim();
 const t=document.createElement('i');t.style.color='var(--hair)';document.body.appendChild(t);const hc=getComputedStyle(t).color;t.remove();
 return {top:parseFloat(cs.borderTopWidth),bot:parseFloat(cs.borderBottomWidth),colT:cs.borderTopColor===hc,colB:cs.borderBottomColor===hc}}"""
async def main(b):
    fallas = []; casos = 0; cifras = {}
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
                async def js(code): return await pg.evaluate(code)
                if 'lista' in SEL:
                    for dem in ('base', 'tight', 'cuotas', 'split', 'house'):
                        await js(f"loadDemo('{dem}');S.name='Wilmer';S.toured=true;S.tips={{debts:1,progress:1,money:1}};S.lang='{lang}';save();dList=true;tab='debts';render()"); await pg.wait_for_timeout(500)
                        for x in await pg.evaluate(J_LISTA):
                            casos += 1; cifras.setdefault('lista', []).append(max(x['alto'], x['monto'], x['ancho'], x['barra']))
                            if x['alto'] >= 1 or x['monto'] >= .5 or x['ancho'] >= .5 or x['barra'] >= .5: fallas.append(f'lista {dem} {W}/{tema}/{lang}: {x}')
                    await js("dList=false")
                await js(f"loadDemo('base');S.name='Wilmer';S.toured=true;S.tips={{debts:1,progress:1,money:1}};S.lang='{lang}';save();dList=false;tab='debts';render()"); await pg.wait_for_timeout(500)
                if 'orden' in SEL:
                    x = await pg.evaluate(J_ORDEN); casos += 1; cifras.setdefault('orden', []).append(x.get('dW'))
                    if x.get('n') != 2 or x['dW'] >= 1 or x['dH'] >= 1 or x['fuera'] or x['corta']: fallas.append(f'orden {W}/{tema}/{lang}: {x}')
                if 'runway' in SEL:
                    await js("shHist(S.debts[0].id)"); await pg.wait_for_timeout(500)
                    x = await pg.evaluate(J_RUN); casos += 1; cifras.setdefault('runway', []).append((x.get('top'), x.get('bot')))
                    if x.get('falta') or x['top'] < 1 or x['bot'] < 1 or not (x['colT'] and x['colB']): fallas.append(f'runway {W}/{tema}/{lang}: {x}')
                    await js("closeSheet(true)")
                if 'leyenda' in SEL and W in (320, 390):
                    for k in ('add', 'use'):
                        await js(f"shFund('{k}')"); await pg.wait_for_timeout(350)
                        tx = await pg.evaluate("(document.querySelector('#sheet .hint')||{}).textContent||''"); casos += 1; cifras.setdefault('leyenda', []).append(len(tx))
                        if len(tx.strip()) < 5 or 'undefined' in tx: fallas.append(f'leyenda {k} {W}/{tema}/{lang}: {tx!r}')
                        await js("closeSheet(true)")
                if 'meses' in SEL and W == 390:
                    await js("tab='savings';render()"); await pg.wait_for_timeout(500)
                    ms = await pg.evaluate("[...document.querySelectorAll('#yearlyCard .row-btn .name small')].map(e=>e.textContent.trim()).filter(x=>x)"); casos += 1
                    mal = [m for m in ms if m[:1] != m[:1].upper() and m.lower() in (', '.join([])+[mm.lower() for mm in I18N[S.lang]['month_names'].split(',')] if False else [])]
                    ml = await pg.evaluate("t('month_names').split(',').map(m=>m.toLowerCase())")
                    mal = [m for m in ms if m.lower() in ml and m[:1] != m[:1].upper()]
                    cifras.setdefault('meses', []).append(ms)
                    if not any(m.lower() in ml for m in ms): fallas.append(f'meses {lang}: la lista no muestra ningún mes ({ms})')
                    if mal: fallas.append(f'meses {W}/{tema}/{lang}: minúscula en la lista {mal}')
                    await js("shYearlyView(S.yearly[0].id)"); await pg.wait_for_timeout(450)
                    v = await pg.evaluate("[...document.querySelectorAll('#sheet .mini')].filter(m=>/Mes|Month/.test(m.querySelector('.eyebrow').textContent)).map(m=>m.querySelector('.num').textContent.trim())"); casos += 1
                    cifras.setdefault('meses-hoja', []).append(v)
                    if not v or v[0][:1] != v[0][:1].upper(): fallas.append(f'meses hoja {W}/{tema}/{lang}: {v}')
                    await js("closeSheet(true)")
                if pg.errs: fallas.append(f'{W}/{tema}/{lang} errores: ' + ' | '.join(sorted(set(pg.errs))[:2]))
                await ctx.close()
    print('copia:', APP, '| casos:', casos, '| fallas:', len(fallas))
    for k, v in cifras.items(): print('  ', k, 'peor/valores:', (max(x for x in v if isinstance(x, (int, float))) if v and all(isinstance(x, (int, float)) for x in v) else str(v[:2])[:120]))
    for f in fallas[:14]: print('  FALLA', f)
    print('OK' if not fallas else 'FALLA')
    return not fallas
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
