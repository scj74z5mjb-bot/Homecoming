import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.58 · arreglo 5 del adversario: la frase de Hoy con varias compras a cuotas junta los nombres con el diccionario («y» / «and»),
# no con Intl.ListFormat (que en español pone «e» antes de «i»/«hi» y en inglés una coma antes de «and»). Usa assert. Falla con 76a320f.
import asyncio,json
from playwright.async_api import async_playwright
def C(i,n): return {'id':i,'name':n,'type':'cuotas','balance':10000,'apr':0,'min':10000,'due':5,'ins':0,'cuotas':1,'cuotasLeft':1}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-10-02T10:00:00-06:00'); await pg.goto(APP)
    async def hoy(lang,names):
      return await pg.evaluate("""([lang,ds])=>{closeSheet();S=sample();S.onboarded=true;S.toured=true;S.lang=lang;S.debts=ds;S.payments=[];save();tab='today';render();const c=document.getElementById('cuoCard');return c?c.querySelector('.body').textContent.replace(/\\u00a0/g,' '):null}""",[lang,[C('c%d'%i,n) for i,n in enumerate(names)]])
    r={}
    r['es2']=await hoy('es',['Ropa','Internet']); assert r['es2'].startswith('Ropa y Internet: últimas cuotas este mes.'),r
    r['es3']=await hoy('es',['Zapatos','Ropa','Iphone']); assert r['es3'].startswith('Zapatos, Ropa y Iphone: últimas cuotas'),r
    r['en2']=await hoy('en',['Shoes','Hat']); assert r['en2'].startswith('Shoes and Hat: last installments this month.'),r
    r['en3']=await hoy('en',['A','B','C']); assert r['en3'].startswith('A, B and C: last installments'),r
    r['xss']=await hoy('es',['<u>x</u>','Ropa']); assert '<u>' in r['xss'] and await pg.evaluate("!document.querySelector('#cuoCard u')"),r
    assert not errs,errs
    print(json.dumps({'ok':True,**r},ensure_ascii=False))
    await b.close()
asyncio.run(main())
