"""l31 · D7 (spec 6l S) y v7.51 EN-01-T4: en Armá tu plan, paso 1, tocar el tema repone lo que estaba escrito, también la línea calculada de la
compra a cuotas («Te faltan ₡120,000. Termina en marzo de 2027.»), aunque el formulario haya venido solo como compra a cuotas después de
«Guardar y agregar otra» con una compra a cuotas.
Guion: la sonda pd7b.py del adversario de v7.56 (hallazgo H3, cierre de v7.56), con asserts.
Falla con d7a4dee (antes del arreglo): «sola» pierde la línea (queda escondida y vacía).
CONTROL: «a_mano» (la misma compra elegida a mano después de una tarjeta) ya pasaba con d7a4dee."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

PRE = """()=>{const r=document.getElementById('wCuoR');return r?{display:getComputedStyle(r).display,texto:r.innerText.replace(/\\s+/g,' ').trim()}:null}"""


async def caso(nueva):
    R = {}
    for k in ('sola', 'a_mano'):
        ctx, pg, errs = await nueva(reloj='2026-10-06T10:00:00-06:00', reducir=True)
        await inyectar(pg, estado([], salary=900000, budget=0, planDone=False))
        await abrir_armar_plan(pg)
        if k == 'sola':
            await anotar_wiz(pg, dict(tipo='cuotas', nombre='Zapatos', minimo=15000, cuotas=3, dia=28))
        else:
            await anotar_wiz(pg, dict(tipo='card', nombre='Tarjeta', saldo=100000, tasa=30, minimo=5000, dia=10))
            await pg.click('#wType [data-v=cuotas]'); await esperar(pg, 200)
        R[k + '_tipo'] = await tipo_elegido(pg, '#wType')
        await pg.fill('#wName', 'Tele'); await pg.fill('#wMin', '20000'); await pg.fill('#wLeft', '6'); await poner(pg, '#wDue', '20'); await esperar(pg, 300)
        R[k + '_linea_antes'] = await pg.evaluate(PRE)
        a = R[k + '_linea_antes']
        R[f'ok_{k}_precondicion_compra_a_cuotas_con_linea'] = R[k + '_tipo'] == 'Compra a cuotas' and bool(a and a['texto'] and a['display'] != 'none')
        await pg.click('header [data-action=theme]'); await esperar(pg, 900)
        R[k + '_tipo_despues'] = await tipo_elegido(pg, '#wType')
        R[k + '_campos_despues'] = await pg.evaluate("()=>['wName','wMin','wLeft','wDue'].map(i=>(document.getElementById(i)||{}).value)")
        R[k + '_linea_despues'] = await pg.evaluate(PRE)
        d = R[k + '_linea_despues']
        R[f'ok_{k}_tipo_y_campos_se_quedan'] = R[k + '_tipo_despues'] == 'Compra a cuotas' and R[k + '_campos_despues'] == ['Tele', '20,000', '6', '20']
        R[f'ok_{k}_linea_igual_tras_el_tema'] = bool(a and d and a['texto'] and a['texto'] == d['texto'] and d['display'] != 'none')
        R[f'errores_{k}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l31', caso)
