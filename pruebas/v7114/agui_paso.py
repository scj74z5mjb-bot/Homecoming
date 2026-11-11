"""agui_paso · v7.114 · spec 6bn.3 (R2-08): tocar el paso «Tu aguinaldo» ya no cuenta el monto del año pasado como de este año.

Estado: 1 dic 2026 (reloj fijo), aguinaldo ₡500,000 anotado con año 2025 (S.aguiYear=2025), con todo lo demás de «Próximos pasos» resuelto (plan, lo básico,
ahorro, gastos del año descartados, sin tasa desconocida) para que «Tu aguinaldo» sea el paso que se ve en Hoy (6f: del 1 nov al 20 dic). Una deuda al día.
Se toca el paso en la pantalla (#stepsCard [data-step=agui] > button, el mismo `data-action="agui-step"`) y se mira:
  (a) se abre «Lo que te llega al mes» en «Cambiar» con el campo «Monto del aguinaldo» (#sAgui) VACÍO (el monto es de otro año: 6o.2);
  (b) salir con «Atrás» sin guardar deja S.aguiYear en 2025, la hoja dice «—» en «Aguinaldo», no hay «Con tu aguinaldo, te sugiero», y al cerrar la hoja
      el paso «Tu aguinaldo» sigue en Hoy;
  (c) volver a tocar el paso, escribir ₡600,000 y guardar: S.aguiYear pasa a 2026, la fila dice ₡600,000 y el paso se va de Hoy.
Control: con el aguinaldo ya de 2026 el paso no sale (el paso se va solo si se guardó este año).
Las expectativas vienen del spec 6bn.3, no del JS de la app. Falla con la v7.113 en (a) y (b): el toque marca 2026 y el campo trae ₡500,000.
Usa assert; imprime un JSON por caso; SOLO=caso. App: primer argumento o APP=.
"""
import asyncio, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar  # noqa: E402,F401
import aguinaldo as AG  # noqa: E402  (tocar_texto; su main está protegido)
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401

RELOJ = reloj_de(fecha('2026-12-01'))
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
LEE = r"""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;
  const n=x=>x.replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const runs=[...s.querySelectorAll('#ingRows .mx-run, #ingRows > *')].map(e=>n(e.innerText));
  const sa=s.querySelector('#sAgui');
  return {runs,sugerencia:!!s.querySelector('#ingSug .ing-r'),campo:sa?sa.value:null,textoHoja:n((document.getElementById('sheetBody')||s).innerText)}}"""
PASO = "()=>!!document.querySelector('#stepsCard [data-step=agui]')"
ANIO = "()=>{try{return S.aguiYear}catch(e){const r=JSON.parse(localStorage.getItem(KEY)||'{}');return r.aguiYear}}"


def est(agui, anio):
    return estado([deuda('t', 'Tarjeta', 'card', 300000, 20000, 10, apr=30)], salary=1200000, essentials=400000, budget=60000, method='snowball', payday=30,
                  hours=173, fund={'balance': 100000, 'monthly': 0}, yearly=[], dismissed={'yearly': True}, aguinaldo=agui, aguiYear=anio,
                  lang='es', theme='light', cur='₡', name='Ana', tips=TIPS, toured=True)


def fila_agui(lee):
    return next((r for r in (lee['runs'] if lee else []) if r.startswith('Aguinaldo')), None)


async def caso_paso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)
    await poner(pg, est(500000, 2025), espera=400)
    await a_pestana(pg, 'today'); await esperar(pg, 300)
    R['ok_paso_sale_en_hoy'] = await pg.evaluate(PASO)          # control: el estado hace que el paso se vea (monto de otro año)
    R['info_anio_inicial'] = await pg.evaluate(ANIO)
    R['ok_control_anio_2025'] = R['info_anio_inicial'] == 2025
    await pg.click('#stepsCard [data-step=agui] button'); await esperar(pg, 500)
    # (a) «Cambiar» con el campo del aguinaldo vacío
    lee = await pg.evaluate(LEE)
    R['info_a_campo'] = lee and lee['campo']
    R['ok_a_abre_cambiar_con_campo_vacio'] = bool(lee) and lee['campo'] == ''
    # (b) «Atrás» sin guardar
    await pg.click('#sheet [data-action=ing-back]'); await esperar(pg, 500)
    if await pg.query_selector('#ask.open, .ask.open, [data-action=ask-yes]'):   # por si pregunta «¿Salir sin guardar?»: no debería, no se escribió nada
        R['info_b_pregunto_salir'] = True
    lee = await pg.evaluate(LEE)
    R['info_b_filas'] = lee and lee['runs']; R['info_b_sugerencia'] = lee and lee['sugerencia']
    R['info_b_anio'] = await pg.evaluate(ANIO)
    R['ok_b_anio_sigue_2025'] = R['info_b_anio'] == 2025
    R['ok_b_fila_aguinaldo_guion'] = bool(lee) and fila_agui(lee) is not None and fila_agui(lee).endswith('—')   # «Aguinaldo llega en diciembre —»
    R['ok_b_sin_sugerencia'] = bool(lee) and not lee['sugerencia'] and 'Con tu aguinaldo' not in lee['textoHoja']
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 400)
    await a_pestana(pg, 'today'); await esperar(pg, 300)
    R['ok_b_paso_sigue_en_hoy'] = await pg.evaluate(PASO)
    # (c) volver, escribir ₡600,000 y guardar
    if await pg.query_selector('#stepsCard [data-step=agui] button'):
        await pg.click('#stepsCard [data-step=agui] button'); await esperar(pg, 500)
    else:   # el paso ya no está (falla (b)): se llega a «Cambiar» por Tu plata para que (c) mida igual lo que guarda
        await a_pestana(pg, 'savings'); await esperar(pg, 300)
        assert await AG.tocar_texto(pg, 'Te llega al mes', 'empieza', 'view', 800)
        await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)
    await pg.fill('#sAgui', '600000'); await esperar(pg, 200)
    await pg.click('#sheet [data-action=ing-save]'); await esperar(pg, 600)
    lee = await pg.evaluate(LEE)
    R['info_c_filas'] = lee and lee['runs']; R['info_c_anio'] = await pg.evaluate(ANIO)
    R['ok_c_anio_2026'] = R['info_c_anio'] == 2026
    R['ok_c_fila_600000'] = bool(lee) and fila_agui(lee) is not None and '₡600,000' in fila_agui(lee)
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 400)
    await a_pestana(pg, 'today'); await esperar(pg, 300)
    R['ok_c_paso_se_va'] = not await pg.evaluate(PASO)
    R['errores'] = errs; await ctx.close()
    return R


async def caso_control_2026(nueva):
    """Control: con el aguinaldo anotado este año el paso no sale (si saliera, el caso de arriba no mediría nada)."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)
    await poner(pg, est(500000, 2026), espera=400)
    await a_pestana(pg, 'today'); await esperar(pg, 300)
    R['ok_sin_paso_con_2026'] = not await pg.evaluate(PASO)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('paso', caso_paso), ('control_2026', caso_control_2026)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'agui_paso v7.114'))
