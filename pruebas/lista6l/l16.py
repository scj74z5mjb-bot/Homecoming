"""l16 · D9 (spec 6l S): «Sin deudas con intereses, las horas de Hoy cuentan las compras a cuotas.»
El caso de la imagen D9: lo que te llega 750,000 (₡4,335 la hora) y solo compras a cuotas por ₡720,000. La tarjeta de las horas de Hoy dice
166 h y ₡720,000 (no «0 h · ₡0»), sin la línea «Más ₡720,000 en compras a cuotas…: no entran en estas horas.».
(b) Lo mismo con una tarjeta que ya quedó en ₡0 («si solo quedan compras a cuotas»).
(c) Lo mismo con un préstamo al 0 % de ₡100,000 (tampoco cobra intereses): 189 h y ₡820,000."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

CUOTAS = [deuda('c1', 'Celular en Gollo', 'cuotas', 360000, 40000, 5), deuda('c2', 'Refri', 'cuotas', 245000, 35000, 5),
          deuda('c3', 'Lentes', 'cuotas', 100000, 25000, 20), deuda('c4', 'Zapatos', 'cuotas', 15000, 15000, 28)]


async def horas_hoy(pg):
    await ir(pg, 'today')
    t_ = await pg.evaluate("""()=>{const c=document.getElementById('hoursCard')||[...document.querySelectorAll('#view section')].find(s=>/horas de trabajo|hours of work/i.test(s.innerText));
      return c?c.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():''}""")
    m = re.search(r'(\d[\d,]*) h\b', t_)
    return t_, (int(m.group(1).replace(',', '')) if m else None)


async def hoy_y_hoja_de_horas(pg):
    """v7.64 · spec 6m.1 f 1 y g: el monto y la línea de las compras a cuotas ya no van en la cajita de horas de Hoy. Devuelve el texto de toda la pantalla de Hoy y el de la hoja que abre la cajita
    («Lo que debés, deuda por deuda»: el total y sus horas)."""
    await ir(pg, 'today')
    hoy = await txt(pg, '#view')
    await pg.click('#hoursCard'); await esperar(pg, 900)
    h = await hoja(pg); await cerrar_hoja(pg)
    return hoy, h


async def caso(nueva):
    R = {}
    for k, debts, total, horas in (('a', CUOTAS, '₡720,000', 166),
                                   ('b', CUOTAS + [deuda('t0', 'Tarjeta BAC', 'card', 0, 15000, 10, apr=36)], '₡720,000', 166),
                                   ('c', CUOTAS + [deuda('p0', 'Préstamo de la tía', 'loan', 100000, 10000, 10, apr=0)], '₡820,000', 189)):
        ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
        await inyectar(pg, estado(debts, salary=750000, budget=125000, essentials=300000))
        t_, h = await horas_hoy(pg)
        R[f'{k}_tarjeta_horas'] = t_
        R[f'ok_{k}_horas_{horas}'] = h == horas
        # v7.64 · 6m.1 g: el monto «{monto} · a {hourly} la hora» (hours_sub) se fue de la cajita; el total que cuenta esas horas está en la hoja que abre (6m.1 f 1), con las mismas horas
        hoy, hj = await hoy_y_hoja_de_horas(pg)
        R[f'{k}_hoja_de_horas'] = hj[:140]
        R[f'ok_{k}_monto'] = (total + ' Debés en total ' + str(horas) + ' h de trabajo') in hj or ('Debés en total ' + total + ' ' + str(horas) + ' h de trabajo') in hj  # v8 (6v8.3): el rótulo arriba del monto
        R[f'ok_{k}_sin_linea_de_cuotas'] = 'no entran en estas horas' not in hoy   # la línea (hours_cuo) tampoco está: se busca en toda la pantalla de Hoy, no solo en la cajita
        R[f'errores_{k}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('l16', caso)
