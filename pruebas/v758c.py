import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.58 · arreglo 3 del adversario: el paso 4 no dice «tanto por la más pequeña como por la más cara» (ni su par en inglés)
# cuando la tasa de arriba es «No la sé» o está empatada (topUnclear): ahí no se sabe cuál es la más cara. Usa assert.
# Con la tasa clara la frase de siempre se queda. Falla con 76a320f.
import asyncio,json,random
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    pg=await (await b.new_context(viewport={'width':390,'height':844})).new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-10-02T10:00:00-06:00'); await pg.goto(APP)
    random.seed(5); malas=[]; claras=0; vagas=0
    for n in range(500):
      ds=[{'id':'d%d'%i,'name':'D%d'%i,'type':random.choice(['card','loan']),'balance':random.choice([300000,600000,900000,2000000,2400000]),'apr':random.choice([0,20,36,36,48]),'min':random.choice([10000,30000,90000,500000]),'due':5,'ins':0,'aprAssumed':random.random()<.4} for i in range(random.choice([2,3]))]
      bud=sum(d['min'] for d in ds)+random.choice([0,20000,100000]); lang=random.choice(['es','en'])
      r=await pg.evaluate("""([ds,bud,pick,lang])=>{closeSheet();wiz=null;S=sample();S.onboarded=true;S.toured=true;S.lang=lang;S.debts=ds;S.payments=[];S.budget=bud;S.planDone=false;save();tab='debts';render();wizOpen();wiz.step=4;wiz.pick=pick;wiz.picked=true;render();const w=document.querySelector('.wz-why');return {t:w?w.textContent:'',v:topUnclear(wizAll())}}""",[ds,bud,random.choice(['snowball','avalanche']),lang])
      dice=('tanto por la más pequeña como por la más cara' in r['t']) or ('both the smallest and the most expensive' in r['t']) or ('as well as' in r['t'] and 'most expensive' in r['t'])
      if dice and r['v']: malas.append((ds,bud,lang,r['t']))
      if dice and not r['v']: claras+=1
      if r['v'] and 'Con los pagos de este mes' in r['t']: vagas+=1
    assert not malas,malas[:2]
    assert claras>0,'control: con la tasa clara la frase de siempre tiene que seguir saliendo'
    assert not errs,errs
    print(json.dumps({'ok':True,'claras':claras,'vagas_con_pagos_de_este_mes':vagas}))
    await b.close()
asyncio.run(main())
