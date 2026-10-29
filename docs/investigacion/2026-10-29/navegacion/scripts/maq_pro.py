# Maquetas para Wil: pantalla completa contra hoja, y el recorrido del PRO. App real de beta-prueba (v7.80.1) a 440x956, DPR 2, día y noche.
import asyncio, sys, os
from playwright.async_api import async_playwright
APP='file://'+sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
SETUP="""()=>{S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:true,g:[],q:{on:false,a:0}};
const e=monthParts().ess,ids=['casa','comida','pasajes','familia','gustos'],w=[.4,.3,.12,.1,.08];const m={};let r=e;ids.forEach((k,i)=>{m[k]=i<4?Math.round(e*w[i]):r;r-=m[k];});bgSave(m);
proAdd(12450,'comida','Súper','mano');proAdd(23400,'comida','Feria','mano');proAdd(3500,'pasajes','','mano');proAdd(18000,'casa','Luz','mano');save();tab='savings';render();}"""
# textos nuevos de la maqueta (no están en la app; necesitan el sí de Wil)
TX={'mk_t1':'Tus grupos','mk_b1':'Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.',
    'mk_t2':'Anotá un gasto','mk_b2':'Tocá el grupo y escribí cuánto gastaste. Se resta solo.',
    'mk_t3':'Cambiá los montos','mk_b3':'Acá decidís cuánto va a cada grupo y de qué color.',
    'mk_t4':'Pegá lo del banco','mk_b4':'Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.'}
