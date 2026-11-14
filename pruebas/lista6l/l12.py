"""l12 · arreglo 1, filas (spec 6l S): «La deuda de la bienvenida no dice «cuota» ni «mínimo». Con «Todas mis deudas» o «Faltan de anotar», las filas
dicen «₡150,000 al mes · 20% · toca pagar el 15». […] Tu plan y «Cambiar mi pago» usan el plural («Tus pagos»).»
El caso de la imagen A1: bienvenida 2,500,000 / 150,000 / 600,000 (solo «Todas mis deudas»). En Deudas la fila dice «₡150,000 al mes · 20% ·
toca pagar el 15»; Tu plan dice «Tus pagos»; «Cambiar mi pago» dice «Tus pagos suman ₡150,000 al mes…»; con ₡20,000 de más, Tu plan dice
«…₡20,000 más que tus pagos…». Ninguno dice «cuota» ni «mínimo». (La hoja y el formulario, «Pago al mes», son de v7.58: no se prueban.)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

PALABRA = {'es': re.compile(r'\b(cuota|cuotas|mínimo|mínimos)\b', re.I), 'en': re.compile(r'\b(installment|installments|minimum|minimums)\b', re.I)}
TXT = {'es': dict(nombre='Todas mis deudas', fila='₡150,000 al mes · 20% · toca pagar el 15', pagos='Tus pagos',
                  sub='Tus pagos ₡150,000 al mes', mas='₡20,000 más que tus pagos', dia='toca pagar el 15',
                  fila_v8='Este mes ₡150,000 · toca pagar el 15', mas_v8='Lo de más'),
       'en': dict(nombre='All my debts', fila='₡150,000 a month · 20% · due the 15th', pagos='Your payments',
                  sub='Your payments ₡150,000 a month', mas='₡20,000 more than your payments', dia='due the 15th',
                  fila_v8='This month ₡150,000 · due the 15th', mas_v8='On top')}
# v8 (spec 6v8.1 fila 31): en «El camino a casa» la línea chica de la parada es la de «Cuánto va a cada deuda este mes» («Este mes {amt}» + su línea),
# sin la tasa (sale de la lista y queda en la hoja); el párrafo «Pagás…» sale y lo de más se ve como el dato chico «Lo de más» de Tu plan


async def cambiar_mi_pago(pg, mas=None):
    """Tu plan → «Cambiar mi pago»: devuelve el texto de la hoja; con mas, lo escribe y guarda."""
    await ir(pg, 'debts')
    await pg.click('#planCard [data-action=budget], #view .rc-acciones [data-action=budget]'); await esperar(pg, 500)
    h = await hoja(pg)
    if mas is not None:
        await pg.fill('#bAmt', str(mas)); await pg.click('#sheet [data-action=budget-save]'); await esperar(pg, 600)
    await cerrar_hoja(pg)
    return h


async def revisar(pg, R, lang):
    T = TXT[lang]; P = PALABRA[lang]
    fila = await fila_de(pg, T['nombre'])
    R[f'{lang}_fila'] = fila
    # v8 (spec 6v8.1 fila 31): la parada lleva la línea de «Cuánto va a cada deuda este mes» solo si ese bloque existe (la app lo arma con más de una
    # deuda viva); con una sola, como aquí, la parada se queda con su línea de siempre. Con la línea copiada, se espera «Este mes …»
    copiada = await pg.locator('#view .rc-ruta small.rc-linea-chica').count() > 0
    R[f'info_{lang}_linea_copiada'] = copiada
    R[f'ok_{lang}_fila'] = fila == (T['fila_v8'] if copiada else T['fila'])   # v7.114 · spec 6bq.5b 1 (M1): lo que la persona ve de esta deuda al abrir Deudas es su fila de la lista (ya no hay carrusel), también con una sola deuda
    R[f'ok_{lang}_deudas_solo_en_lista'] = await en_lista(pg) and await sin_carrusel(pg) and bool(fila) and T['dia'] in fila and not P.search(fila)
    des = await desglose_plan(pg)
    R[f'{lang}_tu_plan'] = des
    R[f'ok_{lang}_tu_plan_tus_pagos'] = bool(des) and des[0][0] == T['pagos'] and not any(P.search(x[0]) for x in des)
    h = await cambiar_mi_pago(pg, 20000)
    R[f'{lang}_cambiar_mi_pago'] = h[:160]
    # v7.66.2 · spec 6r.4 d: la frase «Tus pagos suman … al mes.» pasó a una cajita «Tus pagos» · el monto · «al mes» (esta prueba quedó leyendo la
    # frase de antes hasta el 27 oct: fallaba desde la v7.66.2 y no estaba en las corridas; ver ESTADO, registro de errores)
    R[f'ok_{lang}_cambiar_mi_pago_plural'] = T['sub'] in h and not P.search(h)
    pc = await plan_card(pg) or {'todo': '', 'parrafos': []}
    R[f'{lang}_tu_plan_con_mas'] = pc['parrafos'][:2]
    des = await desglose_plan(pg)
    if pc.get('pagas_fuera') is not None:   # v8 (spec 6v8.1 fila 31): «Pagás…» sale a propósito; la frase (escondida) sigue en plural y el monto de más se ve en «Lo de más»
        R[f'ok_{lang}_tu_plan_con_mas_plural'] = T['mas'] in pc['pagas_fuera'] and [T['mas_v8'], '₡20,000'] in des
    else:
        R[f'ok_{lang}_tu_plan_con_mas_plural'] = T['mas'] in pc['todo']
    R[f'ok_{lang}_desglose_con_mas'] = bool(des) and des[0][0] == T['pagos']
    # nada de la tarjeta Tu plan ni de la fila dice cuota o mínimo (la deuda de la bienvenida es la única)
    R[f'ok_{lang}_tu_plan_sin_palabra'] = not P.search(pc['todo']) and not P.search(await fila_de(pg, T['nombre']) or '')


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '2500000', '150000', '600000')
    await revisar(pg, R, 'es')
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l12', caso)
