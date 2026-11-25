"""v7.87 · 6ad.2 · la quincena cambia a medianoche de Costa Rica, no a medianoche UTC (hallazgo del revisor independiente, 1 nov 15:12Z: g11 usa
siempre las 10:00 y un error que tome la fecha UTC pasaba). Plan: pago el 30, a1 ₡500,000 → q1 ₡100,000 y q2 ₡150,000; ₡300,000 de «Otros» el 10.
Del 1 al 15: Primera −₡200,000 y «Esta quincena no alcanza por ₡200,000.» (N10). Desde el 16: sin esa frase (6ad.2) y Primera igual (G1 = G).
Relojes: 15 oct 23:59:50 CR (= 16 oct 05:59:50Z) y 16 oct 03:00Z (= 15 oct 21:00 CR) son el 15; 16 oct 00:00:10 CR es el 16.
Uso: desde pruebas/, CHROME=... python3 v787/medianoche.py (APP=otra/app para otra copia). Imprime JSON y usa assert."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v780'))
from _v780 import hacer_nueva, est_base, gasto, esperar, CHROME
from playwright.async_api import async_playwright
# (nombre, reloj, fecha del gasto, Primera, Segunda, ¿sale «no alcanza»?)
A, B = ('Primera −₡200,000', 'Segunda ₡150,000'), ('Primera ₡100,000', 'Segunda −₡150,000')
CASOS = [('15_23h59_cr', '2026-10-15T23:59:50-06:00', '2026-10-10') + A + (True,), ('16_03h00_utc', '2026-10-16T03:00:00Z', '2026-10-10') + A + (True,),
         ('16_05h59_utc', '2026-10-16T05:59:00Z', '2026-10-10') + A + (True,), ('16_00h00_cr', '2026-10-16T00:00:10-06:00', '2026-10-10') + A + (False,),
         ('16_06h01_utc', '2026-10-16T06:01:00Z', '2026-10-10') + A + (False,),
         # cambio de mes (revisor independiente, 15:18Z): gasto el 31 oct; el 31 es la segunda quincena (G2) y el 1 nov la primera (G1): cambian las cajitas, no solo la frase
         ('31_23h59_cr', '2026-10-31T23:59:30-06:00', '2026-10-31') + B + (False,), ('1nov_05h59_utc', '2026-11-01T05:59:30Z', '2026-10-31') + B + (False,),
         ('1nov_00h00_cr', '2026-11-01T00:00:30-06:00', '2026-10-31') + A + (True,)]
FRASE = 'Esta quincena no alcanza por ₡200,000.'
async def main():
    R = {'caso': 'v787-medianoche', 'errores': []}; mal = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for nom, reloj, dia, P1, P2, es15 in CASOS:
            e = est_base(on=False, gastos=[gasto(2, dia, 300000, 'otros')], q={'on': True, 'a': 500000}); e['payday'] = 30
            ctx, pg, errs = await nueva(est=e, reloj=reloj)
            await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 300)
            # v7.95 · spec 6an: afuera hay una sola cajita (#pfQNow) y la frase y las dos quincenas están en la hoja (shQuin): se abre, se lee «Queda» de cada caja y la frase, y se cierra
            v = await pg.evaluate("""()=>{const N=s=>(s||'').replace(/\\s+/g,' ').trim();const txt=N(document.body.innerText);shQuin();
              const cj=k=>{const b=document.getElementById('pfQB'+k);const st=b?[...b.querySelectorAll('.runway strong')]:[];return st.length?N(st[st.length-1].textContent):''};
              const ph=document.querySelector('#sheetBody p.body');const r={q1:cj(1),q2:cj(2),ph:ph?N(ph.textContent):'',txt,ahora:N((document.getElementById('pfQNow')||{}).innerText),hoy:localISO()};closeSheet(true);return r}""")
            # «sí sale»: en la hoja de la quincena; «no sale»: en ningún lado de la página, ni afuera de la hoja ni dentro de ella (revisor, 4a)
            frase = FRASE in v['ph'] if es15 else (FRASE in v['txt'] or FRASE in v['ph'])
            ok1 = P1.split(' ')[1] == v['q1'] and P2.split(' ')[1] == v['q2'] and not (FRASE in v['txt'])
            ok2 = frase == es15
            R[nom] = {'reloj': reloj, 'hoy_en_la_app': v['hoy'], 'primera': v['q1'], 'segunda': v['q2'], 'no_alcanza': frase, 'ok_cajitas': ok1, 'ok_frase_del_dia': ok2}
            R['errores'] += errs
            if not (ok1 and ok2): mal.append(nom)
            await ctx.close()
        await b.close()
    R['fallan'] = mal; R['_resultado'] = 'PASA' if not mal and not R['errores'] else 'FALLA'
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert not mal and not R['errores'], f'medianoche falla: {mal} {R["errores"]}'
asyncio.run(main())
