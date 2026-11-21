"""bu_horas.py · v7.116, spec 6bu.2 d (116-Q5, T2): las horas que no se entienden no se guardan. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.2 d y 6bu.15 (puntos 4 y 26). Reloj fijo: 13 nov 2026,
10:00 de Costa Rica. Las horas se escriben (fill): no llevan data-amt.

Estado: S.hours = 200 al mes (unas 46 h a la semana), para que «se guarda 173» y «no cambia» se distingan.

Casos (SOLO=caso):
 Fallan con la v7.115:
  h4_ajustes   «abc», «-5» y «1e3» en Ajustes › Horas a la semana (sHrs, setSave('hrs')) → S.hours sigue en 200 y sale `hrs_range` en el toast
               («Las horas a la semana van de 1 a 112.»). La v7.115 guarda 173 con «abc» y unas 22 con «-5».
  h4_bienvenida «-5» en las horas «Otro» de la bienvenida (paso 5) → no avanza y sale `ob_h_err` en onbErr (el texto de la v7.115). La v7.115 pasa
               con 5 h. Control: «40 horas» sigue siendo 40.
 Controles (pasan con la v7.115 y con la v7.116):
  h26_validas  vacío y «0» en sHrs siguen guardando 173 (6o.3 e); «40» guarda 173; «112» guarda lo de 112 h (485) — sin aviso `hrs_range`.
 Mutante que mata el control: la v7.115 con setSave('hrs') que no guarda un campo vacío (ver el informe).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_horas.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402


def est():
    e = K.base(); e['hours'] = 200
    return e


async def guardar_horas(pg, x):
    await K.ev(pg, "()=>{closeSheet(true);shSetField('hrs')}", 450)
    await pg.fill('#sHrs', x)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=set-save]', 500)
    return await pg.evaluate("()=>S.hours"), await C.toasts(pg, t0)


async def c_h4(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    for x in ('abc', '-5', '1e3'):
        await pg.evaluate("()=>{S.hours=200;save(true)}")
        h, av = await guardar_horas(pg, x)
        C.ok(R, f'{x}_S_hours_sigue_200', h == 200, h)
        C.ok(R, f'{x}_sale_hrs_range', C.tx('hrs_range') in av, av)
    R['errores'] = errs; await ctx.close()
    return R


async def onb_horas(b, carpeta, x):
    ctx, pg, errs = await C.abrir(b, None, carpeta=carpeta)
    ob_h_err = await pg.evaluate("()=>I18N.es.ob_h_err")
    await K.onb_hasta(pg, 4)
    await pg.fill('#onbIn', '900,000')
    if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
        await pg.select_option('#onbDay', '15')
    else:
        await pg.fill('#onbDay', '15')
    await K.clic(pg, '[data-action=onb-next]', 400)
    await K.clic(pg, '[data-action=onb-hw-other]', 400)
    await pg.fill('#onbIn', x)
    await K.clic(pg, '[data-action=onb-next]', 400)
    r = await pg.evaluate("()=>({paso:onbStep,hw:onbData.hw})")
    l = await C.linea(pg, 'onbErr')
    await ctx.close()
    return r, l, ob_h_err, errs


async def c_h4_onb(b):
    R = {}
    _, _, ob_h_err, _ = await onb_horas(b, C.v115(), '40')
    R['info_ob_h_err_de_la_v7115'] = ob_h_err
    r, l, _, errs = await onb_horas(b, C.APPDIR, '-5')
    C.ok(R, 'menos_5_no_avanza', r['paso'] == 5, r)
    C.ok(R, 'menos_5_sale_ob_h_err', l == C.norm(ob_h_err), l)  # linea() pasa el texto por norm() (U+00A0 de «No sé» → espacio)
    r, l, _, errs2 = await onb_horas(b, C.APPDIR, '40 horas')
    C.ok(R, 'control_40_horas_sigue_40', r['hw'] == 40 and r['paso'] == 6, r)
    R['errores'] = errs + errs2
    return R


async def c_h26(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, est())
    for x, quiero in (('', 173), ('0', 173), ('40', 173), ('112', 485)):
        await pg.evaluate("()=>{S.hours=200;save(true)}")
        h, av = await guardar_horas(pg, x)
        k = x or 'vacio'
        C.ok(R, f'control_{k}_guarda_{quiero}', h is not None and abs(h - quiero) <= .5, h)
        C.ok(R, f'control_{k}_sin_hrs_range', C.tx('hrs_range') not in av, av)
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [('h4_ajustes', c_h4), ('h4_bienvenida', c_h4_onb), ('h26_validas', c_h26)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_horas.py (spec 6bu.2 d; 6bu.15 puntos 4 y 26)')
