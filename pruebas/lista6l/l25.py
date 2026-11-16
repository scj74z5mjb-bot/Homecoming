"""l25 · arreglo 11 (spec 6l S) con una compra a cuotas: la variante «sin contar las compras a cuotas». Propuesta del crítico (c02).
Armá tu plan: tarjeta pequeña en «No la sé» (tasa supuesta arriba), préstamo al 14 % y una compra a cuotas. Los dos órdenes coinciden.
Deudas dice «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.» y no «…también es la más cara» (hoy sale la variante con
compras a cuotas); con «La más cara primero», Tu plan no dice «cobra más intereses» y su línea es la de «La más pequeña primero».
El paso 4 va solo como info_: contando la compra son 3 deudas, y «Con 3 o más deudas, el paso 4 dice «Es la más pequeña.» (T7, espera)»
deja abierto qué dice en v7.56 (duda D-2 del LEEME)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l06 import al_paso4
from l24 import lineas_por_camino

DEUDAS = [dict(tipo='card', nombre='Tarjeta Popular', saldo=230000, tasa=None, minimo=15000, dia=5),
          dict(tipo='loan', nombre='Préstamo', saldo=1400000, tasa=14, minimo=55000, dia=20),
          dict(tipo='cuotas', nombre='Zapatos', minimo=15000, cuotas=3, dia=28)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True, init="Object.defineProperty(window,'__v8DobleClic',{get:()=>false,set:()=>{},configurable:true});")  # v8 (6v8.19): seguro del doble clic apagado; esta prueba guarda más rápido que una persona y el seguro lo prueban v8/dobleclic.cjs y v8/pagomedias.cjs
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_llego_al_paso_4'] = await al_paso4(pg, DEUDAS)
    p4 = await txt(pg, '.wiz'); R['paso4'] = p4
    R['info_paso4_da_casi_igual'] = 'Da casi igual por cuál empecés' in p4
    R['info_paso4_sin_cobra_mas_intereses'] = 'cobra más intereses' not in p4
    R['ok_termino'] = await terminar_wiz(pg)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}; R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan: no sale nada del orden (antes «cuestan casi lo mismo en intereses»)
    R['ok_deudas_cuestan_casi_lo_mismo'] = await orden_oculto(pg) and 'cuestan casi lo mismo' not in pc['todo']
    R['ok_deudas_sin_tambien_la_mas_cara'] = 'también es la más cara' not in pc['todo']
    L = await lineas_por_camino(pg)
    R['linea_mas_pequena_primero'] = L['snowball'][0]; R['linea_mas_cara_primero'] = L['avalanche'][0]
    R['ok_sin_cobra_mas_intereses'] = 'cobra más intereses' not in L['avalanche'][1]
    R['ok_linea_igual_que_con_la_mas_pequena'] = bool(L['avalanche'][0]) and L['avalanche'][0] == L['snowball'][0]
    R['ok_linea_dice_lo_que_hace_con_cuotas'] = await orden_dice(pg, None, cuotas=True)   # v7.61 (spec cierre de v7.60, punto 9): los meses y la nota de las compras a cuotas (lo de más es ₡0, así que no sale «Lo de más va a»)
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l25', caso)
