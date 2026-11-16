# B1 a mano: abrir «Anotar un pago extra», cambiar la deuda y escribir un monto que se pasa. ¿El campo trae la sugerida? Solo lee.
# Uso: CHROME=... PRUEBAS=<carpeta pruebas> python campo.py <carpeta-de-la-app>
import asyncio, json, os, sys
PRUEBAS = os.environ['PRUEBAS']
sys.path.insert(0, os.path.join(PRUEBAS, 'v765')); sys.path.insert(0, os.path.join(PRUEBAS, 'v764')); sys.path.insert(0, os.path.join(PRUEBAS, 'lista6l'))
from _v765 import deuda, estado  # noqa: E402
from _v764 import hacer_nueva, CHROME, FUENTE  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
PASOS = r"""async([orden_pasos])=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),n=s=>String(s||'').replace(/\s+/g,' ').trim(),nm=id=>(S.debts.find(d=>d.id===id)||{}).name;
 closeSheet(true);await W(30);shExtra();await W(80);const o={por_defecto:nm($('xDebt').value)};
 for(const p of orden_pasos){if(p[0]==='deuda'){const s=$('xDebt');s.value=p[1];s.dispatchEvent(new Event('change',{bubbles:true}));}
   else{const a=$('xAmt');a.value=amtIn(p[1]);a.dispatchEvent(new Event('input',{bubbles:true}));}await W(40);}
 o.deuda=nm($('xDebt').value);o.aviso=n($('xPrev').textContent);o.campo=nm($('xRest').value);o.opciones=[...$('xRest').options].map(x=>x.textContent);
 const n0=S.payments.length;document.querySelector('[data-action="extra-confirm"]').click();await W(450);
 o.anotado=S.payments.slice(n0).map(p=>[nm(p.debt),p.total]);return o;}"""
async def main():
    ds = [deuda('bac', 'Tarjeta BAC', 'card', 138600, 7000, 5, apr=36), deuda('pop', 'Préstamo Popular', 'loan', 500000, 25000, 15, apr=24),
          deuda('car', 'Carro', 'loan', 900000, 30000, 20, apr=18)]
    out = {'app': os.path.basename(os.path.dirname(os.path.abspath(FUENTE)))}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        for nombre, pasos in {'monto y después la deuda': [['monto', 901400], ['deuda', 'car']],
                              'la deuda y después el monto': [['deuda', 'car'], ['monto', 901400]],
                              'sin cambiar la deuda': [['monto', 140000]]}.items():
            ctx, pg, errs = await nueva(390, 844, est=estado(ds, [], name='Ana', nameAsked=True, earned=[]))
            out[nombre] = await pg.evaluate(PASOS, [pasos]); out[nombre]['errores'] = list(errs); await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(main())
