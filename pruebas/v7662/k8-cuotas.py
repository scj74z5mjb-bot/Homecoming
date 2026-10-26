"""k8-cuotas · spec 6r.4 e: la hoja «Tus cuotas» lleva arriba una cajita «Al mes · ₡…» en vez de la línea «Tus cuotas · ₡… al mes».

Estado: EST de _v764 más dos compras a cuotas: Lentes (₡100,000, cuota ₡25,000, el 20) y Zapatos (₡15,000, cuota ₡15,000, el 28). Modelo: las cuotas
del mes de las que tienen saldo, 25,000 + 15,000 = ₡40,000.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - una cajita a todo el ancho: «Al mes · ₡40,000» (EN «Each month»); el rótulo no repite el título «Tus cuotas» (LENGUAJE 9);
  - la línea de antes («Tus cuotas · ₡40,000 al mes») ya no está;
  - las filas de cada compra siguen (dos, con su «›») y abren su hoja;
  - celeste, sin «›», dentro de la pantalla, nada cortado, del ancho de las filas (el dibujo de la esquina no la achica).
Con la v7.66.1 (19f379c) falla: no hay cajita.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, deuda, esperar, medir_cajitas, revisar_cajitas, solo_este  # noqa: E402

TX = {'es': {'mes': 'Al mes', 'vieja': 'Tus cuotas · ₡40,000 al mes', 'titulo': 'Tus cuotas'},
      'en': {'mes': 'Each month', 'vieja': 'Your installments · ₡40,000 a month', 'titulo': 'Your installments'}}


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        k = f'{W}_{lang}'
        est = EST(lang=lang)
        est['debts'] = est['debts'] + [deuda('k1', 'Lentes', 'cuotas', 100000, 25000, 20), deuda('k2', 'Zapatos', 'cuotas', 15000, 15000, 28)]
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        await pg.evaluate("()=>shCuotas()"); await esperar(pg, 900)
        m = await medir_cajitas(pg, '#sheetBody')
        revisar_cajitas(R, k, m, 'celeste', [(x['mes'], '₡40,000', None)], [1])
        txt = (m or {}).get('texto', '')
        R[f'ok_{k}_sin_la_linea_de_antes'] = x['vieja'] not in txt
        R[f'ok_{k}_el_titulo_sigue'] = await pg.evaluate("()=>{const h=document.querySelector('#sheetBody h3');return h?h.textContent.trim():''}") == x['titulo']
        filas = await pg.evaluate("()=>[...document.querySelectorAll('#cuoList .row-btn')].map(b=>b.querySelector('.name').firstChild.textContent.trim())")
        R[f'ok_{k}_la_cajita_del_ancho_de_las_filas'] = await pg.evaluate("()=>{const c=document.querySelector('#sheetBody .cajita'),f=document.querySelector('#cuoList .row-btn');if(!c||!f)return false;const a=c.getBoundingClientRect(),b=f.getBoundingClientRect();return Math.abs(a.left-b.left)<=1&&Math.abs(a.right-b.right)<=1}")   # el dibujo de la esquina no la achica
        R[f'ok_{k}_las_dos_filas_siguen'] = filas == ['Lentes', 'Zapatos'] or filas == ['Zapatos', 'Lentes']
        await pg.click('#cuoList .row-btn >> nth=0'); await esperar(pg, 800)
        R[f'ok_{k}_la_fila_abre_su_hoja'] = await pg.evaluate("()=>!!document.querySelector('#sheetBody .dv')")
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k8-cuotas', caso)
