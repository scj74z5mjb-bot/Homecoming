"""t17-idiomas · spec 6t.7 en español y en inglés, a 390 y a 320 (y 320 de noche en inglés).

Estados: X29 (t07: una fila «Pagadas este mes ✓» / «Paid this month ✓» −₡99,967, ₡362,533) y X29 con el Préstamo sin pagar (t08: «Pagado ✓»
/ «Paid ✓» −₡59,967 y «Por pagar» / «To pay» −₡40,000, ₡362,533). Reloj 2 oct 2026. En cada combinación:
  · las filas como 6t.1 con 6t.7 (los textos del diccionario en ese idioma: 6t.7 no trae texto nuevo), suma exacta, lo que te queda arriba,
    en Hoy y en «Por día» (el número de su primera fila);
  · nada fuera de la pantalla: cada fila dentro del ancho, la página sin desplazamiento de lado;
  · los montos en la misma columna (borde derecho a 1 px o menos del de «Te llega al mes»), en un renglón, con el «−» a 2 px o más del
    nombre (como v7702/t06-anchos);
  · ningún texto en español en la tarjeta «Tu mes» en inglés (las palabras «Pagado», «Pagadas», «Por pagar», «Tus deudas», «Lo que te queda»).
Con la v7.70.2 falla (dos filas en X29; −₡40,033; ₡362,500).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (x29, sin_pago, PARTES_X29, RELOJ67, HOY67, revisar_67, filas_deudas_vistas, textos, solo_este)  # noqa: E402

COMBOS = [(390, 844, 'es', 'light'), (320, 568, 'es', 'light'), (390, 844, 'en', 'light'), (320, 568, 'en', 'light'), (320, 568, 'en', 'dark')]
ESPANOL = ('Pagado', 'Pagadas', 'Por pagar', 'Tus deudas', 'Lo que te queda')


async def caso(nueva):
    R = {}
    for W, H, lang, tema in COMBOS:
        for nombre, mk, todas in (('x29', x29, True), ('prestamo', lambda **k: sin_pago(x29(**k), 'q2'), False)):
            k = f'{nombre}_{W}_{lang}' + ('_noche' if tema == 'dark' else '')
            est = mk(lang=lang, theme=tema)
            ctx, pg, errs = await nueva(W=W, H=H, est=est, tema=tema, reloj=RELOJ67)
            TX = await textos(pg)
            M, L = await revisar_67(R, k, pg, est, HOY67, PARTES_X29, todas=todas)
            vis = filas_deudas_vistas(L, TX)
            esp = [(TX['mn_o_debts_done'], '−₡99,967', True)] if nombre == 'x29' else \
                [(TX['yv_row_paid'], '−₡59,967', True), (TX['mp_to_pay'], '−₡40,000', False)]
            R[f'info_{k}_deudas'] = vis
            R[f'ok_{k}_deudas'] = vis == esp
            mes = L['mes'] or {'filas': [], 'ancho': W, 'scroll': W}
            F = mes['filas']
            R[f'ok_{k}_en_pantalla'] = bool(F) and all(f['r'][0] >= -0.5 and f['r'][2] <= mes['ancho'] + 0.5 for f in F) and mes['scroll'] <= mes['ancho'] + 0.5
            ing = next((f for f in F if f['titulo'] == TX['brk_income']), None)
            R[f'ok_{k}_montos_en_columna'] = bool(ing) and all(f['r_monto'] and abs(f['r_monto'][2] - ing['r_monto'][2]) <= 1 for f in F if f['monto'])
            R[f'ok_{k}_monto_un_renglon'] = all(f['nw_rects'] == 1 for f in F if f['nw'] is not None)
            sep = []
            for f in F:
                s = f['signo']
                if not s:
                    continue
                misma = [q for q in f['r_texto'] if q[1] < s[3] - 1 and q[3] > s[1] + 1]
                if misma:
                    sep.append(round(s[0] - max(q[2] for q in misma), 1))
            R[f'info_{k}_menos_al_nombre_px'] = sep
            R[f'ok_{k}_menos_a_2px_del_nombre'] = bool(sep) and min(sep) >= 2
            if lang == 'en':
                txt = ' '.join(' '.join(str(x) for x in (f['titulo'], f['linea'] or '')) for f in F) + ' ' + str(((mes.get('total') or {}).get('nombre')))
                R[f'ok_{k}_sin_espanol'] = not any(w in txt for w in ESPANOL)
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t17-idiomas', caso)
