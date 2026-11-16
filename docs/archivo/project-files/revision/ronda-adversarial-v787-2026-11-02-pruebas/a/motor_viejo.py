"""Area 1 · deudas viejas o rotas guardadas en el teléfono (sin apr, apr null/texto, sin ins, sin type, min texto): ¿el motor y la pantalla aguantan?
Se carga cada estado recargando la app (pasa por el arranque) y se lee plan(), S.debts[0] y si hay NaN/undefined/Infinity en Hoy, Deudas y Tu plata.
Uso: CHROME=... python3 motor_viejo.py <carpeta-app> -> motor_viejo.log"""
import asyncio, json, os, sys
W=os.path.dirname(os.path.abspath(__file__)); P='<trabajo>/k29/wt/pruebas'
sys.path.insert(0, os.path.join(P,'v787')); sys.path.insert(0,W)
import _g787 as G  # noqa
from _v780 import hacer_nueva, esperar, async_playwright, CHROME, estado  # noqa
import pro_azar as PA  # noqa
BASE={'id':'d1','onb':False,'name':'Tarjeta','type':'card','balance':500000,'apr':36.48,'min':25000,'due':15,'ins':0}
VAR=[('normal',{}),('sin_apr',{'apr':None,'_del':'apr'}),('apr_null',{'apr':None}),('apr_texto',{'apr':'36.48'}),('sin_ins',{'_del':'ins'}),('ins_null',{'ins':None}),
     ('sin_type',{'_del':'type'}),('min_texto',{'min':'25000'}),('balance_texto',{'balance':'500000'}),('apr_negativa',{'apr':-10}),('min_negativo',{'min':-5000})]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b); ctx,pg,errs=await nueva(est=G.est_base())
        for nm,ch in VAR:
            d=dict(BASE); d.update({k:v for k,v in ch.items() if k!='_del'})
            if '_del' in ch: d.pop(ch['_del'],None)
            e=estado([d],[],salary=1200000,essentials=500000,budget=60000,payday=30)
            errs.clear(); await PA.poner_raw(pg,json.dumps(e,ensure_ascii=False))
            r=await pg.evaluate("""()=>{const R=plan(),o={plan:[R.ok,!!R.short,R.months===Infinity?'Inf':R.months,R.interest],deuda:S.debts[0]?{apr:S.debts[0].apr,min:S.debts[0].min,ins:S.debts[0].ins,type:S.debts[0].type,balance:S.debts[0].balance}:null,malos:{}};
              for(const tb of ['today','debts','savings']){tab=tb;render(true);const t=(document.getElementById('view')||{}).innerText||'';o.malos[tb]=t.match(/NaN|undefined|Infinity|\\[object/g)||[];}
              return o}""")
            print(json.dumps({'caso':nm,**r,'consola':errs[:2]},ensure_ascii=False)[:600]); sys.stdout.flush()
        await ctx.close(); await b.close()
asyncio.run(main())
