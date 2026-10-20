"""t65-wiplain · spec 6n.11, 65-Q18 (arreglo de la revisión de la v7.65): en ¿Y si…?, el resultado pierde la caja de color (clase wi-plain) solo
cuando lleva cajitas. Hasta 015aad1 se decidía buscando «wi-caj» en el HTML del resultado, y ese HTML trae los nombres de las deudas: una deuda
que se llame «wi-caj» dejaba sin caja un resultado sin cajitas.

Casos, en español y en inglés:
  - «Termina todas» (sin cajitas, T5) con una deuda que se llama «wi-caj»: la caja queda (sin wi-plain);
  - lo mismo con un nombre cualquiera (control). La deuda con el nombre es el préstamo, al que va la plata: el nombre sale en la instrucción;
  - un pago extra que no termina la deuda (con cajitas): sin la caja (wi-plain), con el nombre «wi-caj» y con uno cualquiera (control).
Con 015aad1 falla: el primer caso sale con wi-plain.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, estado, deuda, esperar  # noqa: E402

ABRIR = """(v)=>{closeSheet(true);shWhatIf('extra');const i=document.getElementById('wAmt');i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}));
  const r=document.getElementById('wRes');return {plain:r.classList.contains('wi-plain'),cajitas:r.querySelectorAll('.cajita').length,texto:r.innerText.replace(/\\s+/g,' ').slice(0,200)}}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for nm in ('wi-caj', 'Préstamo'):
            e = estado([deuda('a', 'Tarjeta', 'card', 50000, 5000, 5, apr=30), deuda('b', nm, 'loan', 900000, 40000, 15, apr=20)], lang=lang, budget=100000)
            ctx, pg, errs = await nueva(390, 844, est=e)
            for monto, cajitas in ((2000000, False), (10000, True)):
                k = f'{lang}_{nm}_{monto}'
                d = await pg.evaluate(ABRIR, monto); await esperar(pg, 200)
                R[f'info_{k}'] = d
                R[f'ok_control_{k}_cajitas_{"si" if cajitas else "no"}'] = (d['cajitas'] > 0) == cajitas
                R[f'ok_{k}_caja_de_color_{"no" if cajitas else "si"}'] = d['plain'] == cajitas
            R[f'errores_{lang}_{nm}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-wiplain', caso)
