import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v7114/p006')
from _p006 import *  # noqa
def DS(): return [deuda('v','Visa','card',300000,25000,5,apr=36), deuda('p','Préstamo','loan',1200000,60000,10,apr=20)]
def gasto(i,d,a,k='otros',m=''): return {'id':i,'d':d,'a':a,'k':k,'g':'q','m':m,'src':'mano'}
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        e=est(DS(), payday=30, pro={'on':False,'g':[gasto('g1','2026-10-31',100000)],'q':{'on':True,'a':600000}})
        ctx,pg,errs=await abrir(nueva,e,'2026-10-10'); await anotar_filas_sin_pagar(pg)
        for d in ('2026-10-31','2026-11-01','2026-11-29','2026-11-30'):
            await mover(pg,d); tx=await textos_pestanas(pg,['today','savings'])
            h=[l.strip() for l in tx['today'].split('\n') if l.strip()]; s=[l.strip() for l in tx['savings'].split('\n') if l.strip()]
            i=h.index('Hasta tu día de pago') if 'Hasta tu día de pago' in h else -1
            q=[x for x in s if 'quincena' in x.lower()]; j=s.index(q[0]) if q else -1
            R[d]={'hoy_hasta_tu_dia_de_pago':h[i:i+3],'tu_plata_lo_que_te_queda':s[2:4],'cajita_quincena':s[j:j+3] if j>=0 else None,'tu_mes':s[s.index('Tu mes'):s.index('Tu mes')+22] if 'Tu mes' in s else None}
        R['errores']=sin_errores(errs); await ctx.close(); await b.close()
    json.dump(R,open('salida_C2.json','w'),ensure_ascii=False,indent=1); print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
