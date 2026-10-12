# PF3 y PF4 dan los mismos montos que la P. Con los mismos datos, en la P (maq-P) y en cada variante (maq-PF):
#  · Tu plata: «Lo que te queda», las dos cajitas, cada monto de «Tu mes» (las filas de la P), el total y lo gastado debajo del total.
#  · La quincena: Entra, Sale, Queda y «Pasá…» de cada quincena (en la P, la tarjeta «Por quincena»; en la variante, la hoja del detalle)
#    y lo que la variante muestra sin tocar (las dos cajitas, la fila o la barra), que tiene que ser el «Queda» de la P.
#  · PF4 C: las filas cortas dicen lo mismo que las tarjetas de la P (el ahorro y lo de los gastos del año al mes).
# Datos: los 7 ejemplos (base, cards, small, house, tight, split, cuotas) con los gastos del «Ejemplo del PRO» y la quincena con 3 montos del 1 al 15 (la mitad, 48 % y 60 % de lo que llega),
# más el ejemplo base en dólares. Uso: python3 pf-montos.py [--romper]   --romper corre las variantes con la quincena repartida al revés (tiene que dar distinto).
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
G3 = "[{id:'a1',d:'2026-10-01',a:35000,g:'b',m:'SUPER EL EJEMPLO',k:'com'},{id:'a2',d:'2026-10-03',a:8000,g:'q',m:'SODA LA PRUEBA',k:'gus'},{id:'a3',d:'2026-10-05',a:12000,g:'q',m:'TIENDA INVENTADA',k:''}]"
DATOS = [(dm, f, cur) for dm in DEMOS for f in (0.5, 0.48, 0.6) for cur in ('₡',)] + [('base', 0.48, '$')]
LEER = """()=>{const T=e=>e?e.innerText.replace(/\\s+/g,' ').trim():null,q=s=>document.querySelector(s),Q=s=>[...document.querySelectorAll(s)];
  return {top:T(q('#moneyCard .big')),duo:Q('#mnDuo .num').map(T),mes:Q('#payOrder > .row-btn .amt').map(T),tot:T(q('#mnTot')),totbar:T(q('#payOrder .pp-tot small')),
    quin:Q('#ppQuin .pp-q').map(T),fund:T(q('#fundCard .big')),yr:T(q('#yearlyCard .body'))}}"""
async def cargar(pg, dm, f, cur):
    await pg.evaluate("""([dm,f,cur,g])=>{closeSheet(true);loadDemo(dm);S.cur=cur;S.pro={g:eval(g),q:{on:true,a:Math.round(S.salary*f)},k:{d:'2026-09-28',a:150000}};S.lang='es';save();setScr=null;tab='savings';render()}""", [dm, f, cur, G3])
    await pg.wait_for_timeout(350)
async def main(b):
    ctxP, P = await abrir(b, 'P', 390, 844, 'light')
    ref = {}
    for dm, f, cur in DATOS:
        await cargar(P, dm, f, cur); ref[(dm, f, cur)] = await P.evaluate(LEER)
    VS = ['pf3-a', 'pf3-b', 'pf3-c', 'pf4-a', 'pf4-b', 'pf4-c']
    dist = []; n = 0; errs = list(P.errs)
    for k in VS:
        ctx, pg = await abrir(b, 'PF', 390, 844, 'light', v=VARS[k])
        if ROMPER: await pg.evaluate("ppQuin=(f=>()=>{const r=f();return r&&Object.assign({},r,{sA:r.sB,sB:r.sA,qA:r.a-r.sB,qB:r.b-r.sA})})(ppQuin)")
        for dm, f, cur in DATOS:
            await cargar(pg, dm, f, cur); r = await pg.evaluate(LEER); R = ref[(dm, f, cur)]; n += 1
            for c in ('top', 'duo', 'mes', 'tot', 'totbar'):
                if r[c] != R[c]: dist.append((k, dm, f, cur, c, r[c], R[c]))
            # la quincena: el detalle tiene que ser la tarjeta de la P, bloque por bloque
            hay = await pg.evaluate("!!ppQuin()")
            if hay:
                await pg.evaluate("shPfQuin()"); await pg.wait_for_timeout(250)
                det = await pg.evaluate("[...document.querySelectorAll('#sheet .pp-q')].map(e=>e.innerText.replace(/\\s+/g,' ').trim())")
                await pg.evaluate("closeSheet(true)")
                if det != R['quin']: dist.append((k, dm, f, cur, 'detalle de la quincena', det, R['quin']))
                # lo que se ve sin tocar: el «Queda» de la P
                qued = [re.search(r'Queda (\S+)', x).group(1) for x in R['quin']]
                vis = await pg.evaluate("""()=>{const T=e=>e?e.innerText.replace(/\\s+/g,' ').trim():'';const a=[...document.querySelectorAll('#pfQ1 .num,#pfQ2 .num')].map(T);
                    if(a.length)return a;const r=document.querySelector('#payOrder .pf-mes [data-action=pf-q] small');if(r)return T(r).split(/ y /);return [...document.querySelectorAll('#pfQuin .pf-qt strong')].map(e=>T(e).replace(/^queda /,''))}""")
                if vis != qued: dist.append((k, dm, f, cur, 'quincena a la vista', vis, qued))
                mv = [re.search(r'(Pasá .*quincena\.)', x).group(1) for x in R['quin'] if 'Pasá' in x]
                vmv = await pg.evaluate("[...document.querySelectorAll('#pfQuin .pf-mv')].map(e=>e.innerText.trim())")
                if k in ('pf3-a', 'pf3-c', 'pf4-a') and vmv != mv: dist.append((k, dm, f, cur, 'Pasá…', vmv, mv))
            elif R['quin']: dist.append((k, dm, f, cur, 'la P tiene quincena y la variante no', None, R['quin']))
            if k == 'pf4-c':
                s = await pg.evaluate("[...document.querySelectorAll('#pfShort .door .val')].map(e=>e.innerText.trim())")
                ym = re.search(r'Apartá (\S+) al mes', R['yr'] or ''); esp = [R['fund']] + ([ym.group(1) + ' al mes'] if ym else [])   # sin gastos del año, la fila no lleva monto
                if [x.replace(' ', ' ') for x in s] != esp: dist.append((k, dm, f, cur, 'filas cortas', s, esp))
        errs += pg.errs; await ctx.close()
    await ctxP.close()
    print('romper:', ROMPER, '| variantes:', len(VS), '| comparaciones (variante × datos):', n, '| distintas:', len(dist), '| errores de consola:', errs[:3] or 'ninguno')
    for d in dist[:10]: print('  ', json.dumps(d, ensure_ascii=False)[:300])
    ok = (not dist and not errs) if not ROMPER else len(dist) > 0
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
