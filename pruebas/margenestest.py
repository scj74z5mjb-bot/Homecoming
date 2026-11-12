# v7.49 · márgenes de formularios y hojas en tamaños de iPhone (SE 375×667, 13/14 390×844, Pro Max 430×932 y 320×568), de día y de noche (usa assert).
# En cada hoja y en cada paso de Armá tu plan: el mismo margen en todas las hojas; campos, botones anchos, segmentados y filas de cuentas
# de borde a borde del margen; filas de dos campos con el mismo ancho, alto y borde de abajo; todos los campos del mismo alto; nada fuera de pantalla.
# Es Chromium con tamaño, toque y agente de iPhone: no es Safari. Con SHOTS=/carpeta guarda capturas de noche para mirarlas.
import asyncio,json,os,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','app','index.html'))
SHOTS=os.environ.get('SHOTS')
IPHONES={'SE':(375,667),'14':(390,844),'ProMax':(430,932),'mini320':(320,568)}
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
MED=r"""()=>{const sh=document.getElementById('sheet'),open=sheetOpen(),root=open?sh:document.getElementById('view');if(!root)return null;
 const cs=getComputedStyle(root),rr=root.getBoundingClientRect(),L=rr.left+parseFloat(cs.paddingLeft),R=rr.right-parseFloat(cs.paddingRight),W=innerWidth;
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'&&e.offsetParent!==null;};
 const d={pad:[Math.round(L-rr.left),Math.round(rr.right-R)],fuera:[],anchos:[],dos:[],alturas:{}};
 if(!open)return d;
 /* elementos de ancho completo: campos, botones anchos, segmentados, filas de cuentas, bloques .two */
 const big=e=>!!e.closest('.yp-amt'); /* v7.65 · 6n.10 (yp-3, maqueta Q, LENGUAJE 24): el monto grande de «Ya pagué» va centrado con su «₡» y mide 68 px; no es un campo de borde a borde */
 const full=[...root.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=file]),select,textarea,.btn.wide,.seg,.brk,.two,.chips.order')].filter(vis).filter(e=>!big(e));
 for(const e0 of full){const e=(e0.classList.contains('brk')&&e0.closest('.wz-card'))||e0; /* v7.60.2 · el recibo del paso 5 va dentro de su cajita (.wz-card, 15 px de borde y relleno por lado): de borde a borde tiene que ir la cajita */
   if(e.closest('.two')&&e.tagName!=='DIV'||e.closest('.two')&&!e.classList.contains('two'))continue;const r=e.getBoundingClientRect();const dl=r.left-L,dr=R-r.right;
   if(Math.abs(dl)>1.5||Math.abs(dr)>1.5)d.anchos.push([(e.id||e.className||e.tagName).toString().slice(0,30),Math.round(dl),Math.round(dr)]);}
 for(const t of [...root.querySelectorAll('.two')].filter(vis)){const ins=[...t.querySelectorAll('input,select')].filter(vis);if(ins.length<2)continue;const r=ins.map(i=>i.getBoundingClientRect());
   const db=Math.max(...r.map(x=>x.bottom))-Math.min(...r.map(x=>x.bottom)),dw=Math.max(...r.map(x=>x.width))-Math.min(...r.map(x=>x.width)),dh=Math.max(...r.map(x=>x.height))-Math.min(...r.map(x=>x.height));
   if(db>1.5||dw>1.5||dh>1.5)d.dos.push([ins.map(i=>i.id).join('+'),Math.round(db),Math.round(dw),Math.round(dh)]);}
 for(const i of [...root.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=file]),select')].filter(vis).filter(e=>!big(e))){const h=Math.round(i.getBoundingClientRect().height);d.alturas[h]=(d.alturas[h]||0)+1;}
 for(const e of root.querySelectorAll('*')){if(!vis(e))continue;const r=e.getBoundingClientRect();if(r.right>W+0.5||r.left<-0.5)d.fuera.push((e.id||e.className||e.tagName).toString().slice(0,30));}
 if(root.scrollWidth>root.clientWidth+1)d.fuera.push('scroll-horizontal');
 return d;}"""
