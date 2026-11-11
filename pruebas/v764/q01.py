"""q01 · 6m.1 a, d y e (8f 1 y 5; PF4 B; Q3, Q4): el orden de Hoy, la tarjeta de U3 debajo del pago y «Anotar un pago extra» como fila.

Qué mide, con un estado que saca todo lo de la lista a la vez (390 y 320 en español, 375 y 440×956 en inglés, de día):
  - de arriba abajo: la tarjeta del nombre (ob_name_q); la tarjeta del pago (eb_next); la tarjeta de instalar de U3 (inst_card, con el agente
    de iPhone en Safari); la fila de plata extra (extra_door); el aviso de compras a cuotas (cuo_eb); las cuatro cajitas (eb_hours, eb_until,
    eb_fund, eb_way); la línea de la tasa supuesta (apr_note con 20); los próximos pasos (next_steps); el consejo (uno de los 56 tipNN);
    «¿Cómo funciona esta pantalla?» (ct_help). Cada pieza termina antes de que empiece la siguiente (±1 px);
  - la tarjeta de U3 va justo debajo de la del pago (nada entre las dos; 6m.1 d, «como en la v7.62»);
  - «Anotar un pago extra» va como fila: no está dentro de una tarjeta (fondo o borde por los lados con esquinas redondas) y no lleva ícono
    (ni img ni svg en la fila; 6m.8).
  - Después, sin la tarjeta del nombre ni la de U3 (con nombre y en la computadora), el mismo orden con lo que queda.
  - v7.65 · spec 6n.15 (NOMBRE, Wilmer 14 oct): la tarjeta del nombre salió de Hoy. Sin nombre y sin haberlo preguntado ya no sale: el orden
    empieza con la tarjeta del pago, y se pide que la pregunta (ob_name_q) no esté en Hoy.
  - v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): Hoy lleva 2 cajitas («Tu deuda, en horas de trabajo» y «Hasta tu día de pago»); se quitaron
    «Ahorro de emergencia» y «Se va primero» (o «Tu camino»). Las cajitas del orden son esas dos, y se pide que las otras no estén en Hoy.
  - v7.114 · spec 6bo.9 punto 3: mientras sale «¿Ya pagaste?», la tarjeta de instalar espera. Para medir el lugar de la de U3, el teléfono de la
    prueba ya contestó «¿Ya pagaste?» (S.nudge.yp, la marca de 6bo.2 regla 6, más allá del reloj de la prueba).
Control: cada pieza que ya existía se encuentra en la pantalla (si una falta, el orden no dice nada: ok_control_*_esta_*); las cajitas y el
consejo son lo nuevo (ok_*_esta_cajitas, ok_*_esta_consejo).
Con la v7.63 falla: no hay cajitas (las horas y «Hasta tu día de pago» son tarjetas), el consejo no sale en Hoy sin «Ya pagué», la tasa
supuesta va dentro de la tarjeta de las horas y la fila de plata extra va dentro de una tarjeta. Ya se cumple en la v7.63: U3 debajo del pago.

Supuestos (el spec no los fija):
  - Cada pieza se ubica por su texto (sin mayúsculas). Su caja es la de su tarjeta (el antepasado con fondo o borde y esquinas redondas) o,
    si no tiene, la del texto mismo (la fila de plata extra, la línea de la tasa). Las cajitas cuentan como una pieza (de la de más arriba a la
    de más abajo).
  - El consejo es cualquiera de los 56 tipNN del diccionario (el del día lo elige la app).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import IPHONE_SAFARI, a_pestana, deuda, estado, js, solo_este, t  # noqa: E402

PIEZAS_JS = r"""
const [P,tips]=arg;const out={};
for(const [k,txt,modo] of P){const L=busca(view(),txt,modo);if(!L.length){out[k]=null;continue}const e=L[0];const c=tarjetaDe(e);const box=c||e;
  out[k]={rect:R(box),tarjeta:!!c,texto:n(e.textContent).slice(0,50),iconos:(botonDe(e)||e).querySelectorAll('img,svg,picture,canvas').length}}
