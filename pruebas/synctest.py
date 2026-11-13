import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.37 · spec 6j: respaldo cifrado y otros teléfonos (usa assert). Levanta servidor/local.mjs (la misma lógica de la función de Netlify)
# y abre tres "teléfonos" (contextos separados): activar, conectar con código, cambios a la vez, clave de rescate, sacar teléfonos, borrar.
import asyncio,json,subprocess,base64,time
from playwright.async_api import async_playwright
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..'))
PORT=8793; API=f'http://127.0.0.1:{PORT}'

async def main():
  R={}
  u=subprocess.run(['node',_os.path.join(RAIZ,'pruebas','servidor_unidad.mjs')],capture_output=True,text=True,timeout=60)
  un=json.loads(u.stdout); R['server_unit']=all(un.values()); R['server_unit_detail']=[k for k,v in un.items() if not v]
  srv=subprocess.Popen(['node',_os.path.join(RAIZ,'servidor','local.mjs'),str(PORT)],stdout=subprocess.PIPE,text=True)
  srv.stdout.readline()
  try:
   async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    errs=[]
    async def tel(W=390):
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',timezone_id='America/Costa_Rica')
      await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}'")  # v7.62 · U1: el respaldo va apagado en la beta; esta prueba lo enciende
      await ctx.grant_permissions(['clipboard-read','clipboard-write'])
      pg=await ctx.new_page()
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(300)
      return ctx,pg
    async def w(pg,ms=300): await pg.wait_for_timeout(ms)
    async def settings(pg): await pg.evaluate("closeSheet(true);shSettings();shSync()"); await w(pg)  # v7.52 · Ajustes B: el respaldo vive detrás de «Tu respaldo ›»
    async def more(pg): await pg.evaluate("closeSheet(true);shSettings();(()=>{if(document.querySelector('#view .aj-grupo')){document.querySelectorAll('#view .aj-cab[aria-expanded=false]').forEach(b=>b.click());return}document.querySelector('#view [data-action=more],#sheet [data-action=more]').click()})()"); await w(pg)
    shared="JSON.stringify(shared())"

    # 1) teléfono A: activar
    ca,A=await tel()
    await A.evaluate("S=sample();S.onboarded=true;S.toured=true;S.name='Ana';S.tips={today:1,debts:1,savings:1,progress:1,money:1};save();render()"); await w(A)
    await settings(A)
    R['off_block']=await A.evaluate("!!document.querySelector('[data-action=sync-on]')&&!!document.querySelector('[data-action=sync-join]')&&document.body.innerText.includes('Tu respaldo')")
    await A.click('[data-action=sync-on]'); await w(A)
    key=await A.inner_text('#syncKey')
    R['key_format']=len(key)==39 and key.count('-')==7 and all(c in '0123456789ABCDEFGHJKMNPQRSTVWXYZ-' for c in key)
    await A.click('[data-action=sync-copy]'); await w(A)
    R['key_copied']=(await A.evaluate("navigator.clipboard.readText()"))==key
    R['nothing_before_confirm']=await A.evaluate("SY===null")
    await A.click('[data-action=sync-saved]'); await w(A)
    await A.fill('#syConf','ZZZZ'); await A.click('[data-action=sync-confirm]'); await w(A)
    R['confirm_wrong']=(await A.inner_text('#syErr'))=='No coinciden. Revisá tu clave.' and await A.evaluate("SY===null")
    await A.fill('#syConf',key[-4:].lower()); await A.click('[data-action=sync-confirm]'); await w(A,1200)
    R['activated']=await A.evaluate("!!SY&&SY.ver===1&&!sheetOpen()")
    R['activated_toast']='Listo: tu respaldo está activado.' in await A.evaluate("document.getElementById('toast').textContent")
    ct=await A.evaluate("(async()=>{const K=await syncKeys(SY.r);return (await syncReq('GET','/v/'+K.vid,null,K.tok)).d.ct})()")
    raw=base64.b64decode(ct)
    R['server_sees_no_numbers']=b'Tarjeta' not in raw and b'1450000' not in raw and b'Ana' not in raw and len(raw)>200
    await settings(A)
    R['status_now']=(await A.inner_text('#syncSt'))=='Respaldado hace un momento.'

    # 2) conectar el teléfono B desde la bienvenida con un código
    await A.click('[data-action=sync-pair]'); await w(A,2500)
    code=await A.inner_text('#syncCode')
    R['code_format']=len(code)==11 and code[5]=='-'
    cb,B=await tel()
    R['welcome_link']=await B.evaluate("!!document.querySelector('.linkbtn[data-action=sync-join]')&&document.querySelector('.linkbtn').textContent==='Ya uso Homecoming en otro teléfono'")
    await B.click('.linkbtn'); await w(B)
    await B.fill('#syIn','abc'); await B.click('[data-action=sync-join-go]'); await w(B)
    R['join_bad_format']='El código tiene 10 caracteres' in await B.inner_text('#syErr')
    await B.fill('#syIn',code.lower()); await B.click('[data-action=sync-join-go]'); await w(B,3500)
    R['joined']=await B.evaluate("!onb()&&!!SY&&!sheetOpen()")
    # v7.51 · R10-03: el aviso ya se fue y sale del árbol (innerText vacío); se lee su texto, como syncfix.py
    R['joined_toast']='Listo: tus datos llegaron.' in await B.evaluate("document.getElementById('toast').textContent")
    R['same_plan']=(await A.evaluate(shared))==(await B.evaluate(shared))
    R['name_stays_local']=await B.evaluate("!S.name")
    await B.evaluate("shSyncJoin()"); await w(B); await B.fill('#syIn',code); await B.click('[data-action=sync-join-go]'); await w(B,3500)
    R['code_only_once']='no existe o ya venció' in await B.inner_text('#syErr')
    await B.evaluate("closeSheet(true)")

    # 3) cambios a la vez en los dos teléfonos: se juntan sin perder nada
    await A.evaluate("clearTimeout(syncT)"); await B.evaluate("clearTimeout(syncT)")
    bal0=await A.evaluate("S.debts.find(d=>d.id==='d1').balance")
    await A.evaluate("S.payments.push({id:'pa',debt:'d1',date:'2026-09-28',total:50000,interest:10000,ins:0});S.debts.find(d=>d.id==='d1').balance-=40000;S.salary=1500000;save(true)")
    await B.evaluate("S.payments.push({id:'pb',debt:'d1',date:'2026-09-28',total:30000,interest:0,ins:0});S.debts.find(d=>d.id==='d1').balance-=30000;S.yearly.push({id:'yb',name:'Útiles',amount:60000,month:2});S.debts=S.debts.filter(d=>d.id!=='d3');save(true)")
    await A.evaluate("syncNow()"); await w(A,1500); await B.evaluate("syncNow()"); await w(B,1500); await A.evaluate("syncNow()"); await w(A,1500)
    sa,sb=await A.evaluate(shared),await B.evaluate(shared)
    m=json.loads(sa)
    R['merge_equal']=sa==sb
    R['merge_both_payments']={'pa','pb'}<= {x['id'] for x in m['payments']}
    R['merge_balance_adds']=[d for d in m['debts'] if d['id']=='d1'][0]['balance']==bal0-70000
    R['merge_scalar_and_list']=m['salary']==1500000 and any(y['id']=='yb' for y in m['yearly']) and not any(d['id']=='d3' for d in m['debts'])
    R['merge_screen_updated']=await A.evaluate("!!document.querySelector('#view')&&S.yearly.some(y=>y.id==='yb')")
    # la fusión por sí sola (casos borde)
    R['merge_rules']=await A.evaluate("""(()=>{const b={debts:[{id:'x',balance:100,name:'a'}]};
      const edit_vs_delete=merge3(b,{debts:[]},{debts:[{id:'x',balance:100,name:'b'}]}); /* v7.42 · un lado borra y el otro cambia: gana el borrado (spec 6j, syn-09) */
      const both_same=merge3(b,{debts:[{id:'x',balance:90,name:'a'}]},{debts:[{id:'x',balance:90,name:'a'}]});
      const never_negative=merge3(b,{debts:[{id:'x',balance:10,name:'a'}]},{debts:[{id:'x',balance:0,name:'a'}]});
      return edit_vs_delete.debts.length===0&&both_same.debts[0].balance===90&&never_negative.debts[0].balance===0;})()""")

    # 4) la clave de rescate en un teléfono nuevo (con minúsculas y espacios), y una clave que no existe
    cc,C=await tel()
    await C.evaluate("shSyncJoin()"); await w(C)
    await C.fill('#syIn','0'*32); await C.click('[data-action=sync-join-go]'); await w(C,1500)
    R['unknown_key']='No encontramos datos con esa clave' in await C.inner_text('#syErr')
    await C.fill('#syIn',' '.join(key.lower().split('-'))); await C.click('[data-action=sync-join-go]'); await w(C,1500)
    R['rescue_key_restores']=(await C.evaluate(shared))==sa and await C.evaluate("!onb()")
    # 4b) un teléfono con datos propios pregunta antes de reemplazar
    cd,Dp=await tel()
    await Dp.evaluate("S=sample();S.onboarded=true;S.toured=true;S.debts[0].name='Mía';save();render();shSyncJoin()"); await w(Dp)
    await Dp.fill('#syIn',key); await Dp.click('[data-action=sync-join-go]'); await w(Dp,1500)
    R['asks_before_replace']=await Dp.evaluate("askOpen()&&$('confirmText').textContent==='Los datos de este teléfono se cambian por los del respaldo. ¿Seguir?'")
    await Dp.click('#confirmNo'); await w(Dp)
    R['cancel_keeps_own']=await Dp.evaluate("S.debts[0].name==='Mía'&&SY===null")
    await cd.close()

    # 5) sin internet: la app sigue y dice que se respalda cuando vuelva
    await ca.set_offline(True)
    await A.evaluate("S.essentials=810000;save(true);syncNow()"); await w(A,800); await settings(A)
    R['offline_status']=(await A.inner_text('#syncSt'))=='Sin conexión: se respalda cuando vuelva.'
    await ca.set_offline(False); await A.evaluate("syncNow()"); await w(A,1500); await settings(A)
    R['back_online_syncs']=(await A.inner_text('#syncSt'))=='Respaldado hace un momento.'
    await B.evaluate("syncNow()"); await w(B,1500)
    R['other_phone_gets_it']=await B.evaluate("S.essentials===810000")

    # 6) sacar a los otros teléfonos: clave nueva, los otros quedan desconectados con aviso
    oldvid=await A.evaluate("SYK.vid")
    await A.click('[data-action=sync-rot]'); await w(A); await A.click('#confirmYes'); await w(A)
    key2=await A.inner_text('#syncKey')
    await A.click('[data-action=sync-saved]'); await w(A); await A.fill('#syConf',key2[-4:]); await A.click('[data-action=sync-confirm]'); await w(A,1500)
    R['rotated']=key2!=key and await A.evaluate(f"!!SY&&SY.ver===1&&SYK.vid!=='{oldvid}'")
    await B.evaluate("syncNow()"); await w(B,1500)
    R['others_removed']=await B.evaluate("SY===null") and 'ya no está conectado' in await B.evaluate("document.getElementById('toast').textContent")
    R['old_copy_gone']=await C.evaluate(f"(async()=>(await syncReq('GET','/v/{oldvid}',null,SYK.tok)).s)()")==404

    # 7) a 320 px la clave no se sale de la pantalla
    ce,E=await tel(320)
    await E.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save();render();shSettings();shSync()"); await w(E)
    await E.click('[data-action=sync-on]'); await w(E)
    R['key_fits_320']=await E.evaluate("(()=>{const r=$('syncKey').getBoundingClientRect();return r.right<=innerWidth&&r.left>=0&&document.documentElement.scrollWidth<=innerWidth})()")
    await ce.close()

    # 8) borrar todo con respaldo avisa que la copia sigue; borrar la copia del servidor
    await more(A); await A.click('[data-action=reset]'); await w(A)
    R['reset_says_copy_stays']='La copia cerrada sigue en el servidor' in await A.evaluate("$('confirmText').textContent")
    await A.click('#confirmNo'); await w(A)
    vid2=await A.evaluate("SYK.vid")
    await settings(A); await A.click('[data-action=sync-del]'); await w(A); await A.click('#confirmYes'); await w(A,1200)
    R['deleted']=await A.evaluate("SY===null&&S.debts.length>0&&!!document.querySelector('[data-action=sync-on]')")
    R['deleted_on_server']=await C.evaluate(f"(async()=>(await syncReq('GET','/v/{vid2}',null,SYK.tok)).s)()")==404
    R['sw_skips_api']="pathname.startsWith('/api/')" in open(_os.path.join(RAIZ,'app','sw.js')).read()
    R['errors']=[e for e in errs if 'Failed to load resource' not in e and 'ERR_INTERNET_DISCONNECTED' not in e]
    await b.close()
  finally:
    srv.kill()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  bad=[k for k,v in R.items() if v is False or (k in('errors','server_unit_detail') and v)]
  assert not bad, bad

asyncio.run(main())
