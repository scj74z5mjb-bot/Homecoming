import asyncio, sys, json
from playwright.async_api import async_playwright
OUT='/tmp/claude-0/cap/maq'
INJ = r"""
window.MAQ_ALL={
 es:{h:'Cómo ahorrar', n:['1.','2.','3.','4.','5.'],
  s1:'Apartalo cuando te pagan', s1s:'Después de lo básico y tus deudas, antes de gastar en lo demás.', s1z:'Elegí cuánto, aunque sea poco.',
  m:'al mes',
  s2:'Guardalo aparte', s2s:'En otra cuenta que podás sacar el mismo día.',
  s3:'Anotalo aquí', s3s:'Tocá «Agregué» y la barra sube.',
  s4:'Una meta a la vez', s4s:'Primero una semana de lo básico. Después 1, 2 y 3 meses.',
  s5:'Usarlo no es fallar', s5s:'Para eso está: cuando algo se rompe o alguien se enferma.'},
 en:{h:'How to save', n:['1.','2.','3.','4.','5.'],
  s1:'Set it aside when you get paid', s1s:'After your essentials and debts, before spending on anything else.', s1z:'Choose how much, even a little.',
  m:'a month',
  s2:'Keep it separate', s2s:'In another account you can withdraw from the same day.',
  s3:'Record it here', s3s:'Tap “I added” and the bar goes up.',
  s4:'One goal at a time', s4s:'First one week of your essentials. Then 1, 2 and 3 months.',
  s5:'Using it isn’t a failure', s5s:'That is what it is for: when something breaks or someone gets sick.'}};
window.maqRow=function(){const T=MAQ_ALL[S.lang==='en'?'en':'es'],c=document.getElementById('fundProg');if(!c||c.querySelector('#maqDoor'))return;
  c.insertAdjacentHTML('beforeend','<button class="door" id="maqDoor" style="margin-top:14px"><span class="dl">'+T.h+'</span><span class="chev" aria-hidden="true">›</span></button>');};
window.maqB=function(){const c=document.getElementById('fundBtns');if(!c||document.getElementById('maqB'))return;const m=S.fund.monthly;
  c.insertAdjacentHTML('afterend','<p class="hint" id="maqB" style="margin:12px 0 0">'+(m>0?'Paso de hoy: apartá <strong>'+money(m)+'</strong> antes de gastar y anotalo con «Agregué».':'Paso de hoy: elegí cuánto apartar al mes, aunque sea poco. ›')+'</p>');};
window.maqSheet=function(){const T=MAQ_ALL[S.lang==='en'?'en':'es'],m=S.fund.monthly;
  let r='';
  if(m>0) r+=mxRun(T.n[0]+' '+T.s1, money(m), T.s1s);
  else r+='<button class="door" style="width:100%;text-align:left;padding:12px 0;border-bottom:1px solid var(--hair)"><span class="dl" style="display:block">'+T.n[0]+' '+T.s1+'<small class="mx-sub" style="display:block">'+T.s1z+'</small></span><span class="chev" aria-hidden="true">›</span></button>';
  r+=mxRun(T.n[1]+' '+T.s2,'',T.s2s);
  r+=mxRun(T.n[2]+' '+T.s3,'',T.s3s);
  r+=mxRun(T.n[3]+' '+T.s4,'',T.s4s);
  r+=mxRun(T.n[4]+' '+T.s5,'',T.s5s);
  openSheet('<span class="card-art">'+art('piggy')+'</span><h3>'+T.h+'</h3><p class="hint">'+t('sh_fund_add_sub')+'</p><div class="mx-runs">'+r+'</div><div class="btnrow"><button class="btn wide" data-action="fund" data-k="add">'+t('sav_add')+'</button></div>',{k:'maq',f:maqSheet});};
0;
"""
async def shot(b, W, H, tema, demo, modo, nombre, lang='es'):
    ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True,locale=('en-US' if lang=='en' else 'es-CR'),timezone_id='America/Costa_Rica',service_workers='block',color_scheme=tema,reduced_motion='reduce')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    await pg.goto('http://127.0.0.1:8765/index.html'); await pg.wait_for_timeout(1200)
    await pg.evaluate("([d,t,l])=>{loadDemo(d);S.theme=t;S.lang=l;S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};delete S.tourStep;save(true)}",[demo,tema,lang])
    await pg.reload(); await pg.wait_for_timeout(1200)
    await pg.click('.tabs [data-tab=progress]'); await pg.wait_for_timeout(900)
    await pg.evaluate(INJ)
    # quitar avisos (toast) para que no tapen
    await pg.evaluate("()=>document.querySelectorAll('.toast,#toast').forEach(e=>e.style.visibility='hidden')")
    if modo=='A_card':
        await pg.evaluate("maqRow()")
        await pg.evaluate("()=>{const c=document.getElementById('fundProg');window.scrollTo(0,c.getBoundingClientRect().bottom+scrollY-innerHeight+120)}")
    elif modo=='B_card':
        await pg.evaluate("maqB()")
        await pg.evaluate("()=>{const c=document.getElementById('fundProg');window.scrollTo(0,c.getBoundingClientRect().bottom+scrollY-innerHeight+120)}")
    elif modo=='A_sheet':
        await pg.evaluate("maqRow()")
        await pg.evaluate("maqSheet()"); await pg.wait_for_timeout(900)
    await pg.wait_for_timeout(500)
    await pg.evaluate("()=>document.querySelectorAll('.toast,#toast').forEach(e=>e.style.visibility='hidden')")
    # medir desbordes
    ov=await pg.evaluate("()=>{const W=innerWidth,o=[];document.querySelectorAll('#sheet *, #fundProg *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+0.5||r.left<-0.5))o.push(e.tagName+'.'+e.className+' '+Math.round(r.left)+'-'+Math.round(r.right))});const tb=document.querySelector('.tabs');const d=document.getElementById('maqDoor');if(d&&tb&&!document.getElementById('sheet').classList.contains('open')){const r=d.getBoundingClientRect(),q=tb.getBoundingClientRect();if(r.bottom>q.top)o.push('fila tapada por pestañas');}return o.slice(0,8)}")
    await pg.screenshot(path=f'{OUT}/{nombre}.png')
    print(nombre, 'errores:',errs, 'desbordes:',ov)
    await ctx.close()
async def main():
    import os; os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        for tema,tn in [('light','dia'),('dark','noche')]:
            await shot(b,440,956,tema,'base','A_card',f'A1-tarjeta-440-{tn}')
            await shot(b,440,956,tema,'base','A_sheet',f'A2-hoja-440-{tn}')
            await shot(b,440,956,tema,'tight','A_sheet',f'A3-hoja-sin-ahorro-440-{tn}')
            await shot(b,440,956,tema,'base','B_card',f'B1-tarjeta-440-{tn}')
            await shot(b,440,956,tema,'base','A_sheet',f'A2-hoja-440-{tn}-en','en')
        for W,H in [(390,844),(360,780),(320,568)]:
            for demo,nm in [('base','A2-hoja'),('tight','A3-hoja-sin-ahorro')]:
                for lg in ['es','en']:
                    await shot(b,W,H,'light',demo,'A_sheet',f'{nm}-{W}-dia-{lg}',lg)
            await shot(b,W,H,'light','base','A_card',f'A1-tarjeta-{W}-dia')
        await b.close()
asyncio.run(main())
