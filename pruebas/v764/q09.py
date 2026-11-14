"""q09 · 6m.4 a y g (LENGUAJE 4 y 25; C25; PM14 «a»): el orden de Deudas y «Tu plan» y «Cuánto va a cada deuda este mes» en dos tarjetas.

Qué mide (390 y 320 en español, 375 y 440×956 en inglés; de día, y a 390 de noche):
  - con el plan hecho (EST): de arriba abajo, «Debés en total» (eb_total), «Tus deudas» (your_debts) con «Agregar una deuda» (add_debt) adentro,
    «Tu plan» (plan_h), «Cuánto va a cada deuda este mes» (plan_split_h), «¿Cómo funciona esta pantalla?» (ct_help); cada pieza termina antes de
    que empiece la siguiente (±1 px);
  - con el plan por armar (planDone: false): primero el aviso de Armá tu plan (st_plan_t), y después lo mismo;
  - «Tu plan» y «Cuánto va a cada deuda este mes» están en tarjetas distintas (la tarjeta de cada título es otra, y las dos son tarjetas);
  - la caja de las filas de «Cuánto va a cada deuda» no lleva borde ni relleno (6m.9): el antepasado común de las filas, dentro de su tarjeta,
    tiene 0 de borde y 0 de relleno.
Control: cada título se encuentra en Deudas, y «Cuánto va…» trae una fila por deuda (3, con sus nombres).
Con la v7.63 falla: «Tus deudas» va después de «Tu plan», y «Cuánto va a cada deuda» está dentro de la tarjeta de «Tu plan».

Supuestos: cada pieza es la tarjeta de su título (el antepasado con fondo o borde y esquinas redondas) o, si no tiene, el título mismo; el
aviso de Armá tu plan se ubica por st_plan_t; «Agregar una deuda» se busca como texto que contiene add_debt.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, js, solo_este, t  # noqa: E402

PIEZAS_JS = r"""
const [P,nombres]=arg;const out={};
for(const [k,txt,modo] of P){const L=busca(view(),txt,modo);if(!L.length){out[k]=null;continue}const e=L[0];const c=tarjetaDe(e);out[k]={rect:R(c||e),tarjeta:c?(c.id||c.className||c.tagName):null,_c:c}}
const sp=out.split&&out.split._c;let filas=null;
if(sp){const fs=nombres.map(nm=>{const L=busca(sp,nm,'empieza');return L.find(e=>botonDe(e))||L[0]}).filter(Boolean).map(e=>botonDe(e)||e);
  if(fs.length>=2){let a=fs[0];while(a&&!fs.every(f=>a.contains(f)))a=a.parentElement;const q=getComputedStyle(a);
    filas={n:fs.length,caja:a.tagName+'.'+a.className,borde:['Top','Right','Bottom','Left'].map(s=>parseFloat(q['border'+s+'Width'])),relleno:['Top','Right','Bottom','Left'].map(s=>parseFloat(q['padding'+s])),es_la_tarjeta:a===sp}}}
