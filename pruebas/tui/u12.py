"""u12 · T5 paso 2 (Wilmer, 6 oct: círculo «A, siempre»): se ilumina la tarjeta entera (.focus-card), no solo «Ya pagué». Un círculo gris translúcido,
encima de «Ya pagué», hace como que toca, y repite mientras el paso esté abierto (A; B eran 3 veces). Deja de latir al primer toque. Es control de
interfaz, no ilustración. Con «reducir movimiento», queda quieto. Texto ct_today2_b: «La app no ve tu banco. Así baja tu deuda aquí.» /
«The app can't see your bank. This is how your debt goes down here.» Maqueta 11-recorrido-paso2.png. Hallazgo E04.
Regla que salió al escribir la prueba: «el primer toque» es el primer toque de la persona en la pantalla (aquí, en lo oscuro, a la izquierda de la tarjeta).
El círculo se busca por su forma (ver CIRCULO_JS en _tui.py): un elemento (o ::before/::after de «Ya pagué») redondo de 14–100 px, centrado sobre «Ya pagué».
Chromium con dedo y WebKit.
CONTROL: el paso 2 es «Cuando pagués, tocá aquí» (ct_today2_t, sin cambio) — pasa con 1ab6204.
Falla con 1ab6204: el marco rodea solo el botón, no hay círculo y el texto es el de antes («¿Hiciste el pago en el banco?…»)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

TEXTO = {'es': 'La app no ve tu banco. Así baja tu deuda aquí.', 'en': "The app can't see your bank. This is how your debt goes down here."}
TITULO = {'es': 'Cuando pagués, tocá aquí'}


async def paso2(pg):
    await recorrido_hoy(pg); await esperar(pg, 800)
    await tocar(pg, '#tourNext', 1600)


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await paso2(pg)
    R['ok_control_paso_2'] = await tour_paso(pg) == 1 and limpio(await pg.inner_text('#tourT')) == await pg.evaluate("I18N.es.ct_today2_t")
    h, c = await rect(pg, '#tourHole'), await rect(pg, '#view .focus-card')
    R['marco_y_tarjeta'] = dict(hueco=h, tarjeta=c)
    R['ok_ilumina_la_tarjeta_entera'] = bool(h and c) and h['top'] <= c['top'] + 1 and h['bottom'] >= c['bottom'] - 1 and h['left'] <= c['left'] + 1 and h['right'] >= c['right'] - 1
    R['ok_texto_es'] = limpio(await pg.inner_text('#tourB')) == TEXTO['es'] and await pg.evaluate("I18N.es.ct_today2_b") == TEXTO['es']
    await esperar(pg, 300)
    k1 = await circulo(pg); R['circulo_al_abrir'] = k1
    R['ok_hay_circulo_sobre_ya_pague'] = bool(k1.get('hay')) and abs(k1.get('cx', 0)) <= 60
    R['ok_circulo_gris_translucido'] = bool(k1.get('hay')) and k1['gris'] and k1['translucido']
    R['ok_circulo_no_se_toca'] = bool(k1.get('hay')) and k1.get('pe') == 'none'
    m1, _ = await circulo_se_mueve(pg, 1500)
    await esperar(pg, 4500)   # ya van ~6,5 s: con B (3 veces) habría parado
    m2, xs = await circulo_se_mueve(pg, 1500)
    R['muestras_tarde'] = xs[:8]
    R['ok_toca_al_abrir'] = m1
    R['ok_sigue_tocando_despues_de_6_s'] = m2 and await tour_paso(pg) == 1
    # el primer toque: en lo oscuro, a la izquierda de lo iluminado
    hh = await rect(pg, '#tourHole')
    if hh:
        await pg.touchscreen.tap(4, int((hh['top'] + hh['bottom']) / 2)); await esperar(pg, 500)
    m3, xs3 = await circulo_se_mueve(pg, 1500)
    R['tras_el_toque'] = xs3[:6]
    R['ok_deja_de_latir_al_primer_toque'] = R['ok_hay_circulo_sobre_ya_pague'] and m2 and not m3 and await tour_paso(pg) == 1
    R['errores'] = errs; await ctx.close()
    # inglés
    ctx, pg, errs = await nueva(locale='en-US')
    await inyectar(pg, estado(tres_deudas(), lang='en'))
    await paso2(pg)
    R['ok_texto_en'] = limpio(await pg.inner_text('#tourB')) == TEXTO['en'] and await pg.evaluate("I18N.en.ct_today2_b") == TEXTO['en']
    R['errores_en'] = errs; await ctx.close()
    # reducir movimiento: quieto
    ctx, pg, errs = await nueva(reducir=True)
    await inyectar(pg, estado(tres_deudas()))
    await paso2(pg)
    R['info_reducir_paso'] = await tour_paso(pg)
    k = await circulo(pg); m, _ = await circulo_se_mueve(pg, 2000)
    R['circulo_reducir'] = k
    R['ok_reducir_movimiento_circulo_quieto'] = bool(k.get('hay')) and not m and not k.get('anim')
    R['errores_reducir'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u12', caso, motores=('chromium', 'webkit'))
