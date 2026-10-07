# Medición propia de las maquetas (independiente de la de los agentes): desborde horizontal, botones y números cortados,
# a 320/360/390 × día/noche × Hoy/Deudas/Tu plata, Chromium. python3 medir-maq.py E1 E2 E3 [--romper]
# --romper inyecta un CSS que fuerza un desborde, para ver que la medición sí falla.
import sys, os, asyncio, json
from playwright.async_api import async_playwright
SCR=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME=os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
TABS={'hoy':'today','deudas':'debts','plata':'savings'}
JS="""()=>{const W=innerWidth;const out={scrollW:document.documentElement.scrollWidth,W,cortados:[]};
for(const el of document.querySelectorAll('button,.btn,.door,.row-btn,.big,[role=button],.card,.focus-card')){
  const r=el.getBoundingClientRect(); if(r.width===0||r.height===0) continue;
  if(r.right>W+0.5||r.left<-0.5) out.cortados.push((el.className||el.tagName)+':'+(el.textContent||'').trim().slice(0,30)+':'+Math.round(r.right));
  if(el.classList.contains('big') && el.scrollWidth>el.clientWidth+1) out.cortados.push('big-interno:'+(el.textContent||'').trim().slice(0,20));
}
return out}"""
async def main():
    romper='--romper' in sys.argv; maqs=[a for a in sys.argv[1:] if not a.startswith('--')] or ['E1','E2','E3']
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for m in maqs:
            app='file://'+f'{SCR}/maq-{m}/app/index.html'; fallas=[]; errs=[]; casos=0
            for W in (320,360,390):
                for tema in ('light','dark'):
                    ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR',color_scheme=tema)
                    pg=await ctx.new_page()
                    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda msg:errs.append(msg.text) if msg.type=='error' else None)
                    await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(app); await pg.wait_for_timeout(400)
                    await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema)
                    if romper: await pg.add_style_tag(content='.big,.f1b,.f1p .hh-n,.f1-mini .num,.lamt{font-size:90px!important;white-space:nowrap}')
                    for pant,t in TABS.items():
                        await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%t); await pg.wait_for_timeout(1200)
                        r=await pg.evaluate(JS); casos+=1
                        if r['scrollW']>r['W'] or r['cortados']: fallas.append({'caso':f'{pant}-{W}-{tema}','scrollW':r['scrollW'],'cortados':r['cortados'][:4]})
                    await ctx.close()
            print(json.dumps({'maqueta':m,'casos':casos,'fallas':fallas,'errores_consola':sorted(set(errs))[:3]},ensure_ascii=False))
        await b.close()
asyncio.run(main())
