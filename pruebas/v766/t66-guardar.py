"""t66-guardar · spec 6o.2 b, K2 del borrador: guardar en la hoja «Lo que te llega al mes» deja el mismo S que guardar en Ajustes.

Qué mide, para cada par (lo que se escribe en el monto, lo que se escribe en el día): («1.234.567», «16»), («₡700,000», «31»), («0», «16»):
  - camino A: Tu plata › «Tu mes» › «Te llega al mes» › «Cambiar», los dos campos, «Guardar»;
  - camino B: Ajustes › «Lo que te llega al mes» › «Cambiar» (solo el monto) › «Guardar», y Ajustes › «Día de pago» (la hoja de un dato de 6l Q) › «Guardar»;
  - el S de los dos caminos es el mismo (entero, comparado como JSON) y dice lo del modelo: el monto con la regla de montos de la app (miles con punto,
    «₡» y comas fuera; 0 no guarda: queda el de antes) y el día entre 1 y 31.
La parte histórica del día «15,5» con el monto «1.234.567» (v7.116, spec 6bu.19) queda abajo en el código, pero no se corre:
desde 6v8.23 el día es una lista del 1 al 31 y ese texto no se puede escribir desde la pantalla. La salida lo declara en `vieja_dia_15_5`
y ya no imprime las claves `ok_dia_*`.
Con la v7.65 falla: no hay «Cambiar» en la hoja. Con la v7.115 falla el par de «15,5» (guarda 16).
Mutantes: el salario + 1 al guardar en la hoja y «Guardar» sin guardar el monto.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (solo_este, estado, deuda, poner, tx, esperar, abrir_ajustes, abrir_ingreso_desde_tu_mes, campos_hoja, llenar_campo, tocar_texto, estado_app,  # noqa: E402
                   cerrar_hoja)

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
PARES = [('1.234.567', '16', 1234567, 16), ('₡700,000', '31', 700000, 31), ('0', '16', 650000, 16)]
DAY_RANGE = 'El día de pago va del 1 al 31.'   # spec 6bu.19 y 6bu.11, tal cual
TOAST_JS = "()=>{const t=document.getElementById('toast');return t?t.innerText.trim():''}"


def est():
    return estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], salary=650000, essentials=200000, budget=60000, payday=30, name='Ana',
                  tips=dict(TIPS), toured=True)


async def llenar(pg, rotulo, valor, en_lista=None):
    """v8 · spec 6v8.23: el día de pago es una lista del 1 al 31 (la rueda del iPhone); ahí no se puede escribir «15,5», así que se elige
    en_lista (el día que da el modelo). El redondeo de «15,5» ya no se alcanza desde la pantalla (por eso m08 sale de mutantes.py)."""
    cs = await campos_hoja(pg)
    c = [x for x in cs if x['rotulo'] == rotulo]
    if not c:
        return False
    await llenar_campo(pg, c[0], en_lista if (c[0].get('lista') and en_lista is not None) else valor)
    return True


async def fila(pg, rotulo):
    return await tocar_texto(pg, rotulo, 'empieza', 'view', 700)


async def caso(nueva):
    R = {}
    for i, (monto, dia, esp_sal, esp_dia) in enumerate(PARES):
        # A
        ctx, pg, errs = await nueva(390, 844, est=est())
        await abrir_ingreso_desde_tu_mes(pg)
        okA = await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
        okA = okA and await llenar(pg, tx('es', 'f_salary'), monto) and await llenar(pg, tx('es', 'f_payday'), dia, str(esp_dia))
        if okA:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        SA = await estado_app(pg)
        R[f'errores_A{i}'] = errs; await ctx.close()
        # B
        ctx, pg, errs = await nueva(390, 844, est=est())
        await abrir_ajustes(pg)
        okB = await fila(pg, tx('es', 'f_salary'))
        okB = okB and await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600) and await llenar(pg, tx('es', 'f_salary'), monto)
        if okB:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        await cerrar_hoja(pg)
        await abrir_ajustes(pg)
        okB2 = await fila(pg, tx('es', 'f_payday')) and await llenar(pg, tx('es', 'f_payday'), dia, str(esp_dia))
        if okB2:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        SB = await estado_app(pg)
        R[f'errores_B{i}'] = errs; await ctx.close()
        R[f'ok_{i}_caminos_llegan'] = bool(okA and okB and okB2)
        R[f'ok_{i}_mismo_S'] = json.dumps(SA, sort_keys=True) == json.dumps(SB, sort_keys=True)
        R[f'ok_{i}_modelo'] = bool(SA) and SA.get('salary') == esp_sal and SA.get('payday') == esp_dia
        R[f'info_{i}'] = {'A': SA and {k: SA.get(k) for k in ('salary', 'payday')}, 'B': SB and {k: SB.get(k) for k in ('salary', 'payday')},
                          'esperado': (esp_sal, esp_dia),
                          'distinto': sorted(k for k in set(SA or {}) | set(SB or {}) if json.dumps((SA or {}).get(k), sort_keys=True) != json.dumps((SB or {}).get(k), sort_keys=True))}
    R['vieja_dia_15_5'] = '6v8.23: el día de pago es una lista; «15,5» no se puede escribir'
    if False:
        # 6bu.19 · «15,5» no es un día: la hoja no guarda nada; Ajustes guarda el monto (su hoja) y no el día
        ctx, pg, errs = await nueva(390, 844, est=est())
        S0 = await estado_app(pg)
        await abrir_ingreso_desde_tu_mes(pg)
        okA = await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600)
        okA = okA and await llenar(pg, tx('es', 'f_salary'), '1.234.567') and await llenar(pg, tx('es', 'f_payday'), '15,5')
        if okA:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        avisoA = await pg.evaluate(TOAST_JS)
        SA = await estado_app(pg)
        R['errores_A_dia'] = errs; await ctx.close()
        ctx, pg, errs = await nueva(390, 844, est=est())
        await abrir_ajustes(pg)
        okB = await fila(pg, tx('es', 'f_salary'))
        okB = okB and await tocar_texto(pg, tx('es', 'r_change'), 'igual', 'raiz', 600) and await llenar(pg, tx('es', 'f_salary'), '1.234.567')
        if okB:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        await cerrar_hoja(pg)
        await abrir_ajustes(pg)
        okB2 = await fila(pg, tx('es', 'f_payday')) and await llenar(pg, tx('es', 'f_payday'), '15,5')
        if okB2:
            await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 700)
        avisoB = await pg.evaluate(TOAST_JS)
        SB = await estado_app(pg)
        R['errores_B_dia'] = errs; await ctx.close()
        R['ok_dia_caminos_llegan'] = bool(okA and okB and okB2)
        R['ok_dia_hoja_no_guarda_nada'] = bool(S0) and json.dumps(SA, sort_keys=True) == json.dumps(S0, sort_keys=True)
        R['ok_dia_hoja_avisa'] = avisoA == DAY_RANGE
        R['ok_dia_ajustes_monto_si_dia_no'] = bool(SB) and SB.get('salary') == 1234567 and SB.get('payday') == 30
        R['ok_dia_ajustes_avisa'] = avisoB == DAY_RANGE
        R['info_dia'] = {'A': SA and {k: SA.get(k) for k in ('salary', 'payday')}, 'B': SB and {k: SB.get(k) for k in ('salary', 'payday')},
                         'aviso_A': avisoA, 'aviso_B': avisoB}
    return R


if __name__ == '__main__':
    solo_este('t66-guardar', caso)
