"""y07-reducir · spec 6s.5: con «reducir movimiento», la fila sale abierta y quieta, con «Ya pagué» a la vista y el círculo quieto encima; al
terminar el recorrido queda cerrada. Fila y círculo con aria-hidden.

Qué mide (390 × 844, «reducir movimiento»; la fila de la demo es «Préstamo»), cuadro por cuadro por 3 s desde que la tarjeta del atajo está entera
(+100 ms): la lista; la fila corrida ≥ 100 px en todos los cuadros y quieta (varía ≤ 1 px); «Ya pagué» a la vista en todos; un círculo gris en
todos, quieto (centro y ancho ±1 px), encima de la fila; fila y círculo con aria-hidden; ninguna hoja; la tarjeta no tapa la fila.
Lectura de «sale abierta»: abierta desde que la tarjeta del paso está entera, no después de un rato.
  a) desde el carrusel, «Listo»: vuelve el carrusel; en la lista, la fila cerrada, sin círculo, sin la clase de la demo, sin aria-hidden;
  b) desde la lista, «Saltar»: se queda la lista y la fila como estaba.
Con la v7.70 falla: no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, AHORA_JS, base, ir, a_lista, solo_lista, reposo, como_funciona, al_paso, muestrear, parar, esperar_que, revisar_final,  # noqa: E402
                    desplaz, paid_visible, cruce, centro, tx_app, completar, solo_este)

QUIETA = ['ok_{k}paso_atajo_sale', 'ok_{k}lista_durante_el_paso', 'ok_{k}abierta_desde_que_sale', 'ok_{k}quieta', 'ok_{k}paid_a_la_vista', 'ok_{k}circulo_quieto_encima',
          'ok_{k}fila_aria_hidden', 'ok_{k}circulo_aria_hidden', 'ok_{k}sin_hoja_en_el_paso', 'ok_{k}tarjeta_no_tapa_la_fila']


def revisar_quieta(R, fr, cfg, k):
    rest = cfg.get('rest', 0) or 0
    fr = [z for z in fr if z.get('t', -1) >= 0]
    ent = [z for z in fr if z.get('title') == cfg['title'] and z['cop'] >= 0.99]
    if not ent:
        return
    t1 = ent[0]['t'] + 100
    P = [z for z in ent if z['t'] >= t1]
    offs = [desplaz(z, rest) for z in P]
    R[f'info_{k}quieta'] = {'cuadros': len(P), 'ms': (P[-1]['t'] - P[0]['t']) if P else 0, 'off_min': min([o for o in offs if o is not None] or [None]) if offs else None,
                           'off_max': max([o for o in offs if o is not None] or [None]) if offs else None, 'circulo': P[0]['dots'][:1] if P else None}
    R[f'ok_{k}lista_durante_el_paso'] = all(z['lista'] and not z['carr'] for z in P)
    R[f'ok_{k}abierta_desde_que_sale'] = bool(P) and all(o is not None and o >= 100 for o in offs) and (P[-1]['t'] - P[0]['t']) >= 2500
    R[f'ok_{k}quieta'] = bool(P) and all(o is not None for o in offs) and max(offs) - min(offs) <= 1
    R[f'ok_{k}paid_a_la_vista'] = bool(P) and all(paid_visible(z) for z in P)
    con = [z for z in P if z['dots']]
    quieto = len(con) == len(P) and bool(P)
    if quieto:
        c0, w0 = centro(P[0]['dots'][0]['r']), P[0]['dots'][0]['w']
        quieto = all(abs(centro(z['dots'][0]['r'])[0] - c0[0]) <= 1 and abs(centro(z['dots'][0]['r'])[1] - c0[1]) <= 1 and abs(z['dots'][0]['w'] - w0) <= 1 for z in P)
        quieto = quieto and all(cruce(z['dots'][0]['r'], z['row']) > 0 for z in P)
        R[f'info_{k}circulo_sobre_paid'] = all(z['paid'] and z['paid']['r'][0] <= centro(z['dots'][0]['r'])[0] <= z['paid']['r'][2] for z in P)
    R[f'ok_{k}circulo_quieto_encima'] = quieto
    R[f'ok_{k}fila_aria_hidden'] = bool(P) and all(z['ah'] for z in P)
    R[f'ok_{k}circulo_aria_hidden'] = bool(con) and all(d['ah'] for z in con for d in z['dots'])
    R[f'ok_{k}sin_hoja_en_el_paso'] = not any(z['hoja'] or z['conf'] for z in P)
    R[f'ok_{k}tarjeta_no_tapa_la_fila'] = bool(P) and all(cruce(z['card'], z['row']) == 0 for z in P if z['card'] and z['row'])


async def caso(nueva):
    R = {}
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista (se quitaron el carrusel y «Ver de a una»): a) también sale desde la lista y al
    # terminar se queda la lista (antes, 6s.2: desde el carrusel, volvía el carrusel)
    for k, desde, boton in (('a_', 'lista', '#tourNext'), ('b_', 'lista', '#tourSkip')):
        ctx, pg, errs = await nueva(est=base(), reducir=True)
        cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': TX['es']['ct_debts3_t'], 'quieta': True}
        await ir(pg, 'debts')
        await a_lista(pg)
        cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
        R[f'ok_control_{k}solo_lista_6bq5b'] = await solo_lista(pg)
        R[f'ok_control_{k}abre'] = await como_funciona(pg)
        await al_paso(pg, 2)
        await muestrear(pg, dict(cfg, ms=20000))
        await pg.click('#tourNext')
        sale = await esperar_que(pg, AHORA_JS, dict(cfg, que='atajo'))
        R[f'ok_{k}paso_atajo_sale'] = sale
        if sale:
            await pg.wait_for_timeout(3000)   # ventana fija: la fila tiene que quedarse quieta (algo que NO debe pasar: moverse)
        fr = await parar(pg)
        revisar_quieta(R, fr, cfg, k)
        if sale:
            await pg.click(boton)
            await revisar_final(R, pg, cfg, desde, pre=k)
        completar(R, [x.format(k=k) for x in QUIETA] + [f'ok_{k}tarjeta_se_va', f'ok_{k}vuelve_{desde}', f'ok_{k}fila_cerrada_y_sin_circulo',
                                                         f'ok_{k}fila_sin_clase_de_la_demo', f'ok_{k}fila_sin_aria_hidden', f'ok_{k}sin_hoja'])
        R[f'errores_{k}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y07-reducir', caso)