SHEETS=["shSettings();shSetField('sal')","shSettings();shIng(true)","shSettings();shSetField('lang')","shSync()","shMore()","shDebt('d1')","shDebt('')","shPay('d1');document.querySelectorAll('#sheet details').forEach(x=>x.open=true)","shExtra()","shEss()","shBudget()","shFund('add')","shFund('use')","shYearly(S.yearly[0].id)","shYearly('')","shYearlyView(S.yearly[0].id)","shHist('d1')","shTotal()","shSyncJoin()","shSetField('name')","shSetField('sal')","shSetField('pay')","shSetField('lang')","shSetField('theme')"]  # 16a (6l Q): las hojas chicas de Ajustes  # spec 6l T6: sin shUntil (el recibo se quitó)
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for nom,(w,h) in IPHONES.items():
      for tema in ('light','dark'):
        ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=3,is_mobile=True,has_touch=True,user_agent=UA,locale='es-CR',color_scheme=tema)
        await ctx.add_init_script("window.HC_RESPALDO=true")  # v7.62 · U1: mide también la hoja «Tu respaldo», que en la beta está apagada
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(APP);await pg.wait_for_timeout(300)
        await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='%s';save(true);applyTheme();render()"%('dark' if tema=='dark' else 'light'))
        # spec 6l T4d: Ajustes es una pantalla dentro de la página (como Armá tu plan), no una hoja; se mide como pantalla (nada fuera, filas de borde a borde)
        # y sus hojas chicas (un dato, Idioma) como hojas
        vistas=[('pantalla:ajustes',"wiz=null;closeSheet(true);setScr=null;render();shSettings()")]+[('hoja:'+s,"wiz=null;closeSheet(true);setScr=null;render();"+s) for s in SHEETS]+[('wiz:%d'%i,"closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"%i) for i in range(6)]  # cierre de v7.60 (revisor de pantallas, 3): del paso 4 al 5 se elige un camino (wizNext no pasa del 4); antes «wiz:5» medía el paso 4
        for n,js in vistas:
          try: await pg.evaluate(js)
          except Exception as e: R[f'{nom}-{tema}-{n}']={'error':str(e)[:100]};continue
          await pg.wait_for_timeout(450)
          if n.startswith('pantalla'):
            m=await pg.evaluate(MED.replace("const sh=document.getElementById('sheet'),open=sheetOpen(),root=open?sh:document.getElementById('view')","const open=true,root=document.getElementById('view')"))
            m['filas']=await pg.evaluate("[...document.querySelectorAll('#view .set-scr .door')].filter(d=>{const r=d.getBoundingClientRect(),v=document.getElementById('view').getBoundingClientRect(),cs=getComputedStyle(document.getElementById('view'));return Math.abs(r.left-(v.left+parseFloat(cs.paddingLeft)))>1.5||Math.abs(v.right-parseFloat(cs.paddingRight)-r.right)>1.5}).map(d=>d.innerText.slice(0,20))")
            if m['filas']: m['anchos']=m['anchos']+[['fila',f] for f in m['filas']]
          elif n.startswith('wiz'):
            m=await pg.evaluate(MED.replace("const sh=document.getElementById('sheet'),open=sheetOpen(),root=open?sh:document.getElementById('view')","const open=true,root=document.querySelector('.wiz')||document.getElementById('view')"))
            m['paso']=await pg.evaluate("wiz?wiz.step:null");m['paso_esperado']=int(n.split(':')[1])  # la vista tiene que estar en su paso
          else: m=await pg.evaluate(MED)
          R[f'{nom}-{tema}-{n}']=m
          if SHOTS and tema=='dark': await pg.screenshot(path=f"{SHOTS}/{nom}-{n.replace(':','_').replace('(','').replace(')','').replace(chr(39),'').replace('.','_')}.png")
        R[f'{nom}-{tema}-errores']=errs
        await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  malos=[]
  pads={}  # por ancho: todas las hojas con el mismo margen (v8, spec 6v8.8: 24 px, 20 bajo 360; la 7.114 tiene 22 en todos)
  for k,v in R.items():
    if k.endswith('errores'):
      if v: malos.append(k)
      continue
    if not v or 'error' in v: malos.append(k); continue
    if '-hoja:' in k: pads.setdefault(k.split('-')[0],set()).add(tuple(v['pad']))
    if v['fuera'] or v['anchos'] or v['dos'] or len(v['alturas'])>1 or v.get('paso')!=v.get('paso_esperado'): malos.append(k)
  for ancho,ps in pads.items():
    if len(ps)!=1: malos.append('margenes_distintos_entre_hojas:'+ancho+':'+str(sorted(ps)))
  assert not malos, malos
asyncio.run(main())
