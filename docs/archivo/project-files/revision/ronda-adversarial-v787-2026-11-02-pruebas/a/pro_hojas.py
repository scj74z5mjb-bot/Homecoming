"""Area 2 · abrir y cerrar (sin tocar nada) las hojas del dinero con S.pro roto: ¿cambia S en memoria o lo guardado? ¿sale NaN/undefined/Infinity?
¿errores de consola? Hojas: shMonth, shPerDay, shQuin, shPro, shBgSplit, shEss, shIng, shBgList('otros'). Cierre: closeSheet() (como afuera) y, si queda algo, closeSheet(true).
Uso: CHROME=... python3 pro_hojas.py <carpeta-app> -> pro_hojas.log"""
import asyncio, json, os, random, sys, datetime
W=os.path.dirname(os.path.abspath(__file__))
P='<trabajo>/k29/wt/pruebas'
sys.path.insert(0, os.path.join(P,'v787')); sys.path.insert(0,W)
import _g787 as G  # noqa
from _v780 import hacer_nueva, esperar, async_playwright, CHROME, KEY_POR_DEFECTO  # noqa
import pro_azar as PA  # noqa  (corromper, poner_raw, INF)
HOJAS=['shMonth()','shPerDay()','shQuin()','shPro()','shBgSplit()','shEss()','shIng()',"shBgList('otros')"]
JS="""(h)=>{const before=JSON.stringify(S),ls0=localStorage.getItem(KEYS_K);let err=null,txt='';try{tab='savings';render(true);eval(h);}catch(e){err=String(e)}
  const sh=document.getElementById('sheet');txt=sh&&sh.classList.contains('open')?(sh.innerText||''):'';
  return {err,txt:txt.slice(0,400),abierta:!!txt,malos:(txt.match(/NaN|undefined|Infinity|\\bnull\\b|\\[object/g)||[]),before,ls0}}"""
async def main():
    rng=random.Random(int(os.environ.get('SEED','5')))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b); ctx,pg,errs=await nueva(est=G.est_base())
        R={'estados':0,'aperturas':0,'cambia_S':0,'cambia_guardado':0,'malos':0,'errores':0,'ej':[]}
        nV=37
        for i in range(nV*2):
            e,reloj,hoy=G.estado_azar87(rng,i,{'tarjeta':True,'q':True,'pro':True})
            e['_hoy']=hoy.isoformat(); nm,e=PA.corromper(rng,e,i); e.pop('_hoy',None)
            raw=json.dumps(e,ensure_ascii=False).replace(PA.INF,'1e999')
            await pg.clock.set_fixed_time(reloj); await PA.poner_raw(pg,raw); R['estados']+=1
            for h in HOJAS:
                errs.clear()
                r=await pg.evaluate(JS.replace('KEYS_K',json.dumps(KEY_POR_DEFECTO)),h); await esperar(pg,150)
                await pg.evaluate("()=>{try{closeSheet()}catch(e){}}"); await esperar(pg,250)
                await pg.evaluate("()=>{try{if(sheetOpen())closeSheet(true)}catch(e){}}"); await esperar(pg,150)
                after=await pg.evaluate("()=>JSON.stringify(S)"); ls1=await pg.evaluate("(k)=>localStorage.getItem(k)",KEY_POR_DEFECTO)
                R['aperturas']+=1
                cs=after!=r['before']; cl=ls1!=r['ls0']
                if cs: R['cambia_S']+=1
                if cl: R['cambia_guardado']+=1
                if r['malos']: R['malos']+=1
                if errs or r['err']: R['errores']+=1
                if cs or cl or r['malos'] or errs or r['err']:
                    a,bb=json.loads(r['before']),json.loads(after)
                    dk=sorted(k for k in set(a)|set(bb) if a.get(k)!=bb.get(k))
                    pdif=None
                    if 'pro' in dk: pdif=[json.dumps(a.get('pro'),ensure_ascii=False)[:220],json.dumps(bb.get('pro'),ensure_ascii=False)[:220]]
                    ln={'i':i,'caso':nm,'hoja':h,'abierta':r['abierta'],'cambia_S':dk,'pro_antes_despues':pdif,'cambia_guardado':cl,'malos':r['malos'],'err':r['err'],'consola':errs[:2],'txt':r['txt'][:160] if r['malos'] else ''}
                    print(json.dumps(ln,ensure_ascii=False)[:900]); sys.stdout.flush()
                    if len(R['ej'])<60: R['ej'].append(ln)
        await ctx.close(); await b.close()
    json.dump(R,open(os.path.join(W,'pro_hojas.json'),'w'),ensure_ascii=False,indent=1)
    print('RESUMEN',json.dumps({k:v for k,v in R.items() if k!='ej'},ensure_ascii=False))
asyncio.run(main())
