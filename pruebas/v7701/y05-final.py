"""y05-final · spec 6s.2 («al terminar el recorrido, «Listo» o «Saltar», vuelve el carrusel si el recorrido lo cambió») y 6s.4 («al terminar, la
fila queda como estaba: sin la clase de la demo, sin el círculo y cerrada»; los datos no cambian).

Qué mide, con movimiento, a 390 × 844 (la fila de la demo es «Préstamo»):
  a) desde el carrusel, «Saltar» con la demo a medio camino (la fila ya corrida ≥ 30 px): la tarjeta se va, vuelve el carrusel; en la lista,
     la fila cerrada y sin círculo (espera con tope de 9 s), con la misma clase que otra fila pendiente (Visa), sin aria-hidden, sin hoja;
  b) desde la lista («Ver todas en lista» antes de abrir los consejos), «Listo» después de la demo: se queda la lista (lectura de «si el recorrido
     lo cambió»: si ya estaba en lista, no la cambia) y la fila como estaba;
  c) desde la lista, «Saltar» a medio camino: se queda la lista y la fila vuelve a estar como estaba;
  en los tres: deudas, pagos, ahorro, pago al mes, camino, salario, lo básico, gastos del año y día de pago iguales antes y después.
Con la v7.70 falla: no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, AHORA_JS, base, ir, a_lista, solo_lista, reposo, como_funciona, al_paso, muestrear, parar, esperar_que, revisar_final,  # noqa: E402
                    guardado, iguales, tx_app, completar, solo_este)

FINAL = ['tarjeta_se_va', 'fila_cerrada_y_sin_circulo', 'fila_sin_clase_de_la_demo', 'fila_sin_aria_hidden', 'sin_hoja']


async def caso(nueva):
    R = {}
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista; se quitaron el carrusel y el botón «Ver todas en lista» / «Ver de a una». El caso a)
    # («desde el carrusel, vuelve el carrusel», 6s.2) ya no existe: salir desde la lista con «Saltar» a medias es el caso c). En cada caso se
    # comprueba que antes y después del recorrido solo hay lista (ok_control_*_solo_lista_6bq5b y ok_*_solo_lista_al_terminar_6bq5b).
    for k, desde, boton, cuando in (('b_lista_listo_al_final', 'lista', '#tourNext', 'vuelta'),
                                    ('c_lista_saltar_a_medias', 'lista', '#tourSkip', 'abierta')):
        ctx, pg, errs = await nueva(est=base())
        cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': TX['es']['ct_debts3_t']}
        await ir(pg, 'debts')
        await a_lista(pg)
        cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
        R[f'ok_control_{k}_solo_lista_6bq5b'] = await solo_lista(pg)
        antes = await guardado(pg)
        R[f'ok_control_{k}_abre'] = await como_funciona(pg)
        await al_paso(pg, 2)
        await muestrear(pg, dict(cfg, ms=20000))
        await pg.click('#tourNext')
        sale = await esperar_que(pg, AHORA_JS, dict(cfg, que='atajo'))
        R[f'ok_{k}_paso_atajo_sale'] = sale
        if sale:
            R[f'ok_{k}_demo_llega_a_{cuando}'] = await esperar_que(pg, AHORA_JS, dict(cfg, que=cuando, min=30))
            await parar(pg)
            await pg.click(boton)
            await revisar_final(R, pg, cfg, desde, pre=k + '_')
            R[f'ok_{k}_solo_lista_al_terminar_6bq5b'] = await solo_lista(pg)
        else:
            await parar(pg)
        despues = await guardado(pg)
        eq, otras = iguales(antes, despues)
        R[f'ok_{k}_datos_iguales'] = all(eq.values())
        R[f'info_{k}_datos'] = {'iguales': eq, 'otras_claves_que_cambiaron': otras}
        completar(R, [f'ok_{k}_demo_llega_a_{cuando}', f'ok_{k}_vuelve_{desde}', f'ok_{k}_solo_lista_al_terminar_6bq5b'] + [f'ok_{k}_{x}' for x in FINAL])
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y05-final', caso)
