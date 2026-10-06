"""u10 · T5 «Siguiente» (Wilmer, 6 oct: lo recomendado, 0,5 s): se apagan el marco y la tarjeta, la página viaja sola (450–700 ms; antes 250–350 ms) y
después se enciende el paso con un fundido de 0,2 s. El marco no viaja encendido. Maqueta 10-recorrido-siguiente.png. Hallazgo E02.
Medida cuadro a cuadro (requestAnimationFrame) del paso 1 (#hoursCard) al paso 2 (.focus-card) del recorrido de Hoy, a 390 × 724:
  viaje = del primer al último cuadro en que el borde de arriba de .focus-card se mueve (≥ 0,5 px); se aceptan 2 cuadros de más o de menos (±34 ms).
  marco = la opacidad visible de las rayas y esquinas (#tourLayer .tour-e/.tour-c; si no hay, #tourHole); tarjeta = #tour.
Chromium con dedo y WebKit. Con «reducir movimiento» no se mide (va de una vez).
CONTROL: «Siguiente» lleva al paso 2 y la página se mueve (pasa con 1ab6204).
Falla con 1ab6204: viaja en ~270 ms con el marco encendido (opacidad 1) todo el camino."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *


def analizar(M, R, suf=''):
    ini, fin, dist = viaje(M, 'obj', 0.5)
    R['viaje' + suf] = dict(ini=ini, fin=fin, ms=(fin - ini) if ini is not None else None, px=dist)
    R['ok_control_viaja' + suf] = ini is not None and abs(dist) >= 40
    ms = (fin - ini) if ini is not None else -1
    R['ok_viaje_450_a_700_ms' + suf] = 450 - 34 <= ms <= 700 + 34
    enviaje = [m for m in M if ini is not None and ini <= m['t'] <= fin]
    R['max_marco_en_viaje' + suf] = max([m['marco'] or 0 for m in enviaje], default=None)
    R['max_tarjeta_en_viaje' + suf] = max([m['tarjeta'] or 0 for m in enviaje], default=None)
    R['ok_marco_apagado_en_el_viaje' + suf] = bool(enviaje) and R['max_marco_en_viaje' + suf] <= 0.05
    R['ok_tarjeta_apagada_en_el_viaje' + suf] = bool(enviaje) and R['max_tarjeta_en_viaje' + suf] <= 0.05
    R['info_capa_en_viaje' + suf] = [m['capa'] for m in enviaje][::4]
    desp = [m for m in M if fin is not None and m['t'] > fin]
    t_pr = next((m['t'] for m in desp if (m['marco'] or 0) > 0.05), None)
    t_on = next((m['t'] for m in desp if (m['marco'] or 0) >= 0.95), None)
    medio = [m['marco'] for m in desp if t_pr is not None and t_on is not None and t_pr <= m['t'] < t_on]
    R['encendido' + suf] = dict(empieza=t_pr, completo=t_on, intermedios=medio[:12])
    R['ok_enciende_con_fundido_de_0_2_s' + suf] = (t_pr is not None and t_on is not None and any(0.05 < x < 0.95 for x in medio)
                                                 and 120 <= t_on - t_pr + 17 <= 340 and t_on - fin <= 600)
    tp = [m for m in desp if (m['tarjeta'] or 0) >= 0.95]
    R['ok_tarjeta_se_enciende_al_llegar' + suf] = bool(tp) and tp[0]['t'] >= (fin or 0)


async def caso(nueva, motor):
    R = {}
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await recorrido_hoy(pg); await esperar(pg, 900)
    await muestreo_ini(pg, '.focus-card')
    await tocar(pg, '#tourNext', 1800)
    M = await muestreo_fin(pg)
    R['ok_control_llega_al_paso_2'] = await tour_paso(pg) == 1
    analizar(M, R)
    R['muestras'] = [[m['t'], m['obj'], m['marco'], m['tarjeta']] for m in M][:140]
    R['errores'] = errs; await ctx.close()
    # crítica: «todo oscuro, sin marco» (maqueta 10, «Después»). El marco puede no ser .tour-e/.tour-c: si se apagan las rayas pero el hueco claro
    # sigue viajando con la página, lo de arriba pasa y en la pantalla se ve el rectángulo claro moviéndose (E02). Se mide la imagen: de día, a mitad
    # del viaje, casi ningún punto claro (luminancia ≥ 200; la capa oscura sobre el papel da ~100). Se toma en otro contexto para no tocar los tiempos.
    # Con 1ab6204: ~4,5 % de puntos claros (el hueco y las rayas encendidas). Solo cuenta si la captura cayó mientras la página se movía.
    ctx, pg, errs = await nueva()
    await inyectar(pg, estado(tres_deudas()))
    await recorrido_hoy(pg); await esperar(pg, 900)
    t0 = await rect(pg, '.focus-card')
    await tocar(pg, '#tourNext', 0)
    await pg.wait_for_timeout(int(os.environ.get('TUI_MEDIO_MS') or 180))
    a = await rect(pg, '.focus-card'); png = await pg.screenshot(); b = await rect(pg, '.focus-card')
    await esperar(pg, 1500); f = await rect(pg, '.focus-card')
    cl = claros(png)
    tops = [x['top'] if x else None for x in (t0, a, b, f)]
    moviendo = None not in tops and (abs(b['top'] - a['top']) >= 0.5 or abs(f['top'] - b['top']) >= 0.5) and abs(a['top'] - t0['top']) + abs(f['top'] - a['top']) >= 20
    R['mitad_del_viaje'] = dict(claros=cl, tops=tops, moviendo=moviendo)
    R['ok_todo_oscuro_a_mitad_del_viaje'] = bool(moviendo) and cl <= 0.01
    R['errores_mitad'] = errs; await ctx.close()
    return R


def claros(png):
    import io
    from PIL import Image
    h = Image.open(io.BytesIO(png)).convert('L').histogram()
    return round(sum(h[200:]) / max(1, sum(h)), 4)

if __name__ == '__main__':
    correr('u10', caso, motores=('chromium', 'webkit'))
