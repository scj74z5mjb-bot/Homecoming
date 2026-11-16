import asyncio, json, os, sys
from playwright.async_api import async_playwright
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
URL = 'file:///tmp/claude-0/sp-agui/index.html'   # copia de app/ de la v7.113, sin tocar
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

PREP = """()=>{loadDemo('tight');S.toured=true;save(true);render();return stepsList().map(s=>s.k);}"""
# C: el paso «Tu aguinaldo» va primero (solo en esta página; el archivo no cambia)
AGUI_FIRST = """()=>{const o=window.stepsList;window.stepsList=()=>{const L=o();const i=L.findIndex(s=>s.k==='agui');if(i>0)L.unshift(L.splice(i,1)[0]);return L;};render();return stepsList().map(s=>s.k);}"""
SHOW = """()=>{const c=document.getElementById('stepsCard');if(!c)return null;const tb=document.querySelector('nav,.tabs,#tabs');const lim=(tb?tb.getBoundingClientRect().top:innerHeight)-30;window.scrollBy(0,Math.max(0,c.getBoundingClientRect().bottom-lim));
  return {texto:c.innerText.replace(/\\s+/g,' ').slice(0,200),docAncho:document.documentElement.scrollWidth};}"""
MARK = """(a)=>{const st=document.createElement('style');st.textContent='[id*=toast],[class*=toast]{display:none!important}';document.head.appendChild(st);
  const d=document.createElement('div');d.setAttribute('aria-hidden','true');d.style.cssText='position:fixed;top:60px;right:12px;z-index:99999;width:76px;height:76px;border-radius:50%;background:#304DB5;color:#fff;font:700 52px/76px Georgia,serif;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,.3)';d.textContent=a.l;document.body.appendChild(d);
  const b=document.createElement('div');b.style.cssText='position:fixed;bottom:0;left:0;right:0;z-index:99998;background:#304DB5;color:#fff;font:700 13px/22px system-ui,sans-serif;text-align:center';b.textContent=a.b;document.body.appendChild(b);}"""

async def main():
    res = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        for L in ('D', 'C'):
            ctx = await br.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.clock.set_fixed_time('2026-12-01T10:00:00-06:00')
            await pg.goto(URL); await pg.wait_for_timeout(2500)
            res[L + '_pasos_app'] = await pg.evaluate(PREP); await pg.wait_for_timeout(600)
            if L == 'C':
                res['C_pasos'] = await pg.evaluate(AGUI_FIRST); await pg.wait_for_timeout(600)
            res[L + '_tarjeta'] = await pg.evaluate(SHOW); await pg.wait_for_timeout(3000)
            await pg.evaluate(MARK, {'l': L, 'b': ('Maqueta · 1 dic · «Tu aguinaldo» primero' if L == 'C' else 'La app tal cual (v7.113) · 1 dic')})
            await pg.screenshot(path=f'{OUT}/{L}-dia.png')
            res[L + '_errores'] = errs
            await ctx.close()
        await br.close()
    print(json.dumps(res, ensure_ascii=False))
asyncio.run(main())
