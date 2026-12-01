# sonda_mvp3.py · K249: «Con tu plan te ahorrás» (minVsPlan) en cada estado guardado (DUMP), con la app tal cual, con window.__k242=false
# y con window.__k249=false, en una sola carga por estado. «sale» = lo que pide intCardHTML para mostrar la línea: V, sin «never» y save > 0.
# Uso: APPDIR=<app> ENTRADA=<dump.jsonl> SALIDA=<archivo.jsonl> python3 sonda_mvp3.py
import asyncio, json, os, sys
sys.path.insert(0,os.environ['C116']); import _c116 as C
from playwright.async_api import async_playwright
RELOJ='2026-11-13T10:00:00-06:00'
LEER="""(f)=>{const k=[window.__k242,window.__k249];Object.assign(window,f);try{const V=minVsPlan();
 const g=goneSum(S.debts,S.budget);const E=f5Base(S.debts,S.budget,S.method,g,1).map(d=>[d.id,d.balance]);
 return {V:V&&(V.never?{A:V.A,B:V.B,save:V.save,mA:V.mA,mB:V.mB,never:V.never.length}:null),sale:!!(V&&!V.never.length&&V.save>0),E}}
 finally{window.__k242=k[0];window.__k249=k[1]}}"""
async def main():
    out=open(os.environ['SALIDA'],'w')
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        ctx,pg,errs=await C.abrir(b,C.estado([],[]),reloj=RELOJ,carpeta=os.environ['APPDIR'])
        for l in open(os.environ['ENTRADA']):
            c=json.loads(l)
            est=C.estado(c['ds'],c['pays'],budget=c['bud'],method=c['met'],cur=c['cur'],salary=900000 if c['cur']=='₡' else 1800); est['lang']='es'; est['theme']='light'
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[C.KEY,json.dumps(est,ensure_ascii=False)])
            await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
            r={'k':c['k']}
            for nom,f in (('tal_cual',{}),('k242_off',{'__k242':False}),('k249_off',{'__k249':False})):
                r[nom]=await pg.evaluate(LEER,f)
            out.write(json.dumps(r,ensure_ascii=False)+'\n'); out.flush()
        await b.close()
    out.close(); print('errs',errs[:3])
asyncio.run(main())
