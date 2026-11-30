"""k5-extra · spec 6r.4 b: la hoja «Anotar un pago extra» (la fila de Hoy) con las dos cajitas de «Ya pagué» en vez de la frase «Bajan … a casa.».

Estado: EST de _v764 (Tarjeta BAC con ₡310,000; salario ₡900,000 y 173 h; pagos de septiembre que bajaron ₡40,000; reloj 2 oct 2026). Modelo
(spec 6r.4 b: las cuentas de pay_preview): con ₡50,000 a Tarjeta BAC baja mín(50,000, 310,000) = ₡50,000; horas a casa = piso((40,000 + 50,000) ÷
(900,000 ÷ 173)) − piso(40,000 ÷ (900,000 ÷ 173)) = 17 − 7 = 10 h.
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - al abrir, sin monto: «Bajó la deuda · —» y «Horas a casa · —» (como «Ya pagué»);
  - con ₡50,000: «Bajó la deuda · ₡50,000» y «Horas a casa · 10 h»; la frase de antes («Bajan ₡50,000 de Tarjeta BAC: 10 h a casa.») ya no está;
  - con ₡400,000 (más que el saldo): desde la v7.84 (spec 6aa.1 puntos 2 y 4) el aviso dice el saldo (₡310,000) y sugiere a dónde pasar lo que
    sobra; las cajitas suman las partes: «₡400,000» y piso((40,000 + 400,000) ÷ (900,000 ÷ 173)) − 7 = 84 − 7 = 77 h (antes, «—»);
  - celestes, sin «›», en 2 × 2 (a 320, en columna), dentro de la pantalla, nada cortado, números alineados;
  - «Anotar el pago extra» sigue anotando: con ₡50,000, un pago extra de ₡50,000 a Tarjeta BAC y el saldo baja a ₡260,000;
  - control: con un rótulo corrido 14 px, la medida lo ve.
Con la v7.66.1 (19f379c) falla: no hay cajitas, está la frase.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, a_pestana, esperar, estado_app, medir_cajitas, revisar_cajitas, control_alineado, solo_este  # noqa: E402

TX = {'es': {'b': 'Bajó la deuda', 'h': 'Horas a casa', 'vieja': 'Bajan ₡50,000 de', 'btn': 'Anotar el pago extra'},
      'en': {'b': 'Lowered the debt', 'h': 'Hours home', 'vieja': '₡50,000 comes off', 'btn': 'Save the extra payment'}}


def revisar_extra(R, k, m, esperado, cols):
    revisar_cajitas(R, k, m, 'celeste', esperado, cols)
    # color_celeste, filas_2 y el control la_medida_ve_un_rotulo_corrido son VIEJAS por la fila 22 de 6v8.1 («Bajó la deuda» y «Horas a casa» en filas,
    # Wil «Sí, así» 13 nov 03:29:09Z; pruebas/LEEME.md, pieza C, 30 nov). Siguen saliendo en la salida; no cuentan en el «X de Y».
    R[f'ok_{k}_forma_v8'] = bool(m) and all(c['color'] in ('transparent', 'rgba(0, 0, 0, 0)') for c in m['caj']) and all(n == 1 for n in m['columnas'])


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        x = TX[lang]
        k = f'{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang))
        await a_pestana(pg, 'today')
        await pg.click('nav [data-lg-anotar]'); await esperar(pg, 500)
        await pg.click('#sheet.open .an-fila[data-an=extra]'); await esperar(pg, 900)
        R[f'ok_{k}_se_abrio_la_hoja'] = await pg.evaluate("()=>!!document.getElementById('xAmt')")
        await pg.select_option('#xDebt', 'a'); await esperar(pg, 200)   # Tarjeta BAC (la sugerida puede ser otra)
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78: «De otro lado» habilita la vista del pago extra de siempre
        cols = [1, 1] if W < 360 else [2]   # lo de antes de la v8; la clave filas_2 es VIEJA por la fila 22 (LEEME, pieza C)
        m = await medir_cajitas(pg, '#sheetBody')
        revisar_extra(R, f'{k}_sin_monto', m, [(x['b'], '—', None), (x['h'], '—', None)], cols)
        await pg.fill('#xAmt', '50000'); await esperar(pg, 300)
        m = await medir_cajitas(pg, '#sheetBody')
        revisar_extra(R, f'{k}_50000', m, [(x['b'], '₡50,000', None), (x['h'], '10 h', None)], cols)
        R[f'ok_{k}_sin_la_frase_de_antes'] = x['vieja'] not in (m or {}).get('texto', '')
        if W >= 360:
            R[f'ok_control_{k}_la_medida_ve_un_rotulo_corrido'] = await control_alineado(pg, '#sheetBody')
        await pg.fill('#xAmt', '400000'); await esperar(pg, 300)
        m = await medir_cajitas(pg, '#sheetBody')
        revisar_extra(R, f'{k}_de_mas', m, [(x['b'], '₡400,000', None), (x['h'], '77 h', None)], cols)   # v7.84 · 6aa.1 punto 4
        R[f'ok_{k}_de_mas_el_aviso_con_el_saldo'] = '₡310,000' in (m or {}).get('texto', '')
        await pg.fill('#xAmt', '50000'); await esperar(pg, 300)
        await pg.click(f'#sheet button:has-text("{x["btn"]}")'); await esperar(pg, 900)
        e = await estado_app(pg)
        pagos = [p for p in e['payments'] if p.get('extra')]
        R[f'ok_{k}_anota_el_pago_extra'] = len(pagos) == 1 and pagos[0]['total'] == 50000 and pagos[0]['debt'] == 'a' and [d['balance'] for d in e['debts'] if d['id'] == 'a'] == [260000]
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k5-extra', caso)
