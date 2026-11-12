"""agui_primero · v7.114 · spec 6bn.8 b (Wilmer, 11 nov 14:30:34Z: «q»), que reemplaza a 6bn.8 («C», 01:50:16Z, «el aguinaldo va primero»): del 1 de noviembre al
20 de diciembre, sin el monto de este año, el paso «Tu aguinaldo» va después de los pasos urgentes («Tu pago no cubre los intereses» y «Armá tu plan») y antes de todos
los demás; el contador «{done} de {total}» no cambia. Hoy muestra el primer paso y, si ese no es el del aguinaldo, también el del aguinaldo debajo (01 y 02).
Esta prueba mide sobre todo el caso SIN paso urgente, que se ve igual que con 6bn.8 (el aguinaldo primero y solo), más un caso con paso urgente (e). El detalle de
6bn.8 b (recién llegado, las dos cosas, números, 320 px, el toque) lo mide v7114/agui_q.py.

Estado: una deuda al día con su plan, SIN gastos básicos y SIN ahorro (quedan pendientes «Anotá lo básico» y «Empezá tu ahorro»: el otro paso que antes tapaba al del
aguinaldo), gastos del año descartados, aguinaldo en 0. El paso se mira en la pantalla (#stepsCard [data-step]); el contador es el texto «.steps-count».
Casos:
  a) sin aguinaldo de este año, 1 nov, 15 nov, 1 dic, 15 dic y 20 dic: el paso que se ve en Hoy es el del aguinaldo (data-step=agui); abajo, en la lista, siguen en su orden
     (lo básico y después el ahorro). Con aguinaldo de otro año (2025) igual.
  b) fuera de fecha: 15 oct, 31 oct, 21 dic, 31 dic y 5 ene 2027: el paso que se ve es el de lo básico (ess), no el del aguinaldo.
  c) con el aguinaldo de este año guardado (₡500,000, año 2026), 15 nov y 1 dic: sale el otro paso (ess), no el del aguinaldo.
  d) el contador «{done} de {total}» es el mismo con el paso del aguinaldo y sin él (15 oct y 15 nov, mismo estado), y vale 2 de 4 (el plan y los gastos del año descartados
     cuentan; lo básico y el ahorro no): se cuenta aquí desde el estado, no de la app. En ES y EN.
  e) spec 6bn.8 b: el mismo estado con un pago que no cubre los intereses (₡3,000,000 al 36 %, ₡90,000 de intereses al mes, pago de ₡60,000), 1 nov, 15 nov y 20 dic:
     en Hoy se ven dos pasos, 01 el urgente (under) y 02 el del aguinaldo, y la lista es under, agui, ess, fund. Fuera de fecha (15 oct y 21 dic) y con el aguinaldo
     de este año guardado: un solo paso, el urgente, y la lista sin aguinaldo.
Las expectativas vienen del spec 6bn.8 y 6bn.8 b, no del JS de la app. Falla con c9643d7c en a) y en el orden, y con e9c39cbd (6bn.8: el aguinaldo primero y solo) en e). Usa assert; imprime un JSON por caso; SOLO=caso. App: primer argumento o APP=.
"""
import asyncio, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
VISTO = r"""()=>{const r=document.querySelector('#stepsCard [data-step]'),c=document.querySelector('#stepsCard .steps-count span');
  return {paso:r?r.dataset.step:null,cuantos:document.querySelectorAll('#stepsCard [data-step]').length,contador:c?c.innerText.replace(/\s+/g,' ').trim():null,
          pasos:[...document.querySelectorAll('#stepsCard [data-step]')].map(e=>e.dataset.step),nums:[...document.querySelectorAll('#stepsCard [data-step] .n')].map(e=>e.innerText.trim()),
          lista:(typeof stepsList==='function')?stepsList().map(s=>s.k):null}}"""


def est(lang, agui=0, anio=None, saldo=300000, apr=30):
    return estado([deuda('t', 'Tarjeta', 'card', saldo, 20000, 10, apr=apr)], salary=1200000, essentials=0, budget=60000, method='snowball', payday=30, hours=173,
                  fund={'balance': 0, 'monthly': 0}, yearly=[], dismissed={'yearly': True}, aguinaldo=agui, aguiYear=anio, lang=lang, theme='light', cur='₡',
                  name='Ana', tips=TIPS, toured=True)


async def ver(pg, f, e):
    await pg.clock.set_fixed_time(reloj_de(fecha(f)))
    await poner(pg, e, espera=300)
    await a_pestana(pg, 'today'); await esperar(pg, 250)
    return await pg.evaluate(VISTO)


