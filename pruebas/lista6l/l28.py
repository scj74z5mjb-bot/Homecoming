"""l28 · CONTROL de D7 (spec 6l S): «la SIGUIENTE ya viene como compra a cuotas» habla de la deuda nueva, no de una que ya existe.
Propuesta del crítico (c05), más Armá tu plan.
(a) Deudas: después de guardar una compra a cuotas con «+ Agregar una deuda», «Cambiar» de una tarjeta que ya existe trae «Tarjeta», su
saldo, y no «cuotas que faltan».
(b) Armá tu plan, paso 1: Tarjeta y después una compra a cuotas con «Guardar y agregar otra»; tocar la tarjeta ya anotada (para corregirla)
trae «Tarjeta» con su saldo, y no las cajas de la compra.
Pasa con v7.55; atrapa una versión que pone el último tipo en cualquier formulario que se abre."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l18 import ZAPATOS

TARJETA = dict(tipo='card', nombre='Tarjeta BAC', saldo=300000, tasa=36, minimo=15000, dia=10)


def solo_numero(v):
    return (v or '').replace(',', '').split('.')[0]


async def tocar_anotada(pg, nombre):
    """Paso 1 de Armá tu plan: toca la deuda ya anotada que se llama así (el botón dice «{nombre} · {saldo}»)."""
    ok = await pg.evaluate("""(nm)=>{const b=[...document.querySelectorAll('.wiz button')].find(x=>x.innerText.replace(/\\s+/g,' ').trim().startsWith(nm+' ·'));
      if(b){b.setAttribute('data-l6l','1');return true}return false}""", nombre)
    if ok:
        await pg.click('.wiz [data-l6l="1"]'); await esperar(pg, 500)
        await pg.evaluate("()=>document.querySelectorAll('[data-l6l]').forEach(e=>e.removeAttribute('data-l6l'))")
    return ok


async def caso(nueva):
    R = {}
    # (a) Deudas
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado([deuda('t1', 'Tarjeta BAC', 'card', 300000, 15000, 10, apr=36)], budget=15000))
    await nueva_deuda_deudas(pg); await guardar_deuda_deudas(pg, ZAPATOS)
    R['ok_guardo_zapatos'] = await fila_de(pg, 'Zapatos') is not None
    await abrir_deuda(pg, 't1'); await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    R['deudas_tipo'] = await tipo_elegido(pg, '#dType')
    R['ok_deudas_cambiar_trae_tarjeta'] = R['deudas_tipo'] == 'Tarjeta'
    R['ok_deudas_saldo_a_la_vista'] = await pg.evaluate(visible_js('#dBal')) and not await pg.evaluate(visible_js('#dLeft'))
    R['ok_deudas_saldo_es_el_suyo'] = solo_numero(await pg.input_value('#dBal')) == '300000'
    await cerrar_hoja(pg)
    R['errores'] = errs; await ctx.close()
    # (b) Armá tu plan
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '50000', '900000')
    await abrir_armar_plan(pg)
    await anotar_wiz(pg, TARJETA)
    await anotar_wiz(pg, ZAPATOS)
    R['info_wiz_tipo_del_formulario_nuevo'] = await tipo_elegido(pg, '#wType')
    R['ok_wiz_toco_la_tarjeta'] = await tocar_anotada(pg, 'Tarjeta BAC')
    R['wiz_tipo'] = await tipo_elegido(pg, '#wType')
    R['ok_wiz_corregir_trae_tarjeta'] = R['wiz_tipo'] == 'Tarjeta'
    R['ok_wiz_saldo_a_la_vista'] = await pg.evaluate(visible_js('#wBal')) and not await pg.evaluate(visible_js('#wLeft'))
    R['ok_wiz_saldo_es_el_suyo'] = solo_numero(await pg.input_value('#wBal')) == '300000'
    R['errores_wiz'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l28', caso)
