"""v7100/prog-ejemplo.py · spec 6az.3: el recorrido de Progreso con los datos de ejemplo (deudas, pagos anotados y lo básico).

Desde el texto de 6az.3 (sin leer el código nuevo). Datos de ejemplo (loadDemo('base'), PRO apagado), el recorrido de Hoy visto y el de
Progreso no: al abrir Progreso, el recorrido sale solo (como en la v7.99). Se recorre con «Siguiente» hasta «Listo»:
  · ok_*_sale            el recorrido sale solo al abrir Progreso
  · ok_*_cinco_pasos     5 pasos, y «1 de 5» … «5 de 5» (v7.111 · spec 6cb.4: paso 2 «Tus intereses»; hasta 6cb.3 eran 4)
  · ok_*_textos          título y texto de cada paso, exactos (ES o EN): ct_prog1 («Tus horas», 6cb.3), ct_prog_int (6cb.4), ct_prog_tl, ct_prog_fd (con lo
                         básico), ct_prog2b («Tu álbum», 6cb.3: el paso 4 es siempre ese, aunque haya pagos)
  · ok_*_p1_tarrito      el marco del paso 1 contiene #jarHero entero (desde 6cb.3 sin dibujo: las horas, «Faltan…», la barra)
  · ok_*_p2_intereses    el marco del paso 2 es la tarjeta #intCard entera (6cb.4)
  · ok_*_p3_tu_lista     el marco del paso 3 es #tuLista
  · ok_*_p4_ahorro       el marco del paso 4 va desde el rótulo de la tarjeta del ahorro hasta «Agregué» y «Usé», y no pasa de la tarjeta
  · ok_*_p5_album        el marco del paso 5 es #stkCard (6cb.3; hasta la v7.110 era «Deshacer el último pago», que 6cb saca de Progreso)
  · ok_*_distancia       en cada paso, la tarjeta a 24 px o menos del marco y sin taparlo
  · ok_*_no_otra_vez     después de «Listo», ir a Hoy y volver a Progreso no lo muestra (sale una vez)
  · ok_*_no_al_recargar  recargar y abrir Progreso no lo muestra
  · ok_control_*_tarjeta_ahorro  #intCard muestra «Con tu plan te ahorrás» (6cb.4, corrección: por eso el paso 2 dice ct_prog_int_b)
  · ok_control_*         los datos de ejemplo traen deudas, pagos, lo básico, #intCard, #tuLista, #stkCard y «Agregué»/«Usé», y en Progreso no está
                         «Deshacer el último pago» (6cb: va al final de la hoja del historial)
«Contiene … entero» se exige cuando lo iluminado, su marco y la tarjeta caben entre el encabezado y las pestañas; si no caben, se acepta el
corte del motor (6l G) y se anota en info_*_modo (ver _v7100.ilumina).
A 320 × 568, 390 × 844 y 440 × 956, de día, en español y en inglés. Uso: python v7100/prog-ejemplo.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, base_vacia, ejemplo, ir, sale, no_sale, recargar, recorrer, ilumina, region, dist_ok, resumen, pares, cuenta, norm, num,
                    ok, combos, correr_uno, con_ahorro)  # noqa: E402

# v7.111 · spec 6cb.3: el paso 4 es siempre «Tu álbum» (ct_prog2b); antes, con pagos, «Si te equivocaste» (ct_prog2)
# 6cb.4: el paso 2 es «Tus intereses» (ct_prog_int)
CLAVES = [('ct_prog1_t', 'ct_prog1_b'), ('ct_prog_int_t', 'ct_prog_int_b'), ('ct_prog_tl_t', 'ct_prog_tl_b'), ('ct_prog_fd_t', 'ct_prog_fd_b'), ('ct_prog2b_t', 'ct_prog2b_b')]


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        k = f'{W}_{tema}_{lang}'
        ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang, init=('window.__v8Logros=true',))  # K233: con logros (6v8.85 punto 6)
        try:
            await ejemplo(pg)
            c = await pg.evaluate("""()=>({deudas:S.debts.length,pagos:S.payments.length,basico:S.essentials,pro:!!(S.pro&&S.pro.on)})""")
            await ir(pg, 'progress')
            v = await pg.evaluate("""()=>({lista:!!document.getElementById('tuLista'),stk:!!document.getElementById('stkCard'),int:!!document.getElementById('intCard'),
              sin_deshacer:!document.querySelector('#view [data-action=undo-pay]'),
              agregue:!!document.querySelector('#view [data-action=fund][data-k=add]'),use:!!document.querySelector('#view [data-action=fund][data-k=use]')})""")
            ok(R, f'control_{k}_datos', c['deudas'] > 0 and c['pagos'] > 0 and c['basico'] > 0 and not c['pro'] and all(v.values()), {'S': c, 'pantalla': v})
            # 6cb.4, corrección: con los datos de ejemplo la tarjeta muestra «Con tu plan te ahorrás», así que el paso 2 dice ct_prog_int_b
            a = await con_ahorro(pg, lang)
            ok(R, f'control_{k}_tarjeta_ahorro', a is True, a)
            p0 = await sale(pg)
            ok(R, f'{k}_sale', p0 is not None)
            pasos = await recorrer(pg, p0) if p0 else []
            R[f'info_{k}_pasos'] = resumen(pasos)
            ok(R, f'{k}_cinco_pasos', len(pasos) == 5 and [p['n'] for p in pasos] == [cuenta(lang, i + 1, 5) for i in range(5)],   # 6cb.4
               [p['n'] for p in pasos])
            vistos = [(norm(p['t']), norm(p['b'])) for p in pasos]
            ok(R, f'{k}_textos', vistos == pares(lang, CLAVES), {'vistos': vistos, 'esperados': pares(lang, CLAVES)})
            P = pasos + [None] * (5 - len(pasos))
            for i, (nombre, X, Xmax) in enumerate([
                    ('p1_tarrito', lambda p: p['obj']['jar'], None),
                    ('p2_intereses', lambda p: p['obj']['int'], None),   # 6cb.4
                    ('p3_tu_lista', lambda p: p['obj']['tl'], None),
                    ('p4_ahorro', lambda p: region(p['obj']['fund'], p['obj']['fundBtns']), lambda p: p['obj']['fund']),
                    ('p5_album', lambda p: p['obj']['stk'], None)]):   # 6cb.3
                p = P[i]
                if p is None:
                    ok(R, f'{k}_{nombre}', False, 'no hay paso'); continue
                bien, modo = ilumina(p, X(p), Xmax(p) if Xmax else None)
                ok(R, f'{k}_{nombre}', bien, {'modo': modo, 'marco': p['hole'], 'objeto': X(p)})
                R[f'info_{k}_{nombre}_modo'] = modo
            ok(R, f'{k}_distancia', len(pasos) > 0 and all(dist_ok(p) for p in pasos), resumen(pasos))
            # una sola vez: ni al volver a Progreso ni al recargar (con la marca que haya dejado la versión nueva)
            await ir(pg, 'today'); await ir(pg, 'progress')
            ok(R, f'{k}_no_otra_vez', p0 is not None and await no_sale(pg, 3000))
            await recargar(pg); await ir(pg, 'progress')
            ok(R, f'{k}_no_al_recargar', p0 is not None and await no_sale(pg, 3000))
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


if __name__ == '__main__':
    correr_uno('prog-ejemplo', caso)
