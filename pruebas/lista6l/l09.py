"""l09 · CONTROL del arreglo 11 (spec 6l S): cuando lo de arriba SÍ es claro (tasas que la persona dio, la más pequeña con la tasa más alta y
sin empate), todo sigue como hoy: el paso 4 dice «Es la más pequeña y también la que cobra más intereses.», Deudas dice «…la más pequeña también
es la más cara. Elegí cualquiera.» y con «La más cara primero» la línea es «Primero Tarjeta Popular, la más cara (36% al año)…». Pasa con v7.55."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l06 import al_paso4

DEUDAS = [dict(tipo='card', nombre='Tarjeta Popular', saldo=230000, tasa=36, minimo=15000, dia=5),
          dict(tipo='loan', nombre='Préstamo Coopealianza', saldo=1400000, tasa=12, minimo=55000, dia=20)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_llego_al_paso_4'] = await al_paso4(pg, DEUDAS)
    p4 = await txt(pg, '.wiz')
    R['paso4'] = p4
    R['ok_paso4_la_que_cobra_mas'] = 'Es la más pequeña y también la que cobra más intereses.' in p4
    R['ok_termino'] = await terminar_wiz(pg)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    R['tu_plan'] = pc['parrafos']
    R['ok_deudas_la_mas_cara'] = 'Con tus deudas, los dos órdenes dan lo mismo: la más pequeña también es la más cara. Elegí cualquiera.' in pc['todo']
    await pg.click('#planCard [data-action=method][data-m=avalanche]'); await esperar(pg, 600)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    linea = next((p for p in pc['parrafos'] if p.startswith('Primero')), '')
    R['linea_mas_cara_primero'] = linea
    R['ok_linea_la_mas_cara'] = linea.startswith('Primero Tarjeta Popular, la más cara (36% al año)')
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l09', caso)
