"""t66-c5 · spec 6o.1 b (C5 [24 h, A]) y la fila de cajitas de Tu plata.

Qué mide, a 390 y a 320, de día:
  - sin lo básico, con lo que te queda en 0, con lo que te queda negativo y con ₡2,999 en 30 días (la cuenta da 0): no hay cajita «Por día» y
    la de los días («Hasta tu día de pago») va sola y ancha (su ancho es el de la tarjeta «Tu mes», ±2 px);
  - control: con ₡41,292 en 30 días hay dos cajitas, «Por día» a la izquierda (66-Q2) y la de los días a la derecha, del mismo ancho (±1 px) y en la
    misma fila a 390; a 320 (menos de 360 px) una debajo de la otra, cada una del ancho de la tarjeta.
Con la v7.65 falla: el control no tiene «Por día».
Mutante que la tumba: la cajita con «unos ₡0» cuando la cuenta da 0.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import solo_este, estado, deuda, poner, cajita, ancho_tarjeta, a_pestana, tx, reloj_de, fecha  # noqa: E402

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def est(sal, ess, budget=0):
    return estado([], [], salary=sal, essentials=ess, budget=budget, payday=24, fund={'balance': 0, 'monthly': 0}, name='Ana', tips=dict(TIPS), toured=True)


CASOS = [('sin_basico', est(900000, 0)), ('cero', est(400000, 400000)), ('negativo', est(380000, 400000)), ('2999', est(402999, 400000)), ('control', est(441292, 400000))]


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568)):
        ctx, pg, errs = await nueva(W, H, reloj=reloj_de(fecha('2026-10-05')))
        for k, e in CASOS:
            await poner(pg, e)
            await a_pestana(pg, 'savings')
            dia = await cajita(pg, tx('es', 'day_eb'))
            dias = await cajita(pg, tx('es', 'eb_until'))
            wt = await ancho_tarjeta(pg, 'Tu mes')
            # v8 (6v8.1 filas 1 y 2, «al nivel de Corredor»): las cajitas son filas dentro del bloque, una debajo de la otra en todo ancho;
            # «ancha» es el ancho de adentro del bloque (sin su relleno)
            v8 = await pg.evaluate("!!document.querySelector('#view .cr-hoja')")
            if v8 and wt is not None:
                wt = await pg.evaluate("(w)=>{const e=document.getElementById('mnTop');if(!e)return w;const c=getComputedStyle(e);return e.getBoundingClientRect().width-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight)}", wt)
            R[f'info_{W}_{k}'] = {'dia': dia and dia['texto'], 'dia_rect': dia and dia['rect'], 'dias_rect': dias and dias['rect'], 'tarjeta': wt}
            wd = dias and dias['rect'][2] - dias['rect'][0]
            if k != 'control':
                R[f'ok_{W}_{k}_sin_por_dia'] = dia is None
                R[f'ok_{W}_{k}_dias_sola_y_ancha'] = bool(dias) and wt is not None and abs(wd - wt) <= 2
            else:
                R[f'ok_control_{W}_hay_por_dia'] = dia is not None
                if dia and dias:
                    wp = dia['rect'][2] - dia['rect'][0]
                    if W >= 360 and not v8:
                        R[f'ok_{W}_control_lado_a_lado'] = abs(dia['rect'][1] - dias['rect'][1]) <= 1 and dia['rect'][0] < dias['rect'][0] and abs(wp - wd) <= 1
                    else:
                        R[f'ok_{W}_control_en_columna'] = dia['rect'][3] <= dias['rect'][1] + 1 and abs(wp - wt) <= 2 and abs(wd - wt) <= 2
        R[f'errores_{W}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-c5', caso)