let tip=null;for(const s of tips){const L=busca(view(),s,'contiene');if(L.length){const e=L[0],c=tarjetaDe(e)||e;tip={rect:R(c),texto:s.slice(0,40)};break}}out.consejo=tip;
return out"""


def EST_TODO(**k):
    """Una deuda con la tasa supuesta de la bienvenida (20 %), una compra a cuotas que termina este mes, sin gastos del año (sale el paso
    «Gastos del año»), sin nombre y sin haberlo preguntado (sale la tarjeta del nombre)."""
    e = estado([deuda('a', 'Préstamo', 'loan', 500000, 30000, 15, apr=20, aprAssumed=True),
                deuda('z', 'Zapatos', 'cuotas', 15000, 15000, 28, apr=0)],
               fund={'balance': 150000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 150000}]},
               yearly=[], budget=60000, name='', nameAsked=False, nudge={'yp': '2028-01-30'})   # v7.114 · spec 6bo.9 punto 3: «¿Ya pagaste?» ya contestada
    e.update(k)
    return e


async def piezas(pg):
    L = await pg.evaluate("()=>S.lang")
    P = [['nombre', await t(pg, 'ob_name_q'), 'igual'], ['pago', await t(pg, 'eb_next'), 'igual'], ['u3', await t(pg, 'inst_card'), 'igual'],
         ['extra', await t(pg, 'extra_door'), 'igual'], ['cuotas', await t(pg, 'cuo_eb'), 'igual'],
         ['c1', await t(pg, 'eb_hours'), 'empieza'], ['c2', await t(pg, 'eb_until'), 'empieza'], ['c3', await t(pg, 'eb_fund'), 'empieza'],
         ['c4', await t(pg, 'hoy_first'), 'empieza']   # v7.82 · spec 6w.7: la cuarta cajita es «Se va primero»
        , ['tasa', await t(pg, 'apr_note', rate=20), 'igual'], ['pasos', await t(pg, 'next_steps'), 'igual'],
         ['ayuda', await t(pg, 'ct_help'), 'igual']]
    tips = [await t(pg, f'tip{i:02d}') for i in range(1, 57)]
    return await pg.evaluate(js(PIEZAS_JS), [P, tips])


def ordenar(p, nombres):
    """Las piezas en el orden del spec, con las cajitas juntas: [(nombre, rect)]."""
    out = []
    for nm in nombres:
        if nm == 'cajitas':
            cs = [p.get(c) for c in ('c1', 'c2')]   # v7.114 · spec 6bq.5b 2: quedan dos
            if all(cs):
                out.append(('cajitas', [min(c['rect'][0] for c in cs), min(c['rect'][1] for c in cs), max(c['rect'][2] for c in cs), max(c['rect'][3] for c in cs)]))
            else:
                out.append(('cajitas', None))
        else:
            out.append((nm, p.get(nm) and p[nm]['rect']))
    return out


NUEVAS = ('cajitas', 'consejo')   # lo que la v7.63 no tiene en Hoy sin «Ya pagué»: su falta es el fallo, no un control


async def caso(nueva):
    R = {}
    TODO = ['pago', 'u3', 'extra', 'cuotas', 'cajitas', 'tasa', 'pasos', 'consejo', 'ayuda']
    for W, H, lang in ((390, 844, 'es'), (320, 568, 'es'), (375, 667, 'en'), (440, 956, 'en')):
        for var, est, ua, nombres in (('todo', EST_TODO(lang=lang), IPHONE_SAFARI, TODO),
                                      ('sin_nombre_ni_u3', EST_TODO(lang=lang, name='Ana', nameAsked=True), None,
                                       [x for x in TODO if x not in ('nombre', 'u3')])):
            k = f'{W}_{lang}_{var}'
            ctx, pg, errs = await nueva(W=W, H=H, est=est, ua=ua)
            await a_pestana(pg, 'today')
            p = await piezas(pg)
            R[f'info_{k}'] = {a: (b and b['rect']) for a, b in p.items()}
            orden = ordenar(p, nombres)
            for nm, r in orden:
                R[f'ok_{"" if nm in NUEVAS else "control_"}{k}_esta_{nm}'] = r is not None
            rs = [(nm, r) for nm, r in orden if r]
            malos = [f'{a}→{b}' for (a, ra), (b, rb) in zip(rs, rs[1:]) if not ra[3] <= rb[1] + 1]
            R[f'info_{k}_fuera_de_orden'] = malos
            R[f'ok_{k}_orden'] = not malos and len(rs) == len(orden)
            if 'u3' in nombres:
                R[f'ok_{k}_u3_justo_debajo_del_pago'] = bool(p.get('u3') and p.get('pago')) and [nm for nm, _ in rs].index('u3') == [nm for nm, _ in rs].index('pago') + 1 \
                    and p['u3']['rect'][1] >= p['pago']['rect'][3] - 1
            R[f'ok_{k}_sin_cajita_de_ahorro_ni_se_va_primero'] = p.get('c3') is None and p.get('c4') is None   # v7.114 · spec 6bq.5b 2
            if var == 'todo':
                R[f'ok_{k}_sin_tarjeta_del_nombre'] = p.get('nombre') is None   # v7.65 · spec 6n.15
            ex = p.get('extra')
            R[f'ok_{k}_extra_es_fila_sin_tarjeta'] = bool(ex) and not ex['tarjeta']
            R[f'ok_{k}_extra_sin_icono'] = bool(ex) and ex['iconos'] == 0
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q01', caso)
