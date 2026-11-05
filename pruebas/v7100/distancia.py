"""v7100/distancia.py · spec 6az.3 (último punto): «Entre la tarjeta del paso y el marco hay 24 px o menos, y la tarjeta no tapa el marco.
Vale para todos los pasos de las cuatro pestañas, a 320, 390 y 440, de día y de noche.» Y lo mismo para el del PRO (6az.7).

Desde el texto de 6az (sin leer el código nuevo). El marco es #tourHole (la caja que dibujan las esquinas y las rayas; un paso sin marco
falla); la tarjeta es #tour. Hueco = de la tarjeta al borde del marco del lado donde está; si se cruzan, la tarjeta tapa el marco.
Recorridos (cada paso, quieto, con «reducir movimiento»):
  · hoy        datos de ejemplo, «¿Cómo funciona esta pantalla?» en Hoy
  · debts, savings, progress   datos de ejemplo con solo el de Hoy visto: cada pestaña abre el suyo sola, la primera vez
  · progress_sin_pagos         datos de ejemplo sin pagos (el paso 4 es «Tus logros»)
  · pro        PRO sin grupos, primera vez «Guardar» en «Cuánto va a cada grupo», sin HC_PEGAR (la beta: 3 pasos, ok_<combo>_pro_tres_pasos)
  · ok_<combo>_<recorrido>     el recorrido salió y en todos sus pasos el hueco es ≤ 24 px, sin tapar el marco
A 320 × 568, 390 × 844 y 440 × 956, de día y de noche, en español; y a 320 en inglés (el texto más largo), de día y de noche.
V7100_COMBOS=390_dark_es,… corre solo esas. Uso: python v7100/distancia.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, base_vacia, est_base, ejemplo, ir, sale, recorrer, dist_ok, resumen, guardar_grupos, ok, TAMANOS, TEMAS,
                    correr_uno)  # noqa: E402


def lista():
    elegir = [x for x in os.environ.get('V7100_COMBOS', '').split(',') if x]
    c = [(W, H, t, 'es') for W, H in TAMANOS for t in TEMAS] + [(320, 568, t, 'en') for t in TEMAS]
    return [x for x in c if not elegir or f'{x[0]}_{x[2]}_{x[3]}' in elegir]


def mirar(R, k, nombre, pasos):
    R[f'info_{k}_{nombre}_pasos'] = resumen(pasos) if pasos else 'no salió'
    malos = [p['n'] for p in pasos if not dist_ok(p)]
    ok(R, f'{k}_{nombre}', bool(pasos) and not malos, {'pasos_malos': malos} if pasos else 'no salió')


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in lista():
        k = f'{W}_{tema}_{lang}'
        # las cuatro pestañas
        ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang)
        try:
            await ejemplo(pg)
            await pg.click('#view [data-action=tour][data-tt=today]')
            x = await sale(pg)
            mirar(R, k, 'hoy', await recorrer(pg, x) if x else [])
            for tb in ['debts', 'savings', 'progress']:
                await ir(pg, tb)
                x = await sale(pg)
                mirar(R, k, tb, await recorrer(pg, x) if x else [])
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
        # Progreso sin pagos
        ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang)
        try:
            await ejemplo(pg, ajuste='S.payments=[]')
            await ir(pg, 'progress')
            x = await sale(pg)
            mirar(R, k, 'progress_sin_pagos', await recorrer(pg, x) if x else [])
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
        # el PRO
        ctx, pg, errs = await abrir(b, W, H, est_base(), tema, lang)
        try:
            await ir(pg, 'savings')
            await guardar_grupos(pg)
            x = await sale(pg)
            pasos = await recorrer(pg, x) if x else []
            mirar(R, k, 'pro', pasos)
            ok(R, f'{k}_pro_tres_pasos', len(pasos) == 3, [p['n'] for p in pasos])
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('distancia', caso)
