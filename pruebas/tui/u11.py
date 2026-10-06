"""u11 · T5 «Saltar»: fundido de 220 ms y se suelta (el candado). Hallazgo E05 («Saltar» sube de golpe en el iPhone).
Medida cuadro a cuadro desde el toque (el primer pointerdown, touchstart o click que llega a window, en captura): la capa oscura (#tourLayer) y la tarjeta (#tour) bajan de opacidad con cuadros intermedios y se van del todo en
≤ 400 ms (220 ms + margen); el body estaba fijo y al final no; y lo de la página no salta: entre dos cuadros seguidos se mueve a lo sumo
máx(120 px, 35 % de todo lo que se mueve) — si vuelve arriba, se desliza (6l G), no va de golpe.
Pasos: recorrido de Hoy en el paso 1 y, aparte, en el paso 3. Chromium con dedo y WebKit.
CONTROL: «Saltar» cierra el recorrido (pasa con 1ab6204).
Falla con 1ab6204: la capa y la tarjeta desaparecen en un cuadro (endTour pone hidden), sin fundido."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *


async def caso(nueva, motor):
    R = {}
    for paso in (0, 2):
        ctx, pg, errs = await nueva()
        await inyectar(pg, estado(tres_deudas()))
        await recorrido_hoy(pg); await esperar(pg, 800)
        for _ in range(paso):
            await tocar(pg, '#tourNext', 1500)
        R[f'p{paso}_paso'] = await tour_paso(pg)
        c0 = await candado(pg)
        await muestreo_ini(pg, '#hoursCard')
        await tocar(pg, '#tourSkip', 1500)
        M = await muestreo_fin(pg); tc = await muestreo_toque(pg) or 0
        cerrado = not await recorrido_abierto(pg) and await tour_paso(pg) == -1
        R[f'ok_p{paso}_control_saltar_cierra'] = cerrado
        vis = [max(m['capa'] or 0, m['tarjeta'] or 0) for m in M]
        t_fin = next((m['t'] - tc for m, v in zip(M, vis) if v <= 0.05 and m['t'] >= tc), None)   # desde el toque
        inter = [round(v, 2) for m, v in zip(M, vis) if 0.05 < v < 0.95 and m['t'] >= tc]
        R[f'p{paso}_fundido'] = dict(toque_ms=tc, ms_hasta_irse=t_fin, intermedios=inter[:15], primeras=[[m['t'], m['capa'], m['tarjeta']] for m in M[:20]])
        R[f'ok_p{paso}_fundido_con_cuadros_intermedios'] = len(inter) >= 3
        R[f'ok_p{paso}_se_va_en_400_ms'] = t_fin is not None and t_fin <= 400
        # crítica: «fundido de 220 ms» también tiene piso: uno de 80 ms (5 cuadros) pasaba. Se acepta desde 150 ms (220 − 70 de margen por el toque y los cuadros).
        R[f'ok_p{paso}_fundido_no_mas_corto_que_150_ms'] = t_fin is not None and t_fin >= 150
        obj = [m['obj'] for m in M if m['obj'] is not None]
        salto = max([abs(b - a) for a, b in zip(obj, obj[1:])], default=0)
        total = abs(obj[-1] - obj[0]) if obj else 0
        R[f'p{paso}_salto_max_px'] = [salto, total]
        R[f'ok_p{paso}_sin_salto_de_golpe'] = salto <= max(120, 0.35 * total)   # deslizarse está bien (6l G); un cuadro con casi todo el camino, no
        R[f'ok_p{paso}_suelta_el_candado'] = c0['pos'] == 'fixed' and (await candado(pg))['pos'] != 'fixed' and cerrado
        R[f'errores_p{paso}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u11', caso, motores=('chromium', 'webkit'))
