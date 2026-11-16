"""P118 · reproduce la quincena desigual en la app real (Chromium, reloj fijo). No cambia la app.
Uso: CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python3 reproducir.py [carpeta-de-la-app] [carpeta-de-capturas]
Estado: salario ₡1,000,000, lo básico ₡700,000, ahorro ₡100,000 al mes, sin deudas, día de pago 30, quincena encendida.
Lee de la PANTALLA: la cajita «Esta quincena» (#pfQNow), «Hasta tu día de pago» de Hoy (#untilCard) y las dos cajas de la hoja (#pfQB1, #pfQB2)."""
import asyncio, json, os, sys
WT = os.environ.get('WT', '/tmp/claude-0/wt118')
APPDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WT, 'app')
SHOTS = sys.argv[2] if len(sys.argv) > 2 else None
sys.argv[1:] = [APPDIR]
sys.path.insert(0, os.path.join(WT, 'pruebas', 'v780'))
from _v780 import hacer_nueva, est_base, gasto, esperar, CHROME  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

CASOS = []
for nom, a1 in (('60/40', 600000), ('40/60', 400000), ('50/50', 500000), ('30/70', 300000)):
    for dia in ('2026-10-10', '2026-10-20'):
        for otros in (0, 150000):
            CASOS.append((nom, a1, dia, otros))

LEER = r"""()=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const cj=document.getElementById('pfQNow');const r={cajita:cj?N(cj.innerText):null};
 tab='today';render(true);const u=document.getElementById('untilCard');r.hoy=u?N(u.innerText):null;
 tab='savings';render(true);shQuin();
 const bx=k=>{const b=document.getElementById('pfQB'+k);return b?N(b.innerText):null};r.caja1=bx(1);r.caja2=bx(2);
 const ph=document.querySelector('#sheetBody p.body');r.frase=ph?N(ph.textContent):'';closeSheet(true);
 const Q=proQuin();r.q1p=Q.q1p;r.q2p=Q.q2p;r.leftNow=leftNow();return r}"""

async def main():
    out = []; errs_all = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or CHROME); nueva = hacer_nueva(b)
        for nom, a1, dia, otros in CASOS:
            g = [gasto(1, '2026-10-08', otros, 'otros')] if otros else []
            e = est_base(on=False, gastos=g, q={'on': True, 'a': a1}, salary=1000000, essentials=700000, payday=30)
            ctx, pg, errs = await nueva(W=440, H=956, est=e, reloj=dia + 'T10:00:00-06:00')
            await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 400)
            if SHOTS and nom == '60/40' and dia.endswith('20') and otros == 0:
                el = await pg.query_selector('#pfQNow')
                await el.scroll_into_view_if_needed(); await esperar(pg, 200)
                await pg.screenshot(path=os.path.join(SHOTS, 'hoy-app.png'))
            v = await pg.evaluate(LEER)
            v.update(caso=nom, dia=dia, otros=otros); out.append(v); errs_all += errs
            await ctx.close()
        await b.close()
    print(json.dumps({'casos': out, 'errores': errs_all}, ensure_ascii=False, indent=1))

asyncio.run(main())