const dos=!!(out.plan&&out.split&&out.plan._c&&out.split._c&&out.plan._c!==out.split._c&&!out.plan._c.contains(out.split._c)&&!out.split._c.contains(out.plan._c));
for(const k in out)if(out[k])delete out[k]._c;return {piezas:out,filas,dos_tarjetas:dos}"""

# spec 6v8.1 fila 31: el camino (#planCard .rc-ruta) con una parada por deuda (los nombres, en filas que se tocan), y «+ Agregar una deuda» en el bloque aparte
CAMINO_JS = r"""
const nombres=arg;const ru=view().querySelector('#planCard .rc-ruta');if(!ru||!vis(ru))return null;const pc=view().querySelector('#planCard');
const paradas=nombres.filter(nm=>busca(ru,nm,'empieza').some(e=>botonDe(e))).length;
const ac=view().querySelector('section.rc-acciones');const ag=ac&&[...ac.querySelectorAll('.add')].find(vis);
return {paradas,ruta_en_plan:!!pc&&pc.contains(ru),agregar_aparte:!!ag&&!pc.contains(ac)}"""


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        for var, extra in (('plan_hecho', {}), ('plan_por_armar', {'planDone': False})):
            k = f'{W}_{lang}_{tema}_{var}'
            est = EST(lang=lang, theme=tema, **extra)
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            await a_pestana(pg, 'debts')
            P = [['aviso', await t(pg, 'st_plan_t'), 'igual'], ['total', await t(pg, 'eb_total'), 'igual'], ['deudas', await t(pg, 'your_debts'), 'igual'],
                 ['agregar', await t(pg, 'add_debt'), 'contiene'], ['plan', await t(pg, 'plan_h'), 'igual'], ['split', await t(pg, 'plan_split_h'), 'igual'],
                 ['ayuda', await t(pg, 'ct_help'), 'igual']]
            d = await pg.evaluate(js(PIEZAS_JS), [P, [x['name'] for x in est['debts']]])
            p = d['piezas']
            R[f'info_{k}'] = d
            # spec 6v8.1 fila 31 («El camino a casa»): Deudas queda en dos bloques, «Tu plan» con el camino (las deudas como paradas) y aparte
            # «Cambiar mi pago», «¿Y si…?», «Revisar mi plan» y «+ Agregar una deuda» (section.rc-acciones); «Tus deudas» y «Cuánto va a cada deuda
            # este mes» salen. Con el camino se mide ese orden; sin camino, el de 6m.4 a como antes
            cam = await pg.evaluate(js(CAMINO_JS), [x['name'] for x in est['debts']])
            if cam:
                R[f'info_{k}_camino'] = cam
                orden = (['aviso'] if var == 'plan_por_armar' else []) + ['total', 'plan', 'agregar', 'ayuda']
                for nm in orden:
                    R[f'ok_control_{k}_esta_{nm}'] = p.get(nm) is not None
                rs = [(nm, p[nm]['rect']) for nm in orden if p.get(nm)]
                malos = [f'{a}→{b}' for (a, ra), (b, rb) in zip(rs, rs[1:]) if not ra[3] <= rb[1] + 1]
                R[f'info_{k}_fuera_de_orden'] = malos
                R[f'ok_{k}_orden'] = not malos and len(rs) == len(orden)
                R[f'ok_{k}_sin_tus_deudas_ni_cuanto_va'] = p.get('deudas') is None and p.get('split') is None
                R[f'ok_control_{k}_una_parada_por_deuda'] = cam['paradas'] == 3
                R[f'ok_{k}_camino_dentro_de_tu_plan'] = cam['ruta_en_plan']
                R[f'ok_{k}_agregar_en_el_bloque_aparte'] = cam['agregar_aparte'] and bool(p.get('agregar')) and 'rc-acciones' in (p['agregar']['tarjeta'] or '')
                R[f'errores_{k}'] = errs; await ctx.close()
                continue
            orden = (['aviso'] if var == 'plan_por_armar' else []) + ['total', 'deudas', 'plan', 'split', 'ayuda']
            for nm in orden + ['agregar']:
                R[f'ok_control_{k}_esta_{nm}'] = p.get(nm) is not None
            rs = [(nm, p[nm]['rect']) for nm in orden if p.get(nm)]
            malos = [f'{a}→{b}' for (a, ra), (b, rb) in zip(rs, rs[1:]) if not ra[3] <= rb[1] + 1]
            R[f'info_{k}_fuera_de_orden'] = malos
            R[f'ok_{k}_orden'] = not malos and len(rs) == len(orden)
            ag, de, pl = p.get('agregar'), p.get('deudas'), p.get('plan')
            R[f'ok_{k}_agregar_dentro_de_tus_deudas'] = bool(ag and de and pl) and ag['rect'][1] >= de['rect'][1] and ag['rect'][3] <= pl['rect'][1] + 1
            R[f'ok_{k}_dos_tarjetas'] = d['dos_tarjetas']
            f = d['filas']
            R[f'ok_control_{k}_filas_de_cuanto_va'] = bool(f and f['n'] == 3)
            R[f'ok_{k}_filas_sin_borde_ni_relleno'] = bool(f) and (f['es_la_tarjeta'] is False) and all(x == 0 for x in f['borde'] + f['relleno'])
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q09', caso)
