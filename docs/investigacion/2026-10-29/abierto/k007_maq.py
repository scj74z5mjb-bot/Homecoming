import asyncio, os, sys
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); APP='file://'+sys.argv[1]
SETUP="""()=>{S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:true,g:[],q:{on:false,a:0}};
const e=monthParts().ess,ids=['casa','comida','pasajes','familia','gustos'],w=[.4,.3,.12,.1,.08];const m={};let r=e;ids.forEach((k,i)=>{m[k]=i<4?Math.round(e*w[i]):r;r-=m[k];});bgSave(m);
proAdd(Math.round(m.casa*1.1),'casa','Alquiler','mano');proAdd(23400,'comida','Feria','mano');save();tab='savings';render();}"""
# Maqueta: debajo de cada color que ya usa otro grupo, el nombre de ese grupo (texto nuevo, necesita el sí de Wil)
MARCA="""()=>{const id=bgCSel.id;const usa={};bgDraft.forEach(g=>{if(g.id!==id)usa[g.c]=g.n||bgKName(g.id)});
document.querySelectorAll('#sheet .bg-c').forEach(b=>{const c=b.dataset.c;if(usa[c]){const s=document.createElement('span');s.className='bg-uso';s.textContent='en '+usa[c];b.appendChild(s);}});}"""
CSS='#toast{display:none!important} .bg-uso{font-size:.75rem;color:var(--muted,var(--text));margin-top:-4px;text-align:center;width:100%;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow-wrap:normal;word-break:normal;hyphens:auto}'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for th,W in (('light',440),('dark',440),('light',320),('dark',320)):
      ctx=await b.new_context(viewport={'width':W,'height':956 if W==440 else 640},device_scale_factor=2,color_scheme=th,locale='es-CR')
      pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
      await pg.clock.install(time='2026-10-29T10:00:00-06:00')
      await pg.goto(APP); await pg.wait_for_timeout(700); await pg.evaluate(SETUP); await pg.add_style_tag(content=CSS)
      if th=='dark': await pg.evaluate("()=>{S.theme='dark';save();render()}")
      await pg.wait_for_timeout(500)
      # Tu plata con Casa pasada (dorado) para la simulación
      await pg.wait_for_timeout(900); await pg.evaluate("()=>{try{if(tourI>=0)endTour()}catch(e){};const el=document.getElementById('bgC_casa');if(el)el.scrollIntoView({block:'center'})}"); await pg.wait_for_timeout(400)
      await pg.screenshot(path=f'{D}/tuplata-{th}-{W}.png')
      # Deudas con «Faltan …» en rojo: pago menor que los mínimos
      await pg.evaluate("()=>{S.budget=10000;save();tab='debts';render();}"); await pg.wait_for_timeout(900); await pg.evaluate("()=>{try{if(tourI>=0)endTour()}catch(e){};const w=document.querySelector('.warn');if(w)w.scrollIntoView({block:'center'})}"); await pg.wait_for_timeout(400)
      red=await pg.evaluate("[...document.querySelectorAll('.warn')].map(e=>e.textContent)")
      await pg.screenshot(path=f'{D}/deudas-{th}-{W}.png')
      if th=='dark':
        await pg.add_style_tag(content=':root[data-theme=dark] .warn,html .warn{color:#F47C7C!important}'); await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{D}/deudas-rojo-claro-{W}.png')
        await pg.add_style_tag(content='html .warn{color:var(--red)!important}')
      await pg.evaluate(SETUP); await pg.wait_for_timeout(900); await pg.evaluate("()=>{try{if(tourI>=0)endTour()}catch(e){};shBgSplit();shBgColor('casa')}"); await pg.wait_for_timeout(600)
      await pg.screenshot(path=f'{D}/colores-hoy-{th}-{W}.png')
      await pg.evaluate(MARCA); await pg.wait_for_timeout(200)
      ov=await pg.evaluate("()=>[...document.querySelectorAll('#sheet *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+0.5}).length")
      await pg.screenshot(path=f'{D}/colores-propuesta-{th}-{W}.png')
      print(th,W,'warn:',red,'desborde:',ov,errs)
      await ctx.close()
    await b.close()
asyncio.run(main())
