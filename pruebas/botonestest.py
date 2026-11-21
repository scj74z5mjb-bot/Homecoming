# v7.47 · todos los botones (4 pestañas, 19 hojas, Armá tu plan paso a paso) a 320, 360 y 390 px, de día y de noche (usa assert):
# ninguno se sale de la pantalla, ninguno corta su texto, y los botones iguales puestos en columna calzan (así se vio «Cambiar» en «Hasta que te paguen»).
import asyncio,json,sys,os
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','app','index.html'))
OUT=None
MEASURE=r"""(name)=>{const root=sheetOpen()?document.getElementById('sheet'):document.body,W=innerWidth,bs=[...root.querySelectorAll('button,.btn,.chip,[data-action]')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(b).visibility!=='hidden'});
 const out={fuera:[],cortado:[],columnas:[],flechas_pagos:[]};
 /* v7.64 (6m.4 c, L32 13b-a; P19, P20): el carrusel de Deudas y la tira de stickers de Progreso se deslizan de lado: lo que queda fuera de la parte que se ve NO es un botón perdido, mientras se pueda llegar a él
    deslizando. Un botón que está fuera de la pantalla dentro de un deslizador de verdad (overflow-x auto o scroll con contenido de sobra) se lleva a la vista (se centra en su deslizador) y se mide ahí: tiene que
    caber entero en la pantalla. Fuera de un deslizador, o en uno que no se desliza (overflow oculto), sigue contando como fuera. Después se devuelve el deslizador a donde estaba. */
 const deslizador=b=>{let x=b.parentElement;while(x&&x!==document.body){const o=getComputedStyle(x).overflowX;if((o==='auto'||o==='scroll')&&x.scrollWidth>x.clientWidth+1)return x;x=x.parentElement}return null};
 for(const b of bs){let r=b.getBoundingClientRect();const lab=(b.textContent||b.getAttribute('aria-label')||b.className).trim().slice(0,30);
   if(r.right>W+0.5||r.left<-0.5){const d=deslizador(b);if(d){const antes=d.scrollLeft,dr=d.getBoundingClientRect();d.scrollLeft+=(r.left+r.width/2)-(dr.left+dr.width/2);r=b.getBoundingClientRect();d.scrollLeft=antes;}}
   if(r.right>W+0.5||r.left<-0.5)out.fuera.push([lab,Math.round(r.left),Math.round(r.right)]);
   if(b.scrollWidth>b.clientWidth+1&&getComputedStyle(b).overflow!=='visible')out.cortado.push(lab);}
 /* v7.64 (6m.9; P23): en «Pagos de este mes» la flechita de cada fila (.mp-open) va pegada al nombre, no alineada con las de las otras filas: no entra en la comparación de columnas. En su lugar se mide
    lo que 6m.9 y L32 5c-b piden de ella: un botón de 44 × 44 y pegado al final del nombre de su deuda (a 6 px o menos, de un lado o del otro). */
 for(const b of bs){if(!b.classList.contains('mp-open'))continue;const r=b.getBoundingClientRect(),n=b.previousElementSibling,g=document.createRange();g.selectNodeContents(n);const rs=[...g.getClientRects()],nr=rs[rs.length-1];
   if(r.width<44-0.5||r.height<44-0.5||Math.abs(r.left-nr.right)>6)out.flechas_pagos.push([n.textContent.trim().slice(0,20),Math.round(r.width),Math.round(r.height),Math.round((r.left-nr.right)*10)/10]);}
 /* botones de la misma clase en filas hermanas, uno debajo del otro: tienen que calzar a la derecha o a la izquierda */
 const g={};for(const b of bs){if(!b.className||typeof b.className!=='string'||b.classList.contains('mp-open'))continue;const row=b.parentElement,k=b.className+'|'+(row&&row.parentElement?row.parentElement.className+'>'+row.className:'');(g[k]=g[k]||[]).push(b);}
 for(const [k,L] of Object.entries(g)){if(L.length<2)continue;const R=L.map(b=>b.getBoundingClientRect());const tops=new Set(R.map(r=>Math.round(r.top)));if(tops.size<2)continue;
   /* v7.64 (6m.1 f, 6m.2): las cajitas de Hoy van en 2 × 2: dos iguales en la misma fila no comparten borde con las de la otra fila. Si hay dos botones con el mismo alto de fila es una cuadrícula, y lo que tiene que calzar
      es cada columna de ella (los de la misma izquierda: la misma derecha); si no, como antes (todos calzan a la derecha o a la izquierda) */
   const cuadricula=tops.size<R.length;
   if(cuadricula){const cols=[];R.forEach((r,i)=>{const c=cols.find(c=>Math.abs(c.l-r.left)<=1.5);if(c)c.i.push(i);else cols.push({l:r.left,i:[i]});});
     for(const c of cols){if(c.i.length<2)continue;const rs=c.i.map(i=>R[i].right),dr=Math.max(...rs)-Math.min(...rs);
       if(dr>1.5)out.columnas.push([k.slice(0,70),c.i.map(i=>L[i].textContent.trim().slice(0,14)).slice(0,4),0,Math.round(dr)]);}continue;}
   const rs=R.map(r=>r.right),ls=R.map(r=>r.left),dr=Math.max(...rs)-Math.min(...rs),dl=Math.max(...ls)-Math.min(...ls);
   if(Math.min(dr,dl)>1.5)out.columnas.push([k.slice(0,70),L.map(b=>b.textContent.trim().slice(0,14)).slice(0,4),Math.round(dl),Math.round(dr)]);}
 return out;}"""
