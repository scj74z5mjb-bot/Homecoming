"""v7.81 · spec 6v.4 81-Q6: si el título no cabe en los 2 renglones de la franja, el título de la hoja se queda visible y entero.
Lo encontró el revisor (30 oct; su script medía el nombre largo de una deuda en la pantalla de la deuda, `hist`). Esta prueba sale de ese script.
Mide a 320 × 568 y 390 × 844, de día:
  · nombre largo de la persona (79 letras): la franja usa 2 renglones o menos, y el nombre completo se ve en el contenido (el h3 visible y con el nombre entero);
  · control, nombre corto («Carro»): el h3 se esconde (sin título repetido, 6v.2) y la franja lo trae entero.
Falla con ded361a2 (el h3 largo queda escondido y la franja lo corta con «…»). Uso: python v781/titulo-largo.py"""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import v781test as T
from playwright.async_api import async_playwright

LARGO = 'Préstamo personal del Banco Nacional para arreglar el carro y la cocina de mamá'
MIDE = """()=>{const t=document.getElementById('fullT'),h=document.querySelector('#sheetBody h3'),cs=getComputedStyle(t);
 const hv=!!h&&getComputedStyle(h).display!=='none'&&h.getBoundingClientRect().height>0;
 return {full:document.getElementById('sheet').classList.contains('full'),franja:t.textContent,
  lineas:Math.round(t.clientHeight/parseFloat(cs.lineHeight)),cortada:t.scrollHeight>t.clientHeight+1,
  h3_visible:hv,h3:h?h.textContent.replace(/\\s+/g,' ').trim():''}}"""

async def main():
    R = {}; ERR = {}
    srv, T.URL = T.servir()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME)
        for W, H in ((320, 568), (390, 844)):
            for caso, nombre in (('largo', LARGO), ('corto', 'Carro')):
                ctx, pg, errs = await T.nueva(b, W=W, H=H, movimiento='reduce'); ERR[f'{caso}_{W}'] = errs
                await pg.evaluate("(n)=>{S.debts[0].name=n;save();render();}", nombre); await pg.wait_for_timeout(300)
                await pg.evaluate("shHist(S.debts[0].id)"); await pg.wait_for_timeout(600)
                m = await pg.evaluate(MIDE); R[f'info_{caso}_{W}'] = m
                k = f'{caso}_{W}'
                R[f'ok_control_{k}_es_pantalla'] = m['full']
                R[f'ok_{k}_franja_2_renglones_o_menos'] = m['lineas'] <= 2
                if caso == 'largo':
                    R[f'ok_control_{k}_la_franja_no_alcanza'] = m['cortada']
                    R[f'ok_{k}_nombre_entero_visible'] = m['h3_visible'] and nombre in m['h3']
                else:
                    R[f'ok_{k}_franja_entera'] = not m['cortada'] and nombre in m['franja']
                    R[f'ok_{k}_sin_titulo_repetido'] = not m['h3_visible']
                await ctx.close()
        await b.close()
    srv.shutdown()
    R['errores'] = ERR
    print(json.dumps(R, ensure_ascii=False, indent=1))
    F = [k for k, v in R.items() if k.startswith('ok_') and not v] + [k for k, v in ERR.items() if v]
    print(json.dumps({'resumen': 'v781/titulo-largo', 'fallan': F}))
    assert not F, 'falla: ' + ', '.join(F)
asyncio.run(main())
