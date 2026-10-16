"""l06 · arreglo 11 (spec 6l S): «Cuando lo de arriba no es claro, no se dice «la que cobra más intereses». Pasa cuando otra deuda tiene la misma
tasa máxima o cuando esa tasa es supuesta («No la sé» o el 20 % de la bienvenida). Si los dos órdenes coinciden: «Da casi igual por cuál
empecés…» en el paso 4, «Con tus deudas, los dos órdenes cuestan casi lo mismo…» en Deudas, y la línea de la más pequeña en Tu plan.»
El caso de la imagen A11: Armá tu plan con dos deudas con «No la sé» (las dos al tope legal: misma tasa máxima). Paso 4 (en español y en inglés):
«Da casi igual…», sin «cobra más intereses». Terminado el plan, Deudas dice «Con tus deudas, los dos órdenes cuestan casi lo mismo en intereses.»
(no «la más pequeña también es la más cara»); con «La más cara primero», la línea de Tu plan es la de la más pequeña, sin «la que cobra más intereses»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

DOS = [dict(tipo='card', nombre='Tarjeta Popular', saldo=230000, tasa=None, minimo=15000, dia=5),
       dict(tipo='loan', nombre='Préstamo Coopealianza', saldo=1400000, tasa=None, minimo=55000, dia=20)]


async def al_paso4(pg, deudas):
    await abrir_armar_plan(pg)
    for i, d in enumerate(deudas):
        await anotar_wiz(pg, d, ultima=i == len(deudas) - 1)
    return await wiz_hasta(pg, 4)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    R['ok_llego_al_paso_4'] = await al_paso4(pg, DOS)
    p4 = await txt(pg, '.wiz')
    R['paso4'] = p4
    R['ok_paso4_da_casi_igual'] = 'Da casi igual por cuál empecés' in p4
    R['ok_paso4_sin_cobra_mas_intereses'] = 'cobra más intereses' not in p4
    R['ok_termino'] = await terminar_wiz(pg)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    R['tu_plan'] = pc['parrafos']
    # v7.61 (spec cierre de v7.60, punto 9): los dos órdenes dan el mismo plan, así que Deudas ya no dice «cuestan casi lo mismo en intereses» ni muestra «Cuál va primero», los botones o «¿Por qué este orden?»;
    # Tu plan dice cuándo terminás (el pago es justo la suma de los pagos: lo de más es ₡0 y «Lo de más va a» no sale; los meses, del modelo independiente fechaquieta_ref)
    R['ok_deudas_cuestan_casi_lo_mismo'] = await orden_oculto(pg) and 'cuestan casi lo mismo' not in pc['todo']
    R['ok_deudas_sin_tambien_la_mas_cara'] = 'también es la más cara' not in pc['todo']
    R['ok_snowball_dice_lo_que_hace'] = await orden_dice(pg, None)
    # con «La más cara primero» (no hay botón: se pone en el estado) la línea es la misma de la más pequeña
    await camino(pg, 'avalanche')
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    linea = await linea_orden(pg)
    R['linea_mas_cara_primero'] = linea
    R['ok_linea_de_la_mas_pequena'] = await orden_dice(pg, None) and 'Primero' not in linea
    R['ok_linea_sin_cobra_mas_intereses'] = 'cobra más intereses' not in pc['todo'] and 'la más cara (' not in pc['todo']
    R['errores'] = errs; await ctx.close()
    # inglés, paso 4
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True, locale='en-US')
    await bienvenida(pg, '100000', '50000', '900000', ingles=True)
    R['ok_en_llego_al_paso_4'] = await al_paso4(pg, DOS)
    p4 = await txt(pg, '.wiz')
    R['en_paso4'] = p4
    R['ok_en_paso4_hardly_matters'] = 'It hardly matters which one you start with' in p4
    R['ok_en_paso4_sin_charges_the_most'] = 'charges the most' not in p4
    R['errores_en'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l06', caso)