SHEETS=["shMonth()","shTotal()","shSettings()","shSync()","shMore()","shDebt('d1')","shDebt('')","shPay('d1')","shExtra()","shEss()","shBudget()","shFund('add')","shYearly(S.yearly[0].id)","shYearlyView(S.yearly[0].id)","shHist('d1')","shSyncJoin()","shAlbum()","shPays()","shWay()","shSetField('name')","shSetField('sal')","shIng(true)","shSetField('pay')","shSetField('lang')","shSetField('theme')","shSettings();document.querySelector('.dn-pie button').click()"]  # v7.66 · 6o.2 b: shIng(true) son los campos de la hoja del ingreso  # 16a (6l Q): las hojas chicas de Ajustes  # spec 6l T6: sin shUntil (el recibo se quitó)  # v7.52 · Progreso B: el álbum, la lista entera de pagos y «Cuánto del camino llevás» viven en su hoja; Ajustes B: «Tu respaldo» y «Más» (unión de los dos carriles)
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for W in (320,360,390):
      for tema in ('light','dark'):
        ctx=await b.new_context(viewport={'width':W,'height':800},color_scheme=tema,device_scale_factor=2,locale='es-CR')
        await ctx.add_init_script("window.HC_RESPALDO=true")  # v7.62 · U1: mide también la hoja «Tu respaldo» (shSync), que en la beta está apagada
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(APP);await pg.wait_for_timeout(300)
        await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='%s';save(true);applyTheme();render()"%('dark' if tema=='dark' else 'light'))
        vistas=[]
        for tab in ('today','debts','savings','progress'):
          vistas.append(('tab:'+tab,"closeSheet(true);tab='%s';render()"%tab))
        for sh in SHEETS: vistas.append(('hoja:'+sh,"closeSheet(true);"+sh))
        for st in range(6): vistas.append(('wiz:%d'%st,"closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"%st))  # cierre de v7.60 (revisor de pantallas, 3): del paso 4 al 5 se elige un camino; antes «wiz:5» medía el paso 4
        for n,js in vistas:
          try: await pg.evaluate(js)
          except Exception as e: R[f'{W}-{tema}-{n}']={'error':str(e)[:120]};continue
          await pg.wait_for_timeout(450)
          try: await pg.wait_for_function("document.getAnimations().every(a=>{if(a.playState!=='running')return true;let t=null;try{t=a.effect&&a.effect.getComputedTiming();}catch(e){}return !t||!isFinite(t.endTime)})",timeout=4000,polling=50)  # v7.66.7 · con la máquina cargada, el paso 5 todavía se deslizaba a los 450 ms («Empezar mi plan» medido 8 px corrido): se mide cuando termina lo que se mueve (las animaciones sin fin no cuentan)
          except Exception: pass
          m=await pg.evaluate(MEASURE,n)
          if n.startswith('wiz:'):
            st=await pg.evaluate("wiz?wiz.step:null")
            if st!=int(n[4:]): m['paso']=[st,int(n[4:])]  # la vista no llegó a su paso
          if m['fuera'] or m['cortado'] or m['columnas'] or m['flechas_pagos'] or m.get('paso'): R[f'{W}-{tema}-{n}']=m
        await pg.evaluate("wiz=null;closeSheet(true);render()")
        R[f'{W}-{tema}-errores']=errs
        await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  # a propósito sin columna: dos controles distintos de Ajustes (idioma y tema). (Los enlaces «Bola de nieve · Avalancha» ya no existen: spec 6l, D3-A.)
  PERMITIDO=('on|>seg',)
  malos=[]
  for k,v in R.items():
    if k.endswith('errores'):
      if v: malos.append(k)
      continue
    if 'error' in v: malos.append(k); continue
    if v['fuera'] or v['cortado'] or [c for c in v['columnas'] if not c[0].startswith(PERMITIDO)] or v['flechas_pagos'] or v.get('paso'): malos.append(k)
  assert not malos, malos
asyncio.run(main())
