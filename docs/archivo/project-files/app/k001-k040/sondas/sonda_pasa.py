"""Escenario B de la cuadrícula (alquiler ₡300,000 en «Casa» y ₡100,000 en «Otros», los dos el día de pago), el mismo día de pago 30 o 31:
¿qué frase trae la hoja de la quincena? Esperado por la nota E de 6ad.2: G1 = 0 (L después del 15), G2 = ₡100,000 → caja 2 = 75,000 − 100,000 = −₡25,000,
caja 1 = ₡175,000 >= 25,000 → «Pasá ₡25,000 de la otra quincena.»; arriba ₡150,000. Fuera del repo."""
import asyncio, json, sys
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
import k001_quincena as K
from _k import abrir, ir, esperar, async_playwright, CHROME, cifra

CASOS = [(30, '2026-11-30'), (31, '2026-11-30'), (30, '2027-02-28'), (31, '2027-02-28'), (30, '2028-02-29'), (31, '2028-02-29')]


async def main():
    out = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for P, hoy in CASOS:
            gs = [(300000, hoy, 'casa'), (100000, hoy, 'otros')]
            e = K.estado_k('es', gs, 425000, P, 850000, 500000, 100000)
            for i in range(4):
                try:
                    ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es', reloj=hoy + 'T10:00:00-06:00'); break
                except Exception as ex:
                    print('reintento', str(ex)[:60], flush=True)
            ctx.set_default_timeout(45000)
            await ir(pg, 'savings')
            big = await pg.evaluate("()=>document.querySelector('#moneyCard .big').textContent")
            await pg.evaluate("()=>shQuin()"); await esperar(pg, 800)
            tx = await pg.evaluate("()=>document.getElementById('sheet').innerText.replace(/\\s+/g,' ')")
            mv = await pg.evaluate("()=>t('pp_move',{amount:money(25000)})")
            r = {'P': P, 'hoy': hoy, 'arriba': cifra(big), 'frase_pasa_25000': mv in tx, 'cola_hoja': tx[-120:], 'errs': errs[:2]}
            out.append(r); print(json.dumps(r, ensure_ascii=False), flush=True)
            await ctx.close()
        await b.close()
    json.dump(out, open('/tmp/claude-0/k001k040/v2/pasa_B.json', 'w'), ensure_ascii=False, indent=1)

asyncio.run(main())
