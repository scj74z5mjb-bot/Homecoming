# Comprueba a mano lo de c11 «desde_B0»: con el PRO prendido y grupos inválidos, la puerta «Repartí lo básico en grupos ›» abre la hoja con los montos guardados. Solo lee.
import asyncio, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'A', 'card', 1000, 100, 5)], [], name='Ana', nameAsked=True), reloj='2026-10-24T10:00:00-06:00')
        await pg.evaluate("""()=>{S.salary=1450000;S.essentials=800000;S.pro={on:true,g:[{id:'x1',d:localISO(),a:5000,k:'comida',g:'b',m:'',src:'mano'}],q:{on:false,a:0},grp:[['casa',300000,'dorado'],['comida',200000,'verde'],['pasajes',0,'celeste'],['familia',0,'rosado'],['gustos',0,'violeta']].map(([id,a,c])=>({id,n:'',a,c}))};save();tab='savings';render(true);}""")
        await pg.wait_for_timeout(200)
        acciones = await pg.evaluate("()=>[...document.querySelectorAll('#bgCard [data-action]')].map(e=>e.dataset.action)")
        await pg.locator('#bgCard [data-action="bg-split"]').click(); await pg.wait_for_timeout(600)
        r = await pg.evaluate("""()=>{const sh=document.getElementById('sheet');return {abierta:!!sh&&sh.classList.contains('open'),texto:sh?sh.innerText.replace(/\\s+/g,' ').slice(0,300):'',campos:[...(sh?sh.querySelectorAll('input[data-amt]'):[])].map(i=>i.value)}}""")
        print(json.dumps({'acciones_en_la_tarjeta': acciones, **r, 'bg_now': await pg.evaluate("()=>t('bg_now',{amount:money(800000)})"), 'errores': list(errs)}, ensure_ascii=False, indent=1))
        await ctx.close(); await b.close()

asyncio.run(main())
