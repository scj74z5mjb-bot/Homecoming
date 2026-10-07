# Igual que ../medir-maq.py (desborde horizontal, botones y números cortados; 320/360/390 × día/noche × Hoy/Deudas/Tu plata, Chromium),
# con UNA diferencia: lo que está dentro de un contenedor que se desliza de lado (el carrusel de sobres) se compara con ese contenedor y no con la pantalla,
# porque los sobres 2 y 3 están fuera de la pantalla a propósito. Además comprueba que el contenedor mismo cabe y que el primer sobre se ve entero.
# python3 medir-carrusel.py [F2|F3] [--romper] [--romper-carrusel]   (F2 por defecto; la carpeta es SP/maq-F2/app o SP/maq-F3/app; desde el 6 oct F3 usa los mismos sobres de F2, así que el mismo medidor sirve para las dos)
#   --romper            mismo CSS que usa ../medir-maq.py (.big a 90 px): tiene que fallar
#   --romper-carrusel   quita el overflow del carrusel (.f2-car{overflow:visible}): tiene que fallar por el desborde horizontal de la página
import sys, os, asyncio, json
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
MAQ = next((a for a in sys.argv[1:] if a in ('F2', 'F3')), 'F2')
SP = os.path.dirname(AQUI) if os.path.basename(AQUI).startswith('maq-') else '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
TABS = {'hoy': 'today', 'deudas': 'debts', 'plata': 'savings'}
JS = """()=>{const W=innerWidth;const out={scrollW:document.documentElement.scrollWidth,W,cortados:[],enCarrusel:0};
const scroller=el=>{for(let p=el.parentElement;p&&p!==document.body;p=p.parentElement){const o=getComputedStyle(p).overflowX;if((o==='auto'||o==='scroll')&&p.scrollWidth>p.clientWidth+1)return p}return null};
for(const el of document.querySelectorAll('button,.btn,.door,.row-btn,.big,[role=button],.card,.focus-card,.f2-sobre,.f2-amt,.f2-lrow')){
  const r=el.getBoundingClientRect(); if(r.width===0||r.height===0) continue;
  const sc=scroller(el);
  if(sc){out.enCarrusel++;const R=sc.getBoundingClientRect();if(el.classList.contains('f2-amt')&&el.scrollWidth>el.clientWidth+1)out.cortados.push('saldo-interno:'+el.textContent.trim());
     const sob=el.closest('.f2-sobre');if(sob&&sob!==el){const S=sob.getBoundingClientRect();if(r.right>S.right+.5||r.left<S.left-.5)out.cortados.push('se-sale-del-sobre:'+(el.className||el.tagName)+':'+Math.round(r.right-S.right))}continue}
  if(r.right>W+0.5||r.left<-0.5) out.cortados.push((el.className||el.tagName)+':'+(el.textContent||'').trim().slice(0,30)+':'+Math.round(r.right));
  if((el.classList.contains('big')||el.classList.contains('f2-amt'))&&el.scrollWidth>el.clientWidth+1) out.cortados.push('big-interno:'+(el.textContent||'').trim().slice(0,20));
}
const car=document.getElementById('f2Car');if(car){const R=car.getBoundingClientRect();if(R.right>W+.5||R.left<-.5)out.cortados.push('carrusel-fuera:'+Math.round(R.right));const f=car.children[0].getBoundingClientRect();if(f.left<-.5||f.right>W+.5)out.cortados.push('primer-sobre-cortado:'+Math.round(f.right));out.primerSobre=[Math.round(f.left),Math.round(f.right)];if(car.children.length>1){const s=car.children[1].getBoundingClientRect();out.asoma=Math.round(W-s.left)}}
return out}"""
async def main():
    romper = '--romper' in sys.argv; romperC = '--romper-carrusel' in sys.argv
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        app = 'file://' + os.path.join(SP, 'maq-' + MAQ, 'app', 'index.html'); fallas = []; errs = []; casos = 0; asoma = {}
        for W in (320, 360, 390):
            for tema in ('light', 'dark'):
                ctx = await b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme=tema)
                pg = await ctx.new_page()
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda msg: errs.append(msg.text) if msg.type == 'error' else None)
                await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto(app); await pg.wait_for_timeout(400)
                await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()" % tema)
                if romper: await pg.add_style_tag(content='.big{font-size:90px!important;white-space:nowrap}')
                if romperC: await pg.add_style_tag(content='.f2-car{overflow:visible!important}')
                for pant, t in TABS.items():
                    await pg.evaluate("tab='%s';render();window.scrollTo(0,0)" % t); await pg.wait_for_timeout(1200)
                    r = await pg.evaluate(JS); casos += 1
                    if r.get('asoma') is not None: asoma[f'{W}'] = r['asoma']
                    if r['scrollW'] > r['W'] or r['cortados']: fallas.append({'caso': f'{pant}-{W}-{tema}', 'scrollW': r['scrollW'], 'cortados': r['cortados'][:4]})
                await ctx.close()
        await b.close()
    print(json.dumps({'maqueta': MAQ, 'casos': casos, 'fallas': fallas, 'errores_consola': sorted(set(errs))[:3], 'borde_del_2.º_sobre_que_asoma_px': asoma}, ensure_ascii=False))
asyncio.run(main())
