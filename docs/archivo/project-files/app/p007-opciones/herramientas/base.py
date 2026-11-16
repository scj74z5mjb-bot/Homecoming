import asyncio, os, json
from playwright.async_api import async_playwright
CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
COPIA = 'http://127.0.0.1:8707/app/index.html'
ORIG = 'http://127.0.0.1:8708/index.html'
RELOJ = '2026-11-10T10:00:00-06:00'
async def abrir(b, url, tema):
    ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce', color_scheme=tema)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(url); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.evaluate("(t)=>{loadDemo('base');S.toured=true;S.tips={today:true,debts:true,money:true,progress:true,savings:true};delete S.tourStep;S.theme=t;save(true)}", tema)
    await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(600)
    await pg.add_style_tag(content='#toast{display:none!important}')
    return ctx, pg, errs
async def ir(pg, tb):
    await pg.click(f'.tabs [data-tab={tb}]'); await pg.wait_for_timeout(900)
