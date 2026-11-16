"""E9 · 6bu.4 y 6bu.6 en la función: bigMes, bigSal y salBad con un campo de prueba, por moneda, en los bordes, con 400 nueves, «1e21» y «-0»."""
import asyncio, json, sys
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116')
import _c116 as C  # noqa
from playwright.async_api import async_playwright
APP='<revisor>/v116/tree/app'
JS=r"""(casos)=>{const e=document.createElement('input');e.id='zzT';document.body.appendChild(e);const out=[];const c0=S.cur;
 for(const [cur,v] of casos){S.cur=cur;e.defaultValue='';e.value=v;out.push([cur,v.length>30?v.slice(0,6)+'…('+v.length+')':v,{mes:bigMes('zzT'),saldo:bigSal('zzT'),sal:salBad('zzT'),numT:numT('zzT'),numBad:numBad(v)}]);}
 S.cur=c0;e.remove();return out;}"""
N9='9'*400
casos=[]
for cur,(m,s,lo) in {'₡':(5e7,5e9,1e4),'$':(1e5,1e7,20),'MX$':(2e6,2e8,400),'¥':(5e7,5e9,1e4)}.items():
    for v in (m,m+.01,s,s+.01,lo,lo-.01):
        casos.append([cur,f'{v:,.2f}'])
for v in (N9,'1e21','-0','0','Infinity'):
    casos.append(['₡',v])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=C.CHROME)
        ctx,pg,errs=await C.abrir(b,C.estado([C.deuda('a','T','card',1000,100,5)]),carpeta=APP)
        r=await pg.evaluate(JS,casos)
        for x in r: print(json.dumps(x,ensure_ascii=False))
        print('errores',errs[:3]); await ctx.close(); await b.close()
asyncio.run(main())
