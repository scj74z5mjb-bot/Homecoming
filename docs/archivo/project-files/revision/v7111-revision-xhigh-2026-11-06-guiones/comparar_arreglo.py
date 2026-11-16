"""Revisión de los arreglos de la v7.111 (A1, spec 6bj.1). Los mismos 1,800 estados de tarjeta.py.
Pasada 1, versión revisada antes (b672fa5b): mi copia arreglada de minVsPlan (la de redondeo.py: con short la parte es dueMin, y lo pagado al céntimo) → V esperado.
Pasada 2, versión arreglada (V111=…): mide la tarjeta y la hoja con MEAS de tarjeta.py y comprueba:
  a1 minVsPlan() nuevo = mi copia, en todos      a2 ningún ahorro < 0      a3 «solo el mínimo» nunca termina antes que tu plan con una sola deuda
  a4 qué estados cambian contra b672fa5b (solo los que mi copia cambió)  + las comprobaciones t0–t9 de tarjeta.py (tarjeta = hoja, cuenta propia, etc.)
Uso: V111=<app arreglada> V110=<app b672fa5b> python comparar_arreglo.py ESTADOS.json SALIDA.json"""
import asyncio, json, sys, time
from playwright.async_api import async_playwright
from base import *
from tarjeta import MEAS, Med, revisar

COPIA = r"""()=>{const a=f5Base.toString(),m=minVsPlan.toString();
 if(!window.__mvpC){const b=a.replace('sp.short?0:','sp.short?dueMin(d):').replace('own=Math.round(monthRegular(d).reduce((t,p)=>t+(+p.total||0),0))','own=cents(monthRegular(d).reduce((t,p)=>t+(+p.total||0),0))');
  if(b===a)return {err:1};window.__fC=eval('('+b.replace(/^function f5Base/,'function')+')');
  window.__mvpC=eval('('+m.replace('E=Q.q?Q.E:ds','E=Q.q?__fC(ds,S.budget,S.method):ds').replace(/^function minVsPlan/,'function')+')');}
 return {V0:minVsPlan(),VC:__mvpC()};}"""


async def pasada(br, url, E, js):
    out = [None] * len(E)

    async def w(ix):
        ctx, pg, e = await abrir(br, url)
        for i in ix:
            await cargar(pg, E[i]['S'], E[i]['hoy'])
            out[i] = await pg.evaluate(js)
        await ctx.close()
    await asyncio.gather(*[w(list(range(j, len(E), 3))) for j in range(3)])
    return out


async def main():
    E = json.load(open(sys.argv[1])); outp = sys.argv[2]
    t0 = time.time()
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        A = await pasada(br, servir(V110), E, COPIA)
        B = await pasada(br, servir(V111), E, MEAS)
        await br.close()
    M = Med(); cat = {}
    for i, o in enumerate(E):
        b = B[i]; b['k'], b['m'], b['hoy'] = o['k'], o['m'], o['hoy']
        revisar(M, b, cat)
        ej = {'i': i, 'k': o['k'], 'hoy': o['hoy']}
        if 'err' in A[i]: M.ver('copia', False, ej); continue
        nz = lambda v: None if v is None else ({'never': v['never']} if v.get('never') else {k: v[k] for k in ('A', 'B', 'save', 'mA', 'mB', 'later')})   # MEAS guarda «no termina» con A…later en null
        V, VC, V0 = nz(b['fn']['V']), nz(A[i]['VC']), nz(A[i]['V0'])
        M.ver('a1 minVsPlan nuevo = mi copia arreglada', V == VC, {**ej, 'nuevo': V, 'copia': VC})
        if V and not V.get('never'):
            M.ver('a2 ningún ahorro < 0', V['save'] >= 0, {**ej, 'V': V})
            if len([d for d in o['S']['debts'] if d['balance'] > .005]) == 1:
                M.ver('a3 una deuda: «solo el mínimo» no termina antes que tu plan', V['mB'] >= V['mA'], {**ej, 'V': V})
        M.ver('a4 cambia contra b672fa5b solo donde cambió mi copia', (V != V0) == (VC != V0), {**ej, 'nuevo': V, 'antes': V0, 'copia': VC})
        if V != V0: cat['cambia contra b672fa5b'] = cat.get('cambia contra b672fa5b', 0) + 1
        if (b['card'] or {}).get('runs') != (o['card'] or {}).get('runs'): cat['fila de ahorro de la tarjeta cambia'] = cat.get('fila de ahorro de la tarjeta cambia', 0) + 1
    r = {'n': len(E), 'seg': round(time.time() - t0), 'casos': cat, 'f': M.f}
    json.dump(r, open(outp, 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({'n': len(E), 'seg': r['seg'], 'casos': cat}, ensure_ascii=False))
    for k, v in sorted(M.f.items()):
        print(f"{k:72s} {v['n']:5d}  fallan {v['fallan']}")
        for e in v['ejs'][:2]: print('     ', json.dumps(e, ensure_ascii=False)[:300])

if __name__ == '__main__':
    asyncio.run(main())
