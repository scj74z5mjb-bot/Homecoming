"""Fotos del arte chico (6r.8, v7.66.3): python fotos.py <carpeta-app> <salida>. Copia de ../arte/fotos.py sin las pestañas (solo los otros usos).
Original: Fotos del arte de las tarjetas (6r.7): python fotos_arte.py <carpeta-app> <salida>
Datos de ejemplo «base», reloj fijo (2 oct 2026, 10:00 CR), sin movimiento, sin el aviso «Logro nuevo» (se esconde para la foto), a 2×. Pestañas Hoy, Deudas, Tu plata a 440×956 y 320×568, día y noche; y los otros usos de
hourglass y wallet (bienvenida paso 5; hojas «Por día», «Mover plata», «Gastos básicos») a 390×844, día y noche."""
import asyncio, os, sys, http.server, threading, functools
from playwright.async_api import async_playwright

APP, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
CHROME = os.environ.get('CHROME')
os.makedirs(OUT, exist_ok=True)


def servir():
    class Callado(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Callado, directory=APP)
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


PREP = "(t)=>{loadDemo('base');S.onboarded=true;S.toured=true;S.name='';S.nameAsked=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);tab=t;render();window.scrollTo(0,0)}"
# el aviso «Logro nuevo» que sale al cargar el ejemplo tapa la pantalla: se esconde solo para la foto
SIN_AVISO = "()=>{if(!document.getElementById('fotoSinAviso')){const s=document.createElement('style');s.id='fotoSinAviso';s.textContent='#toast{display:none!important}';document.head.appendChild(s)}}"


async def main():
    port = servir()
    url = f'http://127.0.0.1:{port}/index.html'
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for tema, nm in (('light', 'dia'), ('dark', 'noche')):
            for W, H in ():
                ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR', color_scheme=tema, service_workers='block',
                                          timezone_id='America/Costa_Rica', reduced_motion='reduce', device_scale_factor=2)
                pg = await ctx.new_page()
                await pg.clock.install(time='2026-10-02T10:00:00-06:00')
                await pg.goto(url); await pg.wait_for_timeout(800)
                await pg.evaluate("(th)=>{S.theme=th;save(true)}", tema)
                for tab, f in (('today', 'hoy'), ('debts', 'deudas'), ('savings', 'tuplata')):
                    await pg.evaluate(PREP, tab); await pg.evaluate("()=>{applyTheme&&applyTheme()}"); await pg.wait_for_timeout(900)
                    await pg.evaluate(SIN_AVISO); await pg.screenshot(path=os.path.join(OUT, f'{f}-{W}x{H}-{nm}.png'))
                await ctx.close()
            # otros usos, a 390×844
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', color_scheme=tema, service_workers='block',
                                      timezone_id='America/Costa_Rica', reduced_motion='reduce', device_scale_factor=2)
            pg = await ctx.new_page()
            await pg.clock.install(time='2026-10-02T10:00:00-06:00')
            await pg.goto(url); await pg.wait_for_timeout(800)
            await pg.evaluate("(th)=>{S.theme=th;save(true)}", tema)
            for fn, f in (('shPerDay()', 'hoja-por-dia'), ('shMove()', 'hoja-mover'), ('shEss()', 'hoja-basicos')):
                await pg.evaluate(PREP, 'savings'); await pg.evaluate("()=>{applyTheme&&applyTheme()}"); await pg.wait_for_timeout(600)
                await pg.evaluate("()=>" + fn); await pg.wait_for_timeout(900)
                await pg.evaluate(SIN_AVISO); await pg.screenshot(path=os.path.join(OUT, f'{f}-390x844-{nm}.png'))
                await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{S.onboarded=false;onbStep=5;onbData.debt=1500000;onbData.pay=100000;onbData.sal=600000;render();window.scrollTo(0,0)}")
            await pg.wait_for_timeout(900)
            await pg.evaluate(SIN_AVISO); await pg.screenshot(path=os.path.join(OUT, f'bienvenida-paso5-390x844-{nm}.png'))
            await ctx.close()
        await b.close()


asyncio.run(main())
