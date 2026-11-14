"""q10 · «Tus deudas» solo en lista (v7.114, spec 6bq.5b 1, M1; Wilmer 11 nov 04:47:55Z: «El resto estoy de acuerdo M1 2 3 4 y 5-2»).

Antes (6m.4 c y d, v7.64) medía el carrusel, su barrita con «{pct}% pagado» y el botón «Ver todas en lista» / «Ver de a una». La regla 6bq.5b 1 quita las
tres cosas («Tus deudas» muestra solo la lista), así que este caso mide ahora lo que queda de 6m.4 c y d con esa regla. El punto del color de cada deuda
(6bp) lo mide v7114/mtest.py (m1_lista); el «% pagado» de cada deuda, que ya no está en Deudas, lo miden k063test (k5-pct) y v7113/camino.py.

Qué mide en Deudas (EST más «Celular», un préstamo ya en ₡0 con un pago de agosto; 320, 375, 390 y 440×956 en español, 390 de noche,
390 y 440 en inglés):
  - al abrir la pestaña, «Tus deudas» es la lista (leer_lista de _v764.py): una fila que se toca por cada deuda que no es compra a cuotas (4), una
    debajo de la otra y con el mismo borde izquierdo; nada con el nombre de una deuda se desliza de lado (no hay carrusel);
  - no sale «Ver todas en lista» (f2_list) ni «Ver de a una» (f2_one), tampoco con una sola deuda, y Deudas no dice «{pct}% pagado» (e3_pct);
  - cada fila trae el nombre, el saldo (money) y «toca pagar el {day}» (due_day) o, en ₡0, dh_zero;
  - la página no es más ancha que la pantalla;
  - tocar una fila abre la hoja de esa deuda (la hoja trae su nombre);
  - ir a Hoy y volver: sigue la lista;
  - con dos compras a cuotas: no tienen fila propia, y debajo de la última deuda sale la fila «Tus cuotas · {amount} al mes» (cuo_group); con una, su
    fila (su nombre), debajo de la última deuda.
Control: Deudas se abre (your_debts a la vista) y los nombres de las deudas están en la pantalla.
Con la v7.113 falla: «Tus deudas» arranca en carrusel (algo se desliza de lado, con «{pct}% pagado») y sale «Ver todas en lista».

Supuestos (el spec no los fija):
  - Las filas de la lista y la de las compras a cuotas están en la misma pieza de la pantalla que el título «Tus deudas» (your_debts).
  - La fila de una deuda es lo tocable (botón) que trae su nombre al principio.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST, a_pestana, abierta, cerrar_hoja, deuda, deudas_en_lista, dia_txt, js, leer_lista, money, pago, solo_este, t,  # noqa: E402
                   texto_hoja, tocar_marcado, tx)

# spec 6v8.1 fila 31: sin el título «Tus deudas», las filas son las paradas del camino (#planCard .rc-ruta), como en leer_lista de _v764.py
FILA_JS = r"""const hd=busca(view(),arg[1],'igual')[0];const blk=hd?bloque(hd):view().querySelector('#planCard .rc-ruta');if(!blk)return null;
const L=busca(view(),arg[0],'empieza').filter(e=>blk.contains(e));for(const e of L){const b=botonDe(e);if(b)return b}return null"""


def EST_C(**k):
    e = EST(**k)
    e['debts'] = e['debts'] + [deuda('d', 'Celular', 'loan', 0, 20000, 20, apr=24)]
    e['payments'] = e['payments'] + [pago('pc', 'd', '2026-08-10', 60000, 10000)]
    return e


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((320, 568, 'es', 'light'), (375, 667, 'es', 'light'), (390, 844, 'es', 'light'), (440, 956, 'es', 'light'),
                             (390, 844, 'es', 'dark'), (390, 844, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        est = EST_C(lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        nh = [d for d in est['debts'] if d['type'] != 'cuotas']
        nombres = [d['name'] for d in nh]
        c = await deudas_en_lista(pg, lang, nombres)
        R[f'info_{k}'] = c
        # spec 6v8.1 fila 31: con «El camino a casa» el título «Tus deudas» sale y las deudas se ven como paradas (leer_lista: camino)
        R[f'ok_control_{k}_deudas_a_la_vista'] = await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'your_debts')) or bool(c.get('camino'))
        R[f'ok_{k}_tus_deudas_en_lista'] = c['lista']
        R[f'ok_{k}_nada_se_desliza_de_lado'] = c.get('se_desliza_de_lado') == 0
        R[f'ok_{k}_sin_ver_todas_ni_de_a_una'] = c.get('ver_todas') == 0 and c.get('de_a_una') == 0
        fl = c.get('filas') or {}
        R[f'ok_{k}_una_fila_por_deuda'] = sorted(fl) == sorted(nombres) and len(nombres) == 4
        R[f'ok_{k}_sin_pct_pagado'] = not await pg.evaluate(js("return lo(view().textContent).includes(lo(arg))"), tx(lang, 'e3_pct', pct=''))
        R[f'ok_{k}_la_pagina_no_es_mas_ancha'] = not await pg.evaluate(js("return desbordaPagina()"))
        for d in nh:
            x = fl.get(d['name'])
            kd = f'{k}_{d["id"]}'
            txt = (x or {}).get('texto', '')
            R[f'ok_{kd}_saldo'] = bool(x) and money(d['balance']) in txt
            dia = (await t(pg, 'due_day', day=dia_txt(d['due'], lang))) if d['balance'] > .005 else await t(pg, 'dh_zero')
            R[f'ok_{kd}_dia_o_en_cero'] = bool(x) and dia in txt
        ok = await tocar_marcado(pg, FILA_JS, [nombres[0], await t(pg, 'your_debts')])
        # v7.81 · spec 6v.2 b/c: en una pantalla completa el título (el nombre de la deuda) está en la franja #fullT y el h3 va escondido; se lee de ahí
        tit_pantalla = await pg.evaluate("()=>{const s=document.getElementById('sheet'),t=document.getElementById('fullT');return s&&s.classList.contains('full')&&t?t.textContent:''}")
        R[f'ok_{k}_tocar_la_fila_abre_la_deuda'] = ok and await abierta(pg) and nombres[0] in (tit_pantalla + ' ' + await texto_hoja(pg))
        await cerrar_hoja(pg)
        # ir a Hoy y volver: sigue la lista
        await a_pestana(pg, 'today')
        l3 = await deudas_en_lista(pg, lang, nombres)
        R[f'ok_{k}_al_volver_sigue_la_lista'] = l3['lista']
        R[f'errores_{k}'] = errs; await ctx.close()
    # una sola deuda, y las compras a cuotas
    cuotas2 = [deuda('r', 'Refri', 'cuotas', 420000, 35000, 5, apr=0), deuda('l', 'Lentes', 'cuotas', 200000, 25000, 20, apr=0)]
    for var, est in (('una_deuda', EST(debts=[deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36)], budget=40000)),
                     ('dos_cuotas', EST(budget=150000, debts=EST()['debts'] + cuotas2)),
                     ('una_cuota', EST(budget=150000, debts=EST()['debts'] + cuotas2[:1]))):
        k = f'390_es_{var}'
        ctx, pg, errs = await nueva(W=390, H=844, est=est)
        nombres = [d['name'] for d in est['debts'] if d['type'] != 'cuotas']
        cu = [d['name'] for d in est['debts'] if d['type'] == 'cuotas']
        c = await deudas_en_lista(pg, 'es', nombres)
        R[f'info_{k}'] = c
        R[f'ok_{k}_tus_deudas_en_lista'] = c['lista']
        fl = c.get('filas') or {}
        abajo = max([x['rect'][3] for x in fl.values()] or [0])     # el borde de abajo de la última fila de deuda
        if var == 'una_deuda':
            R[f'ok_{k}_sin_ver_todas_en_lista'] = c.get('ver_todas') == 0 and c.get('de_a_una') == 0
            R[f'ok_control_{k}_la_deuda_se_ve'] = bool(fl.get('Tarjeta BAC'))
        else:
            fc = (await leer_lista(pg, 'es', cu)).get('filas') or {}
            R[f'info_{k}_filas_de_cuotas'] = fc
            if var == 'dos_cuotas':
                R[f'ok_{k}_las_cuotas_sin_fila_propia'] = not fc
                g = await pg.evaluate(js("const L=busca(view(),arg,'empieza');return L.length?R(botonDe(L[0])||L[0]):null"), await t(pg, 'cuo_group', amount=money(60000)))
                R[f'info_{k}_tus_cuotas'] = g
                R[f'ok_{k}_fila_tus_cuotas_debajo_de_las_deudas'] = bool(g) and bool(fl) and g[1] >= abajo - 1
            else:
                f = fc.get('Refri')
                R[f'ok_{k}_su_fila_debajo_de_las_deudas'] = bool(f) and bool(fl) and f['rect'][1] >= abajo - 1
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q10', caso)
