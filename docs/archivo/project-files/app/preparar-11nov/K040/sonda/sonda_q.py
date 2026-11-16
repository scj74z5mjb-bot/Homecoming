import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v7114/p006')
from _p006 import *  # noqa
def DS(): return [deuda('v','Visa','card',300000,25000,5,apr=36), deuda('p','Préstamo','loan',1200000,60000,10,apr=20)]
async def q(pg):
    await cerrar(pg); await pg.evaluate("()=>shQuin()"); await esperar(pg,500)
    s=await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText:null}"); await cerrar(pg)
    n=await pg.evaluate("()=>{const Q=proQuin();return {left:leftNow(),dA:Q.dA,dB:Q.dB,q1p:Q.q1p,q2p:Q.q2p,h:Q.h}}")
    return {'num':n,'hoja':[l.strip() for l in (s or '').split('\n') if l.strip()]}
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        e=est(DS(), payday=30, pro={'on':False,'g':[],'q':{'on':True,'a':600000}})
        ctx,pg,errs=await abrir(nueva,e,'2026-10-10'); await anotar_filas_sin_pagar(pg)
        await mover(pg,'2026-10-31'); R['31oct_antes']=await q(pg)
        await ir(pg,'today'); h=await tocar_si(pg); R['hoja_si']=h and h['title']
        if h: R['anotadas']=await anotar_en_hoja_abierta(pg, filtro_id='v')
        await cerrar(pg); await recargar(pg); R['31oct_despues']=await q(pg)
        await mover(pg,'2026-11-01'); R['1nov']=await q(pg); R['1nov_filas']=[(f['name'],f['amt'],f['done'],f['sub']) for f in await filas_mes_de_hoy(pg)]
        R['errores']=sin_errores(errs); await ctx.close(); await b.close()
    json.dump(R,open('salida_Q.json','w'),ensure_ascii=False,indent=1); print(json.dumps(R,ensure_ascii=False))
asyncio.run(main())
