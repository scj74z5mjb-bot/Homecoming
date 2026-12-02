"""_prog.py · lo que comparten prog-sin-basico, prog-sin-pagos y prog-sin-deudas (spec 6az.3). No es una prueba.

Cada variante abre Progreso con el recorrido de Progreso sin ver (sale solo), lo recorre y compara, paso por paso, el texto exacto y lo que
ilumina el marco (ver _v7100.ilumina) con una lista esperada: [(clave_título, clave_cuerpo, qué ilumina)].
Qué ilumina: 'jar' (#jarHero), 'int' (#intCard, spec 6cb.4), 'tl' (#tuLista), 'fund' (del rótulo de la tarjeta del ahorro hasta «Agregué»/«Usé»), 'undo', 'stk'.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, ejemplo, ir, sale, recorrer, ilumina, region, dist_ok, resumen, pares, cuenta, norm, ok, combos, con_ahorro)  # noqa: E402


def objeto(p, que):
    o = p['obj']
    if que == 'fund':
        return region(o['fund'], o['fundBtns']), o['fund']
    return o[que], None


INIT = ()  # K233 (Revisión 2, 1 dic, revision/2026-12-01-k233/INFORME.md §3; 6v8.85 punto 6): las variantes con logros ponen ('window.__v8Logros=true',)


async def variante(b, R, k, W, H, tema, lang, est_, ajuste, esperado, control_js, control_ok, demo=True, int_ahorro=None):
    """est_: el estado de arranque; con demo=True encima se cargan los datos de ejemplo y luego `ajuste` (JS sobre S).
    int_ahorro (6cb.4, corrección): True/False = la tarjeta #intCard tiene que mostrar / no mostrar «Con tu plan te ahorrás» (control del caso:
    de eso depende si el paso 2 dice ct_prog_int_b o ct_prog_int_b0)."""
    ctx, pg, errs = await abrir(b, W, H, est_, tema, lang, init=INIT)
    try:
        if demo:
            await ejemplo(pg, ajuste=ajuste)
        await ir(pg, 'progress')
        c = await pg.evaluate(control_js)
        ok(R, f'control_{k}', control_ok(c), c)
        if int_ahorro is not None:
            a = await con_ahorro(pg, lang)
            ok(R, f'control_{k}_tarjeta_ahorro', a is int_ahorro, {'muestra_con_tu_plan_te_ahorras': a, 'el_caso_pide': int_ahorro})
        p0 = await sale(pg)
        ok(R, f'{k}_sale', p0 is not None)
        pasos = await recorrer(pg, p0) if p0 else []
        R[f'info_{k}_pasos'] = resumen(pasos)
        n = len(esperado)
        ok(R, f'{k}_{n}_pasos', len(pasos) == n and [p['n'] for p in pasos] == [cuenta(lang, i + 1, n) for i in range(n)], [p['n'] for p in pasos])
        claves = [(a, bb) for a, bb, _ in esperado]
        vistos = [(norm(p['t']), norm(p['b'])) for p in pasos]
        ok(R, f'{k}_textos', vistos == pares(lang, claves), {'vistos': vistos, 'esperados': pares(lang, claves)})
        for i, (_, _, que) in enumerate(esperado):
            p = pasos[i] if i < len(pasos) else None
            if p is None:
                ok(R, f'{k}_p{i + 1}_{que}', False, 'no hay paso'); continue
            X, Xmax = objeto(p, que)
            bien, modo = ilumina(p, X, Xmax)
            ok(R, f'{k}_p{i + 1}_{que}', bien, {'modo': modo, 'marco': p['hole'], 'objeto': X})
            R[f'info_{k}_p{i + 1}_modo'] = modo
        ok(R, f'{k}_distancia', len(pasos) > 0 and all(dist_ok(p) for p in pasos), resumen(pasos))
        return pasos
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


TAM_VAR = [(320, 568), (390, 844), (440, 956)]
