"""(spec 6l Q decidido, 5 oct: Tu plan ya no empieza por «Faltan de anotar»; ver ok_linea_empieza_por_tarjeta_sin_la_mas) l08 · arreglo 11 (spec 6l S), el 20 % de la bienvenida: «…o cuando esa tasa es supuesta (… o el 20 % de la bienvenida)».
Bienvenida 100,000 (pago 20,000); en Deudas, «+ Agregar una deuda»: Tarjeta 70,000 al 18 %. Queda «Faltan de anotar» 30,000 con el 20 % que supuso
la app: es la más pequeña y la de tasa más alta, así que los dos órdenes coinciden. Tu plan en Deudas dice «Con tus deudas, los dos órdenes
cuestan casi lo mismo en intereses.» (no «la más pequeña también es la más cara»), y con «La más cara primero» la línea es la de la más pequeña
(«Primero Faltan de anotar, la más pequeña…»), sin «la que cobra más intereses»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *


async def agregar_deuda(pg, name, bal, minimo, apr='30', due='10', tipo='card'):
    await ir(pg, 'debts')
    await pg.click('#view button.add, #view [data-action=edit][data-id=""]'); await esperar(pg, 500)   # «+ Agregar una deuda» (no el «Cambiar» de una fila)
    await pg.click(f'#dType [data-v={tipo}]')
    await pg.fill('#dName', name); await pg.fill('#dBal', bal); await pg.fill('#dApr', apr); await pg.fill('#dMin', minimo); await poner(pg, '#dDue', due)
    await pg.click('[data-action=debt-save]'); await esperar(pg, 650); await cerrar_hoja(pg)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '70000', '5000', '18', '10')
    R['filas'] = await filas_deudas(pg)
    R['ok_queda_faltan_de_anotar'] = any(n == 'Faltan de anotar' for n, s in R['filas'])
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan: no sale nada del orden; Tu plan dice que lo de más va a Tarjeta (nunca a «Faltan de anotar») y cuándo terminás
    R['ok_cuestan_casi_lo_mismo'] = await orden_oculto(pg) and 'cuestan casi lo mismo' not in pc['todo']
    R['ok_sin_tambien_la_mas_cara'] = 'también es la más cara' not in pc['todo']
    await camino(pg, 'avalanche')
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    linea = await linea_orden(pg)
    R['linea_mas_cara_primero'] = linea
    # spec 6l Q decidido (5 oct): lo de más nunca va a «Faltan de anotar»; Tu plan empieza por Tarjeta y, como «Faltan de anotar» es más pequeña y más cara,
    # no dice «la más pequeña» ni «la más cara» (plan_first_only, regla que salió al construir). Antes: ok_linea_de_la_mas_pequena («Primero Faltan de anotar, la más pequeña…»)
    R['ok_linea_empieza_por_tarjeta_sin_la_mas'] = await orden_dice(pg, 'Tarjeta') and 'la más' not in linea and 'Primero' not in linea   # v7.61 (spec cierre de v7.60, punto 9): antes «Primero Tarjeta.»; ahora «Lo de más va a Tarjeta. Terminás todo en unos N meses.»
    R['ok_linea_sin_cobra_mas_intereses'] = 'cobra más intereses' not in pc['todo']
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l08', caso)
