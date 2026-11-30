import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME); R={}; lay=[]
    for W in [390,360,320]:
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR'); await ctx.add_init_script('window.__v8Logros=true'); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("S=sample();save();tab='progress';render()"); await pg.wait_for_timeout(2200)
      # v7.64 (L32 13b-a/13b-b): la tira de Progreso se desliza (26 stickers en una fila). Lo que queda fuera de su caja no se ve y no cuenta; lo que se ve tiene que caber en la pantalla,
      # la caja misma cabe, y el cuarto asoma 10 px (la tira usa el margen de la tarjeta, 22 px, menos lo que hay entre stickers: 12 px, y 8 px a 340 o menos, donde asoma 14)
      MID='''(W)=>{const out=[],tr=document.querySelector('#stkCard .stk-tira'),tq=tr?tr.getBoundingClientRect():null;document.querySelectorAll('.ach-row,.ach-slot,.ach-t,.reel,.stk-tira figure,.stk-tira figcaption,.slot-wm,.slot-no').forEach(e=>{const q=e.getBoundingClientRect();if(!q.width)return;if(tq&&tr.contains(e)&&(q.left>=tq.right-1||q.right<=tq.left+1||q.right>tq.right+1||q.left<tq.left-1))return;if(q.right>W-1||q.left<-1)out.push(e.className+' '+Math.round(q.left)+'-'+Math.round(q.right));});
        let asoma=null;if(tq){if(tq.left<-1||tq.right>W+1)out.push('tira '+Math.round(tq.left)+'-'+Math.round(tq.right));const f=[...tr.children].find(x=>{const r=x.getBoundingClientRect();return r.left<tq.right-1&&r.right>tq.right+1;});asoma=f?Math.round((tq.right-f.getBoundingClientRect().left)*10)/10:null;}
        /* v7.52 · en la fila de tres, lo escrito en la cajita no se sale de ella (a 320 «homecoming» medía 72 en una cajita de 66) */
        document.querySelectorAll('.ach-slot').forEach(s=>{ /* v7.82 · 6w.8: sin tira, se miran las cajitas del álbum */const q=s.getBoundingClientRect();s.querySelectorAll('.slot-wm,.slot-no').forEach(x=>{const r=x.getBoundingClientRect();if(r.width&&(r.left<q.left+1||r.right>q.right-1))out.push('dentro '+x.className+' '+Math.round(r.width)+'>'+Math.round(q.width));});});
        const fl=document.getElementById('stkCard'),fq=fl?fl.getBoundingClientRect():null;return {out,docW:document.documentElement.scrollWidth,asoma,tira:!!tr,fila:fq?[Math.round(fq.left),Math.round(fq.right),Math.round(fq.height)]:null};}'''
      m=await pg.evaluate(MID,W)
      # v7.82 · spec 6w.8: la tira se cambia por la fila «Tus logros» (#stkCard): no hay tira y la fila cabe en la pantalla
      if m['out'] or m['docW']>W or m['tira'] or not m['fila'] or m['fila'][0]<0 or m['fila'][1]>W or m['fila'][2]<40: lay.append((W,'pantalla',m))
      await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(500)  # v7.52 · Progreso B: el álbum completo vive en su hoja (spec 6l A, F4)
      m=await pg.evaluate(MID,W)
      if m['out'] or m['docW']>W: lay.append((W,'album',m))
      if W==390:
        R['sample_earned']=await pg.evaluate("achievements().filter(a=>a.ok).map(a=>a.id)")
        R['count_text']=await pg.evaluate("document.querySelector('.ach .steps-count span').textContent")
        R['streak_sample']=await pg.evaluate("onTimeStreak()")
        R['secret_hidden']=await pg.evaluate("[...document.querySelectorAll('.ach-row')].filter(r=>r.textContent.includes('Sorpresa')).length")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
        R['reel_back_to_text']=await pg.evaluate("[...document.querySelectorAll('.jar-hero [data-roll]')].every(e=>!e.querySelector('.reel')&&e.textContent===hrs(+e.dataset.roll))")  # v7.24: al terminar vuelve a ser texto
        R['reel_present']=await pg.evaluate("(()=>{for(const k in rolled)delete rolled[k];render();return document.querySelectorAll('.jar-hero .reel').length})()")
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='a1.png'); await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(400); await pg.evaluate("document.querySelector('#sheet .ach').scrollIntoView();document.querySelector('.ach-list').scrollTop=0"); await pg.wait_for_timeout(300); await pg.screenshot(path='a2.png')
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
        # fresh user: nothing earned; then one payment -> toast + drop
        await pg.evaluate("S.onboarded=false;onbStep=6;onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;render()"); await pg.wait_for_timeout(300)
        R['reveal_reels']=await pg.evaluate("document.querySelectorAll('#revealNum .reel').length")
        await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
        R['fresh_earned']=await pg.evaluate("achievements().filter(a=>a.ok).map(a=>a.id)")
        await pg.click('.focus-card [data-action=pay]'); await pg.wait_for_timeout(400); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
        R['after_pay_earned']=await pg.evaluate("(S.earned||[]).slice()")
        R['toast_after_pay']=await pg.evaluate("document.getElementById('toast').textContent")
        await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(100)
        # v7.52 · el sticker que cae (6h) cae a la vista, en la tarjeta de los tres: el último ganado; los otros que se ganaron con el mismo pago caen al abrir el álbum
        R['drop_in_tira']=await pg.evaluate("[...document.querySelectorAll('#stkCard .ach-stk.drop')].map(e=>e.closest('[data-id]').dataset.id)")
        R['drop_in_tira_ok']=R['drop_in_tira']==[]   # v7.82 · spec 6w.8: sin tira, todos los ganados con el pago caen al abrir el álbum (drop_all_fall_once)
        await pg.wait_for_timeout(500); await pg.screenshot(path='a3.png')
        await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(100)
        R['drop_in_album']=await pg.evaluate("[...document.querySelectorAll('#sheet .ach-stk.drop')].map(e=>e.closest('[data-id]').dataset.id)")
        R['drop_anim']=len(R['drop_in_tira'])+len(R['drop_in_album'])
        R['drop_all_fall_once']=sorted(R['drop_in_tira']+R['drop_in_album'])==sorted(R['after_pay_earned'])
        await pg.evaluate("closeSheet(true);S.lang='en';render();shAlbum()"); await pg.wait_for_timeout(200); R['en_ok']=await pg.evaluate("document.querySelector('.ach-g').textContent")
        await pg.evaluate("closeSheet(true);S.lang='es';render()")
        # reduced motion path
        ctx2=await b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); await ctx2.add_init_script('window.__v8Logros=true'); pg2=await ctx2.new_page(); e2=[]; pg2.on('pageerror',lambda e:e2.append(str(e)))
        await pg2.goto(APP); await pg2.evaluate("S=sample();save();render()"); await pg2.wait_for_timeout(300)
        R['reduced_motion_plain']=await pg2.evaluate("document.querySelector('#hoursCard .num').textContent.trim()")  # v7.64 (spec 6m.1 f): las horas van en el número de la cajita (.num); antes en .dato
        R['reduced_motion_no_reels']=await pg2.evaluate("!document.querySelector('#hoursCard .reel')"); R['errors_rm']=e2; await ctx2.close()
      R[f'errors_{W}']=errs; await ctx.close()
    # v7.52 · Progreso B, «los dos que siguen» (spec 6l A, F4): los dos logros no ganados más cerca de ganarse (prog: llevás ÷ pide), sin sorpresas;
    # empate → orden de ACH_GROUPS y, dentro del grupo, el que pide menos. Reloj fijo: un pago del 1 al 4 del mes gana una sorpresa
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica'); await ctx.add_init_script('window.__v8Logros=true'); pg=await ctx.new_page(); e3=[]
    pg.on('pageerror',lambda e:e3.append(str(e))); pg.on('console',lambda m:e3.append(m.text) if m.type=='error' else None)
    await pg.clock.set_fixed_time('2026-09-20T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
    PICK="(()=>{const k=stkPick();return {got:k.got,last:k.last.map(a=>a.id),next:k.next.map(a=>a.id)}})()"
    NUEVO="S.onboarded=false;onbData.name='';onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbFinish();endTour();S.nameAsked=true;"
    UNA="S.debts=[{id:'d1',name:'Tarjeta',type:'card',balance:500000,apr:30,min:20000,due:15,ins:0}];S.yearly=[];S.planDone=true;S.salary=173000;S.hours=173;"
    CASOS={
     # a) 0 ganados (recién salida de la bienvenida): los dos que siguen, los dos de «Para arrancar» (0 de 1, empate; manda el orden de ACH)
     'a_cero':(NUEVO,{'got':0,'last':[],'next':['plan','ess']}),
     # b) 1 ganado (anotó lo básico): ese y los dos que siguen (Armá tu plan y el primer pago, 0 de 1 en el primer grupo)
     'b_uno':(NUEVO+"S.essentials=520000;",{'got':1,'last':['ess'],'next':['plan','pay1']}),
     # c) empate entre grupos: Dos meses al día (1 de 2), Un mes de ahorro (0,5 de 1) y Una jornada completa (4 de 8 h) van en 0,5; manda ACH_GROUPS (al día, ahorro, horas).
     #    El último ganado es el último que se ganó (S.earned), no el último en el orden de ACH
     'c_empate':(UNA+"S.essentials=100000;S.fund={balance:50000,monthly:0};S.payments=[{id:'q1',debt:'d1',date:'2026-09-10',total:4000,interest:0,ins:0}];S.earned=['plan','ess','fund0','pay1','ontime1'];",
                 {'got':5,'last':['ontime1'],'next':['ontime2','fund1']}),
     # d) solo sorpresas pendientes: no hay «que siguen» (las sorpresas son secretas); los tres últimos ganados
     'd_sorpresas':(UNA+"S.essentials=100000;S.payments=[{id:'q1',debt:'d1',date:'2026-09-10',total:4000,interest:0,ins:0}];S.earned=ACH.filter(a=>!a.secret).map(a=>a.id);",
                 {'got':23,'last':['h2076','debt1','debtall'],'next':[]}),
     # e) todo ganado: los tres últimos
     'e_todo':(UNA+"S.essentials=100000;S.payments=[{id:'q1',debt:'d1',date:'2026-09-10',total:4000,interest:0,ins:0}];S.earned=ACH.map(a=>a.id);",
                 {'got':26,'last':['s_early','s_double','s_dec'],'next':[]}),
     # f) dentro del grupo, el que pide menos: sin pagos este mes y con ₡400 pagados (0 horas), todo va 0; «Un mes al día» (0 de 1) antes que «Dos meses al día» (0 de 2)
     'f_mas_chico':(UNA+"S.essentials=100000;S.fund={balance:0,monthly:0};S.payments=[{id:'q1',debt:'d1',date:'2026-06-10',total:400,interest:0,ins:0}];S.earned=['plan','ess','pay1'];",
                 {'got':3,'last':['pay1'],'next':['ontime1','ontime2']}),
    }
    # spec 6l S (4, v7.56): con 0 ganados ya no sale «Tu primer sticker llega con tu primer pago» (contradecía las dos cajitas que se ganan sin pagar): la frase está vacía en todos los casos
    for k,(js,want) in CASOS.items():
      await pg.evaluate("S=sample();S.toured=true;S.tips={progress:true};"+js+"save();tab='progress';render()"); await pg.wait_for_timeout(200)
      got=await pg.evaluate(PICK); R['siguen_'+k]=got
      # v7.64 (L32 13b-a): la tira trae los 26; lo que se ve al abrir (completo dentro de su caja) es el último ganado y los dos que siguen; primero los ganados, después los demás
      # v7.82 · spec 6w.8: la tira se cambia por la fila «Tus logros · {have} de {need} ›», que abre el álbum; stkPick sigue dando el {have}
      dom=await pg.evaluate("(()=>{const c=document.getElementById('stkCard'),a=c&&c.querySelector('[data-action=album]');return {tira:!!document.querySelector('.stk-tira'),fila:a?a.textContent.replace(/\\s+/g,' ').trim():''}})()")
      R['siguen_'+k+'_pantalla']=dom
      R['siguen_'+k+'_ok']=got==want and not dom['tira'] and dom['fila'].replace('\u00a0',' ').startswith('Tus logros') and f"{want['got']} de 26" in dom['fila'].replace('\u00a0',' ')
    # v7.52 · las tres puertas de Progreso B abren su hoja; desde el álbum y desde la lista, lo que se abre vuelve a ella (6e8)
    await pg.evaluate("S=sample();S.toured=true;S.tips={progress:true};loadDemo('cards');S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(300)
    await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(500)
    R['album_sheet']=await pg.evaluate("({rows:document.querySelectorAll('#sheet .ach-row').length,title:document.querySelector('#sheet h3').textContent,count:document.querySelector('#sheet .steps-count span').textContent})")
    await pg.click('#sheet button.ach-slot.on >> nth=0'); await pg.wait_for_timeout(500); await pg.click('#sheet [data-action=close]'); await pg.wait_for_timeout(500)
    R['album_back_after_zoom']=await pg.evaluate("sheetOpen()&&document.querySelectorAll('#sheet .ach-row').length")==26
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    R['album_sheet_ok']=R['album_sheet']=={'rows':26,'title':'Tu álbum','count':await pg.evaluate("t('ach_count',{done:achievements().filter(a=>a.ok).length,total:26})")}
    way=await pg.evaluate("(document.querySelector('#jarHero [data-action=way] .val')||{}).textContent")
    await pg.click('#jarHero [data-action=way]'); await pg.wait_for_timeout(500)
    R['way']={'door':way,'sheet':await pg.evaluate("document.querySelector('#sheet .body').textContent")}
    R['way_ok']=bool(way) and way.replace('\u00a0','') in R['way']['sheet'].replace('% pagado','%') and await pg.evaluate("document.querySelector('#sheet h3').textContent")=='Cuánto del camino llevás'
    # ronda 1 del adversario (menor 4) · la puerta y su hoja escriben el porcentaje igual («10%» y «10% pagado», como prog_paid), no «10 %» arriba y «10%» abajo
    R['way_same_text_ok']=bool(way) and (way+' pagado') in R['way']['sheet']
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    # v7.111 · spec 6cb (Y) y 6cb.2: la tarjeta del historial (tres pagos y «Ver los 18 pagos ›») pasa a la fila «Historial de pagos ›» con cuántos pagos hay
    # a la derecha, solo el número («como Entradas y salidas · 0»); en Progreso ya no hay filas de pagos
    R['pays_card']=await pg.evaluate("(()=>{const d=document.querySelector('#paysRow [data-action=pays]');return {filas_en_progreso:document.querySelectorAll('#view [data-action=dhist]').length,label:d?((d.querySelector('.dl')||{}).textContent||'').trim():'',val:d?((d.querySelector('.val')||{}).textContent||'').trim():'',n:S.payments.length}})()")
    await pg.click('#paysRow [data-action=pays]'); await pg.wait_for_timeout(500)
    R['pays_sheet_rows']=await pg.evaluate("document.querySelectorAll('#paysList .row-btn').length")
    await pg.click('#paysList .row-btn >> nth=4'); await pg.wait_for_timeout(500); await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(500)
    R['pays_back_after_hist']=await pg.evaluate("sheetOpen()&&!!document.getElementById('paysList')")
    R['pays_ok']=R['pays_card']=={'filas_en_progreso':0,'label':'Historial de pagos','val':'18','n':18} and R['pays_sheet_rows']==18
    # ronda 2 del adversario (N1 y M-N3) · #sheet guardaba su scrollTop de una hoja a otra: con Ajustes abajo (como cuando se carga un ejemplo), «Tu álbum ›» abría
    # sin su título ni el «9 de 26», y con el álbum abajo «Ver los 18 pagos ›» abría en mayo. Ahora una hoja nueva abre arriba; la misma hoja que se vuelve a dibujar
    # no se mueve; y al volver de una hoja a la de antes (la cajita de cerca → el álbum; el historial de una deuda → la lista), queda donde estaba.
    # Como una persona: Ajustes con el dedo (la rueda), cerrar, tocar la puerta. A 320 × 568 (iPhone SE) y 390 × 664 (iPhone 14 en Safari)
    VE="(sel)=>{const s=document.getElementById('sheet'),e=document.querySelector(sel);if(!e)return null;const r=e.getBoundingClientRect(),q=s.getBoundingClientRect();return {y:Math.round(s.scrollTop),ve:r.top>=q.top-1&&r.bottom<=q.bottom+1}}"
    SY="Math.round(document.getElementById('sheet').scrollTop)"
    VISIBLE="(sel)=>{const q=document.getElementById('sheet').getBoundingClientRect();return [...document.querySelectorAll(sel)].findIndex(e=>{const r=e.getBoundingClientRect();return r.top>q.top+20&&r.bottom<q.bottom-20;})}"
    HA={}
    for W_,H_ in ((320,568),(390,664)):
      await pg.set_viewport_size({'width':W_,'height':H_})
      await pg.evaluate("closeSheet(true);S=sample();S.toured=true;S.tips={progress:true};loadDemo('cards');S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(400)
      h={}
      await pg.click('header [data-action=settings]'); await pg.wait_for_timeout(500); await pg.mouse.move(W_/2,H_/2)
      for _ in range(20): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['ajustes_abajo']=await pg.evaluate(SY)
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(200); h['ajustes_redibujada']=await pg.evaluate(SY)
      # unión v7.51 · la hoja pone el foco en su primer campo a los 300 ms: leer a los 200 pasaba por el reloj (con la máquina lenta salía 129). Se mira también después,
      # y lo mismo al volver de «Más ›» (la puerta de abajo de Ajustes) a Ajustes: antes, a los 300 ms Ajustes subía sola hasta «Tu nombre»
      await pg.wait_for_timeout(500); h['ajustes_redibujada_tarde']=await pg.evaluate(SY)
      await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await pg.wait_for_timeout(600); h['mas']=await pg.evaluate("(document.querySelector('#sheet h3')||{}).textContent")
      # 16a (6l Q): Ajustes ya es corto (una fila por dato; a 390 × 664 no baja); la hoja larga de esa puerta es «Más»: se baja hasta el fondo, se vuelve a dibujar y
      # se queda; al volver a Ajustes, Ajustes queda donde estaba; y el álbum, que se abre después de cerrar «Más» bajada, abre arriba
      await pg.mouse.move(W_/2,H_/2)
      for _ in range(20): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['mas_abajo']=await pg.evaluate(SY)
      await pg.evaluate("shMore()"); await pg.wait_for_timeout(200); h['mas_redibujada']=await pg.evaluate(SY)
      await pg.wait_for_timeout(500); h['mas_redibujada_tarde']=await pg.evaluate(SY)
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(800); h['ajustes_tras_mas']=await pg.evaluate(SY)
      await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await pg.wait_for_timeout(600); await pg.mouse.move(W_/2,H_/2)
      for _ in range(20): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['mas_abajo_2']=await pg.evaluate(SY)
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(500)
      await pg.click('#stkCard [data-action=album]'); await pg.wait_for_timeout(600)
      h['album_titulo']=await pg.evaluate(VE,'#sheet h3'); await pg.mouse.move(W_/2,H_/2)
      for _ in range(8): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['album_abajo']=await pg.evaluate(SY)
      await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(200); h['album_redibujada']=await pg.evaluate(SY)
      await pg.locator('#sheet .ach-slot').nth(await pg.evaluate(VISIBLE,'#sheet .ach-slot')).click(); await pg.wait_for_timeout(500)
      h['cajita']=await pg.evaluate("!!document.querySelector('#sheet .stk-zoom')"); await pg.click('#sheet [data-action=close]'); await pg.wait_for_timeout(500)
      h['album_tras_cajita']=await pg.evaluate(SY); await pg.mouse.move(W_/2,H_/2)
      for _ in range(8): await pg.mouse.wheel(0,250); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['album_antes_de_pagos']=await pg.evaluate(SY)
      await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(500)
      await pg.click('#paysRow [data-action=pays]'); await pg.wait_for_timeout(600)   # v7.111 · 6cb: la fila «Historial de pagos ›»
      h['pagos_primera']=await pg.evaluate(VE,'#paysList .row-btn'); await pg.mouse.move(W_/2,H_/2)
      for _ in range(3): await pg.mouse.wheel(0,200); await pg.wait_for_timeout(20)
      await pg.wait_for_timeout(300); h['pagos_abajo']=await pg.evaluate(SY)
      await pg.locator('#paysList .row-btn').nth(await pg.evaluate(VISIBLE,'#paysList .row-btn')).click(); await pg.wait_for_timeout(500)
      h['historial']=await pg.evaluate("!document.getElementById('paysList')&&sheetOpen()"); await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(500)
      h['pagos_tras_historial']=await pg.evaluate(SY)
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      HA[f'{W_}x{H_}']=h
    await pg.set_viewport_size({'width':390,'height':844})
    R['hojas_al_abrir']=HA
    R['hoja_arriba_album_ok']=all(h['mas_abajo_2']>300 and h['album_titulo']['ve'] and h['album_titulo']['y']==0 for h in HA.values())   # 16a: la hoja bajada antes del álbum es «Más». En la v8 esta medida de «Más» es VIEJA por la fila 24 (6v8.1): umbral original, no cuenta en el «X de Y» (Revisión, tanda 12, R2)
    R['hoja_arriba_pagos_ok']=all(h['album_antes_de_pagos']>300 and h['pagos_primera']['ve'] and h['pagos_primera']['y']==0 for h in HA.values())
    R['hoja_redibujada_ok']=all(h['ajustes_redibujada']==h['ajustes_abajo'] and h['ajustes_redibujada_tarde']==h['ajustes_abajo'] and h['mas_abajo']>300 and h['mas_redibujada']==h['mas_abajo'] and h['mas_redibujada_tarde']==h['mas_abajo'] and h['album_redibujada']==h['album_abajo'] for h in HA.values())
    R['hoja_vuelve_ok']=all(h['mas']=='Más' and h['ajustes_tras_mas']==h['ajustes_abajo'] and h['cajita'] and h['album_tras_cajita']==h['album_abajo'] and h['historial'] and h['pagos_abajo']>100 and h['pagos_tras_historial']==h['pagos_abajo'] for h in HA.values())
    # v7.52 · el tarrito y la cajita del mismo logro dicen el mismo número: «137 h», «Faltan 36 h» y «137 de 173 h» (antes el tarrito decía «97 de 133 horas»)
    await pg.evaluate("closeSheet(true);S=sample();S.toured=true;S.tips={progress:true};loadDemo('cards');S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(2300)
    j=await pg.evaluate("(()=>{const J=jarState(),c=[...document.querySelectorAll('#stkCard figure')].find(f=>f.querySelector('[data-id=h'+J.next+']'));return {big:document.querySelector('#jarHero .big').textContent.trim(),txt:document.querySelector('#jarHero p.body').textContent,next:J.next,caja:c?((c.querySelector('figcaption span')||{}).textContent||null):'sin figura'}})()")
    R['jar_cuadra']=j
    # v7.65.1 · spec 6n.6 a y e: el tarrito dice «Faltan 36 h para {name}.» y el sticker que es su meta ya no lleva línea en la tira (el «137 de 173 h» queda en el álbum, 6n.6 f)
    R['jar_cuadra_ok']=j['big']=='137 h' and j['next']==173 and 'Faltan 36 h para ' in j['txt'].replace('\u00a0',' ') and j['caja']=='sin figura'   # v7.82 · 6w.8: ya no hay tira con figuras
    # una hora: «Falta 1 h», no «Faltan 1 h»; en inglés «1 h to go»
    await pg.evaluate("S.debts=[{id:'d1',name:'Tarjeta',type:'card',balance:900000,apr:30,min:20000,due:15,ins:0}];S.salary=173000;S.hours=173;S.payments=[{id:'q1',debt:'d1',date:'2026-09-10',total:172000,interest:0,ins:0}];save();render()"); await pg.wait_for_timeout(2300)
    uno=await pg.evaluate("document.querySelector('#jarHero p.body').textContent")
    await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(2300)
    uno_en=await pg.evaluate("document.querySelector('#jarHero p.body').textContent"); await pg.evaluate("S.lang='es';render()")
    # «137 of 173 h»: la «h» no queda sola en otra línea en la fila de tres (a 320 en inglés partía «137 of 173 / h»)
    R['prog_h_nbsp_ok']=await pg.evaluate("I18N.es.ach_prog_h.endsWith('}\u00a0h')&&I18N.en.ach_prog_h.endsWith('}\u00a0h')")
    R['jar_one_hour']=[uno,uno_en]; R['jar_one_hour_ok']='Falta 1 h para ' in uno.replace('\u00a0',' ') and '1 h to go for ' in uno_en.replace('\u00a0',' ')   # v7.65.1 · 6n.6 a: jar_left_one
    # ronda 1 del adversario (menor 3) · el tarrito («Tu tarrito hacia {name}», ms_N; desde la v7.65.1 «Faltan {n} h para {name}.») y su sticker (ach_hN) nombran igual el mismo logro, en español y en inglés
    # (antes en inglés: «A work week» contra «A week of work», «A full workday» contra «A full day»); lista los que no calzan
    R['jar_name_is_sticker_name']=await pg.evaluate("['es','en'].flatMap(l=>ACH.filter(a=>/^h\\d+$/.test(a.id)).filter(a=>I18N[l]['ms_'+a.id.slice(1)]!==I18N[l]['ach_'+a.id]).map(a=>l+':'+a.id))")
    R['jar_name_is_sticker_name_ok']=R['jar_name_is_sticker_name']==[]
    # v7.52 · regla 6: una fecha rota o con HTML que ya esté adentro sale escapada en las filas de Progreso y en «Ver los N pagos» (dateWords → esc);
    # una fecha buena con basura atrás se lee solo por su parte buena
    await pg.evaluate("closeSheet(true);S=sample();S.toured=true;S.tips={progress:true};loadDemo('cards');S.payments[0].date='<img src=x id=inyectado>';S.payments[1].date='2026-09-19<img src=x id=inyectado2>';save();tab='progress';render();shPays()"); await pg.wait_for_timeout(300)
    R['date_html_escaped']=await pg.evaluate("({img:!!document.getElementById('inyectado')||!!document.getElementById('inyectado2'),texto:[...document.querySelectorAll('[data-action=dhist] .name small')].some(e=>e.textContent==='<img src=x id=inyectado>'),cola:(document.querySelector('#sheet [data-p='+S.payments[1].id+'] .name small')||{}).textContent})")   # v7.111 · 6cb: las filas viven en la hoja (shPays), no en Progreso
    # spec 6l F4: un pago del año en curso dice el día y el mes («19 de setiembre»), sin el año
    R['date_html_escaped_ok']=R['date_html_escaped']=={'img':False,'texto':True,'cola':'19 de setiembre'}
    await pg.evaluate("closeSheet(true)")
    # unión con v7.51 (R2-09) y spec 6l F4: un pago de otro año sale con el año, en Progreso B y en «Ver los N pagos», en los dos idiomas; los del año en curso, sin él
    DOY={}
    for lang in ('es','en'):
      await pg.evaluate(f"closeSheet(true);S=sample();S.toured=true;S.tips={{progress:true}};loadDemo('cards');S.lang='{lang}';S.payments.forEach(p=>p.date='2025-12-20');S.payments[0].date='2026-09-19';S.payments[1].date='2026-01-05';save();tab='progress';render();shPays()"); await pg.wait_for_timeout(300)
      DOY[lang]=await pg.evaluate("(()=>{const f=id=>(document.querySelector('#sheet [data-p='+id+'] .name small')||{}).textContent||null;const P=S.payments;return {hoy:f(P[0].id),enero:f(P[1].id),viejo:f(P[2].id),progreso:[...document.querySelectorAll('#view [data-action=dhist] .name small')].map(e=>e.textContent),hoja:[...document.querySelectorAll('#sheet [data-action=dhist] .name small')].slice(0,3).map(e=>e.textContent)};})()")   # v7.111 · 6cb: Progreso ya no tiene filas de pagos; las tres primeras de la hoja, del más nuevo al más viejo
    await pg.evaluate("closeSheet(true);S.lang='es';save();render()")
    R['date_other_year']=DOY
    R['date_other_year_ok']=DOY=={'es':{'hoy':'19 de setiembre','enero':'5 de enero','viejo':'20 de diciembre de 2025','progreso':[],'hoja':['19 de setiembre','5 de enero','20 de diciembre de 2025']},
                                  'en':{'hoy':'September 19','enero':'January 5','viejo':'December 20, 2025','progreso':[],'hoja':['September 19','January 5','December 20, 2025']}}
    R['errors_siguen']=e3; await ctx.close()
    # v7.52 · a 320 × 568 (iPhone SE) hay algo de Progreso que se toca al abrir: la puerta «Cuánto del camino llevás» entera sobre la barra de pestañas (spec 6l A, F4).
    # Solo a 320 el tarrito va a la derecha y más chico. En los demás tamaños, también los bajos de Safari (360 × 640, 375 × 667, 390 × 664), queda el tarrito aprobado
    # de 190 px (achicarlo fuera de 320 es decisión de Wilmer, ABANICO §4); ahí la puerta puede quedar abajo y se sigue leyendo en el JSON (ve, abajo, barra)
    T320={}
    for W_,H_ in ((320,568),(360,640),(375,667),(390,664),(393,659),(430,740),(390,844),(430,932)):
      for nom,js in (('cards',"loadDemo('cards')"),('base',"loadDemo('base')"),('nueva',"S.onboarded=false;onbData.name='';onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbFinish();endTour();"),('cards_en',"loadDemo('cards');S.lang='en'")):
        ctx=await b.new_context(viewport={'width':W_,'height':H_},locale='es-CR',timezone_id='America/Costa_Rica'); await ctx.add_init_script('window.__v8Logros=true'); pg=await ctx.new_page(); e4=[]
        pg.on('pageerror',lambda e:e4.append(str(e)))
        await pg.clock.set_fixed_time('2026-09-20T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
        await pg.evaluate("S=sample();S.toured=true;S.tips={progress:true};"+js+";S.nameAsked=true;S.toured=true;S.tips={progress:true};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(300)
        r=await pg.evaluate("(()=>{const nav=document.querySelector('.tabs').getBoundingClientRect().top,d=document.querySelector('#jarHero [data-action=way]').getBoundingClientRect(),j=document.querySelector('#jarHero .jar-r,#jarHero>svg');return {ve:d.top>=0&&d.bottom<=nav,abajo:Math.round(d.bottom),barra:Math.round(nav),tarrito:j?Math.round(j.getBoundingClientRect().width):0,ancho:document.documentElement.scrollWidth}})()")
        r['errores']=e4; T320[f'{W_}x{H_}-{nom}']=r; await ctx.close()
    R['tocable_al_abrir']=T320
    # v7.111 · spec 6cb (Y): «La tarjeta de las horas (#jarHero) sin el dibujo del tarrito»: no hay tarrito en ningún tamaño (antes 190 px, y más chico a 320)
    R['tocable_al_abrir_ok']=all(not v['errores'] and v['ancho']<=int(k.split('x')[0]) for k,v in T320.items()) and all(v['ve'] for k,v in T320.items() if k.startswith('320x568')) and all(v['tarrito']==0 for k,v in T320.items()) \
      and all(v['ve'] for k,v in T320.items() if k.startswith(('390x844','430x932')))  # ronda 2 del adversario (M-N2) · en las pantallas altas la puerta también se ve al abrir, y se sigue exigiendo
    # ronda 2 del adversario (M-N1) · en la fila de tres, ningún nombre de logro se parte a media palabra sin guion (a 320 y 340, «Madrugador» medía 81 px en una
    # columna de 70 y quedaba «Madrugad / or»). Se pone cada uno de los 26 nombres, en español y en inglés, en la primera cajita de la fila y se busca, letra por letra,
    # dónde cambia de renglón: solo vale después de un espacio, de un guion o de un guion suave (U+00AD, que se ve como «-» solo si ahí se parte).
    # De cada letra cuenta su último rectángulo: la letra que sigue a un guion suave partido trae uno extra en el renglón de arriba (el del guion)
    CORTES="(()=>{const fc=document.querySelector('.stk-tira figcaption'),tn=fc.firstChild,orig=tn.textContent,out=[];for(const l of ['es','en'])for(const a of ACH){const s=I18N[l]['ach_'+a.id];tn.textContent=s;const r=document.createRange();let top=null;for(let i=0;i<s.length;i++){r.setStart(tn,i);r.setEnd(tn,i+1);const c=[...r.getClientRects()].filter(q=>q.width);if(!c.length)continue;const y=Math.round(c[c.length-1].top);if(top!==null&&y>top+2&&!/[\\s\\-\\u00ad]/.test(s[i-1])&&s[i]!==' ')out.push(l+':'+a.id+':'+s.slice(0,i)+'|'+s.slice(i));top=y;}}tn.textContent=orig;return {col:Math.round(fc.getBoundingClientRect().width),out};})()"
    TC={}
    for W_ in (320,340,360):
      ctx=await b.new_context(viewport={'width':W_,'height':700},locale='es-CR',timezone_id='America/Costa_Rica'); await ctx.add_init_script('window.__v8Logros=true'); pg=await ctx.new_page(); e5=[]
      pg.on('pageerror',lambda e:e5.append(str(e)))
      await pg.clock.set_fixed_time('2026-09-20T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("S=sample();S.toured=true;S.tips={progress:true};loadDemo('small');S.nameAsked=true;S.toured=true;S.tips={progress:true};S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(300)
      # v7.82 · spec 6w.8: la tira (y su fila de tres con los nombres) ya no está; en el álbum los nombres van en filas anchas (.ach-t). Se comprueba que no vuelve.
      TC[W_]={'out':['hay tira'] if await pg.evaluate("!!document.querySelector('.stk-tira figcaption')") else []}; TC[W_]['errores']=e5; await ctx.close()
    R['tira_cortes']=TC
    R['tira_cortes_ok']=all(v['out']==[] and not v['errores'] for v in TC.values())
    # v7.112 · K063 (Revisión del inventario, 7 nov, sección 3, puntos 2 y 8): el «N h» de la tarjeta de las horas, «Faltan N h para {name}.» y el
    # «{have} de {need} h» de cada logro de horas en el álbum, contra una cuenta hecha aquí desde el spec, con estados propios (no los de ejemplo):
    #   horas a casa = capital pagado ÷ (salario ÷ horas al mes), hacia abajo (§ Qué es y §9: «nunca se muestra un logro antes de ganarlo»);
    #   capital de un pago = total − intereses − póliza; metas de horas 8, 40, 173, 346, 519, 1038 y 2076 (6h);
    #   el tarrito: Faltan {meta siguiente − horas} h para {la meta}, «Falta 1 h» con 1 (6n.6 a); el álbum: «{have} de {need} h» con have = mín(meta, horas) (6n.6 f);
    #   las horas con separador de miles («1,038», como la app escribe las horas en todos lados). Con «reducir movimiento» los números no ruedan (6h).
    HM=[8,40,173,346,519,1038,2076]
    def horas_propias(sal,hm,pagos): return int(sum(max(0.0,t-i-s) for t,i,s in pagos)/(sal/hm)+1e-9)
    HP={'a':(173000,173,[(140000,2000,600)],'es'),                                   # 137 h: «Faltan 36 h», «137 de 173 h»
        'b':(950000,173,[(600000,15000,0),(450000.5,0,1200)],'en'),                   # 188 h (hora de ₡5,491.33): «158 h to go», «188 of 346 h»
        'c':(1250000,160,[(5000000,0,0),(3113000,0,0)],'es')}                         # 1,038 h justo en la meta: «Faltan 1,038 h», «1,038 de 2,076 h»
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica',reduced_motion='reduce'); await ctx.add_init_script('window.__v8Logros=true'); pg=await ctx.new_page(); e6=[]
    pg.on('pageerror',lambda e:e6.append(str(e))); pg.on('console',lambda m:e6.append(m.text) if m.type=='error' else None)
    await pg.clock.set_fixed_time('2026-09-20T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(300)
    HPR={}; HPOK=[]; HPALB=[]
    for k,(sal,hm,pagos,lang) in HP.items():
      H=horas_propias(sal,hm,pagos); nxt=next(m for m in HM if m>H)
      P=[{'id':f'hp{i}','debt':'d1','date':f'2026-08-{10+i:02d}','total':t,'interest':it,'ins':ins} for i,(t,it,ins) in enumerate(pagos)]
      await pg.evaluate("(a)=>{closeSheet(true);S=sample();S.toured=true;S.tips={progress:true};S.nameAsked=true;S.debts=[{id:'d1',name:'Tarjeta',type:'card',balance:9000000,apr:30,min:20000,due:15,ins:0}];"
                        "S.yearly=[];S.planDone=true;S.salary=a.sal;S.hours=a.hm;S.payments=a.P;S.earned=[];S.lang=a.lang;save();tab='progress';render()}",{'sal':sal,'hm':hm,'P':P,'lang':lang})
      await pg.wait_for_timeout(300)
      v=await pg.evaluate("(n)=>({big:document.querySelector('#jarHero .big').textContent.trim(),txt:document.querySelector('#jarHero p.body').textContent.trim(),name:t('ach_h'+n)})",nxt)
      left=nxt-H; nm=v['name'][0].lower()+v['name'][1:]
      esp_big=f'{H:,} h'
      esp_txt=(('Falta 1 h para ' if left==1 else f'Faltan {left:,} h para ')+nm+'.') if lang=='es' else (('1 h to go for ' if left==1 else f'{left:,} h to go for ')+nm+'.')
      await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(300)
      alb=await pg.evaluate("[...document.querySelectorAll('#sheet .ach-row')].map(r=>{const b=r.querySelector('[data-id]'),e=r.querySelector('.ach-t em');return [b?b.dataset.id:null,e?e.textContent:null]}).filter(x=>/^h\\d+$/.test(x[0]))")
      esp_alb=[['h'+str(m),None if H>=m else (f'{min(m,H):,} de {m:,} h' if lang=='es' else f'{min(m,H):,} of {m:,} h')] for m in HM]
      alb_n=[[i,(x or '').replace('\u00a0',' ') or None] for i,x in alb]
      HPR[k]={'horas':H,'meta':nxt,'tarjeta':[v['big'],v['txt']],'esperado':[esp_big,esp_txt],'album':alb_n,'album_esperado':esp_alb}
      HPOK.append(v['big'].replace('\u00a0',' ')==esp_big and v['txt'].replace('\u00a0',' ')==esp_txt); HPALB.append(alb_n==esp_alb)
    await pg.evaluate("closeSheet(true);S.lang='es';save();render()")
    R['horas_propias']=HPR
    R['jar_horas_propias_ok']=all(HPOK) and [HPR[k]['horas'] for k in HP]==[137,188,1038]   # control: el modelo da lo que dice cada comentario
    R['album_horas_propias_ok']=all(HPALB)
    R['errors_horas']=e6; await ctx.close()
    await b.close(); R['layout']=lay; print(json.dumps(R,ensure_ascii=False,indent=0))
    # v7.52 · lo de Progreso B se verifica con assert (lo de antes se sigue leyendo en el JSON)
    CHEQUEOS=[k for k in R if k.endswith('_ok') and k.startswith(('siguen_','album_','way','pays_','drop_','jar_','tocable_','date_','prog_h','hoja_','tira_'))]+['reduced_motion_no_reels','album_back_after_zoom','pays_back_after_hist','drop_all_fall_once']
    malos=[k for k in CHEQUEOS if R.get(k) is not True]+[k for k in R if (k.startswith('errors') or k=='layout') and R[k]]
    assert not malos, malos
asyncio.run(main())
