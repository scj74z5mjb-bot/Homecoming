# Foto para la pregunta 2: el paso 5 real (v7.60), caso (c), sin pagar, con la tarjeta pagada y con el préstamo pagado. Solo las dos líneas de fechas.
import asyncio, json, sys, os, base64
exec(open('meta.py',encoding='utf8').read().split('JS=r"""')[0])
OUTD=os.path.abspath('../verificacion/fecha'); os.makedirs(OUTD,exist_ok=True)
SEL=[('c sin pago','Sin pagar nada este mes'),('c Tarjeta pagada completa (95,000)','Con la tarjeta ya pagada este mes'),('c Préstamo pagado (25,000)','Con la cuota del préstamo ya pagada')]
CLIP=r"""()=>{const s=document.querySelector('section.wiz');const ps=[...s.querySelectorAll('p,li,div')].filter(e=>e.children.length<4&&/queda en cero en|Terminás todo/.test(e.innerText)&&e.innerText.length<200);
 const r=ps.map(e=>e.getBoundingClientRect());const top=Math.min(...r.map(x=>x.top)),bot=Math.max(...r.map(x=>x.bottom));return {x:0,y:top-10+scrollY,width:innerWidth,height:bot-top+20};}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        for i,(k,cap) in enumerate(SEL):
            e=ESC[k]
            ctx=await b.new_context(viewport={'width':390,'height':1400},device_scale_factor=2,service_workers='block',timezone_id='America/Costa_Rica',reduced_motion='reduce')
            pg=await ctx.new_page(); await pg.clock.install(time=RELOJ)
            await pg.goto(BASE+'/manifest.webmanifest'); await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}",[KEY,json.dumps(e)])
            await pg.goto(BASE+'/index.html'); await pg.wait_for_timeout(600)
            await pg.evaluate("()=>{wizOpen();}"); await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{wiz.step=5;renderWiz();}"); await pg.wait_for_timeout(700)
            clip=await pg.evaluate(CLIP)
            await pg.screenshot(path=f'{OUTD}/p5-{i}.png',clip=clip)
            await ctx.close()
        await b.close()
    css=open('../src/app.css',encoding='utf8').read()
    def img(i): return 'data:image/png;base64,'+base64.b64encode(open(f'{OUTD}/p5-{i}.png','rb').read()).decode()
    filas=''.join(f'<div class="cap">{c}</div><img src="{img(i)}" alt="">' for i,(k,c) in enumerate(SEL))
    html=f'''<!doctype html><html lang="es-CR" class="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>{css}
body{{background:var(--ink)}} .w{{padding:18px 20px 20px}} .t{{font:700 var(--t-titulo)/1.2 var(--serif);letter-spacing:-.03em;color:var(--text)}}
.s{{font-size:var(--t-rotulo);color:var(--muted);margin:4px 0 6px;line-height:1.4}} .cap{{font:650 var(--t-rotulo)/1.4 var(--ui);color:var(--muted);margin:16px 0 6px}}
img{{display:block;width:100%;border:1px solid var(--hair);border-radius:14px}} .ok{{margin-top:16px;font-size:var(--t-lectura);color:var(--text)}}</style></head>
<body><div class="w"><div class="t">Pregunta 2 · La fecha de fin</div><div class="s">«Revisar mi plan», paso 5, hoy (v7.60). Tarjeta + préstamo, la más cara primero.</div>
{filas}<p class="ok">Lo cierto en los tres: la tarjeta en septiembre de 2027 y todo en noviembre de 2027.</p></div></body></html>'''
    open('../html/tuplan-fecha.html','w',encoding='utf8').write(html)
    print('ok')
asyncio.run(main())
