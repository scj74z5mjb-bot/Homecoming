# Ejemplos para Wilmer sobre maq-H2 (sin cambiar la maqueta: CSS o HTML inyectado en la captura). 390×844, día, reloj fijo.
import asyncio, json
from playwright.async_api import async_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
OUT=SP+'/ejemplos'
INIT="loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render();scrollTo(0,0)"
MAYUS='.mini .eyebrow{text-transform:uppercase;letter-spacing:.07em}'
MINUS='.eyebrow{text-transform:none!important;letter-spacing:normal!important}'
ALBA_TODO='.btn:not(.soft):not(.danger):not(.red){background:var(--apricot)!important;color:var(--on-apricot)!important}'
AZUL_HOY='#view [data-action=pay]{background:var(--cta)!important;color:var(--on-cta)!important}'
async def abrir(b, css=None, tema='light'):
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',color_scheme=tema)
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+SP+'/maq-H2/app/index.html'); await pg.wait_for_timeout(300)
    await pg.evaluate(INIT%tema)
    await pg.add_style_tag(content='.toast{display:none!important}')
    if css: await pg.add_style_tag(content=css)
    await pg.wait_for_timeout(2600)
    return ctx,pg,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        # filas de G1 con ícono, tal como se vieron en G1
        ctx=await b.new_context(viewport={'width':390,'height':844}); g=await ctx.new_page()
        await g.clock.set_fixed_time('2026-10-05T15:00:00'); await g.goto('file://'+SP+'/maq-G1/app/index.html'); await g.wait_for_timeout(300)
        await g.evaluate(INIT%'light'); await g.wait_for_timeout(500)
        g1=await g.evaluate("({month:document.querySelector('#view [data-action=month] .lico').outerHTML,extra:document.querySelector('#extraCard .lico').outerHTML,tour:document.querySelector('#view [data-action=tour] .lico').outerHTML})")
        await ctx.close()
        log={}
        # 1) rótulos
        for nombre,css in (('rot-mayus',MAYUS),('rot-minus',MINUS)):
            ctx,pg,errs=await abrir(b,css); await pg.screenshot(path=f'{OUT}/{nombre}-hoy.png')
            await pg.evaluate("shTotal()"); await pg.wait_for_timeout(1800); await pg.screenshot(path=f'{OUT}/{nombre}-dona.png')
            log[nombre]=errs; await ctx.close()
        # 2) filas con y sin ícono
        ctx,pg,errs=await abrir(b); await pg.screenshot(path=f'{OUT}/ico-sin.png'); log['ico-sin']=errs; await ctx.close()
        ctx,pg,errs=await abrir(b)
        await pg.add_style_tag(content='.door .lico{margin-right:12px;flex:none}')
        await pg.evaluate("""(g)=>{const r=(s,h)=>{const e=document.querySelector(s);e.insertAdjacentHTML('afterbegin',h);};
            r('#view [data-action=month]',g.month);r('#extraCard [data-action=extra]',g.extra);r('#view [data-action=tour]',g.tour);}""",g1)
        await pg.wait_for_timeout(300); await pg.screenshot(path=f'{OUT}/ico-con.png'); log['ico-con']=errs
        await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(400); await pg.screenshot(path=f'{OUT}/ico-con-abajo.png')
        await ctx.close()
        ctx,pg,errs=await abrir(b); await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await pg.wait_for_timeout(400); await pg.screenshot(path=f'{OUT}/ico-sin-abajo.png'); await ctx.close()
        # 3) botón: solo en Hoy (H2 tal cual), en toda la app, todo azul
        for nombre,css in (('bot-solohoy',None),('bot-toda',ALBA_TODO),('bot-azul',AZUL_HOY)):
            ctx,pg,errs=await abrir(b,css); await pg.screenshot(path=f'{OUT}/{nombre}-hoy.png')
            await pg.evaluate("shPay('d1',140000)"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{OUT}/{nombre}-pago.png')
            await pg.evaluate("closeSheet&&closeSheet()") if await pg.evaluate("typeof closeSheet==='function'") else None
            await pg.wait_for_timeout(500); await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(1200); await pg.screenshot(path=f'{OUT}/{nombre}-plan.png')
            colores=await pg.evaluate("[...document.querySelectorAll('.btn')].filter(e=>e.offsetParent).slice(0,4).map(e=>e.textContent.trim().slice(0,20)+': '+getComputedStyle(e).backgroundColor)")
            log[nombre]={'errores':errs,'botones_plan':colores}; await ctx.close()
        print(json.dumps(log,ensure_ascii=False,indent=0))
        await b.close()
asyncio.run(main())