FULL_CSS='.full-scr .scr-top{position:sticky;top:0;z-index:5;background:var(--ink);margin:0 -20px 10px;padding:6px 20px 8px;border-bottom:1px solid var(--line)} .full-scr .scr-top .onb-back{margin:0} .full-scr .scr-top h3{margin:0} .full-scr .bg-name{border:0;background:transparent;padding:0;min-height:0;height:auto;box-shadow:none;margin:0 0 6px;text-decoration:underline dotted var(--line);text-underline-offset:4px} .full-scr .bg-sum{position:sticky;bottom:0;background:var(--ink);padding:12px 0;border-top:1px solid var(--line)} #view .full-scr .onb-back{color:var(--text)} body.set-mode #sheet,body.set-mode #shade{display:none!important} #toast{display:none!important} .full-scr .cajitas.uno{grid-template-columns:1fr}'
def full(inner): return f'<section class="set-scr full-scr"><button class="onb-back" data-action="set-close">‹ Atrás</button>{inner}</section>'
async def shot(pg,name,theme):
  await pg.wait_for_timeout(1300)
  ov=await pg.evaluate("()=>{const W=innerWidth;return [...document.querySelectorAll('#view *,#sheet *,.tour *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&(r.right>W+0.5||r.left<-0.5)}).length}")
  await pg.screenshot(path=f'{OUT}/{name}-{theme}.jpg',type='jpeg',quality=86)
  return ov
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); log=[]
    for theme in ('light','dark'):
      ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=2,locale='es-CR',color_scheme=theme)
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:160])); pg.on('console',lambda c: errs.append(c.text[:160]) if c.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(700); await pg.evaluate(SETUP); await pg.add_style_tag(content=FULL_CSS)
      await pg.evaluate("tx=>{Object.assign(I18N.es,tx)}",TX)
      async def reset():
        await pg.evaluate("()=>{try{if(tourI>=0)endTour()}catch(e){};try{closeSheet(true)}catch(e){};setScr=null;document.body.classList.remove('set-mode');tab='savings';render();window.scrollTo(0,0)}")
      # 0 · Lo que trae el PRO (pantalla completa nueva). Hoy: la hoja shPro
      await reset(); await pg.evaluate("()=>{S.pro.on=false;save();render();shPro()}")
      log.append(('0-ahora-hoja-pro',await shot(pg,'0-ahora-hoja-pro',theme)))
      await reset(); await pg.evaluate("()=>{S.pro.on=false;save();render();}"); await pg.wait_for_timeout(900); await pg.evaluate("()=>{try{if(tourI>=0)endTour()}catch(e){}}"); await pg.wait_for_timeout(600)
      await pg.evaluate("""()=>{document.body.classList.add('set-mode');const C=(l,n,s)=>cajita('','','',l,n,s);
        document.getElementById('view').innerHTML=`<section class="set-scr full-scr"><button class="onb-back">‹ Atrás</button>${pfSeal(72)}<h1>Lo que trae el PRO</h1>
        <div class="cajitas uno">${C('Tu presupuesto','Por grupos','Casa, Comida, Gustitos y más')}${C('Anotar un gasto','A mano o pegado','Tocás el grupo y escribís cuánto, o pegás el aviso del banco')}${C('Lo que te queda','Hasta el '+new Date(paydays().next).getDate(),'En cada grupo, hasta tu día de pago')}</div>
        <p class="pf-price">${t('pp_off_price')}</p><div class="btnrow"><button class="btn wide">${t('pf_on')}</button></div><div class="btnrow"><button class="btn soft wide">${t('pp_off_no')}</button></div></section>`;window.scrollTo(0,0)}""")
      log.append(('0-nuevo-lo-que-trae',await shot(pg,'0-nuevo-lo-que-trae',theme)))
      await pg.evaluate("()=>{S.pro.on=true;save();}")
      # 1 · Cuánto va a cada grupo: hoja de hoy contra pantalla completa
      await reset(); await pg.evaluate("()=>shBgSplit()")
      log.append(('1-ahora-hoja-grupos',await shot(pg,'1-ahora-hoja-grupos',theme)))
      await pg.evaluate("()=>{const b=document.getElementById('sheetBody');const h3=b.querySelector('h3').outerHTML;b.querySelector('h3').remove();const h=b.innerHTML;closeSheet(true);document.body.classList.add('set-mode');document.getElementById('view').innerHTML=`<section class=\"set-scr full-scr\"><div class=\"scr-top\"><button class=\"onb-back\">‹ Atrás</button>${h3}</div>${h}</section>`;window.scrollTo(0,0)}")
      log.append(('1-nuevo-pantalla-grupos',await shot(pg,'1-nuevo-pantalla-grupos',theme)))
      await pg.evaluate('window.scrollTo(0,300)'); await pg.wait_for_timeout(200)
      log.append(('1-nuevo-pantalla-grupos-bajada',await shot(pg,'1-nuevo-pantalla-grupos-bajada',theme)))
      # 2 · Un grupo (Comida): hoja contra pantalla completa
      await reset(); await pg.evaluate("()=>shBgGroup('comida')")
      log.append(('2-ahora-hoja-comida',await shot(pg,'2-ahora-hoja-comida',theme)))
      await pg.evaluate("()=>{const h=document.getElementById('sheetBody').innerHTML;closeSheet(true);document.body.classList.add('set-mode');document.getElementById('view').innerHTML=`<section class=\"set-scr full-scr\"><button class=\"onb-back\">‹ Atrás</button>${h}</section>`;window.scrollTo(0,0)}")
      log.append(('2-nuevo-pantalla-comida',await shot(pg,'2-nuevo-pantalla-comida',theme)))
      # 3 · El recorrido del PRO, con el motor real del recorrido
      await reset()
      await pg.evaluate("""()=>{TIPS.savings=()=>[{sel:'#bgCard',t:'mk_t1',b:'mk_b1'},{sel:'#bgC_comida',tap:true,t:'mk_t2',b:'mk_b2'},{sel:'#bgEdit',t:'mk_t3',b:'mk_b3'},{sel:'.pf-paste',t:'mk_t4',b:'mk_b4'}];}""")
      for i in range(4):
        await reset(); await pg.evaluate("i=>startTour('savings',i)",i)
        log.append((f'3-recorrido-{i+1}',await shot(pg,f'3-recorrido-{i+1}',theme)))
      log.append(('errs-'+theme,errs[:6]))
      await ctx.close()
    for l in log: print(l)
    await br.close()
asyncio.run(main())
