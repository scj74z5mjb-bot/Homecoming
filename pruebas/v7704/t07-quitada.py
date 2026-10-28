"""t07-quitada · spec 6t.8 punto 4: «Si la deuda ya no está (la quitaron en otro teléfono mientras la pregunta estaba abierta), no se guarda
nada, como hoy con «Sí» o «No»».
Escenario «pagos» (tres deudas; Tarjeta B por ₡20,000 desde «Pagos de este mes»). Con la pregunta abierta llega del otro teléfono el plan sin
Tarjeta B, por el mismo camino que syncNow (shared → sin la deuda → okShared → applyShared → save(true) → render(true)). Después, en páginas
separadas: «No» y «Sí» (controles: así es hoy), y cerrar afuera, atrás, Escape y arrastrar. En cada una: ningún pago guardado, Tarjeta B no
vuelve, las otras dos deudas con su saldo, sin el aviso de las horas, la pregunta no queda en pantalla, sin errores de consola.
Pasa con la v7.70.3 (ahí cerrar nunca guarda); con la v7.70.4 mide que cerrar sin elegir no guarde un pago de una deuda que ya no está.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import (abrir_pregunta, quitar_desde_otro_telefono, boton_pregunta, esperar, guardado, registros, estado_pantalla, tx_app,  # noqa: E402
                    CIERRES, SI, NO, solo_este)


async def caso(nueva):
    R = {}
    for k, como in (('a_no', 'No'), ('b_si', 'Si'), ('c_afuera', 'afuera'), ('d_atras', 'atras'), ('e_escape', 'escape'), ('f_arrastrar', 'arrastrar')):
        ctx, pg, errs, est = await abrir_pregunta(R, k, nueva, 'pagos')
        if R[f'ok_control_{k}_pregunta_sale']:
            R[f'ok_control_{k}_llega_sin_la_deuda'] = await quitar_desde_otro_telefono(pg, 'y')
            P0 = await estado_pantalla(pg)
            R[f'info_{k}_al_llegar'] = P0
            R[f'info_{k}_pregunta_sigue_al_llegar'] = P0.get('pregunta_en_pantalla')
            if como in ('No', 'Si'):
                ok = await boton_pregunta(pg, NO if como == 'No' else SI)
                R[f'info_{k}_boton_estaba'] = ok
                if ok:
                    await pg.click('[data-v7704="1"]'); await esperar(pg, 900)
            elif P0.get('pregunta_en_pantalla'):
                await CIERRES[como](pg)
            P = await estado_pantalla(pg); g = await guardado(pg)
            R[f'info_{k}_despues'] = P
            R[f'info_{k}_guardado'] = registros(g)
            R[f'ok_{k}_nada_guardado'] = registros(g) == []
            R[f'ok_{k}_la_deuda_no_vuelve'] = not any(d['id'] == 'y' for d in g.get('debts', []))
            R[f'ok_{k}_las_otras_igual'] = {d['id']: d['balance'] for d in g.get('debts', [])} == {'x': 30000, 'z': 500000}
            pre = ((await tx_app(pg, 'pay_toast', hours='§')) or '§').split('§')[0].strip()
            R[f'ok_{k}_sin_aviso_de_pago'] = not (P.get('aviso') and pre and P['aviso'].startswith(pre))
            R[f'ok_{k}_la_pregunta_no_queda'] = not P.get('pregunta_en_pantalla')
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t07-quitada', caso)
