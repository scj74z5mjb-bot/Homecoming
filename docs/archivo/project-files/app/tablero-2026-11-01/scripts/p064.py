"""P064: atrás del navegador después de tocar la fila del ahorro en «Tu mes» (Tu plata → Progreso)."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(sys.argv[1])
LISTO = "S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};"
EST = "()=>({tab,h:(history.state||{}).h,NAVh:NAV.h,niveles:navLevels(),len:history.length,y:Math.round(scrollY)})"
async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nombre, pasos in [
            ('tu_mes_fila_ahorro', ['tab:savings', 'fila:#payOrder [data-scroll=fundProg], #view [data-tab=progress][data-scroll=fundProg]']),
            ('control_pestanas', ['tab:savings', 'tab:progress']),
            ('control_hoy_cajita', ['fila:#fundMini']),
        ]:
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
            await pg.clock.install(time='2026-10-21T10:00:00-06:00')
            await pg.goto(APP); await pg.wait_for_timeout(800)
            await pg.evaluate("S=sample();" + LISTO + "S.lang='es';save(true);tab='today';render()"); await pg.wait_for_timeout(500)
            r = {'inicio': await pg.evaluate(EST), 'pasos': []}
            for paso in pasos:
                k, v = paso.split(':', 1)
                if k == 'tab':
                    await pg.click(f'.tabs [data-tab={v}]')
                else:
                    loc = pg.locator(v).first
                    r.setdefault('fila_texto', (await loc.inner_text()).replace('\n', ' | '))
                    await loc.scroll_into_view_if_needed(); await loc.click()
                await pg.wait_for_timeout(900)
                r['pasos'].append({paso: await pg.evaluate(EST)})
            await pg.go_back(); await pg.wait_for_timeout(900)
            r['despues_de_atras'] = await pg.evaluate(EST)
            r['errores'] = errs
            R[nombre] = r
            await ctx.close()
        await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1))
asyncio.run(main())
