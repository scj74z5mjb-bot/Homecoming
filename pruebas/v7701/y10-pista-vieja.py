"""y10-pista-vieja · spec 6s.6: la pista vieja del deslizar (P2, v7.64: la tarjeta «Deslizá una deuda para anotar su pago.» con «Listo», y el meneo
de la primera fila) deja de salir. «No se enseña lo mismo dos veces.»

Qué mide (390 × 844, con movimiento), en la lista de Deudas, donde la v7.70 la mostraba:
  a) consejos de Deudas ya vistos y la pista nunca vista (S.swHint sin poner, como quien viene de antes de la v7.64): ni #swHint ni .sw-hint a
     la vista, ni el texto de sw_hint en la pantalla; y por 2,5 s ninguna fila se menea (lectura: el meneo de 44 px era parte de la pista P2,
     se prendía con swHintDue);
  b) lo mismo en inglés («Swipe a debt to record its payment.»);
  c) «Ver el recorrido otra vez» (en la v7.70 volvía a prender la pista): Hoy «Saltar», Deudas «Saltar»; al día siguiente (reloj al 3 de octubre,
     recarga), en la lista: ni la tarjeta ni el texto ni el meneo.
Con la v7.70 falla: la pista sale en a, b y c.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (PISTA_VIEJA, base, ir, a_lista, recorrido_otra_vez, tarjeta_quieta, cerrado, muestrear, parar, desplaz, tx_app, esperar,  # noqa: E402
                    solo_este)

PISTA_JS = r"""(txt)=>{const h=document.querySelector('#swHint,.sw-hint');const v=document.getElementById('view');
  return {tarjeta:!!(h&&h.getClientRects().length&&getComputedStyle(h).visibility!=='hidden'),texto:!!v&&v.innerText.replace(/[  ]/g,' ').includes(txt)}}"""


async def revisar(R, k, pg, lang):
    await ir(pg, 'debts')
    R[f'ok_control_{k}_lista'] = await a_lista(pg)
    cfg = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC', 'paid': await tx_app(pg, 'paid_btn'), 'title': '-', 'ms': 2500}
    await muestrear(pg, cfg)
    await esperar(pg, 2600)   # ventana fija: algo que NO debe pasar (el meneo de la pista vieja)
    fr = [z for z in await parar(pg) if z.get('t', -1) >= 0]
    offs = [abs(desplaz(z, 0)) for z in fr if desplaz(z, 0) is not None]
    p = await pg.evaluate(PISTA_JS, PISTA_VIEJA[lang])
    R[f'info_{k}'] = {'pista': p, 'meneo_max_px': max(offs) if offs else None, 'cuadros': len(fr), 'pista_en_cuadros': sum(1 for z in fr if z['hint'])}
    R[f'ok_{k}_sin_tarjeta_de_la_pista'] = not p['tarjeta'] and not any(z['hint'] for z in fr)
    R[f'ok_{k}_sin_texto_de_la_pista'] = not p['texto']
    R[f'ok_{k}_sin_meneo'] = bool(offs) and max(offs) <= 3


async def caso(nueva):
    R = {}
    for k, lang in (('a_es', 'es'), ('b_en', 'en')):
        est = base(lang=lang)
        est.pop('swHint', None)
        ctx, pg, errs = await nueva(est=est)
        await revisar(R, k, pg, lang)
        R[f'errores_{k}'] = errs
        await ctx.close()

    k = 'c_recorrido_otra_vez_al_dia_siguiente'
    ctx, pg, errs = await nueva(est=base())
    R[f'ok_control_{k}_hoy'] = await recorrido_otra_vez(pg)
    await pg.click('#tourSkip'); await cerrado(pg)
    await ir(pg, 'debts')
    R[f'ok_control_{k}_deudas'] = await tarjeta_quieta(pg)
    await pg.click('#tourSkip'); await cerrado(pg)
    await pg.clock.set_fixed_time('2026-10-03T10:00:00-06:00')
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 600)
    await revisar(R, k, pg, 'es')
    R[f'errores_{k}'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y10-pista-vieja', caso)
