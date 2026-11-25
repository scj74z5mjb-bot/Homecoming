# v7.49 · márgenes de formularios y hojas en tamaños de iPhone (SE 375×667, 13/14 390×844, Pro Max 430×932 y 320×568), de día y de noche (usa assert).
# En cada hoja y en cada paso de Armá tu plan: el mismo margen en todas las hojas; campos, botones anchos, segmentados y filas de cuentas
# de borde a borde del margen; filas de dos campos con el mismo ancho, alto y borde de abajo; todos los campos del mismo alto; nada fuera de pantalla.
# Es Chromium con tamaño, toque y agente de iPhone: no es Safari. Con SHOTS=/carpeta guarda capturas de noche para mirarlas.
import asyncio,json,os,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.path.join(os.environ.get('APP_DIR') or os.path.join(os.path.dirname(__file__),'..','app'),'index.html'))  # APP_DIR=carpeta prueba otra versión (p. ej. la 7.114)
MUTANTE=os.environ.get('MUTANTE')  # 1: «Idioma» 24 px más angosta que su pantalla; 2: los datos de «Tus números» 24 px más angostos que su grupo. Las dos tienen que fallar (fila 45); 3: la fila del paso 1 (#v8Par, 6v8.81) con columnas disparejas; 4: esa fila 24 px antes del borde. Las dos tienen que fallar a 390 y 430
# v8 (spec 6v8.1 fila 24): Ajustes va en cuatro grupos (.aj-grupo) que se abren y se cierran; al entrar solo «Tus números» está abierto.
# Antes se medía cada .door contra el margen de #view, y las filas de los grupos cerrados (sin caja, ancho 0) salían todas como «no de borde a borde».
# Ahora se abren todos los grupos y cada fila (.door, los botones que subieron de «Más» y «Borrar todo») tiene que ir de borde a borde de su grupo
# (la caja de adentro de .aj-grupo), todas con el mismo borde izquierdo y derecho, y dentro de la pantalla. Sin grupos (la 7.114) el grupo es #view, como antes.
FILAS=r"""(modo)=>{const v=document.getElementById('view'),W=innerWidth;
 const caja=e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return [r.left+parseFloat(cs.borderLeftWidth)+parseFloat(cs.paddingLeft),r.right-parseFloat(cs.borderRightWidth)-parseFloat(cs.paddingRight)];};
 const malas=[],bordes=[];
 /* fila 45 (spec 6v8.40, «Tus números a la vista»): arriba, los seis datos en su rejilla: cada uno dentro de su grupo y la rejilla de borde a borde */
 if(modo==='arriba'){if(document.documentElement.dataset.reac!=='numeros-a-la-vista')return [['sin «Tus números a la vista»']];
   const g=document.querySelector('#view .aj-grupo[data-g=num]'),ds=g?[...g.querySelectorAll('.reac-dato')]:[];if(ds.length!==6)return [['datos',ds.length]];
   const fl=g.querySelector('.aj-filas'),[GL,GR]=caja(g),fr=fl.getBoundingClientRect(),[L,R]=caja(fl);   /* el bloque de los datos, de borde a borde del grupo; los datos, de borde a borde del bloque */
   if(Math.abs(fr.left-GL)>1.5||Math.abs(GR-fr.right)>1.5)malas.push(['bloque',Math.round(fr.left-GL),Math.round(GR-fr.right)]);
   for(const d of ds){const r=d.getBoundingClientRect(),n=d.innerText.slice(0,20);if(r.width===0){malas.push([n,'oculta']);continue;}
     if(r.left<L-1.5||r.right>R+1.5)malas.push([n,'sale',Math.round(r.left-L),Math.round(R-r.right)]);if(r.left<-0.5||r.right>W+0.5)malas.push([n,'fuera']);}
   const ls=ds.map(d=>d.getBoundingClientRect().left),rs=ds.map(d=>d.getBoundingClientRect().right);
   if(Math.abs(Math.min(...ls)-L)>1.5||Math.abs(R-Math.max(...rs))>1.5)malas.push(['rejilla',Math.round(Math.min(...ls)-L),Math.round(R-Math.max(...rs))]);
   return malas;}
 /* la pantalla de un grupo: cada fila de borde a borde de la pantalla, como antes en su grupo */
 const p=document.querySelector('#sheet.open .reac-pant');if(!p)return [['sin pantalla']];
 const filas=[...new Set(p.querySelectorAll('.door,.aj-filas>*,.aj-borrar'))],[L,R]=caja(p.querySelector('.aj-filas')?p:p);
 for(const d of filas){const r=d.getBoundingClientRect(),n=d.innerText.slice(0,20);
   if(r.width===0){malas.push([n,'oculta']);continue;}
   bordes.push([r.left,r.right]);
   if(Math.abs(r.left-L)>1.5||Math.abs(R-r.right)>1.5)malas.push([n,Math.round(r.left-L),Math.round(R-r.right)]);
   if(r.left<-0.5||r.right>W+0.5)malas.push([n,'fuera']);}
 if(bordes.length){const ls=bordes.map(b=>b[0]),rs=bordes.map(b=>b[1]);
   if(Math.max(...ls)-Math.min(...ls)>1.5||Math.max(...rs)-Math.min(...rs)>1.5)malas.push(['desalineadas',Math.round(Math.max(...ls)-Math.min(...ls)),Math.round(Math.max(...rs)-Math.min(...rs))]);}
 return malas;}"""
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
 const full=[...root.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=file]),select,textarea,.btn.wide,.seg,.brk,.two,.chips.order,#v8Par')].filter(vis).filter(e=>!big(e));
 for(const e0 of full){const e=(e0.classList.contains('brk')&&e0.closest('.wz-card'))||e0; /* v7.60.2 · el recibo del paso 5 va dentro de su cajita (.wz-card, 15 px de borde y relleno por lado): de borde a borde tiene que ir la cajita */
   const par=e.closest('#v8Par');if(par&&e!==par&&getComputedStyle(par).display==='grid')continue; /* spec 6v8.81 (punto 6): desde 390 el saldo y la tasa del paso 1 van en una fila (#v8Par, grid de dos columnas); se mide como un .two: la fila de borde a borde y sus dos campos parejos */
   if(e.closest('.two')&&e.tagName!=='DIV'||e.closest('.two')&&!e.classList.contains('two'))continue;const r=e.getBoundingClientRect();const dl=r.left-L,dr=R-r.right;
   if(Math.abs(dl)>1.5||Math.abs(dr)>1.5)d.anchos.push([(e.id||e.className||e.tagName).toString().slice(0,30),Math.round(dl),Math.round(dr)]);}
 for(const t of [...root.querySelectorAll('.two,#v8Par')].filter(vis).filter(t=>t.id!=='v8Par'||getComputedStyle(t).display==='grid')){const ins=[...t.querySelectorAll('input:not([type=checkbox]):not([type=radio]),select')].filter(vis);if(ins.length<2)continue;const r=ins.map(i=>i.getBoundingClientRect());
   const db=Math.max(...r.map(x=>x.bottom))-Math.min(...r.map(x=>x.bottom)),dw=Math.max(...r.map(x=>x.width))-Math.min(...r.map(x=>x.width)),dh=Math.max(...r.map(x=>x.height))-Math.min(...r.map(x=>x.height));
   if(db>1.5||dw>1.5||dh>1.5)d.dos.push([ins.map(i=>i.id).join('+'),Math.round(db),Math.round(dw),Math.round(dh)]);}
 for(const i of [...root.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=file]),select')].filter(vis).filter(e=>!big(e))){const h=Math.round(i.getBoundingClientRect().height);d.alturas[h]=(d.alturas[h]||0)+1;}
 for(const e of root.querySelectorAll('*')){if(!vis(e))continue;const r=e.getBoundingClientRect();if(r.right>W+0.5||r.left<-0.5)d.fuera.push((e.id||e.className||e.tagName).toString().slice(0,30));}
 if(root.scrollWidth>root.clientWidth+1)d.fuera.push('scroll-horizontal');
 return d;}"""
SHEETS=["shSettings();shSetField('sal')","shSettings();shIng(true)","shSettings();shSetField('lang')","shSync()","shMore()","shDebt('d1')","shDebt('')","shPay('d1');document.querySelectorAll('#sheet details').forEach(x=>x.open=true)","shExtra()","shEss()","shBudget()","shFund('add')","shFund('use')","shYearly(S.yearly[0].id)","shYearly('')","shYearlyView(S.yearly[0].id)","shHist('d1')","shTotal()","shSyncJoin()","shSetField('name')","shSetField('sal')","shSetField('pay')","shSetField('lang')","shSetField('theme')","shSettings();document.querySelector('.dn-pie button').click()"]  # 16a (6l Q): las hojas chicas de Ajustes  # spec 6l T6: sin shUntil (el recibo se quitó)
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
        vistas=[('pantalla:ajustes',"wiz=null;closeSheet(true);setScr=null;render();shSettings()")]+[('hoja:ajustes-'+g,"wiz=null;closeSheet(true);setScr=null;render();shSettings()") for g in ('app','datos','ayuda')]+[('hoja:'+s,"wiz=null;closeSheet(true);setScr=null;render();"+s) for s in SHEETS]+[('wiz:%d'%i,"closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"%i) for i in range(6)]  # cierre de v7.60 (revisor de pantallas, 3): del paso 4 al 5 se elige un camino (wizNext no pasa del 4); antes «wiz:5» medía el paso 4
        for n,js in vistas:
          try: await pg.evaluate(js)
          except Exception as e: R[f'{nom}-{tema}-{n}']={'error':str(e)[:100]};continue
          await pg.wait_for_timeout(450)
          if n.startswith('pantalla'):
            m=await pg.evaluate(MED.replace("const sh=document.getElementById('sheet'),open=sheetOpen(),root=open?sh:document.getElementById('view')","const open=true,root=document.getElementById('view')"))
            # v8 (spec 6v8.1 fila 24): primero lo de siempre con solo «Tus números» abierto (arriba); después se abren todos los grupos y se miden las filas contra su grupo
            # fila 45 (spec 6v8.40): arriba los seis datos en su rejilla; «Preferencias», «Tus datos» y «Ayuda» se miden como hojas (hoja:ajustes-…)
            if MUTANTE=='2': await pg.add_style_tag(content="#view .aj-grupo[data-g=num] .aj-filas{margin-right:24px!important}")
            m['filas']=await pg.evaluate(FILAS,'arriba')
            if m['filas']: m['anchos']=m['anchos']+[['fila']+f for f in m['filas']]
          elif n.startswith('hoja:ajustes-'):   # fila 45: se toca la fila del grupo, como una persona, y se mide su pantalla
            g=n.split('-',1)[1]
            try: await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=%s] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla %s (fila 45)');b.click()})()"%(g,g))
            except Exception as e: R[f'{nom}-{tema}-{n}']={'error':str(e)[:100]};continue
            await pg.wait_for_timeout(450)
            if MUTANTE=='1': await pg.add_style_tag(content="#sheet .reac-pant .door[data-k=lang]{width:calc(100% - 24px)!important}")
            m=await pg.evaluate(MED)
            m['filas']=await pg.evaluate(FILAS,'pantalla')
            if m['filas']: m['anchos']=m['anchos']+[['fila']+f for f in m['filas']]
          elif n.startswith('wiz'):
            if MUTANTE=='3': await pg.add_style_tag(content="#v8Par{grid-template-columns:minmax(0,3fr) minmax(0,2fr)!important}")  # 6v8.81: la fila del paso 1 con columnas disparejas
            if MUTANTE=='4': await pg.add_style_tag(content="#v8Par{margin-right:24px!important}")  # 6v8.81: la fila del paso 1 sin llegar al borde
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
