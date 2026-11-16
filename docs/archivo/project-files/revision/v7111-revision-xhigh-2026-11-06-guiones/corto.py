"""Revisión v7.111 · causa del ahorro negativo: cuando el presupuesto no cubre los mínimos de la BASE del mes (monthSplit da short),
f5Base toma TODO lo pagado este mes como «pagado de más» (over = own − 0) y lo quita de la base. Después «solo el mínimo» (minVsPlan) vuelve a pagar
el mínimo de este mes sobre esa base: el pago de este mes cuenta dos veces.
Prueba: en los mismos estados de tarjeta.py, minVsPlan tal cual contra una copia (__mvp2) donde solo «solo el mínimo» usa una base con
over = own − dueMin(base) cuando hay short (la parte de cada deuda es su mínimo). La fila de tu plan (A) no cambia.
También el caso al revés como control: la copia no cambia nada cuando no hay short.
Uso: python corto.py ESTADOS.json SALIDA.json"""
import asyncio, json, sys
from playwright.async_api import async_playwright
from base import *

JS = r"""()=>{
 if(!window.__mvp2){const a=f5Base.toString(),b=a.replace('sp.short?0:','sp.short?dueMin(d):');if(a===b)return {err:'f5Base'};
  window.__f5fix=eval('('+b.replace(/^function f5Base/,'function')+')');const m=minVsPlan.toString(),m2=m.replace('E=Q.q?Q.E:ds','E=Q.q?__f5fix(ds,S.budget,S.method):ds');if(m===m2)return {err:'minVsPlan'};
  window.__mvp2=eval('('+m2.replace(/^function minVsPlan/,'function')+')');}
 const ym=localISO().slice(0,7),B=monthBase(S.debts),sp=S.debts.length?monthSplit(B,bud1(B,S.budget,goneSum(S.debts,S.budget)),S.method,recInt(S.debts)):{short:false};
 const own=S.debts.map(d=>Math.round(monthRegular(d).reduce((t,p)=>t+(+p.total||0),0)));
 const V=minVsPlan(),V2=__mvp2();const P=plan();
 return {short:!!sp.short,pagos:own.some(x=>x>0),V,V2,ok:P.ok,mins:B.reduce((a,d)=>a+dueMin(d),0),budget:S.budget};}"""


async def main():
    E = json.load(open(sys.argv[1])); outp = sys.argv[2]
    url = servir(V111)
    res = [None] * len(E)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)

        async def w(ix):
            ctx, pg, e = await abrir(br, url)
            for i in ix:
                await cargar(pg, E[i]['S'], E[i]['hoy'])
                res[i] = await pg.evaluate(JS)
            await ctx.close()
        await asyncio.gather(*[w(list(range(j, len(E), 3))) for j in range(3)])
        await br.close()
    c = {'estados': len(E), 'short con pagos este mes': 0, 'short sin pagos': 0, 'V cambia': 0, 'V cambia sin short': 0, 'B sube': 0, 'B baja': 0,
         'ahorro<0 antes': 0, 'ahorro<0 después': 0, 'mB<mA antes': 0, 'mB<mA después': 0, 'fila de la tarjeta cambia': 0, 'int_same aparece': 0, 'never cambia': 0}
    ej = []; dif = []
    for i, r in enumerate(res):
        if 'err' in r: print('ERR', r); return
        if r['short'] and r['pagos']: c['short con pagos este mes'] += 1
        elif r['short']: c['short sin pagos'] += 1
        V, V2 = r['V'], r['V2']
        if V and not V.get('never') and V['save'] < 0: c['ahorro<0 antes'] += 1
        if V2 and not V2.get('never') and V2['save'] < 0: c['ahorro<0 después'] += 1
        if V and not V.get('never') and V['mB'] < V['mA']: c['mB<mA antes'] += 1
        if V2 and not V2.get('never') and V2['mB'] < V2['mA']: c['mB<mA después'] += 1
        if V != V2:
            c['V cambia'] += 1
            if not r['short']: c['V cambia sin short'] += 1
            if V and V2 and not V.get('never') and not V2.get('never'):
                d = V2['B'] - V['B']; dif.append(d)
                c['B sube' if d > 0 else 'B baja'] += 1 if d else 0
                card = lambda v: v['save'] if v['save'] > 0 else None
                if card(V) != card(V2): c['fila de la tarjeta cambia'] += 1
                if V2['save'] == 0 and V2['mA'] > 1 and V2['later'] and not (V['save'] == 0 and V['mA'] > 1 and V['later']): c['int_same aparece'] += 1
            else:
                c['never cambia'] += 1
            if len(ej) < 12: ej.append({'i': i, 'k': E[i]['k'], 'hoy': E[i]['hoy'], 'V': V, 'V2': V2, 'mins': r['mins'], 'budget': r['budget']})
    dif.sort()
    c['B: diferencias (mín, mediana, máx)'] = [dif[0], dif[len(dif) // 2], dif[-1]] if dif else None
    json.dump({'c': c, 'ej': ej, 'res': res}, open(outp, 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(c, ensure_ascii=False, indent=1))
    for e in ej[:8]: print(json.dumps(e, ensure_ascii=False)[:400])

if __name__ == '__main__':
    asyncio.run(main())
