import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
async def main():
    d=json.load(open('/mnt/project-files/app/intereses-muestra/numeros.json'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        for c in d['casos']:
            e=c['entrada'];a=c['salida']['anio'];k=c['salida']['comparacion']
            st={'debts':[dict(x,onb=False) for x in e['debts']],'budget':e['budget'],'method':e['method'],'payments':e['payments']}
            R=await correr_estado(pg,st,[])
            V=R['V'];Y=R['Y']
            ref={'anio':a['total'],'filas':[f['muestra'] for f in a['filas']],'A':k['plan']['intereses'],'mA':k['plan']['meses'],'B':k['minimo']['intereses'],'mB':k['minimo']['meses'],'save':k['ahorro'],'never':k['minimo']['no_termina']}
            app={'anio':Y['T'],'filas':[r['v'] for r in Y['rows']],'A':V and V.get('A'),'mA':V and V.get('mA'),'B':V and V.get('B'),'mB':V and V.get('mB'),'save':V and V.get('save'),'never':V and V.get('never')}
            diff={kk:(app[kk],ref[kk]) for kk in ref if app[kk]!=ref[kk]}
            print(c['caso'],'IGUAL' if not diff else 'DIFIERE',json.dumps(diff,ensure_ascii=False),'| V null' if V is None else '')
        print('errs',errs[:3])
        await b.close()
asyncio.run(main())
