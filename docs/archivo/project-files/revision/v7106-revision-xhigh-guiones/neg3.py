import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from casos import D, hoja_int
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        st={'debts':[D('a','Préstamo mamá','loan',168000,500,0),D('b','Tarjeta','card',894000,38400.01,51.5)],'budget':38901,'method':'snowball','payments':[]}
        await pg.evaluate("(o)=>__set(o)",st);row,txt=await hoja_int(pg);print(await pg.evaluate("()=>minVsPlan()"));print(txt[txt.find('Lo que te'):][:330])
        # mismo caso en inglés
        await pg.evaluate("()=>{S.lang='en'}");row,txt=await hoja_int(pg);print(txt[txt.find('What your'):][:300])
        # avalancha: ¿también?
        await pg.evaluate("()=>{S.lang='es';S.method='avalanche'}");print('aval',await pg.evaluate("()=>minVsPlan()"))
        # el mismo caso con mínimo entero (25,001): sin negativo
        st2={'debts':[D('a','Préstamo mamá','loan',50000,1000,0),D('b','Tarjeta','card',500000,25001,45)],'budget':26001,'method':'snowball','payments':[]}
        await pg.evaluate("(o)=>__set(o)",st2);print('entero',await pg.evaluate("()=>minVsPlan()"))
        print('errs',errs[:3])
        await b.close()
asyncio.run(main())
