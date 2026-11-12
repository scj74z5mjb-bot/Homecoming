"""y03-demo · spec 6s.2, 6s.4, 6s.5 y 6s.6 (la demo con movimiento), a 390 × 844, de día, sin «reducir movimiento».

Qué mide, con base() (Tarjeta BAC pagada, Préstamo a medias, Visa sin pagar; la primera fila con pago pendiente es «Préstamo»):
  · Deudas en lista (v7.114 · spec 6bq.5b 1, M1: ya no hay carrusel); «¿Cómo funciona esta pantalla?»; «Siguiente» hasta «2 de 3» y otra vez: sale «3 de 3», el atajo;
  · un muestreador con requestAnimationFrame dentro de la página mira cada cuadro: la lista durante el paso; la fila «Préstamo» quieta mientras
    aparece la tarjeta; se corre ≥ 100 px con «Ya pagué» a la vista (prueba de toque) y en albaricoque (--apricot); el círculo gris sale sobre la
    fila, pasa sobre «Ya pagué», se achica; el botón se oscurece; la fila vuelve deslizándose (≥ 3 cuadros intermedios, ≥ 300 ms, ningún salto
    de más del 60 %); los tiempos de la tabla con holgura; ninguna hoja; no se repite en 4 s; fila y círculo con aria-hidden; la pista vieja no
    sale; la tarjeta no tapa la fila; el marco (#tourHole) contiene la fila;
  · el círculo es el mismo del paso 2 de Hoy (6l T5): mismo ancho (±2 px) y mismo color, medido en el recorrido de Hoy de otra página;
  · «Listo»: se queda la lista (v7.114 · 6bq.5b 1; antes volvía el carrusel); la fila cerrada, sin círculo, con la clase de otra fila pendiente y sin aria-hidden;
  · los datos guardados iguales antes y después (deudas, pagos, ahorro, pago al mes, camino, salario, lo básico, gastos del año, día de pago).
Con la v7.70 (0f8005f) falla: Deudas tiene 2 consejos y no hay atajo.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7701 import (TX, base, ir, a_lista, solo_lista, reposo, como_funciona, correr_atajo, revisar_demo, revisar_final,  # noqa: E402
                    guardado, iguales, tarjeta, tx_app, color_token, recorrido_otra_vez, siguiente, completar, CLAVES_DEMO, mismo_color, solo_este, esperar)

CFG = {'demo': 'Préstamo', 'ref': 'Tarjeta BAC'}


async def circulo_de_hoy(nueva):
    """El círculo del paso 2 de Hoy (6l T5, ya existía): [ancho, color] del círculo gris sobre «Ya pagué» de la tarjeta del pago."""
    ctx, pg, errs = await nueva(est=base())
    try:
        if not await recorrido_otra_vez(pg) or not await siguiente(pg):
            return None, errs
        d = await pg.evaluate("""()=>{const b=document.querySelector('#view .focus-card [data-action=pay]');if(!b)return null;const r=b.getBoundingClientRect();
          for(const e of document.body.querySelectorAll('*')){const w=e.offsetWidth;if(!(w>=20&&w<=90&&Math.abs(w-e.offsetHeight)<=3))continue;const q=getComputedStyle(e),c=e.getBoundingClientRect();
            const s=q.borderTopLeftRadius;if(!(s.includes('%')?parseFloat(s)>=45:parseFloat(s)>=w*.45))continue;if(q.backgroundColor==='rgba(0, 0, 0, 0)')continue;
            if(c.left<r.right&&c.right>r.left&&c.top<r.bottom&&c.bottom>r.top)return [w,q.backgroundColor]}return null}""")
        return d, errs
    finally:
        await ctx.close()


async def caso(nueva):
    R = {}
    hoy, errs0 = await circulo_de_hoy(nueva)
    R['info_circulo_de_hoy'] = hoy
    R['ok_control_circulo_de_hoy_medido'] = bool(hoy)
    R['errores_hoy'] = errs0

    ctx, pg, errs = await nueva(est=base())
    paid = await tx_app(pg, 'paid_btn')
    cfg = dict(CFG, paid=paid, title=TX['es']['ct_debts3_t'])
    await ir(pg, 'debts')
    R['ok_control_lista_se_abre'] = await a_lista(pg)
    cfg['rest'] = await reposo(pg, cfg['demo'], cfg['ref']) or 0
    R['info_reposo_px'] = cfg['rest']
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista (se quitaron el carrusel y «Ver de a una»); antes, v7.64 · 6m.4: arrancaba en carrusel
    R['ok_control_solo_lista_6bq5b'] = await solo_lista(pg)
    antes = await guardado(pg)
    R['ok_control_consejos_abren'] = await como_funciona(pg)
    sale, vuelve, A = await correr_atajo(pg, cfg, 2)
    revisar_demo(R, sale, vuelve, A, await color_token(pg, '--apricot'))
    c = await tarjeta(pg)
    R['info_tarjeta'] = c
    if sale:
        R['ok_es_3_de_3_y_listo'] = bool(c) and c['n'] == '3 de 3' and c['next'] == await tx_app(pg, 'tour_done')
        if hoy and A.get('circulo'):
            R['ok_mismo_circulo_que_hoy'] = abs(A['circulo_ancho_max'] - hoy[0]) <= 2 and mismo_color(A['circulo']['bg'], hoy[1], 3)
        await pg.click('#tourNext')   # «Listo»
        await revisar_final(R, pg, cfg, 'lista')   # v7.114 · spec 6bq.5b 1: al terminar se queda la lista (ya no hay carrusel al que volver, 6s.2)
    despues = await guardado(pg)
    eq, otras = iguales(antes, despues)
    R['ok_datos_iguales'] = all(eq.values())
    R['info_datos'] = {'iguales': eq, 'otras_claves_que_cambiaron': otras}
    completar(R, CLAVES_DEMO + ['ok_es_3_de_3_y_listo', 'ok_mismo_circulo_que_hoy', 'ok_tarjeta_se_va', 'ok_vuelve_lista', 'ok_fila_cerrada_y_sin_circulo',
                                'ok_fila_sin_clase_de_la_demo', 'ok_fila_sin_aria_hidden', 'ok_sin_hoja'])
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('y03-demo', caso)
