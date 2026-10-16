"""l24 · arreglo 11 (spec 6l S), el empate solo: «Pasa cuando otra deuda tiene la misma tasa máxima…». Propuesta del crítico (c01).
Armá tu plan con dos tarjetas al 24 % que la persona SÍ dio (ninguna es supuesta): la más pequeña primero en los dos órdenes, así que coinciden.
Paso 4 «Da casi igual por cuál empecés», sin «cobra más intereses»; Deudas «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.»,
sin «también es la más cara»; con «La más cara primero», la línea de Tu plan es la de la más pequeña: la misma que con «La más pequeña primero».
(l06 junta empate y «No la sé»: una versión que solo mira la tasa supuesta la pasa; esta no.)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l06 import al_paso4

DEUDAS = [dict(tipo='card', nombre='Tarjeta A', saldo=230000, tasa=24, minimo=15000, dia=5),
          dict(tipo='card', nombre='Tarjeta B', saldo=1400000, tasa=24, minimo=55000, dia=20)]


async def lineas_por_camino(pg):
    """Tu plan en Deudas: la línea de #planOrder con cada camino («La más pequeña primero» y «La más cara primero»).
    v7.61 (spec cierre de v7.60, punto 9): antes la línea «Primero…» con cada chip; los chips solo salen si los dos órdenes dan un plan distinto, así que el camino se pone con camino()."""
    out = {}
    for m in ('snowball', 'avalanche'):
        await camino(pg, m)
        pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
        out[m] = (await linea_orden(pg), pc['todo'])
    return out


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_llego_al_paso_4'] = await al_paso4(pg, DEUDAS)
    p4 = await txt(pg, '.wiz'); R['paso4'] = p4
    R['ok_paso4_da_casi_igual'] = 'Da casi igual por cuál empecés' in p4
    R['ok_paso4_sin_cobra_mas_intereses'] = 'cobra más intereses' not in p4
    R['ok_termino'] = await terminar_wiz(pg)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}; R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan: no sale nada del orden (antes «cuestan casi lo mismo en intereses»)
    R['ok_deudas_cuestan_casi_lo_mismo'] = await orden_oculto(pg) and 'cuestan casi lo mismo' not in pc['todo']
    R['ok_deudas_sin_tambien_la_mas_cara'] = 'también es la más cara' not in pc['todo']
    L = await lineas_por_camino(pg)
    R['linea_mas_pequena_primero'] = L['snowball'][0]; R['linea_mas_cara_primero'] = L['avalanche'][0]
    R['ok_linea_de_la_mas_pequena'] = L['avalanche'][0].startswith('Terminás todo en unos ') and 'Primero' not in L['avalanche'][0] and 'Lo de más va a' not in L['avalanche'][0] and await orden_dice(pg, None)   # v7.61: antes «Primero Tarjeta A, la más pequeña…»; los meses, del modelo independiente
    R['ok_linea_igual_que_con_la_mas_pequena'] = bool(L['avalanche'][0]) and L['avalanche'][0] == L['snowball'][0]
    R['ok_sin_cobra_mas_intereses'] = 'cobra más intereses' not in L['avalanche'][1]
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l24', caso)
