"""t01-sale · spec 6t.6 «Cuándo» y «Qué sale»: la pregunta sale en el ejemplo del spec.

390 × 844, español, de día. Riteve ₡14,500, mes de cobro setiembre, marcado el 28 oct 2026 con «El que pasó» (paid = 2026-10-28, sin next:
cubre 2026), y Marchamo sin pagar. 6t.6: «del 1 dic 2026 al 30 set 2027 la pregunta sale». Relojes: 1 dic 2026 (el primer día), 15 dic 2026,
20 ago 2027 y 30 set 2027 (el último día, k = 0). En cada uno, con la hoja del gasto abierta desde «Gastos del año» de Tu plata:
  · la hoja ofrece «Ya lo pagué» (no está «Pagado ✓»)                                   (ok_control: con la v7.70.1 falla, no tiene la gracia)
  · al tocarlo sale la pregunta: la línea exacta «Ya anotaste el de set. 2026 el 28 de octubre de 2026. ¿Es otro pago?» y los botones
    «Sí, es otro» y «No, es el mismo»; no es «¿De cuál setiembre es este pago?» ni la hoja del gasto otra vez («Ya lo pagué» o
    «Todavía no lo pagué»);
  · «como shPayAll»: el dibujo del recibo (la misma imagen que la hoja del gasto), «Gasto del año» y el nombre;
  · «Sí, es otro» con el fondo del botón albaricoque de la hoja del gasto («Ya lo pagué») y «No, es el mismo» con el de un botón suave de hoy;
  · todavía no se guardó nada (localStorage igual al de antes de tocar) y no salió el aviso.
Dos estados más, para ver que {año} sale de yrCubre(y) y {fecha} de fmtLong(y.paid):
  · e_next25: Riteve pagado el 28 oct 2025 con «El próximo» (next = 1: cubre 2026), reloj 15 dic 2026 →
    «Ya anotaste el de set. 2026 el 28 de octubre de 2025. ¿Es otro pago?»
  · f_a_tiempo: Riteve pagado el 15 set 2026 (k = 0: cubre 2026), reloj 15 mar 2027 → «Ya anotaste el de set. 2026 el 15 de setiembre de 2026.
    ¿Es otro pago?» (es «lo que cuesta» de 6t.6: quien pagó a tiempo también ve la pregunta)
Con la v7.70.1 y la v7.70.2 falla (no hay pregunta).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7703 import (RITEVE, RIT_PASO, LINEA_ES, SI_ES, NO_ES, est_con, reloj, fecha, modelo_pregunta, anual_estado, ir, abrir_gasto, hoja,  # noqa: E402
                    es_otra, es_cual, tocar_ya_lo_pague, guardado, vaciar_aviso, aviso, fondo_suave, tx_app, solo_este)

CASOS = [('a_1dic26', '2026-12-01', RIT_PASO, LINEA_ES),
         ('b_15dic26', '2026-12-15', RIT_PASO, LINEA_ES),
         ('c_20ago27', '2027-08-20', RIT_PASO, LINEA_ES),
         ('d_30set27', '2027-09-30', RIT_PASO, LINEA_ES),
         ('e_next25', '2026-12-15', dict(RITEVE, paid='2025-10-28', next=1), 'Ya anotaste el de set. 2026 el 28 de octubre de 2025. ¿Es otro pago?'),
         ('f_a_tiempo', '2027-03-15', dict(RITEVE, paid='2026-09-15'), 'Ya anotaste el de set. 2026 el 15 de setiembre de 2026. ¿Es otro pago?')]


async def una(R, k, nueva, dia, y, linea):
    est = est_con(y)
    hoy = fecha(reloj(dia))
    R[f'ok_control_{k}_modelo_pregunta'] = modelo_pregunta(est['yearly'][1], hoy) and anual_estado(est['yearly'][1], hoy) is None
    ctx, pg, errs = await nueva(est=est, reloj=reloj(dia))
    await ir(pg, 'savings')
    await abrir_gasto(pg, 'rv')
    h0 = await hoja(pg)
    R[f'ok_control_{k}_ofrece_ya_lo_pague'] = bool(h0) and h0['ya_lo_pague'] and not h0['todavia_no']
    if not R[f'ok_control_{k}_ofrece_ya_lo_pague']:
        R[f'info_{k}_hoja_del_gasto'] = h0 and h0['texto'][:200]
    apricot = next((b['css']['bg'] for b in (h0 or {}).get('botones', []) if b['action'] == 'yearly-paid'), None)
    recibo = ((h0 or {}).get('imgs') or [None])[0]
    s0 = await guardado(pg)
    await vaciar_aviso(pg)
    tocado = await tocar_ya_lo_pague(pg, 'rv')
    h1 = await hoja(pg)
    R[f'info_{k}_pregunta'] = h1 and {'texto': h1['texto'][:300], 'botones': [b['texto'] for b in h1['botones']]}
    R[f'ok_{k}_pregunta_sale'] = tocado and es_otra(h1, linea)
    R[f'ok_{k}_linea_exacta'] = bool(h1) and linea in h1['texto']
    bt = {b['texto']: b for b in (h1 or {}).get('botones', [])}
    R[f'ok_{k}_boton_si'] = SI_ES in bt
    R[f'ok_{k}_boton_no'] = NO_ES in bt
    R[f'ok_{k}_no_es_la_de_la_gracia'] = bool(h1) and not es_cual(h1)
    R[f'ok_{k}_no_es_la_hoja_del_gasto'] = bool(h1) and not h1['ya_lo_pague'] and not h1['todavia_no']
    R[f'ok_{k}_dibujo_del_recibo'] = bool(recibo) and recibo in (h1 or {}).get('imgs', [])
    eb = await tx_app(pg, 'yv_eb')
    R[f'ok_{k}_gasto_del_anio_y_nombre'] = bool(h1) and bool(eb) and eb in h1['texto'] and 'Riteve' in h1['texto']
    suave = await fondo_suave(pg)
    R[f'info_{k}_fondos'] = {'si': (bt.get(SI_ES) or {}).get('css'), 'no': (bt.get(NO_ES) or {}).get('css'), 'albaricoque_de_hoy': apricot, 'suave_de_hoy': suave}
    R[f'ok_{k}_si_albaricoque'] = bool(apricot) and (bt.get(SI_ES) or {}).get('css', {}).get('bg') == apricot
    R[f'ok_{k}_no_suave'] = bool(suave) and (bt.get(NO_ES) or {}).get('css', {}).get('bg') == suave and suave != apricot
    s1 = await guardado(pg)
    R[f'ok_{k}_nada_guardado_antes_de_contestar'] = s0 is not None and s1 == s0
    R[f'ok_{k}_sin_aviso_antes_de_contestar'] = not (await aviso(pg))
    R[f'errores_{k}'] = errs
    await ctx.close()


async def caso(nueva):
    R = {}
    for k, dia, y, linea in CASOS:
        await una(R, k, nueva, dia, y, linea)
    return R


if __name__ == '__main__':
    solo_este('t01-sale', caso)
