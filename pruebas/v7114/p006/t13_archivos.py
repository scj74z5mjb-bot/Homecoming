"""t13 · 6bo.13 punto 13 · ARCHIVOS RAROS (6bo.7 regla 7, 6bo.10 «Restaurar un archivo» y «Dos teléfonos»).

Lo que llega de un archivo (`okFile`, `cleanPays`): `mes` vale solo si es `AAAA-MM` y es el mes SIGUIENTE al de su fecha. Si no, se borra y el pago cuenta por su fecha. NUNCA rechaza el archivo.
Casos con un pago de la Visa del 30 oct (fecha 2026-10-30):
  mes_mal   · `mes` = «2026-1», «basura», 2026 (número), «2025-11» (de otro año), «2026-12» (dos meses después), «2026-10» (el mismo mes), «2026-13», {}, [] → el archivo entra, a ningún pago le queda `mes`
              y la Visa cuenta como pagada en octubre (por su fecha).
  mes_bien  · «2026-11» con fecha 30 oct se queda; «2027-01» con fecha 31 dic 2026 se queda (cambio de año); «2026-12» con fecha 31 dic 2026 (mes mal para esa fecha) se borra.
  nudge     · las fechas de `S.nudge` de este teléfono se quedan (U3 3A): el archivo con otra marca (`yp`), `ypR`, `ypP`, `ypS` no las cambia; `S.diaOk` sí viaja (6bo.10 «Dos teléfonos»).
  ctrl_entra · CONTROL (no depende de P006): un archivo con `mes` raro y todo lo demás bien se restaura (no se rechaza): las deudas y los pagos quedan.
Mutantes: rechazar el archivo con un `mes` raro (`mes_mal` y `ctrl_entra` fallan en «entra»); dejar `mes` sin validar (`mes_mal`); validar solo el formato y no que sea el mes siguiente («2026-12»,
«2025-11» se quedan); restaurar la marca del archivo (`nudge`).
"""
import asyncio, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def base(**k):
    pagos = [pago_mes('o1', 'p', '2026-10-10'), pago_mes('o3', 'c', '2026-10-25')]
    return est(D3(), pagos, payday=30, **k)


async def restaurar(pg, archivo):
    """Restaura un archivo como una persona: «Restaurar» (el `input` oculto) y «Restaurar» en la pregunta."""
    await pg.set_input_files('#restoreFile', archivo)
    await esperar(pg, 600)
    yes = pg.locator('[data-action=confirm-yes]')
    if await yes.count() and await yes.first.is_visible():
        await yes.first.click()
    await esperar(pg, 1000)


def escribir(d):
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
    json.dump(d, f, ensure_ascii=False)
    f.close()
    return f.name


async def mes_mal(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    s = await estado_guardado(pg)
    malos = ['2026-1', 'basura', 2026, '2025-11', '2026-12', '2026-10', '2026-13', {}, []]
    s['payments'] = [pago_mes(f'm{i}', 'v', '2026-10-30', 500000, mes=v) for i, v in enumerate(malos)] + s['payments']
    arch = escribir(s)
    await restaurar(pg, arch)
    s2 = await estado_app(pg)
    R['ok_el_archivo_entra'] = len(s2['payments']) == len(s['payments']) and len(s2['debts']) == 3
    R['ok_a_ningun_pago_le_queda_mes'] = all(('mes' not in p) for p in s2['payments'])
    R['info_mes_que_quedo'] = [(p['id'], p.get('mes')) for p in s2['payments'] if 'mes' in p]
    fh = await filas_mes_de_hoy(pg)
    v = [r for r in fh if r['id'] == 'v']
    R['ok_la_visa_cuenta_en_octubre_por_su_fecha'] = bool(v) and v[0]['done']
    R['errores'] = sin_errores(errs)
    await ctx.close()
    os.unlink(arch)
    return R


async def mes_bien(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    s = await estado_guardado(pg)
    s['payments'] = [pago_mes('b1', 'v', '2026-10-30', 30000, mes='2026-11'), pago_mes('b2', 'p', '2026-12-31', 30000, mes='2027-01'),
                     pago_mes('b3', 'c', '2026-12-31', 30000, mes='2026-12')] + s['payments']
    arch = escribir(s)
    await restaurar(pg, arch)
    s2 = await estado_app(pg)
    por_id = {p['id']: p for p in s2['payments']}
    R['ok_el_archivo_entra'] = len(s2['payments']) == len(s['payments'])
    R['ok_2026_11_con_fecha_30_oct_se_queda'] = por_id.get('b1', {}).get('mes') == '2026-11'
    R['ok_2027_01_con_fecha_31_dic_se_queda'] = por_id.get('b2', {}).get('mes') == '2027-01'
    R['ok_2026_12_con_fecha_31_dic_se_borra'] = 'mes' not in por_id.get('b3', {'mes': 1})
    for p in s['payments'][:3]:
        R[f'ok_ref_{p["id"]}'] = REF.mes_de_archivo(p['date'], p.get('mes')) == por_id.get(p['id'], {}).get('mes')
    R['errores'] = sin_errores(errs)
    await ctx.close()
    os.unlink(arch)
    return R


async def nudge_no_entra(nueva):
    e = base(nudge={'yp': '2026-11-30', 'ypR': '2026-11-02', 'ypP': '2026-11-30', 'ypS': '2026-10-30'})
    e.pop('diaOk', None)
    ctx, pg, errs = await abrir(nueva, e, '2026-10-30')
    R = {}
    s = await estado_guardado(pg)
    propio = dict(s.get('nudge') or {})
    s['nudge'] = {'yp': '2027-03-01', 'ypR': '2027-03-04', 'ypP': '2027-03-30', 'ypS': '2027-03-02', 'k36': '2027-03-01'}
    s['diaOk'] = True
    arch = escribir(s)
    await restaurar(pg, arch)
    s2 = await estado_app(pg)
    n2 = s2.get('nudge') or {}
    R['ok_la_marca_de_este_telefono_se_queda'] = all(n2.get(k) == propio.get(k) for k in ('yp', 'ypR', 'ypP', 'ypS')) and bool(propio.get('yp'))
    R['ok_diaOk_viaja_en_el_archivo'] = s2.get('diaOk') is True
    R['errores'] = sin_errores(errs)
    await ctx.close()
    os.unlink(arch)
    return R


async def ctrl_entra(nueva):
    ctx, pg, errs = await abrir(nueva, base(), '2026-10-30')
    R = {}
    s = await estado_guardado(pg)
    s['payments'] = [pago_mes('m0', 'v', '2026-10-30', 30000, mes='basura')] + s['payments']
    arch = escribir(s)
    await restaurar(pg, arch)
    s2 = await estado_app(pg)
    R['ok_ctrl_el_archivo_entra'] = len(s2['payments']) == len(s['payments']) and len(s2['debts']) == 3 and any(p['id'] == 'm0' for p in s2['payments'])
    R['errores'] = sin_errores(errs)
    await ctx.close()
    os.unlink(arch)
    return R


CASOS = [('mes_mal', mes_mal), ('mes_bien', mes_bien), ('nudge_no_entra', nudge_no_entra), ('ctrl_entra', ctrl_entra)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't13_archivos'))
