"""fotos.py · fotos antes y después de las hojas de 6r.4 (cajitas). Uso: python fotos.py <carpeta app> <carpeta salida> [solo,...]
Datos de ejemplo de Ajustes (loadDemo), de día, 440×956 (y 320×568 en las que tienen más texto), reloj 26 oct 2026 10:00 CR.
Las hojas se abren llamando a su función (como el barrido del 21 oct); las tarjetas de una pestaña se bajan hasta que se ven."""
import asyncio, functools, json, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR, OUT = sys.argv[1], sys.argv[2]
SOLO = sys.argv[3].split(',') if len(sys.argv) > 3 else None
os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
RELOJ = '2026-10-26T10:00:00-06:00'
KEY = 'homecoming.v7.proto'


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=APPDIR))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}'

# (nombre, ejemplo, cambio al estado, cómo se abre, anchos)
#   cómo se abre: 'tab:<pestaña>:<selector a la vista>' o 'js:<código que abre la hoja>' o 'wiz:<paso>'
LUGARES = [
    ('01-siguiente-paso', 'base', '', 'js:shSavNext()', (440, 320)),
    ('01b-siguiente-paso-sin-ahorro-al-mes', 'base', 'S.fund.monthly=0;', 'js:shSavNext()', (440,)),
    ('01c-siguiente-paso-meta-cumplida', 'base', 'S.fund.balance=2500000;', 'js:shSavNext()', (440,)),
    ('02-deuda-tarjeta', 'base', '', "js:shHist(S.debts.find(d=>d.type!=='loan'&&d.type!=='cuotas').id)", (440, 320)),
    ('02b-deuda-prestamo', 'base', '', "js:shHist(S.debts.find(d=>d.type==='loan').id)", (440,)),
    ('02c-deuda-compra-a-cuotas', 'cuotas', '', "js:shHist(S.debts.find(d=>d.type==='cuotas').id)", (440,)),
    ('02d-deuda-no-la-se', 'base', "S.debts[0].apr=36.48;S.debts[0].aprUnknown=true;", 'js:shHist(S.debts[0].id)', (440, 320)),
    ('06-gasto-del-ano', 'base', '', 'js:shYearlyView(S.yearly[0].id)', (440, 320)),
    ('08-tus-cuotas', 'cuotas', '', 'js:shCuotas()', (440, 320)),
    ('09-cambiar-mi-pago', 'base', '', 'js:shBudget()', (440, 320)),
    ('11-arma-tu-plan-paso-3', 'base', '', 'wiz:3', (440, 320)),
    ('12-arma-tu-plan-paso-5', 'base', '', 'wiz:5', (440, 320)),
    ('13-tu-plata-gastos-del-ano', 'base', '', 'tab:savings:#yearlyCard', (440, 320)),
    ('16-anotar-un-pago-extra', 'base', '', "js:shExtra();setTimeout(()=>{const i=document.getElementById('xAmt');i.value='50000';i.dispatchEvent(new Event('input',{bubbles:true}))},300)", (440, 320)),
]


def estado_min():
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'debts': [],
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}}


SETUP = r"""([demo,mut])=>{loadDemo(demo);S.theme='light';S.name='Ana';S.nameAsked=true;S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};
 S.nudge={inst:'2026-10-25',bk:'2026-10-25'};S.bkAt='2026-10-25';(new Function('S',mut||''))(S);applyTheme();save(true);}"""
OCULTA = "()=>{const s=document.createElement('style');s.id='fotoCss';s.textContent='#moreCue,#toast{visibility:hidden!important}';document.head.appendChild(s)}"


async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        errores = {}
        for nombre, demo, mut, como, anchos in LUGARES:
            if SOLO and not any(nombre.startswith(s) for s in SOLO):
                continue
            for W in anchos:
                H = 956 if W == 440 else 568
                ctx = await br.new_context(viewport={'width': W, 'height': H}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica',
                                           reduced_motion='reduce', color_scheme='light')
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.clock.install(time=RELOJ)
                await pg.goto(BASE + '/manifest.webmanifest')
                await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(estado_min())])
                await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(600)
                await pg.evaluate(SETUP, [demo, mut])
                await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(900)
                await pg.evaluate(OCULTA)
                f = os.path.join(OUT, f'{nombre}_{W}.png')
                kind, _, rest = como.partition(':')
                if kind == 'tab':
                    tab, _, sel = rest.partition(':')
                    if tab != 'today':
                        await pg.click(f'.tabs [data-tab={tab}]'); await pg.wait_for_timeout(900)
                    await pg.evaluate("(s)=>{const e=document.querySelector(s);if(e){const r=e.getBoundingClientRect();window.scrollTo(0,Math.max(0,scrollY+r.top-90))}}", sel)
                    await pg.wait_for_timeout(500)
                    await pg.screenshot(path=f)
                elif kind == 'wiz':
                    await pg.evaluate("(n)=>{wizOpen();wiz.step=n;render()}", int(rest)); await pg.wait_for_timeout(1200)
                    await pg.evaluate(OCULTA)
                    await pg.screenshot(path=f, full_page=True)
                else:
                    await pg.click('.tabs [data-tab=today]'); await pg.wait_for_timeout(300)
                    await pg.evaluate("()=>{" + rest + "}"); await pg.wait_for_timeout(1400)
                    await pg.screenshot(path=f)
                    sc = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?[s.scrollHeight,s.clientHeight]:[0,0]}")
                    k = 1
                    while sc[0] > sc[1] + 4 and k < 4:
                        await pg.evaluate(f"()=>{{const s=document.getElementById('sheet');s.scrollTop={k}*(s.clientHeight-120)}}"); await pg.wait_for_timeout(300)
                        await pg.screenshot(path=f.replace('.png', f'_{k + 1}.png'))
                        if await pg.evaluate("()=>{const s=document.getElementById('sheet');return s.scrollTop+s.clientHeight>=s.scrollHeight-2}"):
                            break
                        k += 1
                if errs:
                    errores[f'{nombre}_{W}'] = errs
                await ctx.close()
        await br.close()
        print('listo', OUT, 'errores:', errores)


asyncio.run(main())
