# Área 2b: Armá tu plan — tema y recarga en cada paso, lo escrito sin agregar, salir con el logo y volver, claves borradas
import asyncio,json
from playwright.async_api import async_playwright
from h import *
D="({open:!!wiz,step:wiz&&wiz.step,n:wiz&&wiz.debts.length,method:wiz&&wiz.method,budget:wiz&&wiz.budget,acts:[...document.querySelectorAll('#view [data-action]')].map(e=>e.dataset.action+(e.dataset.m?'='+e.dataset.m:'')).join(','),inp:[...document.querySelectorAll('#view input')].filter(i=>i.type!=='checkbox').map(i=>i.id+'='+i.value).join(','),over:document.documentElement.scrollWidth>innerWidth,eyebrow:(document.querySelector('#view .eyebrow')||{}).textContent||''})"
async def theme(pg):
  try: await pg.click('header [data-action=theme]',timeout=1500)
  except Exception: await pg.evaluate("document.querySelector('header [data-action=theme]').click()")
  await pg.wait_for_timeout(450)
VAL={'wName':'BAC','wBal':'500000','wApr':'36','wMin':'25000','wDue':'15','wIns':'0','wLeft':'10'}
async def fill_step(pg,d):
  for part in d['inp'].split(','):
    if not part: continue
    i,v=part.split('=',1)
    if i in VAL and not v:
      try: await pg.fill('#'+i,VAL[i],timeout=1000)
      except Exception: pass
    elif i not in VAL and not v:
      try: await pg.fill('#'+i,'50000',timeout=1000)
      except Exception: pass
async def advance(pg,d):
  a=d['acts']
  if d['step']==1 and d['n']==0:
    await pg.click('#view [data-action=wiz-add]'); await pg.wait_for_timeout(500); return
  if 'wiz-choose=' in a:
    await pg.click('#view [data-action=wiz-choose]>>nth=0'); await pg.wait_for_timeout(500); return
  if 'wiz-finish' in a:
    return 'finish'
  await pg.click('#view [data-action=wiz-next]'); await pg.wait_for_timeout(500)
async def main():
  R={}; fails=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for Wd,H in ((320,568),(360,640),(390,844),(440,956)):
      ctx,pg,errs=await nueva(b,Wd,H); await al_hoy(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500)
      steps=[]
      for k in range(12):
        d0=await pg.evaluate(D)
        await fill_step(pg,d0); d0f=await pg.evaluate(D)
        await theme(pg); d1=await pg.evaluate(D)
        await pg.reload(); await pg.wait_for_timeout(800); d2=await pg.evaluate(D)
        rec={'step':d0['step'],'n':d0['n'],'tema_ok':d1['open'] and d1['step']==d0['step'],'tema_campos':d1['inp']==d0f['inp'],'recarga_ok':d2['open'] and d2['step']==d0['step'] and d2['n']==d0['n'],'recarga_campos':d2['inp']==d0f['inp'],'campos_antes':d0f['inp'][:120],'campos_recarga':d2['inp'][:120],'over':d0['over'] or d2['over']}
        steps.append(rec)
        if not(rec['tema_ok'] and rec['recarga_ok']) or rec['over']: fails.append((Wd,rec))
        if not d2['open']: break
        await fill_step(pg,d2)
        r=await advance(pg,await pg.evaluate(D))
        if r=='finish': break
      fin=await pg.evaluate(D)
      if 'wiz-finish' in fin['acts']:
        await pg.click('#view [data-action=wiz-finish]'); await pg.wait_for_timeout(900)
      R[str(Wd)]={'steps':steps,'final':await pg.evaluate("({wiz:!!wiz,planDone:S.planDone,debts:S.debts.map(d=>d.name)})"),'errs':errs[:5]}
      await ctx.close()
    # salir con el logo a la mitad y volver; recargar en medio
    ctx,pg,errs=await nueva(b); await al_hoy(pg)
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(400)
    for k in range(3):
      d=await pg.evaluate(D); await fill_step(pg,d); await advance(pg,await pg.evaluate(D))
    mid=await pg.evaluate(D)
    await pg.evaluate("document.querySelector('header [data-action=home]').click()"); await pg.wait_for_timeout(500)
    out=await pg.evaluate("({wiz:!!wiz,pausa:!!localStorage.getItem(KEY+'.wizPausa'),tab:tab})")
    await pg.reload(); await pg.wait_for_timeout(700)
    rl=await pg.evaluate("({wiz:!!wiz,pausa:!!localStorage.getItem(KEY+'.wizPausa')})")
    await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(500); back=await pg.evaluate(D)
    R['logo_y_volver']={'mid':(mid['step'],mid['n']),'after_logo':out,'after_reload':rl,'reopen':(back['step'],back['n']),'errs':errs}
    await ctx.close()
    # claves borradas a la mitad
    kill={}
    for key in ("KEY+'.wiz'","KEY"):
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(400)
      for k in range(2):
        d=await pg.evaluate(D); await fill_step(pg,d); await advance(pg,await pg.evaluate(D))
      await pg.evaluate(f"localStorage.removeItem({key})"); await pg.reload(); await pg.wait_for_timeout(800)
      kill[key]={'d':await pg.evaluate("({wiz:!!wiz,step:wiz&&wiz.step,onb:onb(),debts:S.debts.length})"),'errs':errs}
      await ctx.close()
    R['claves_borradas']=kill
    R['FALLAS']=fails
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
asyncio.run(main())
