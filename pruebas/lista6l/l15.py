"""l15 · CONTROL del arreglo 1 (spec 6l S): «El tipo «Préstamo» y la póliza de su hoja no cambian.» «Si se vuelve tuya (K-5), es un préstamo y dice
«Tu cuota».» y un préstamo de verdad no cambia.
(a) Bienvenida 2,500,000 / 150,000 / 600,000. La hoja de «Todas mis deudas» sigue con «Póliza al mes ₡0» y su formulario con «Préstamo» elegido.
En su hoja, «Cambiar», nombre «Préstamo del banco», «Guardar» (K-5: ahora es tuya). La fila dice
«cuota ₡150,000 · 20% · toca pagar el 15», Tu plan «Tu cuota» y «Cambiar mi pago» «Tu cuota es ₡150,000 al mes».
(b) Un préstamo anotado por la persona (solo él): la fila dice «cuota …» y Tu plan «Tu cuota». Pasa con v7.55 y tiene que seguir pasando."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l12 import cambiar_mi_pago


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '2500000', '150000', '600000')
    R['ok_abrio'] = await abrir_deuda_por_nombre(pg, 'Todas mis deudas')
    # «El tipo «Préstamo» y la póliza de su hoja no cambian.»
    h = await hoja(pg); R['hoja_bienvenida'] = h
    R['ok_hoja_poliza_sigue'] = 'Póliza al mes ₡0' in h
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    R['tipo_formulario'] = await tipo_elegido(pg, '#dType')
    R['ok_formulario_prestamo_sigue'] = R['tipo_formulario'] == 'Préstamo'
    await pg.fill('#dName', 'Préstamo del banco'); await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
    R['fila'] = await fila_de(pg, 'Préstamo del banco')
    R['ok_k5_fila_cuota'] = R['fila'] == 'cuota ₡150,000 · 20% · toca pagar el 15'
    des = await desglose_plan(pg); R['tu_plan'] = des
    R['ok_k5_tu_cuota'] = bool(des) and des[0][0] == 'Tu cuota'
    h = await cambiar_mi_pago(pg)
    R['cambiar_mi_pago'] = h[:160]
    # v7.66.2 · spec 6r.4 d: la cajita de arriba dice «Tu cuota» · ₡150,000 · «al mes» (antes, la frase «Tu cuota es ₡150,000 al mes.»)
    R['ok_k5_cambiar_tu_cuota'] = 'Tu cuota ₡150,000 al mes' in h and 'Tus pagos' not in h
    R['errores'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado([deuda('l1', 'Préstamo BN', 'loan', 3000000, 90000, 12, apr=14)], budget=90000))
    R['fila_prestamo'] = await fila_de(pg, 'Préstamo BN')
    R['ok_prestamo_cuota'] = R['fila_prestamo'] == 'cuota ₡90,000 · 14% · toca pagar el 12'
    des = await desglose_plan(pg)
    R['ok_prestamo_tu_cuota'] = bool(des) and des[0][0] == 'Tu cuota'
    R['errores_b'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l15', caso)
