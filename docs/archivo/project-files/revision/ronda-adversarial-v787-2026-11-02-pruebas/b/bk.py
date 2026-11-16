# Área 1: respaldo e importación
import asyncio,json,os,copy
from playwright.async_api import async_playwright
from h import *
F=os.path.join(W,'f')
def wf(name,txt):
  p=os.path.join(F,name); open(p,'w',encoding='utf-8').write(txt); return p
async def restore(pg,path,confirm=True):
  await pg.set_input_files('#restoreFile',path); await pg.wait_for_timeout(400)
  op=await pg.evaluate("document.getElementById('confirm').classList.contains('open')")
  if op and confirm: await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
  elif op: await pg.click('#confirmNo'); await pg.wait_for_timeout(300)
  toast=await pg.evaluate("document.getElementById('toast').textContent")
  return {'confirm_shown':op,'toast':toast}
async def export(pg,tag=''):
  async with pg.expect_download() as d:
    await pg.evaluate("bkDownload()")
  dl=await d.value; p=os.path.join(F,'exp_'+tag+dl.suggested_filename); await dl.save_as(p); return p
TABTXT="""(async()=>{const o={};for(const t of ['today','debts','savings','progress']){const b=document.querySelector('.tabs [data-tab='+t+']');if(b){b.click();await new Promise(r=>setTimeout(r,450));}o[t]=document.getElementById('view').innerText.replace(/\\s+/g,' ').slice(0,4000);}document.querySelector('.tabs [data-tab=today]').click();return o;})()"""
def diff(a,b,skip=('nudge','bkAt')):
  ks=set(a)|set(b); return {k:[a.get(k),b.get(k)] for k in ks if k not in skip and a.get(k)!=b.get(k)}
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    # 1. roundtrip con cada ejemplo + pagos reales anotados
    for demo in ('cards','house','cuotas','split'):
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      await pg.evaluate(f"loadDemo('{demo}');S.name='Ana';S.pro={{on:true,g:[],q:{{on:false,a:0}}}};proAdd(5000,'comida','Super','mano');proAdd(12000,'casa','Luz','pegado');save();render()"); await pg.wait_for_timeout(400)
      s0=json.loads(await ls(pg)); txt0=await pg.evaluate(TABTXT)
      fp=await export(pg,demo+'_')
      ctx2,pg2,errs2=await nueva(b); await al_hoy(pg2)
      r=await restore(pg2,fp); s1=json.loads(await ls(pg2)); txt1=await pg2.evaluate(TABTXT)
      await pg2.reload(); await pg2.wait_for_timeout(600); s2=json.loads(await ls(pg2))
      R['roundtrip_'+demo]={'restore':r,'diff_state':diff(s0,s1),'diff_after_reload':diff(s1,s2),'text_equal':{k:txt0[k]==txt1[k] for k in txt0},'errs':errs+errs2}
      if not all(R['roundtrip_'+demo]['text_equal'].values()):
        R['roundtrip_'+demo]['text_diff']={k:[txt0[k][:600],txt1[k][:600]] for k in txt0 if txt0[k]!=txt1[k]}
      if demo=='cards': good=fp; good_state=s0
      await ctx.close(); await ctx2.close()
    goodtxt=open(good).read(); G=json.loads(goodtxt)
    # 2. archivos malos: no cambia nada, aviso, sin errores
    bad={
      'malformado.json':'{not json',
      'truncado.json':goodtxt[:len(goodtxt)//2],
      'vacio.json':'',
      'null.json':'null',
      'array.json':'[]',
      'numero.json':'42',
      'debts_obj.json':json.dumps({**G,'debts':{'a':1}}),
      'balance_str.json':json.dumps({**G,'debts':[{**G['debts'][0],'balance':'1000'}]+G['debts'][1:]}),
      'salary_str.json':json.dumps({**G,'salary':'950000'}),
      'fund_missing.json':json.dumps({k:v for k,v in G.items() if k!='fund'}),
      'lang_xx.json':json.dumps({**G,'lang':'xx'}),
      'bom.json':'﻿'+goodtxt,
    }
    for name,txt in bad.items():
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      await pg.evaluate("loadDemo('house');save();render()"); await pg.wait_for_timeout(300)
      s0=await ls(pg); r=await restore(pg,wf(name,txt)); s1=await ls(pg)
      R['malo_'+name]={'restore':r,'unchanged':s0==s1,'errs':errs}
      await ctx.close()
    # 3. textos enormes y XSS
    big='A'*3_000_000
    xss='<img src=x onerror="window.__xss=1">'
    xss2='"><svg onload=window.__xss=2>'
    cases={
      'nombre_deuda_enorme.json':json.dumps({**G,'debts':[{**G['debts'][0],'name':big}]+G['debts'][1:]}),
      'xss_deuda.json':json.dumps({**G,'name':'Ana','debts':[{**G['debts'][0],'name':xss},{**G['debts'][1],'name':xss2}]+G['debts'][2:],'payments':[{**x,'name':xss} for x in G['payments']]}),
      'xss_yearly.json':json.dumps({**G,'yearly':[{**y,'name':xss} for y in G.get('yearly',[])] or [{'id':'y1','name':xss,'amount':1000,'month':5}]}),
      'xss_nombre.json':json.dumps({**G,'name':'<b>x</b><img src=x onerror=window.__xss=3>'}),
      'xss_cur.json':json.dumps({**G,'cur':'<'}),
      'xss_pro.json':json.dumps({**G,'pro':{'on':True,'g':[{'id':'g1','d':'2026-11-01','a':5000,'k':'com','g':'b','m':xss,'src':''}],'q':{'on':False,'a':0},'grp':[{'id':'com','n':xss,'a':1,'c':0}]}}),
    }
    for name,txt in cases.items():
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      r=await restore(pg,wf(name,txt)); s1=json.loads(await ls(pg))
      t=await pg.evaluate(TABTXT)
      # abrir la hoja de cada deuda
      n=await pg.evaluate("S.debts.length")
      opened=[]
      for i in range(n):
        try:
          await pg.evaluate(f"(()=>{{const d=S.debts[{i}];if(typeof openDebt==='function')openDebt(d.id);}})()"); await pg.wait_for_timeout(300)
          opened.append(await pg.evaluate("document.getElementById('sheet')?document.getElementById('sheet').innerText.slice(0,120):''"))
          await pg.evaluate("closeSheet&&closeSheet(true)"); await pg.wait_for_timeout(200)
        except Exception as e: opened.append('ERR '+str(e)[:100])
      x=await pg.evaluate("window.__xss||0")
      imgs=await pg.evaluate("[...document.querySelectorAll('img[src=x],svg[onload]')].length")
      R['raro_'+name]={'restore':r,'xss_fired':x,'injected_nodes':imgs,'debt_names_len':[len(d.get('name') or '') for d in s1.get('debts',[])],'name':(s1.get('name') or '')[:60],'text_has_literal':any(('<img' in v or '<svg' in v or '<b>' in v) for v in t.values()),'sheets':opened[:2],'errs':errs[:5]}
      await ctx.close()
    # 4. respaldos de versiones viejas
    for fn in sorted(os.listdir(F)):
      if not fn.startswith('old_'): continue
      ctx,pg,errs=await nueva(b); await al_hoy(pg)
      j=json.load(open(os.path.join(F,fn)))
      r=await restore(pg,os.path.join(F,fn)); s1=json.loads(await ls(pg))
      t=await pg.evaluate(TABTXT)
      await pg.reload(); await pg.wait_for_timeout(600)
      R['viejo_'+fn]={'restore':r,'onb_file':j.get('onboarded'),'onboarded_after':s1.get('onboarded'),'debts_file':len(j['debts']),'debts_after':len(s1['debts']),'pays_file':len(j['payments']),'pays_after':len(s1['payments']),'nan_in_text':any(('NaN' in v or 'undefined' in v or 'Infinity' in v) for v in t.values()),'onb_screen_after_reload':await pg.evaluate("onb()"),'view_head':(await pg.evaluate("document.getElementById('view').innerText"))[:160].replace('\n',' | '),'errs':errs[:5]}
      await ctx.close()
    # 5. borrar todo y después restaurar; restaurar dos veces; con PRO prendido
    ctx,pg,errs=await nueva(b); await al_hoy(pg)
    await pg.evaluate("document.querySelector('header [data-action=settings]').click()"); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('[data-action=more]').click()"); await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelector('[data-action=reset]')?document.querySelector('[data-action=reset]').click():0"); await pg.wait_for_timeout(300)
    have=await pg.evaluate("document.getElementById('confirm').classList.contains('open')")
    if have: await pg.click('#confirmYes'); await pg.wait_for_timeout(700)
    R['borrar_todo']={'reset_dialog':have,'onb_after':await pg.evaluate("onb()"),'restore_button_reachable_in_welcome':await pg.evaluate("!!document.querySelector('[data-action=restore]')")}
    await al_hoy(pg)
    r=await restore(pg,good); s1=json.loads(await ls(pg))
    R['borrar_todo']['restore']=r; R['borrar_todo']['diff_vs_file']=diff(good_state,s1)
    r2=await restore(pg,good); s2=json.loads(await ls(pg))
    R['dos_veces']={'restore':r2,'diff_1_vs_2':diff(s1,s2),'payments':[len(s1['payments']),len(s2['payments'])]}
    # PRO prendido con gastos y archivo sin PRO
    await pg.evaluate("S.pro={on:true,g:[{id:'g9',d:'2026-11-01',a:7000,k:'comida',g:'b',m:'Pali',src:'mano'}],q:{on:false,a:0}};save();render()")
    old=os.path.join(F,'old_8a406a45_cards.json')
    r3=await restore(pg,old); s3=json.loads(await ls(pg))
    R['pro_prendido_archivo_viejo']={'restore':r3,'pro_after':s3.get('pro'),'name_after':s3.get('name')}
    await pg.evaluate("S.pro={on:true,g:[{id:'g9',d:'2026-11-01',a:7000,k:'comida',g:'b',m:'Pali',src:'mano'}],q:{on:false,a:0}};save();render()")
    r4=await restore(pg,good); s4=json.loads(await ls(pg))
    R['pro_prendido_archivo_con_pro']={'restore':r4,'pro_after':s4.get('pro')}
    # cancelar la confirmación: nada cambia
    s5=await ls(pg); r5=await restore(pg,old,confirm=False); R['cancelar']={'restore':r5,'unchanged':s5==await ls(pg)}
    R['errs_final']=errs[:8]; await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False))
if __name__=="__main__": asyncio.run(main())