async def caso_con_fecha(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos = {}
    obs = {}
    for f in ['2026-11-01', '2026-11-15', '2026-12-01', '2026-12-15', '2026-12-20']:
        for nm, e in (('sin_monto', est('es')), ('monto_2025', est('es', 500000, 2025))):
            v = await ver(pg, f, e)
            obs[f'{f} {nm}'] = v
            if v['paso'] != 'agui' or v['cuantos'] != 1:
                malos[f'{f} {nm}'] = f"se ve {v['paso']!r} ({v['cuantos']} pasos), debía verse 'agui'"
            if v['lista'] != ['agui', 'ess', 'fund']:
                malos[f'{f} {nm} lista'] = f"lista {v['lista']}, debía ser ['agui','ess','fund']"
    R['info_vistos'] = {k: v['paso'] for k, v in obs.items()}
    R['ok_aguinaldo_primero_del_1_nov_al_20_dic'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_fuera_de_fecha(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos, vistos = {}, {}
    for f in ['2026-10-15', '2026-10-31', '2026-12-21', '2026-12-31', '2027-01-05']:
        v = await ver(pg, f, est('es'))
        vistos[f] = v['paso']
        if v['paso'] != 'ess' or v['lista'] != ['ess', 'fund']:
            malos[f] = f"se ve {v['paso']!r}, lista {v['lista']}; debía verse 'ess' y la lista ['ess','fund']"
    R['info_vistos'] = vistos
    R['ok_fuera_de_fecha_sale_el_otro_paso'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_con_monto_de_este_anio(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos, vistos = {}, {}
    for f in ['2026-11-15', '2026-12-01']:
        v = await ver(pg, f, est('es', 500000, 2026))
        vistos[f] = v['paso']
        if v['paso'] != 'ess' or v['lista'] != ['ess', 'fund']:
            malos[f] = f"se ve {v['paso']!r}, lista {v['lista']}; debía verse 'ess'"
    R['info_vistos'] = vistos
    R['ok_con_el_monto_de_este_anio_sale_el_otro_paso'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_contador(nueva):
    R = {}
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, locale='es-CR' if L == 'es' else 'en-US', reloj=reloj_de(fecha('2026-12-05')))
        sin = await ver(pg, '2026-10-15', est(L))          # sin el paso del aguinaldo
        con = await ver(pg, '2026-11-15', est(L))          # con el paso del aguinaldo, mismo estado
        R[f'info_{L}'] = {'oct': sin['contador'], 'nov': con['contador'], 'paso_nov': con['paso']}
        R[f'ok_{L}_contador_igual'] = bool(sin['contador']) and sin['contador'] == con['contador']
        R[f'ok_{L}_contador_2_de_4'] = bool(con['contador']) and re.findall(r'\d+', con['contador']) == ['2', '4']
        R[f'ok_{L}_el_paso_de_nov_es_el_aguinaldo'] = con['paso'] == 'agui'     # si no, el contador no se midió con el paso
        R[f'errores_{L}'] = errs; await ctx.close()
    return R


async def caso_con_urgente(nueva):
    """e) spec 6bn.8 b: con un paso urgente, el urgente arriba (01) y el del aguinaldo debajo (02); fuera de fecha o con el monto de este año, el urgente solo."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos, vistos = {}, {}
    nocubre = lambda **k: est('es', saldo=3000000, apr=36, **k)     # ₡90,000 de intereses al mes contra ₡60,000 de pago
    for f in ['2026-11-01', '2026-11-15', '2026-12-20']:
        v = await ver(pg, f, nocubre())
        vistos[f] = [v['pasos'], v['nums']]
        if v['pasos'] != ['under', 'agui'] or v['nums'] != ['01', '02'] or v['lista'] != ['under', 'agui', 'ess', 'fund']:
            malos[f] = f"se ve {v['pasos']} {v['nums']}, lista {v['lista']}; debía verse ['under','agui'] 01 y 02, y la lista ['under','agui','ess','fund']"
    for nm, f, e in (('15 oct', '2026-10-15', nocubre()), ('21 dic', '2026-12-21', nocubre()), ('15 nov con monto de 2026', '2026-11-15', nocubre(agui=500000, anio=2026))):
        v = await ver(pg, f, e)
        vistos[nm] = [v['pasos'], v['nums']]
        if v['pasos'] != ['under'] or v['lista'] != ['under', 'ess', 'fund']:
            malos[nm] = f"se ve {v['pasos']}, lista {v['lista']}; debía verse ['under'] solo y la lista ['under','ess','fund']"
    R['info_vistos'] = vistos
    R['ok_urgente_arriba_y_aguinaldo_debajo'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('con_urgente', caso_con_urgente), ('con_fecha', caso_con_fecha), ('fuera_de_fecha', caso_fuera_de_fecha), ('con_monto', caso_con_monto_de_este_anio), ('contador', caso_contador)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'agui_primero v7.114'))
