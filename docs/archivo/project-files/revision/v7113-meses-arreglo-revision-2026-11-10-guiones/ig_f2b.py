"""Revisión 10 nov · F2b: en todos los estados de igual7112 (misma semilla), con la app nueva, cuando planEndQ va por el camino viejo,
compara mB con la regla por deuda: el mayor de (meses con solo el mínimo − 1 + 1 si esa deuda ya pagó este mes). Uso: python3 ig_f2b.py <pruebas>"""
import asyncio, json, os, sys, random
sys.path.insert(0, os.path.join(sys.argv[1], 'v7113'))
import igual7112 as I
from playwright.async_api import async_playwright
JS = r"""()=>{try{const mp=monthPayments(),P=plan();if(!P.ok)return {skip:'plan'};const Q=planEndQ(S.debts,S.budget,S.method,P,mp),V=minVsPlan();
 if(!V||V.never&&V.never.length)return {skip:'mvp'};
 const solo=S.debts.filter(d=>d.balance>.005).map(d=>{const r=simulate([{...d,xc:0}],dueMin(d),S.method,{soloMin:1});return [d.name,r.months,monthDone(d,mp)];});
 return {q:Q.q,sh:Q.sh,mA:V.mA,mB:V.mB,solo};}catch(e){return {err:e.message}}}"""
async def main():
    rng = random.Random(I.SEMILLA); F = I.fijos(); casos = list(F)
    for i in range(I.N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]; html = open(I.HTML, 'rb').read(); out = {'estados': 0, 'viejo': 0, 'q': 0, 'saltados': 0, 'dif': []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pg = await I.abrir(br, html, False, 'nueva', F0)
        for c in casos:
            nom, st, dia = c[0], c[1], c[2]
            await I.cargar(pg, st, dia, F0)
            r = await pg.evaluate(JS); out['estados'] += 1
            if 'skip' in r or 'err' in r: out['saltados'] += 1; continue
            if r['q']: out['q'] += 1; continue
            out['viejo'] += 1
            regla = max(m - 1 + (1 if dn else 0) for _, m, dn in r['solo'])
            if regla != r['mB']: out['dif'].append({'caso': nom, 'dia': dia, 'mB': r['mB'], 'regla': regla, 'sh': r['sh'], 'solo': r['solo']})
        await br.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
