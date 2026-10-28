"""t06-anchos · spec 6t.3: las dos filas a 320, 390 y 440 px, en español y en inglés, de día y de noche.

Estado: ahorro a medias (A = ₡8,000 de ₡20,000), deudas a medias (Tarjeta 15,000 y Préstamo 25,000: P = ₡40,000 de ₡100,000) y Regalos de
diciembre pagado el 28 oct (Marchamo sin pagar). Para cada ancho × idioma × tema (12 combinaciones):
  · las filas como 6t (textos del diccionario en ese idioma: «Paid ✓», «To pay», «Set aside ✓», «To set aside»), suma exacta, lo que te queda;
  · nada fuera de la pantalla: cada fila dentro del ancho y la página sin desplazamiento de lado;
  · los montos en la misma columna (borde derecho a 1 px o menos del de «Te llega al mes») y en un renglón;
  · el «−» de cada monto a 2 px o más del texto del nombre en su misma altura (spec 6r.14, la regla de letratest);
  · las filas nuevas con los colores de hoy: la primera (hecha) igual que una fila única hecha («Apartado ✓», ahorro justo) y la segunda igual
    que una fila única sin hacer («Por pagar», deudas sin pagar), medidas en la misma combinación (6t: «marcada como hecha (la clase ok de hoy)»);
  · la fila de Regalos en «Gastos del año»: «Pagado ✓» / «Paid ✓», sin «al mes» / «a month», dentro de la pantalla.
Con la v7.70.1 falla (no hay dos filas; Regalos sigue restando). El contraste de letra y fondo de las filas nuevas sale en info_ (no se exige:
6t no lo pide, y las filas son las de hoy).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import (base, con_ahorro, con_pagos, modelo_mes, leer_todo, textos, revisar_mes, fecha, RELOJ, ANCHOS, contraste, mismo_color,  # noqa: E402
                    tx_app, solo_este)

HOY = fecha(RELOJ)


def estado_dos(lang, tema):
    e = base(lang=lang, theme=tema)
    e['yearly'] = [{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12},
                   {'id': 'r1', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12, 'paid': '2026-10-28'}]
    e = con_ahorro(e, ('2026-10-15', 8000))
    return con_pagos(e, ('a', '2026-10-05', 15000), ('b', '2026-10-15', 25000))


def estado_ref(lang, tema):
    """Referencia de colores: ahorro justo (fila única hecha) y deudas sin pagar (fila única sin hacer)."""
    return con_ahorro(base(lang=lang, theme=tema), ('2026-10-01', 20000))


def colores(f):
    return {'titulo': f['css_titulo'] and f['css_titulo']['color'], 'linea': f['css_linea'] and f['css_linea']['color'],
            'monto': f['css_monto'] and f['css_monto']['color'], 'fondo': f['fondo'], 'op': f['css_fila'] and f['css_fila']['op'],
            'peso_titulo': f['css_titulo'] and f['css_titulo']['fw']}


def iguales(a, b):
    return all((mismo_color(a[x], b[x], 3) if x in ('titulo', 'linea', 'monto', 'fondo') else a[x] == b[x]) for x in a)


async def caso(nueva):
    R = {}
    for W, H in ANCHOS:
        for lang in ('es', 'en'):
            for tema in ('light', 'dark'):
                k = f'{W}_{lang}_{"dia" if tema == "light" else "noche"}'
                # referencia
                ctx, pg, errs0 = await nueva(W=W, H=H, est=estado_ref(lang, tema))
                TX = await textos(pg)
                L0 = await leer_todo(pg)
                F0 = (L0['mes'] or {}).get('filas') or []
                ref_ok = next((f for f in F0 if f['titulo'] == TX['mn_o_fund'] and f['ok']), None)
                ref_no = next((f for f in F0 if f['titulo'] == TX['mn_o_debts'] and not f['ok']), None)
                R[f'ok_control_{k}_referencias'] = bool(ref_ok and ref_no)
                await ctx.close()
                # las dos filas
                est = estado_dos(lang, tema)
                ctx, pg, errs = await nueva(W=W, H=H, est=est)
                R[f'ok_control_{k}_tema'] = await pg.evaluate("(t)=>{const b=getComputedStyle(document.body).backgroundColor.match(/\\d+/g).map(Number);const L=(b[0]*299+b[1]*587+b[2]*114)/1000;return t==='dark'?L<100:L>150}", tema)
                TX = await textos(pg)
                L = await leer_todo(pg)
                M = modelo_mes(est, HOY)
                revisar_mes(R, k, L, M, TX)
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
                dos = [f for f in F if f['titulo'] in (TX['mn_o_fund'], TX['mn_o_debts'])]
                hechas = [f for f in dos if f['linea'] in (TX['mn_o_fund_done'], TX['yv_row_paid'])]
                faltan = [f for f in dos if f['linea'] in (TX['mn_o_fund_to'], TX['mp_to_pay'])]
                R[f'ok_{k}_cuatro_filas_nuevas'] = len(hechas) == 2 and len(faltan) == 2
                if ref_ok and ref_no and hechas and faltan:
                    R[f'ok_{k}_hecha_con_colores_de_hoy'] = all(f['ok'] and iguales(colores(f), colores(ref_ok)) for f in hechas)
                    R[f'ok_{k}_por_hacer_con_colores_de_hoy'] = all((not f['ok']) and iguales(colores(f), colores(ref_no)) for f in faltan)
                    R[f'info_{k}_contraste'] = [{'linea': f['linea'], 'titulo': contraste(colores(f)['titulo'], f['fondo']), 'linea_c': contraste(colores(f)['linea'], f['fondo']),
                                                 'monto': contraste(colores(f)['monto'], f['fondo'])} for f in hechas + faltan]
                else:
                    R[f'ok_{k}_hecha_con_colores_de_hoy'] = False
                    R[f'ok_{k}_por_hacer_con_colores_de_hoy'] = False
                an = (L['anual'] or {}).get('filas') or []
                rg = next((f for f in an if f['id'] == 'r1'), None)
                corto = await tx_app(pg, 'per_mo_short')
                R[f'ok_{k}_regalos_pagado_sin_al_mes'] = bool(rg) and rg['linea'] == TX['yv_row_paid'] and corto not in rg['debajo'] and '10,000' not in rg['debajo'] \
                    and rg['r'][0] >= -0.5 and rg['r'][2] <= W + 0.5
                R[f'errores_{k}'] = errs0 + errs
                await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t06-anchos', caso)
