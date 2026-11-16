# Área 2: bienvenida — tema y recarga en cada paso, a 320/360/390/440, idas y vueltas, saltar horas, datos de ejemplo, claves borradas
import asyncio,json,sys
from playwright.async_api import async_playwright
from h import *
SNAP="""(()=>({onb:onb(),step:onbStep,data:JSON.parse(JSON.stringify(onbData)),inp:[...document.querySelectorAll('#view input')].map(i=>i.id+'='+i.value).join(','),theme:S.theme,dark:document.documentElement.dataset.theme||'',over:document.documentElement.scrollWidth>innerWidth,head:(document.querySelector('#view .eyebrow,#view h1,#view .onb-q')||{}).textContent||''}))()"""
async def theme(pg):
  try: await pg.click('header [data-action=theme]',timeout=1500)
  except Exception: await pg.evaluate("document.querySelector('header [data-action=theme]').click()")
  await pg.wait_for_timeout(450)
async def main():
  R={}; fails=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for Wd,H in ((320,568),(360,640),(390,844),(440,956)):
      for tema in ('light','dark'):
        ctx,pg,errs=await nueva(b,Wd,H,tema)
        steps=[]
        for i in range(7):
          s0=await pg.evaluate(SNAP)
          # escribir sin tocar Siguiente
          typed=None
          if s0['step']==1: await pg.fill('#onbName','Ana'); typed='Ana'
          if s0['step'] in (2,3,4): typed=['','','3500000','180000','950000'][s0['step']]; await pg.fill('#onbIn',typed)
          await theme(pg); s1=await pg.evaluate(SNAP)
          await theme(pg); s1b=await pg.evaluate(SNAP)
          await pg.reload(); await pg.wait_for_timeout(700); s2=await pg.evaluate(SNAP)
          rec={'step':s0['step'],'tema_mismo_paso':s1['step']==s0['step'] and s1['onb'],'tema_guarda_lo_escrito':(typed is None) or (typed[:3] in s1['inp'].replace(',','')) ,'tema2_mismo_paso':s1b['step']==s0['step'],'recarga_mismo_paso':s2['step']==s0['step'] and s2['onb'],'recarga_lo_escrito_sin_siguiente':s2['inp'],'desborde':s0['over'] or s1['over'] or s2['over']}
          steps.append(rec)
          if not (rec['tema_mismo_paso'] and rec['tema2_mismo_paso'] and rec['recarga_mismo_paso']) or rec['desborde']: fails.append((Wd,tema,rec))
          st=s2['step']
          if st==1: await pg.fill('#onbName','Ana')
          if st in (2,3,4): await pg.fill('#onbIn',['','','3500000','180000','950000'][st])
          if st==5: await pg.click('#view [data-action=onb-hw][data-h="48"]') if await pg.locator('#view [data-action=onb-hw][data-h="48"]').count() else await pg.evaluate("document.querySelectorAll('#view [data-action=onb-hw]')[2].click()"); await pg.wait_for_timeout(250)
          if st<6: await pg.click('#view [data-action=onb-next]'); await pg.wait_for_timeout(500)
        R[f'{Wd}_{tema}']={'steps':steps,'errs':errs[:5]}
        await ctx.close()
    # idas y vueltas + recarga
    ctx,pg,errs=await nueva(b)
    await pg.click('#view [data-action=onb-next]'); await pg.wait_for_timeout(400)
    await pg.click('#view [data-action=onb-skip]'); await pg.wait_for_timeout(400)
    for v in ('3500000','180000','950000'):
      await pg.fill('#onbIn',v); await pg.click('#view [data-action=onb-next]'); await pg.wait_for_timeout(450)
    seq=[]
    for a in ('onb-back','onb-back','onb-back'):
      await pg.click(f'#view [data-action={a}]'); await pg.wait_for_timeout(400); seq.append(await pg.evaluate(SNAP))
    await pg.reload(); await pg.wait_for_timeout(700); rl=await pg.evaluate(SNAP)
    await pg.fill('#onbIn','999'); await theme(pg); th=await pg.evaluate(SNAP)
    R['idas_vueltas']={'after_backs':[(x['step'],x['inp']) for x in seq],'reload':(rl['step'],rl['inp'],rl['data']),'theme_after_edit':(th['step'],th['inp']),'errs':errs}
    await ctx.close()
    # saltar las horas y recargar en la revelación
    ctx,pg,errs=await nueva(b)
    await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=5;render()"); await pg.wait_for_timeout(400)
    await pg.click('#view [data-action=onb-h-skip]'); await pg.wait_for_timeout(500); a=await pg.evaluate(SNAP)
    await theme(pg); bth=await pg.evaluate(SNAP)
    await pg.reload(); await pg.wait_for_timeout(700); c=await pg.evaluate(SNAP)
    R['saltar_horas']={'after_skip':(a['step'],a['data']),'theme':bth['step'],'reload':(c['step'],c['data'],c['head']),'errs':errs}
    await ctx.close()
    # "Otro número" de horas y recarga
    ctx,pg,errs=await nueva(b)
    await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=5;render()"); await pg.wait_for_timeout(400)
    await pg.click('#view [data-action=onb-hw-other]'); await pg.wait_for_timeout(400)
    ins=await pg.evaluate("[...document.querySelectorAll('#view input')].map(i=>i.id)")
    if ins: await pg.fill('#'+ins[0],'35')
    await theme(pg); a=await pg.evaluate(SNAP)
    await pg.reload(); await pg.wait_for_timeout(700); c=await pg.evaluate(SNAP)
    R['horas_otro']={'inputs':ins,'theme':(a['step'],a['inp'],a['data'].get('hwOther')),'reload':(c['step'],c['inp'],c['data'].get('hw'),c['data'].get('hwOther')),'errs':errs}
    await ctx.close()
    # datos de ejemplo desde la bienvenida
    ctx,pg,errs=await nueva(b)
    await pg.click('#view [data-action=onb-demo]'); await pg.wait_for_timeout(700)
    d1=await pg.evaluate("({onb:onb(),demo:S.demo,debts:S.debts.length,tour:tourI,txt:document.getElementById('view').innerText.slice(0,120)})")
    await theme(pg); d2=await pg.evaluate("({onb:onb(),demo:S.demo,tour:tourI})")
    await pg.reload(); await pg.wait_for_timeout(700); d3=await pg.evaluate("({onb:onb(),demo:S.demo,debts:S.debts.length,tour:tourI})")
    R['ejemplo_bienvenida']={'tap':d1,'theme':d2,'reload':d3,'errs':errs}
    await ctx.close()
    # borrar claves a medias
    kill={}
    for key in ("KEY+'.onb'","KEY"):
      ctx,pg,errs=await nueva(b)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbStep=4;render()"); await pg.wait_for_timeout(300)
      await pg.evaluate(f"localStorage.removeItem({key})"); await pg.reload(); await pg.wait_for_timeout(700)
      kill[key]={'snap':await pg.evaluate(SNAP),'errs':errs}
      await ctx.close()
    R['claves_borradas']=kill
    R['FALLAS']=fails
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
asyncio.run(main())
