import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# spec 6l A (F2 · Primer uso): idioma a un toque, la pregunta 3 sin «salario neto»,
# el recorrido que no se rompe (capa que bloquea, tarjeta pegada, vuelve si se cerró a medias) y «Más abajo» que no sale nunca (desde la v7.66.2, spec 6r.2; antes: que nunca tapara un botón).
# Usa assert y reloj fijo en hora de Costa Rica. SOLO=idioma|nombre|q3|recorrido|consejos|abajo corre una parte.
# spec 6l N (Wilmer, 3 oct): vuelve la pantalla del nombre, opcional con «Saltar», entre «Empezar» y la primera pregunta (deshace la parte de F2 que la
# sacó). Los pasos de la bienvenida quedan: 0 bienvenida, 1 nombre, 2 deuda, 3 pago, 4 lo que te llega, 5 tus horas. La parte «nombre» mide eso.
import asyncio,json
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes

HOY='2026-10-01T10:00:00-06:00'
SOLO=_os.environ.get('SOLO')
TAMANOS=((320,568),(360,640),(390,844),(430,932))

# v7.66.2 (spec 6r.2): «Más abajo» ya no existe. SIN_CUE dice qué se ve con ese texto (o con #moreCue / .more-cue) y si la pantalla sigue con botones fuera de la vista.
SIN_CUE="""(()=>{const vis=e=>{const a=e.getBoundingClientRect(),cs=getComputedStyle(e);return !e.closest('[hidden]')&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight};
  const vistas=[...document.querySelectorAll('#moreCue,.more-cue,button,[role=button],a')].filter(e=>(e.id==='moreCue'||e.classList.contains('more-cue')||/^(Más abajo|More below)$/i.test(e.textContent.trim()))&&vis(e)).map(e=>e.id||e.textContent.trim());
  const tb=document.querySelector('.tabs'),tbh=tb&&getComputedStyle(tb).display!=='none'?tb.getBoundingClientRect().height:0,vb=innerHeight-tbh;
  const abajo=document.documentElement.scrollHeight-(scrollY+innerHeight)>=24&&[...document.querySelectorAll('#view button,#view [data-action]')].some(e=>{const q=e.getBoundingClientRect();return q.width>0&&q.height>0&&q.bottom>vb+1});
  return {vistas,abajo}})()"""

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,tema='light',locale='es-CR',logros=False):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,locale=locale,timezone_id='America/Costa_Rica',color_scheme=tema)
      if logros: await ctx.add_init_script('window.__v8Logros = true;')   # K233 (spec 6v8.85 punto 6, capa 99f): el caso «consejos» mide el último paso de Progreso = el álbum, que con los logros fuera de la beta no está; solo ese caso los prende
      pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(400)
      return ctx,pg,errs
    async def al_hoy(pg,saltar=True):
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()"); await pg.wait_for_timeout(250)   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
      await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(700)
      if saltar: await pg.click('#tourSkip'); await pg.wait_for_timeout(400)

    # 1) idioma: español aunque el teléfono esté en inglés; «English» arriba en la bienvenida, el nombre, las tres preguntas y la de las horas; después, el engranaje
    if not SOLO or SOLO=='idioma':
      for W,H in TAMANOS:
        ctx,pg,errs=await nueva(W,H,locale='en-US')
        pant=[]
        for paso in range(6):   # bienvenida, nombre (6l N), las tres preguntas y la de las horas (v7.66: onbStep 5; la revelación, el 6, no se mide aquí)
          # Se mide cuando el paso terminó de deslizarse (stepIn: 28 px a la derecha, 0,34 s): a 320, a los 350 ms la sección a veces
          # seguía corrida 2–8 px y la página medía más que la pantalla (fallaba 3 o 4 de 12 corridas, de 3 en 3, en la v7.66 sola y en el ensayo de la v7.72).
          # Si el paso no termina de deslizarse en 3 s, eso falla (desliza_termina) y se mide igual.
          try:
            await pg.wait_for_function("(()=>{const s=document.querySelector('#view section.onb');return !!s&&s.getAnimations().length===0&&getComputedStyle(s).transform==='none'})()",timeout=3000); fin=True
          except Exception: fin=False
          pant.append(await pg.evaluate("""(()=>{const p=document.getElementById('langPill'),q=p.getBoundingClientRect(),br=document.querySelector('.brand').getBoundingClientRect(),th=document.querySelector('header [data-action=theme]').getBoundingClientRect(),g=document.querySelector('header [data-action=settings]');
            return {lang:S.lang,pill:p.textContent,visible:getComputedStyle(p).display!=='none'&&q.width>0,alto:Math.round(q.height),dentro:q.right<=innerWidth&&q.left>=0,brand_no_toca:br.right<=th.left-4,gear_oculto:getComputedStyle(g).display==='none',ancho:document.documentElement.scrollWidth<=innerWidth,letra:parseFloat(getComputedStyle(p).fontSize)}})()""")); pant[-1]['desliza_termina']=fin
          if paso<5:
            if paso>1: await pg.fill('#onbIn',['','','3500000','180000','950000'][paso])
            if paso==4: await pg.select_option('#onbDay','15')   # v7.114 · spec 6bo.8 a: la pregunta de lo que te llega pide el día de pago
            await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
        ok=all(x['lang']=='es' and x['pill']=='English' and x['visible'] and x['alto']>=44 and x['dentro'] and x['brand_no_toca'] and x['gear_oculto'] and x['ancho'] and x['letra']>=14 and x['desliza_termina'] for x in pant)
        R[f'idioma_{W}']=ok
        if not ok: R[f'idioma_{W}_detalle']=pant
        if W==390:
          # un toque: todo en inglés, se guarda, y no se pierde lo que ya escribiste
          await pg.click('[data-action=onb-back]'); await pg.wait_for_timeout(300)
          await pg.fill('#onbIn','190000'); await pg.click('#langPill'); await pg.wait_for_timeout(300)
          R['idioma_toque']=await pg.evaluate("[S.lang,document.getElementById('langPill').textContent,document.querySelector('.onb-q').textContent,document.getElementById('onbIn').value,JSON.parse(localStorage.getItem(KEY)).lang]")==['en','Español','How much reaches you each month?','190,000','en']
          await pg.reload(); await pg.wait_for_timeout(500)
          R['idioma_recarga']=await pg.evaluate("onb()&&S.lang==='en'&&document.getElementById('langPill').textContent==='Español'")
          await pg.click('#langPill'); await pg.wait_for_timeout(300)
          await al_hoy(pg)
          R['idioma_despues_engranaje']=await pg.evaluate("getComputedStyle(document.getElementById('langPill')).display==='none'&&getComputedStyle(document.querySelector('header [data-action=settings]')).visibility!=='hidden'&&!document.body.classList.contains('onb-first')")
          await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(300)
          R['idioma_no_en_arma_tu_plan']=await pg.evaluate("getComputedStyle(document.getElementById('langPill')).display==='none'")
        R[f'idioma_errores_{W}']=errs; await ctx.close()

    # 2) el nombre vuelve a la bienvenida (spec 6l N, Wilmer 3 oct): después de «Empezar», opcional, con «Saltar»; saltarlo lleva a la primera pregunta (Paso 1 de 3)
    if not SOLO or SOLO=='nombre':
      ctx,pg,errs=await nueva()
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(350)
      R['nombre_vuelve']=await pg.evaluate("!!document.getElementById('onbName')&&onbStep===1&&!!document.querySelector('#view [data-action=onb-skip]')")
      if await pg.locator('#view [data-action=onb-skip]').count(): await pg.click('#view [data-action=onb-skip]'); await pg.wait_for_timeout(350)
      R['nombre_saltar_primera_pregunta']=await pg.evaluate("!!document.getElementById('onbIn')&&onbStep===2&&document.querySelector('.onb .eyebrow').textContent==='Paso 1 de 4'&&onbData.name===''")
      for _ in range(2):
        if await pg.locator('#view [data-action=onb-back]').count(): await pg.click('#view [data-action=onb-back]'); await pg.wait_for_timeout(300)
      R['nombre_atras_bienvenida']=await pg.evaluate("onbStep===0&&!!document.querySelector('#view .onb-barrio')")  # v7.98 (spec 6av = 6p): la bienvenida es la calle, sin .onb-art
      R['nombre_errores']=errs; await ctx.close()

    # 3) pregunta 3: salario, pensión, alquileres o negocio; sin «salario neto»; quincena y mes flojo debajo del campo; avisos cortos
    if not SOLO or SOLO=='q3':
      for lang,want,bad,warn in (('es','Salario, pensión, alquileres o tu negocio.','salario neto|cargas sociales','Pagás más de lo que te llega.'),('en','Salary, pension, rent or your business.','take-home|deductions','You pay more than what reaches you.')):
        ctx,pg,errs=await nueva(320,568)
        await pg.evaluate(f"S.lang='{lang}';onbData.debt=3500000;onbData.pay=180000;onbStep=4;render()"); await pg.wait_for_timeout(300)
        R[f'q3_{lang}']=await pg.evaluate("([w,bad])=>{const v=document.getElementById('view').innerText,n=document.querySelector('.onb-note3'),i=document.getElementById('onbIn');return v.includes(w)&&!new RegExp(bad,'i').test(v)&&!!n&&n.getBoundingClientRect().top>=i.getBoundingClientRect().bottom&&parseFloat(getComputedStyle(n).fontSize)>=(document.documentElement.classList.contains('mq-corredor')?13:14)}",[want,bad])  # v8 (spec 6v8.1 fila 16): la nota es la ayuda fija de la familia, 13/18; contraste medido 5,9:1 de día y 8,0:1 de noche en el peor píxel
        await pg.fill('#onbIn','100000'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
        R[f'q3_aviso_{lang}']=await pg.evaluate("(w)=>{const e=document.getElementById('onbErr'),n=document.querySelector('.onb-note3');return e.textContent.startsWith(w)&&e.getBoundingClientRect().top>=n.getBoundingClientRect().bottom&&onbStep===4}",warn)
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
        R[f'q3_segundo_toque_{lang}']=await pg.evaluate("onbStep===5")
        R[f'q3_errores_{lang}']=errs; await ctx.close()
      # cambiar de idioma con el aviso a la vista: el siguiente «Ver mis horas» lo muestra otra vez, en el idioma nuevo, y el otro sigue (ronda 1, M2)
      ctx,pg,errs=await nueva(320,568)
      await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbStep=4;render()"); await pg.wait_for_timeout(300)
      await pg.fill('#onbIn','100000'); await pg.select_option('#onbDay','15'); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      antes=await pg.evaluate("document.getElementById('onbErr').textContent")
      await pg.click('#langPill'); await pg.wait_for_timeout(300)
      await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(300)
      despues=await pg.evaluate("[onbStep,($('onbErr')||{}).textContent||'',($('onbIn')||{}).value||'']")
      if despues[0]==4: await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await pg.wait_for_timeout(400)
      R['q3_aviso_tras_idioma']=antes.startswith('Pagás más') and despues[0]==4 and despues[1].startswith('You pay more') and despues[2]=='100,000' and await pg.evaluate("onbStep===5")
      if not R['q3_aviso_tras_idioma']: R['q3_aviso_tras_idioma_detalle']=[antes,despues]
      R['q3_errores_idioma']=errs; await ctx.close()

    # 4) recorrido de Hoy: capa que bloquea, tarjeta pegada a lo iluminado, botones lado a lado, la pestaña del último paso lo termina
    if not SOLO or SOLO=='recorrido':
      for W,H in TAMANOS:
        for tema in ('light','dark'):
          ctx,pg,errs=await nueva(W,H,tema)
          await al_hoy(pg,saltar=False)
          pasos=[]
          n=await pg.evaluate("tourL.length")
          for k in range(n):
            # v7.70 · se mide cuando el paso quedó quieto: la página terminó de ir hasta lo iluminado (tourScroll, unos 650 ms al abrir) y la tarjeta
            # terminó de aparecer (tourIn: 200 ms, de 6 px más abajo a su lugar). Antes se medía a los 700 ms de «Entrar» y, con la máquina cargada,
            # el paso 1 a 320 y 360 caía a media aparición: la tarjeta, corrida 3 o 4 px, tapaba la fila de puntos que queda a 10 px bajo el marco
            # y daba «libres» 11 (fallaba 1 de cada 3 o 4 corridas, de 3 en 3). Quieto: ninguna animación corriendo en la página, la tarjeta sin
            # transform y con opacidad 1, sin viaje ni desplazamiento del recorrido, y el marco, la tarjeta y la página iguales 3 cuadros seguidos. No cuentan
            # las animaciones que no terminan nunca (la manito «tocá aquí» del paso 2, tourTap, se repite sin fin y es parte del paso quieto).
            # Si no queda quieto en 3 s, eso falla (termina) y se mide igual. Mismas medidas y mismo umbral que antes.
            try:
              await pg.wait_for_function("""(()=>{const c=document.getElementById('tour'),h=document.getElementById('tourHole');if(tourI<0||!c||c.hidden)return false;
                const corre=document.getAnimations().filter(a=>(a.playState==='running'||a.pending)&&!(a.effect&&a.effect.getComputedTiming().iterations===Infinity)).length,cs=getComputedStyle(c),hr=h.getBoundingClientRect(),cr=c.getBoundingClientRect(),
                  key=[tourI,scrollY,hr.top,hr.bottom,hr.left,hr.right,cr.top,cr.bottom,cr.left,cr.right].join(',');
                if(corre||tourScB||tourVjOn||cs.transform!=='none'||cs.opacity!=='1'){window.__quieto=null;return false;}
                if(!window.__quieto||window.__quieto.key!==key){window.__quieto={key,n:1};return false;}
                return ++window.__quieto.n>=3;})()""",polling='raf',timeout=3000); fin=True
            except Exception: fin=False
            await pg.evaluate("window.__quieto=null")
            m=await pg.evaluate("""(()=>{const c=document.getElementById('tour').getBoundingClientRect(),h=document.getElementById('tourHole'),hr=h.getBoundingClientRect(),s=document.getElementById('tourSkip').getBoundingClientRect(),nx=document.getElementById('tourNext').getBoundingClientRect(),tb=document.querySelector('.tabs').getBoundingClientRect();
              // v8 (6v8.29, el ajuste del marco): la tarjeta puede quedar en media fila de píxel (top 163.2); un punto en y=163 da en la tarjeta misma, que tampoco deja tocar la página: cuenta como tapado
              let libres=0;for(let y=2;y<innerHeight;y+=23)for(let x=3;x<innerWidth;x+=29){if(x>=c.left&&x<=c.right&&y>=c.top&&y<=c.bottom)continue;if(!h.hidden&&x>=hr.left&&x<=hr.right&&y>=hr.top&&y<=hr.bottom)continue;const e=document.elementFromPoint(x,y);if(!e||!(/^tourB/.test(e.id)||e.closest('#tour')))libres++;}
              const gap=c.top>=hr.bottom?c.top-hr.bottom:hr.top-c.bottom;
              return {i:tourI,alto:(t=>{const e=tourEl(),er=e&&e.getBoundingClientRect();return t.dataset.side==='tall'&&t.classList.contains('fx')&&hr.top>=0&&hr.bottom<=c.top+.5&&hr.height>=120&&c.bottom<=tb.top+1&&c.height<=230&&!!er&&er.height+18+10+c.height>tb.top-10-8+.5;})(document.getElementById('tour')),abierta:!h.hidden&&hr.height>=20,pegada:gap>=0&&gap<=24,no_tapa:c.bottom<=hr.top+.5||c.top>=hr.bottom-.5,sobre_pestanas:c.bottom<=tb.top+1,en_pantalla:c.top>=0,lado_a_lado:Math.abs(s.top-nx.top)<2,libres}})()""")
            m['termina']=fin; pasos.append(m)
            if k==1:
              # tocar una pestaña que no está iluminada: no pasa nada (la tarjeta se mueve)
              await pg.mouse.click(W*0.62,H-28); await pg.wait_for_timeout(350)
              m2=await pg.evaluate("[tab,tourI,document.getElementById('tour').hidden,document.getElementById('tour').classList.contains('nudge')]")
              R[f'recorrido_pestana_bloqueada_{W}_{tema}']=m2==['today',1,False,True]
            if k<n-1: await pg.click('#tourNext'); await pg.wait_for_timeout(800)   # ronda 3 · si la página va hasta lo iluminado, la tarjeta aparece cuando llega (340 ms + 200 de fundido): se mide en reposo
          # spec 6l G · lo iluminado muy alto («alto»): la tarjeta va fija abajo y el marco cierra justo encima de ella (ronda 2 del adversario: antes seguía por debajo
          # y la tarjeta tapaba una parte; ahora la tarjeta no tapa nunca). Solo si es muy alto de verdad: lo iluminado entero, el espacio y la tarjeta (la compacta, si es
          # la que está) no caben entre el tope y las pestañas; con la tarjeta compacta (230 px como mucho) y al menos 120 px de marco a la vista
          # v8, spec 6v8.29 (a) (Wil 16 nov 23:06:29Z): Hoy tiene 5 pasos; el 4.º es «Anotar» (an_door) y el último sigue siendo «Tu plan está en Deudas»
          orden=await pg.evaluate("tourL.map(x=>x.t)")
          ok=n==5 and orden[3]=='an_door' and orden[4]=='ct_today4_t' and all(x['abierta'] and x['no_tapa'] and (x['pegada'] or x['alto']) and x['sobre_pestanas'] and x['en_pantalla'] and x['lado_a_lado'] and x['libres']==0 and x['termina'] for x in pasos)
          R[f'recorrido_{W}_{tema}']=ok
          if not ok: R[f'recorrido_{W}_{tema}_detalle']=pasos
          # último paso: la pestaña Deudas iluminada termina el recorrido y abre Deudas
          q=await pg.evaluate("(()=>{const r=tourEl().getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
          await pg.mouse.click(q[0],q[1]); await pg.wait_for_timeout(500)
          R[f'recorrido_ultima_pestana_{W}_{tema}']=await pg.evaluate("tab==='debts'&&tourI<0&&S.toured===true&&!S.tourStep&&!!S.tips")
          R[f'recorrido_errores_{W}_{tema}']=errs; await ctx.close()
      # se cierra a medias (atrás) → vuelve al abrir la app en el mismo paso; Saltar lo da por visto y sube la página
      ctx,pg,errs=await nueva(390,844)
      await al_hoy(pg,saltar=False)
      await pg.click('#tourNext'); await pg.wait_for_timeout(500); await pg.click('#tourNext'); await pg.wait_for_timeout(500)
      await pg.go_back(); await pg.wait_for_timeout(500)
      R['recorrido_atras_guarda']=await pg.evaluate("tourI<0&&!S.toured&&JSON.stringify(S.tourStep)==='{\"t\":\"today\",\"i\":2}'")
      await pg.reload(); await pg.wait_for_timeout(1200)
      R['recorrido_vuelve_en_su_paso']=await pg.evaluate("tourI===2&&!document.getElementById('tour').hidden&&document.getElementById('tourT').textContent===t('ct_today3_t')")
      # hacer lo que pide la tarjeta no lo deja a medias (ronda 1 del adversario, B1): «Ya pagué» iluminado abre su hoja, se guarda el paso
      # siguiente y, al cerrarla, el recorrido sigue ahí, en la misma vez
      await pg.evaluate("tourStep(-1)"); await pg.wait_for_timeout(500)
      await pg.evaluate("document.querySelector('#view [data-action=pay]').click()"); await pg.wait_for_timeout(400)
      R['recorrido_hoja_desde_lo_iluminado']=await pg.evaluate("tourI<0&&sheetOpen()&&!S.toured&&S.tourStep.i===2")
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(900)
      R['recorrido_sigue_al_cerrar']=await pg.evaluate("tourI===2&&!document.getElementById('tour').hidden&&document.getElementById('tourT').textContent===t('ct_today3_t')")
      # una hoja que se abre por fuera de lo iluminado (no la pidió la tarjeta) sí lo deja a medias, en su paso, y no insiste en la misma vez
      await pg.evaluate("shSettings()"); await pg.wait_for_timeout(400)
      R['recorrido_hoja_por_fuera_a_medias']=await pg.evaluate("tourI<0&&(sheetOpen()||!!setScr)&&!S.toured&&S.tourStep.i===2")   # spec 6l T4d: Ajustes es una pantalla (setScr), no una hoja
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(900)
      R['recorrido_no_insiste']=await pg.evaluate("tourI<0")
      await pg.reload(); await pg.wait_for_timeout(1200)
      R['recorrido_vuelve_tras_hoja']=await pg.evaluate("tourI===2&&!document.getElementById('tour').hidden")
      # el caso del adversario: tocar el botón de la tarjeta iluminada del paso 3 (aquí, sin gastos básicos, «Agregar gastos básicos»; con ellos,
      # «Ver de dónde sale»), con el dedo, y cerrar la app con la hoja abierta: al abrirla otra vez sigue en el paso 4, no vuelve al 3
      q=await pg.evaluate("(()=>{const L=tourEl(),e=L&&(L.matches('[data-action]')?L:L.querySelector('[data-action]'));if(!e||tourI!==2)return null;const r=e.getBoundingClientRect(),h=document.getElementById('tourHole').getBoundingClientRect();return [r.left+r.width/2,(Math.max(r.top,h.top)+Math.min(r.bottom,h.bottom))/2]})()")
      if q: await pg.mouse.click(q[0],q[1]); await pg.wait_for_timeout(500)
      R['recorrido_toque_iluminado_guarda_siguiente']=bool(q) and await pg.evaluate("tourI<0&&sheetOpen()&&!S.toured&&S.tourStep.i===3")
      await pg.reload(); await pg.wait_for_timeout(1200)
      # v8, spec 6v8.29 (a) (Wil 16 nov 23:06:29Z): el paso 4 de Hoy es «Anotar» (an_door), antes de «Tu plan está en Deudas» (antes el 4 era ct_today4_t)
      R['recorrido_no_repite_el_paso']=await pg.evaluate("tourI===3&&!document.getElementById('tour').hidden&&document.getElementById('tourT').textContent===t('an_door')&&tourL.length===5&&tourL[4].t==='ct_today4_t'")
      await pg.evaluate("window.scrollTo(0,400)"); await pg.click('#tourSkip'); await pg.wait_for_timeout(400)
      R['recorrido_saltar']=await pg.evaluate("tourI<0&&S.toured===true&&!S.tourStep&&scrollY===0")
      await pg.reload(); await pg.wait_for_timeout(1200)
      R['recorrido_no_vuelve']=await pg.evaluate("tourI<0&&document.getElementById('tour').hidden")
      # «¿Cómo funciona esta pantalla?» empieza desde el primero aunque haya un paso guardado
      await pg.evaluate("S.tourStep={t:'today',i:3};save()"); await pg.click('#view .how, .brand-bar .how');  # v8 (6v8.2, fila 6): el «?» de la barra
      await pg.wait_for_timeout(500)
      R['recorrido_como_funciona_desde_1']=await pg.evaluate("tourI===0")
      await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
      R['recorrido_errores']=errs; await ctx.close()
      # v7.64 (6m.1 f, 6m.2 a): lo iluminado en el paso 3 de Hoy es la cajita «Hasta tu día de pago», que ella misma es el botón [data-action=until] (antes era un enlace dentro de la tarjeta)
      # de punta a punta como la persona que sigue la tarjeta al pie de la letra (B1): «Ver de dónde sale», cerrar la hoja tocando el fondo,
      # tocar Deudas iluminada → el recorrido queda visto y salen los consejos de Deudas; al recargar no vuelve
      # (a 320×568 «Ver de dónde sale» queda debajo de la tarjeta del recorrido y no se puede tocar: ver el informe de la ronda 1)
      for W,H in ((390,844),(360,640)):
        ctx,pg,errs=await nueva(W,H)
        await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(900)
        await pg.click('#tourNext'); await pg.wait_for_timeout(500); await pg.click('#tourNext'); await pg.wait_for_timeout(600)
        q=await pg.evaluate("(()=>{const L=tourEl(),e=L&&(L.matches('[data-action=until]')?L:L.querySelector('[data-action=until]'));if(!e)return null;const r=e.getBoundingClientRect(),h=document.getElementById('tourHole').getBoundingClientRect();return [r.left+r.width/2,(Math.max(r.top,h.top)+Math.min(r.bottom,h.bottom))/2]})()")
        if q: await pg.mouse.click(q[0],q[1]); await pg.wait_for_timeout(900)
        # spec 6l T6 opción A: «Ver de dónde sale» ya no abre el recibo: lleva a «Tu mes» en Tu plata. El recorrido de Hoy queda guardado en el paso siguiente
        # (S.tourStep, como con Armá tu plan) y vuelve al abrir la app otra vez (regla que salió al construir; el spec deja abierto este paso 3).
        # Antes: abría la hoja y, al cerrarla tocando el fondo, el recorrido seguía en Hoy
        abre=await pg.evaluate("tab==='savings'&&tourI<0&&!sheetOpen()&&!!S.tourStep&&S.tourStep.i===3")
        await pg.reload(); await pg.wait_for_timeout(1500)
        sigue=await pg.evaluate("tourI===3&&tab==='today'&&tourL[3].t==='an_door'")
        # v8, 6v8.29 (a): el paso 4 es «Anotar» (al pie de la letra, tocarlo abre «¿Qué querés anotar?»: lo mide v8/rec39/probar.cjs); aquí se sigue con
        # «Siguiente» hasta «Tu plan está en Deudas» (el 5) y se toca Deudas, como antes en el 4
        await pg.click('#tourNext'); await pg.wait_for_timeout(700)
        sigue=sigue and await pg.evaluate("tourI===4&&tourL[4].t==='ct_today4_t'")
        q=await pg.evaluate("(()=>{const e=tourEl();if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        consejos=False
        if q:
          await pg.mouse.click(q[0],q[1]); await pg.wait_for_timeout(1500)
          consejos=await pg.evaluate("tab==='debts'&&S.toured===true&&tourTab==='debts'&&tourI===0")
          await pg.click('#tourSkip'); await pg.wait_for_timeout(300)
        await pg.reload(); await pg.wait_for_timeout(1300)
        R[f'recorrido_al_pie_de_la_letra_{W}']=[abre,sigue,consejos,await pg.evaluate("tourI<0&&!S.tourStep")]==[True,True,True,True]
        R[f'recorrido_al_pie_errores_{W}']=errs; await ctx.close()

    # 5) consejos de las otras pestañas: a medias no se dan por vistos, no insisten en la misma vez y vuelven al abrir la app, en su paso
    if not SOLO or SOLO=='consejos':
      ctx,pg,errs=await nueva(390,844,logros=True)
      await pg.evaluate("loadDemo('base');S.onboarded=true;S.toured=true;S.tips={};save();tab='today';render()"); await pg.wait_for_timeout(400)
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(1400)
      R['consejos_salen']=await pg.evaluate("tourI===0&&tourTab==='debts'")
      await pg.click('#tourNext'); await pg.wait_for_timeout(500)
      await pg.go_back(); await pg.wait_for_timeout(500)
      R['consejos_a_medias']=await pg.evaluate("tourI<0&&!S.tips.debts&&S.tourStep.t==='debts'&&S.tourStep.i===1")
      await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(300); await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(1200)
      R['consejos_no_insisten']=await pg.evaluate("tourI<0")
      await pg.reload(); await pg.wait_for_timeout(500)
      R['consejos_hoy_no_arranca']=await pg.evaluate("tourI<0")
      await pg.click('.tabs [data-tab=debts]'); await pg.wait_for_timeout(1400)
      R['consejos_vuelven_en_su_paso']=await pg.evaluate("tourI===1&&tourTab==='debts'")
      # v7.70.1 (spec 6s.1): con el ejemplo base Deudas tiene un paso más al final (el atajo de «Ya pagué», 3 de 3): «Siguiente» hasta «Listo»
      R['info_consejos_deudas_pasos']=await pg.evaluate("tourL.length")
      for _ in range(R['info_consejos_deudas_pasos']-2): await pg.click('#tourNext'); await pg.wait_for_timeout(1100)
      await pg.click('#tourNext'); await pg.wait_for_timeout(500)
      R['consejos_listo']=await pg.evaluate("tourI<0&&S.tips.debts===true&&!S.tourStep")
      # en el último consejo, tocar lo iluminado los da por vistos, aunque abra una hoja o una confirmación. v7.111 · spec 6cb.3: el último
      # paso de Progreso es siempre «Tu álbum» (#stkCard, su fila abre la hoja del álbum); hasta la v7.110 era «Deshacer el último pago»
      await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(1400)
      for _ in range(await pg.evaluate('tourL.length-1')-1): await pg.click('#tourNext'); await pg.wait_for_timeout(1100)   # v7.100 · spec 6az.3: Progreso tiene 4 pasos; desde 6cb.3 el último es «Tu álbum»
      await pg.click('#tourNext')
      await pg.wait_for_timeout(1100)   # spec 6l T5 (Wilmer, 6 oct: el viaje de 0,5 s): «Siguiente» apaga 120 ms, la página viaja 550 ms y el paso enciende en 200 ms; con 500 ms el toque caía en lo oscuro con la página todavía andando (11 de 16 veces no abría la confirmación)
      q=await pg.evaluate("(()=>{const L=tourEl(),e=L&&(L.matches('[data-action]')?L:L.querySelector('[data-action]'));if(!e)return [L&&L.id,null,null];const r=e.getBoundingClientRect(),h=document.getElementById('tourHole').getBoundingClientRect();return [L.id||e.dataset.action,r.left+r.width/2,(Math.max(r.top,h.top)+Math.min(r.bottom,h.bottom))/2,e.dataset.action]})()")
      if q[1] is not None: await pg.mouse.click(q[1],q[2]); await pg.wait_for_timeout(500)
      pide=await pg.evaluate("(sheetOpen()||askOpen())&&tourI<0&&S.tips.progress===true&&!S.tourStep")
      R['info_consejos_ultimo']=[q[0],q[3] if len(q)>3 else None,pide]
      await pg.evaluate("if(askOpen())document.getElementById('confirmNo').click();else if(sheetOpen())closeSheet()"); await pg.wait_for_timeout(900)
      R['consejos_ultimo_iluminado_listo']=[q[0],q[3] if len(q)>3 else None,pide,await pg.evaluate("tourI<0&&!askOpen()&&!sheetOpen()")]==['stkCard','album',True,True]
      # en un consejo que no es el último, lo iluminado que abre una hoja (Tu plata sin gastos básicos) sigue en el siguiente al cerrarla
      await pg.evaluate("S.essentials=0;save();render()"); await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(1400)
      q=await pg.evaluate("(()=>{const L=tourEl(),e=L.matches('[data-action]')?L:L.querySelector('[data-action]');if(!e)return null;const r=e.getBoundingClientRect(),h=document.getElementById('tourHole').getBoundingClientRect();return [e.dataset.action,r.left+r.width/2,(Math.max(r.top,h.top)+Math.min(r.bottom,h.bottom))/2,tourI]})()")
      if q:
        await pg.mouse.click(q[1],q[2]); await pg.wait_for_timeout(500)
        hoja=await pg.evaluate("sheetOpen()&&tourI<0&&!S.tips.money&&S.tourStep.t==='money'&&S.tourStep.i===1")
        await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(900)
        R['consejos_iluminado_sigue']=[q[0],q[3],hoja,await pg.evaluate("tourI===1&&tourTab==='savings'")]==['ess',0,True,True]
      else: R['consejos_iluminado_sigue']=False
      R['consejos_errores']=errs; await ctx.close()

    # 6) «Más abajo»: desde la v7.66.2 (spec 6r.2; Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo») no sale nunca, en
    #    ninguna pantalla. Antes (6l A F2, 6l S D2, 6m.1 m) se pedía que saliera donde la pantalla seguía con botones fuera de la vista, que no tapara
    #    nada, que se fuera al bajar y que tocarla bajara; todo eso se cambia por «no sale». Se miran las mismas pantallas que antes (bienvenida,
    #    tus horas, Hoy nuevo y las cuatro pestañas con dos ejemplos), con una hoja abierta y en el recorrido, y en inglés a 320×568.
    #    Control: en alguna de ellas la pantalla sigue con botones fuera de la vista (donde antes salía), si no, «no sale» no mediría nada.
    if not SOLO or SOLO=='abajo':
      malos=[]; con_botones_abajo=0
      for W,H in TAMANOS:
        for tema in ('light','dark'):
          ctx,pg,errs=await nueva(W,H,tema)
          await pg.wait_for_timeout(1300); pant=[('bienvenida',await pg.evaluate(SIN_CUE))]
          await pg.evaluate("onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;onbStep=6;render()"); await pg.wait_for_timeout(1600); pant.append(('tus_horas',await pg.evaluate(SIN_CUE)))   # v7.66 · spec 6o.3 b: la revelación es el paso 6 (el 5 es la pregunta de horas)
          await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(700); await pg.click('#tourSkip'); await pg.wait_for_timeout(1400); pant.append(('hoy_nuevo',await pg.evaluate(SIN_CUE)))
          for demo in ('base','cards'):
            await pg.evaluate(f"loadDemo('{demo}');S.onboarded=true;S.toured=true;S.tips={{debts:1,money:1,progress:1}};save();tab='today';render()")
            for tb in ('today','debts','savings','progress'):
              await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(1400); pant.append((f'{demo}_{tb}',await pg.evaluate(SIN_CUE)))
          await pg.evaluate("shSettings()"); await pg.wait_for_timeout(1300); pant.append(('hoja',await pg.evaluate(SIN_CUE)))
          await pg.evaluate("closeSheet(true);startTour('today',0)"); await pg.wait_for_timeout(1300); pant.append(('recorrido',await pg.evaluate(SIN_CUE)))
          await pg.evaluate("endTour(true)")
          for nom,m in pant:
            if m['abajo']: con_botones_abajo+=1
            if m['vistas']: malos.append((W,tema,nom,m['vistas']))
          if errs: malos.append((W,tema,'errores',errs))
          await ctx.close()
      R['abajo_no_sale_nunca']=not malos
      if malos: R['abajo_detalle']=malos
      R['abajo_control_hay_pantallas_con_botones_abajo']=con_botones_abajo>0
      R['info_abajo_pantallas_con_botones_abajo']=con_botones_abajo
      ctx,pg,errs=await nueva(320,568)
      await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(1300)
      m=await pg.evaluate(SIN_CUE)
      R['abajo_no_sale_en_ingles']=not m['vistas']   # antes (ronda 1, M11) tenía que salir «More below»
      R['abajo_sin_moreCue_ni_more_below']=await pg.evaluate("!document.getElementById('moreCue')&&!('more_below' in I18N.es)&&!('more_below' in I18N.en)")
      R['abajo_errores_en']=errs; await ctx.close()
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (('errores' in k) and v)]
  assert not malos, malos
asyncio.run(main())
