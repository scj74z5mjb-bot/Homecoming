"""k6-deuda · spec 6r.4 c, y desde la v7.101 spec 6ba.9 1 e: en la hoja de una deuda, «Sus datos». Eran cajitas celestes 2 × 2 (6r.4 c); 6ba.9 1 e (Wilmer, 5 nov 07:41:27Z) las pasa a filas (#dvRows .runway): rótulo a la izquierda, número a la derecha, raya fina; la póliza del préstamo es una fila más; mismos rótulos, números y orden.

Estado: EST de _v764 (Tarjeta BAC: tarjeta, ₡310,000, mínimo ₡15,000, vence el 5, 36 %; Préstamo: préstamo, ₡900,000, cuota ₡40,000, el 15,
20 %, póliza ₡0; Visa) más una compra a cuotas (Lentes: ₡100,000, cuota ₡25,000, el 20: faltan 100,000 ÷ 25,000 = 4) y una tarjeta con «No la sé»
(36.48 %, el máximo legal). Lo esperado se copia del spec (los rótulos de «Sus datos» son los de las filas de antes).
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - tarjeta: Saldo · ₡310,000 / Tasa al año · 36% / Pago mínimo · ₡15,000 / Día que toca pagar · 5 (EN «5th»), en cuatro filas, una debajo de otra a cualquier ancho (v7.101; antes 2 × 2 y a 320 en columna);
  - préstamo: lo mismo con «Cuota del mes» y una quinta fila, «Póliza al mes · ₡0» (antes una cajita a todo el ancho);
  - compra a cuotas: Saldo · Cuota al mes / Cuotas que faltan · Día que toca pagar (₡100,000, ₡25,000, 4, 20);
  - «No la sé»: la tasa dice «36.48% (el máximo legal)» entera (puede ir en dos renglones, sin cortarse);
  - filas sin caja, con raya fina, sin «›», dentro de la pantalla, nada cortado, números en la misma columna; ya no hay cajitas (.cajita) en «Sus datos» (v7.101; antes pedía que no hubiera filas .runway con «Saldo»);
  - «Sus datos» y «Cambiar» en una línea; «Cambiar» mide 44 px de alto, termina donde terminan las filas (±1) y queda a 4–8 px arriba de ellas (6 px medidos);
    tocarlo abre la hoja para cambiar la deuda (sigue funcionando);
  - control: con un número corrido 14 px, la medida lo ve.
Con la v7.100 falla: «Sus datos» son cajitas, no filas.
v7.114 (spec 6bp.1 regla 6 y 6bp.4): debajo de esas filas va una más, «Color ›», que abre la hoja «Color de {debt}». Es la única que abre algo (con «›» y botón);
  dice el nombre del color de la deuda. Sin elegir, la app pone los colores en el orden de la lista (6bp.1 reglas 4 y 5, 6bp.4 punto 4, tabla de 6bp.4):
  Tarjeta BAC 1 Azul / Blue, Préstamo 2 Naranja / Orange, Visa 3, Lentes 4 Morado / Purple, Tarjeta Sin Tasa 5 Mostaza / Mustard. La fila va de última, del ancho de
  las demás, dentro de la pantalla y sin cortarse; las de «Sus datos» siguen sin «›». Con la v7.113 falla: no hay fila «Color».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, deuda, esperar, medir_filas, revisar_filas, control_filas, solo_este  # noqa: E402

TX = {'es': {'saldo': 'Saldo', 'tasa': 'Tasa al año', 'min': 'Pago mínimo', 'cuota_mes': 'Cuota del mes', 'dia': 'Día que toca pagar', 'poliza': 'Póliza al mes',
             'cuota': 'Cuota al mes', 'faltan': 'Cuotas que faltan', 'legal': '36.48% (el máximo legal)', 'datos': 'Sus datos', 'cambiar': 'Cambiar', 'th': '',
             'color': 'Color', 'colores': {'a': 'Azul', 'b': 'Naranja', 'k': 'Morado', 'u': 'Mostaza'}},
      'en': {'saldo': 'Balance', 'tasa': 'Yearly rate', 'min': 'Minimum payment', 'cuota_mes': 'Installment', 'dia': 'Day the payment is due', 'poliza': 'Insurance per month',
             'cuota': 'Installment a month', 'faltan': 'Installments left', 'legal': '36.48% (the legal maximum)', 'datos': 'Its details', 'cambiar': 'Change', 'th': 'th',
             'color': 'Color', 'colores': {'a': 'Blue', 'b': 'Orange', 'k': 'Purple', 'u': 'Mustard'}}}   # spec 6bp.2 y tabla de 6bp.4

CAMBIAR_JS = r"""()=>{const b=document.querySelector('#sheetBody .rc-edit');if(!b)return null;const r=b.getBoundingClientRect();const c=[...document.querySelectorAll('#sheetBody #dvRows .runway')];
 const fila=b.parentElement,h=fila.querySelector('strong');return {alto:Math.round(r.height*10)/10,derecha:Math.round(r.right*10)/10,abajo:r.bottom,
 caj_derecha:c.length?Math.max(...c.map(x=>x.getBoundingClientRect().right)):null,caj_arriba:c.length?Math.min(...c.map(x=>x.getBoundingClientRect().top)):null,
 titulo:h?h.textContent.trim():'',misma_linea:!!h&&Math.abs((h.getBoundingClientRect().top+h.getBoundingClientRect().bottom)/2-(r.top+r.bottom)/2)<8,
 cajitas:document.querySelectorAll('#sheetBody .dv .cajita').length}}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        est = EST(lang=lang)
        est['debts'] = est['debts'] + [deuda('k', 'Lentes', 'cuotas', 100000, 25000, 20), deuda('u', 'Tarjeta Sin Tasa', 'card', 200000, 10000, 10, apr=36.48, aprUnknown=True)]
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        for id, nom, esp in (
                ('a', 'tarjeta', [(x['saldo'], '₡310,000', None), (x['tasa'], '36%', None), (x['min'], '₡15,000', None), (x['dia'], '5' + x['th'], None)]),
                ('b', 'prestamo', [(x['saldo'], '₡900,000', None), (x['tasa'], '20%', None), (x['cuota_mes'], '₡40,000', None), (x['dia'], '15' + x['th'], None), (x['poliza'], '₡0', None)]),
                ('k', 'cuotas', [(x['saldo'], '₡100,000', None), (x['cuota'], '₡25,000', None), (x['faltan'], '4', None), (x['dia'], '20' + x['th'], None)]),
                ('u', 'nolase', [(x['saldo'], '₡200,000', None), (x['tasa'], x['legal'], None), (x['min'], '₡10,000', None), (x['dia'], '10' + x['th'], None)])):
            k = f'{nom}_{W}_{lang}'
            await pg.evaluate("(id)=>{try{if(sheetOpen())closeSheet(true)}catch(e){};shHist(id)}", id); await esperar(pg, 900)
            m = await medir_filas(pg, '#dvRows')
            # solo las filas de «Sus datos» (#dvRows): las del historial (Horas a casa, Pagos anotados) van aparte
            # v7.114 · spec 6bp.1 regla 6: la última fila es «Color ›» (abre la hoja del color); se revisa aparte y las de «Sus datos» siguen como antes
            fc = m['filas'][-1] if m and m['filas'] and m['filas'][-1]['rot'] == x['color'] else None
            R[f'info_{k}_fila_color'] = fc and {q: fc[q] for q in ('rot', 'num', 'chev', 'boton', 'dentro', 'num_cortado', 'rot_cortado')}
            R[f'ok_{k}_fila_color_de_ultima_con_su_nombre'] = bool(fc) and fc['num'].rstrip('› ').strip() == x['colores'][id] and sum(f['rot'] == x['color'] for f in m['filas']) == 1
            R[f'ok_{k}_fila_color_abre_con_flechita'] = bool(fc) and bool(fc['chev'] or fc['boton']) and fc['num'].endswith('›')
            R[f'ok_{k}_fila_color_dentro_y_sin_cortar'] = bool(fc) and fc['dentro'] and not fc['num_cortado'] and not fc['rot_cortado']
            if fc:
                m = dict(m, filas=m['filas'][:-1])   # en_columna, alineados y mismo_ancho ya se midieron con la fila «Color» incluida
            revisar_filas(R, k, m, esp)
            c = await pg.evaluate(CAMBIAR_JS)
            R[f'info_{k}_cambiar'] = c
            R[f'ok_{k}_sin_cajitas_en_sus_datos'] = bool(c) and c['cajitas'] == 0
            R[f'ok_{k}_sus_datos_y_cambiar_en_una_linea'] = bool(c) and c['titulo'] == x['datos'] and c['misma_linea']
            R[f'ok_{k}_cambiar_44_alto'] = bool(c) and c['alto'] >= 44
            R[f'ok_{k}_cambiar_termina_con_las_filas'] = bool(c) and c['caj_derecha'] is not None and abs(c['derecha'] - c['caj_derecha']) <= 1
            R[f'ok_{k}_cambiar_a_4_8_px_de_las_filas'] = bool(c) and c['caj_arriba'] is not None and 4 <= c['caj_arriba'] - c['abajo'] <= 8
            if nom == 'tarjeta':
                R[f'ok_control_{k}_la_medida_ve_un_numero_corrido'] = await control_filas(pg, '#dvRows') if m else False
                await pg.click('#sheetBody .dv .rc-edit'); await esperar(pg, 700)
                R[f'ok_{k}_cambiar_abre_la_hoja_de_la_deuda'] = await pg.evaluate("()=>!!document.getElementById('dName')||!!document.querySelector('#sheetBody input')")
        R[f'errores_{W}_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k6-deuda', caso)
