"""k6-deuda · spec 6r.4 c: en la hoja de una deuda, «Sus datos» en cajitas celestes 2 × 2, como «Sus datos» del gasto del año (6m.2 d).

Estado: EST de _v764 (Tarjeta BAC: tarjeta, ₡310,000, mínimo ₡15,000, vence el 5, 36 %; Préstamo: préstamo, ₡900,000, cuota ₡40,000, el 15,
20 %, póliza ₡0; Visa) más una compra a cuotas (Lentes: ₡100,000, cuota ₡25,000, el 20: faltan 100,000 ÷ 25,000 = 4) y una tarjeta con «No la sé»
(36.48 %, el máximo legal). Lo esperado se copia del spec (los rótulos de «Sus datos» son los de las filas de antes).
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - tarjeta: Saldo · ₡310,000 / Tasa al año · 36% / Pago mínimo · ₡15,000 / Día que toca pagar · 5 (EN «5th»), en 2 × 2; a 320, en columna (6m.2; corregido el 26 oct, 6r.4 c: antes pedía 2 × 2 también a 320);
  - préstamo: lo mismo con «Cuota del mes» y una quinta, «Póliza al mes · ₡0», a todo el ancho (filas 2, 2, 1; a 320, cinco en columna);
  - compra a cuotas: Saldo · Cuota al mes / Cuotas que faltan · Día que toca pagar (₡100,000, ₡25,000, 4, 20);
  - «No la sé»: la tasa dice «36.48% (el máximo legal)» entera (puede ir en dos renglones, sin cortarse);
  - celestes, sin «›», dentro de la pantalla, nada cortado, números alineados por fila; ya no hay filas (.runway) con «Saldo»;
  - «Sus datos» y «Cambiar» en una línea; «Cambiar» mide 44 px de alto, termina donde terminan las cajitas (±1) y queda a 4–8 px arriba de ellas;
    tocarlo abre la hoja para cambiar la deuda (sigue funcionando);
  - control (a 390 y 440, donde hay filas de dos): con un rótulo corrido 14 px, la medida lo ve.
Con la v7.66.1 (19f379c) falla: «Sus datos» son filas en una caja.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, deuda, esperar, medir_cajitas, revisar_cajitas, control_alineado, solo_este  # noqa: E402

TX = {'es': {'saldo': 'Saldo', 'tasa': 'Tasa al año', 'min': 'Pago mínimo', 'cuota_mes': 'Cuota del mes', 'dia': 'Día que toca pagar', 'poliza': 'Póliza al mes',
             'cuota': 'Cuota al mes', 'faltan': 'Cuotas que faltan', 'legal': '36.48% (el máximo legal)', 'datos': 'Sus datos', 'cambiar': 'Cambiar', 'th': ''},
      'en': {'saldo': 'Balance', 'tasa': 'Yearly rate', 'min': 'Minimum payment', 'cuota_mes': 'Installment', 'dia': 'Day the payment is due', 'poliza': 'Insurance per month',
             'cuota': 'Installment a month', 'faltan': 'Installments left', 'legal': '36.48% (the legal maximum)', 'datos': 'Its details', 'cambiar': 'Change', 'th': 'th'}}

CAMBIAR_JS = r"""()=>{const b=document.querySelector('#sheetBody .rc-edit');if(!b)return null;const r=b.getBoundingClientRect();const c=[...document.querySelectorAll('#sheetBody .cajita')];
 const fila=b.parentElement,h=fila.querySelector('strong');return {alto:Math.round(r.height*10)/10,derecha:Math.round(r.right*10)/10,abajo:r.bottom,
 caj_derecha:c.length?Math.max(...c.map(x=>x.getBoundingClientRect().right)):null,caj_arriba:c.length?Math.min(...c.map(x=>x.getBoundingClientRect().top)):null,
 titulo:h?h.textContent.trim():'',misma_linea:!!h&&Math.abs((h.getBoundingClientRect().top+h.getBoundingClientRect().bottom)/2-(r.top+r.bottom)/2)<8,
 filas_saldo:[...document.querySelectorAll('#sheetBody .runway')].filter(x=>/Saldo|Balance/.test(x.textContent)).length}}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        est = EST(lang=lang)
        est['debts'] = est['debts'] + [deuda('k', 'Lentes', 'cuotas', 100000, 25000, 20), deuda('u', 'Tarjeta Sin Tasa', 'card', 200000, 10000, 10, apr=36.48, aprUnknown=True)]
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        col = (lambda f: [1] * sum(f)) if W < 360 else (lambda f: f)   # 6m.2: debajo de 360 px, en columna
        for id, nom, esp, filas in (
                ('a', 'tarjeta', [(x['saldo'], '₡310,000', None), (x['tasa'], '36%', None), (x['min'], '₡15,000', None), (x['dia'], '5' + x['th'], None)], col([2, 2])),
                ('b', 'prestamo', [(x['saldo'], '₡900,000', None), (x['tasa'], '20%', None), (x['cuota_mes'], '₡40,000', None), (x['dia'], '15' + x['th'], None), (x['poliza'], '₡0', None)], col([2, 2, 1])),
                ('k', 'cuotas', [(x['saldo'], '₡100,000', None), (x['cuota'], '₡25,000', None), (x['faltan'], '4', None), (x['dia'], '20' + x['th'], None)], col([2, 2])),
                ('u', 'nolase', [(x['saldo'], '₡200,000', None), (x['tasa'], x['legal'], None), (x['min'], '₡10,000', None), (x['dia'], '10' + x['th'], None)], col([2, 2]))):
            k = f'{nom}_{W}_{lang}'
            await pg.evaluate("(id)=>{try{if(sheetOpen())closeSheet(true)}catch(e){};shHist(id)}", id); await esperar(pg, 900)
            m = await medir_cajitas(pg, '#sheetBody .dv')
            # solo las cajitas de «Sus datos» (dentro de .dv): las del historial (Pagaste en total…) van aparte
            revisar_cajitas(R, k, m, 'celeste', esp, filas)
            c = await pg.evaluate(CAMBIAR_JS)
            R[f'info_{k}_cambiar'] = c
            R[f'ok_{k}_sin_filas_de_saldo'] = bool(c) and c['filas_saldo'] == 0
            R[f'ok_{k}_sus_datos_y_cambiar_en_una_linea'] = bool(c) and c['titulo'] == x['datos'] and c['misma_linea']
            R[f'ok_{k}_cambiar_44_alto'] = bool(c) and c['alto'] >= 44
            R[f'ok_{k}_cambiar_termina_con_las_cajitas'] = bool(c) and c['caj_derecha'] is not None and abs(c['derecha'] - c['caj_derecha']) <= 1
            R[f'ok_{k}_cambiar_a_4_8_px_de_las_cajitas'] = bool(c) and c['caj_arriba'] is not None and 4 <= c['caj_arriba'] - c['abajo'] <= 8
            if nom == 'tarjeta':
                if W >= 360:   # en columna (debajo de 360) no hay fila con dos números que alinear
                    R[f'ok_control_{k}_la_medida_ve_un_rotulo_corrido'] = await control_alineado(pg, '#sheetBody .dv') if m else False
                await pg.click('#sheetBody .dv .rc-edit'); await esperar(pg, 700)
                R[f'ok_{k}_cambiar_abre_la_hoja_de_la_deuda'] = await pg.evaluate("()=>!!document.getElementById('dName')||!!document.querySelector('#sheetBody input')")
        R[f'errores_{W}_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k6-deuda', caso)
