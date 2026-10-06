"""u13 · T5: interruptores SW_QUIETA, SW_VIAJE, SW_ACLARA y SW_PUNTITO (junto a SW_DEDO, como 6l S). «Con false, la app vuelve a v7.55 en eso, y la
prueba lo comprueba» (6l S, «Interruptores»). Cada uno se apaga en una copia de la app (const SW_X=false) y se mira lo suyo:
  SW_QUIETA=false  → el recorrido no fija el body (vuelve el tourLock de antes).            (con true: u09)
  SW_VIAJE=false   → «Siguiente» como antes: el marco viaja encendido, 250–350 ms.          (con true: u10)
  SW_ACLARA=false  → el paso 2 ilumina solo «Ya pagué», no la tarjeta entera.               (con true: u12)
  SW_PUNTITO=false → no hay círculo sobre «Ya pagué».                                       (con true: u12)
Reglas que salieron al escribir la prueba: SW_ACLARA es «iluminar la tarjeta entera» (aclarar = encender); el texto ct_today2_b no depende de un
interruptor (es diccionario) y solo se anota. Solo Chromium con dedo.
CONTROL (solo si hay copias): con cada uno en false, «Siguiente» llega al paso 2. Con 1ab6204 no hay copia que probar y se anota en info_.
Falla con 1ab6204: no existe ninguno de los cuatro interruptores."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *
import u10


async def caso(nueva, motor):
    R = {}
    llega = []
    for sw in ('SW_QUIETA', 'SW_VIAJE', 'SW_ACLARA', 'SW_PUNTITO'):
        R[f'ok_{sw}_existe_en_true'] = interruptor(sw)
        copia = app_con(sw, False)
        if not copia:
            R[f'ok_{sw}_false_vuelve_a_lo_de_antes'] = False
            continue
        app, base = copia
        ctx, pg, errs = await nueva(app=app)
        await inyectar(pg, estado(tres_deudas()), base=base, app=app)
        await recorrido_hoy(pg); await esperar(pg, 800)
        if sw == 'SW_QUIETA':
            c = await candado(pg)
            R[f'{sw}_candado'] = c
            R[f'ok_{sw}_false_vuelve_a_lo_de_antes'] = c['pos'] != 'fixed' and await recorrido_abierto(pg)
            await tocar(pg, '#tourNext', 1600)
        elif sw == 'SW_VIAJE':
            await muestreo_ini(pg, '.focus-card')
            await tocar(pg, '#tourNext', 1800)
            M = await muestreo_fin(pg); A = {}
            u10.analizar(M, A)
            R[f'{sw}_viaje'] = A['viaje']
            ms = A['viaje']['ms'] or 0
            R[f'ok_{sw}_false_vuelve_a_lo_de_antes'] = 250 - 34 <= ms <= 350 + 34 and (A['max_marco_en_viaje'] or 0) >= 0.95
        else:
            await tocar(pg, '#tourNext', 1600)
            if sw == 'SW_ACLARA':
                h, b, c = await rect(pg, '#tourHole'), await rect(pg, '#view [data-action=pay]'), await rect(pg, '#view .focus-card')
                R[f'{sw}_rects'] = dict(hueco=h, boton=b, tarjeta=c)
                R[f'ok_{sw}_false_vuelve_a_lo_de_antes'] = bool(h and b and c) and h['top'] >= b['top'] - 12 and h['bottom'] <= b['bottom'] + 12 and h['h'] < c['h'] - 40
            else:
                k = await circulo(pg); R[f'{sw}_circulo'] = k
                R[f'ok_{sw}_false_vuelve_a_lo_de_antes'] = k.get('boton') is True and not k.get('hay')
        llega.append(await tour_paso(pg) == 1)
        R[f'info_{sw}_texto_paso2'] = limpio(await pg.inner_text('#tourB'))
        R[f'errores_{sw}'] = errs; await ctx.close()
    if llega:
        R['ok_control_con_cada_uno_en_false_llega_al_paso_2'] = all(llega)
    R['info_copias_probadas'] = len(llega)
    return R

if __name__ == '__main__':
    correr('u13', caso)
