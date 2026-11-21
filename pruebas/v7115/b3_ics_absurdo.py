"""B3 (Revisión de la v7.115) · el archivo .ics no escribe un aviso con el mes después del año 9999 (spec 6bs.3 punto 7, 4a210d33).

Regla 12: lo escribió un agente que NO hizo el arreglo, desde el texto de 6bs.3: «Un aviso cuyo mes cae después del año 9999 no se escribe: el formato
.ics solo acepta años de 4 cifras, y con unos 3 millones de cuotas la fecha ni siquiera existe (`DTSTART:NaN…`) […] Los demás avisos del archivo no
cambian.» El aviso que cae tan lejos es el del último pago más corto (6bs.3 punto 5), que va aparte en su mes.

Estado: Tele (cuota ₡1,000 el 20, nada pagado salvo donde se dice), Refri y Visa. Hoy 11 nov 2026: el primer pago es el 20 nov (k = 0).
Lo que 6bs.3 pide de Tele, contado aquí a mano (N cuotas, la última de ₡500, en el mes k = N − 1):
  nan             saldo ₡4,000,000,500: N = 4,000,001; el último pago cae unos 333,000 años después: la fecha no existe. No se escribe.
                  Queda el aviso de siempre: 20 nov, COUNT 4,000,000, ₡1,000. (v7.114: `DTSTART:NaNNaNNaN…` y `UID:homecoming-t-NaNNaN`.)
  nan_medias      lo mismo con noviembre a medias (₡400 pagados): el aviso aparte de noviembre (₡600) SIGUE, el de siempre empieza el 20 dic con
                  COUNT 3,999,999, y el último (₡900) no se escribe.
  anio_5_cifras   saldo ₡199,999,500: N = 200,000; el último cae en junio del año 18693: la fecha existe, pero el año tiene 5 cifras. No se escribe.
                  Queda 20 nov, COUNT 199,999. (v7.114: `DTSTART:186930620…`.)
  borde_10000     saldo ₡95,678,500: N = 95,679; el último cae en enero del año 10000. No se escribe. Queda COUNT 95,678.
 CONTROLES (tienen que pasar también con la v7.114):
  borde_9999      saldo ₡95,677,500: N = 95,678; el último cae en diciembre de 9999: SÍ se escribe (`homecoming-t-999912`, 20 dic 9999, ₡500).
  normal          saldo ₡4,500: N = 5; el último (₡500) va aparte el 20 mar 2027 y el de siempre lleva COUNT 4.
Cada uno en ES y en EN. Qué se mira:
  · el archivo que BAJA («Pagos de este mes» › el botón de recordatorios, con `expect_download`) y, aparte, el de suscripción (`remindersICS(true)`);
  · ninguno trae `NaN`; todo `DTSTART` es `DTSTART:` + 8 cifras de una fecha que existe + `T` + la hora; todo `UID` es `homecoming-<id>[-AAAAMM]@homecoming.app`;
    cada BEGIN tiene su END;
  · los avisos de Tele en el archivo son exactamente los de arriba (UID, DTSTART, COUNT, el monto en `rem_desc`, dos alarmas);
  · «los demás avisos no cambian»: los de Refri, Visa y el del día de pago son iguales, renglón por renglón (sin `DTSTAMP`), a los del archivo que baja
    con Tele en ₡5,000 (5 cuotas iguales);
  · la suscripción: un solo aviso de Tele con COUNT = N, sin monto (6bs.3: «no se parte»).
Cómo se ve fallar (medido el 12 nov, 12 casos): con la v7.114 (/tmp/claude-0/w7114int, 7cb5675d) y con un mutante de la v7.115 sin el `if` del año 9999 fallan los 8 de `nan`,
`nan_medias`, `anio_5_cifras` y `borde_10000` (DTSTART, UID y los avisos de Tele; los de `nan`, además, por `NaN`); pasan los 4 controles. Con la v7.115 pasan los 12.
Usa assert (correr_casos). SOLO=caso corre uno. Reloj fijo. Solo Chromium; no comprobado en iPhone ni en un calendario de verdad.
"""
import asyncio, datetime, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7114', 'p006')); sys.path.insert(0, os.path.join(AQUI, '..', 'v7114'))
from _p006 import *  # noqa: F401,F403
import n3n5 as N  # noqa: E402

HOY, YM0, DIA, CUOTA = '2026-11-11', (2026, 11), 20, 1000


def mes_k(k):
    """(año, mes) k meses después de noviembre de 2026."""
    t = YM0[0] * 12 + YM0[1] - 1 + k
    return t // 12, t % 12 + 1


def esperados(saldo, p0=0):
    """Los avisos de Tele que 6bs.3 pide en el archivo: [(uid, DTSTART de 8 cifras, COUNT o None, monto en colones)] en el orden del archivo, y N.
    Punto 1: el mes a medias va aparte. Punto 2: los demás, en el aviso de siempre. Punto 5: el último más corto va aparte y el COUNT baja en 1.
    Punto 7: el aparte no se escribe si su mes cae después del año 9999."""
    out, k, resto = [], 0, saldo
    if p0:
        out.append(('homecoming-t-%04d%02d@homecoming.app' % YM0, '%04d%02d%02d' % (YM0 + (DIA,)), None, CUOTA - p0)); resto -= CUOTA - p0; k = 1
    n, corto = -(-resto // CUOTA), resto % CUOTA
    y, m = mes_k(k)
    out.append(('homecoming-t@homecoming.app', '%04d%02d%02d' % (y, m, DIA), n - (1 if corto else 0), CUOTA))
    if corto:
        y, m = mes_k(k + n - 1)
        if y <= 9999:
            out.append(('homecoming-t-%04d%02d@homecoming.app' % (y, m), '%04d%02d%02d' % (y, m, DIA), None, corto))
    return out, n + (1 if p0 else 0)


# lo que la cabecera dice de cada estado, contra la cuenta de arriba
assert esperados(4000000500) == ([('homecoming-t@homecoming.app', '20261120', 4000000, 1000)], 4000001)
assert esperados(4000000500, 400) == ([('homecoming-t-202611@homecoming.app', '20261120', None, 600), ('homecoming-t@homecoming.app', '20261220', 3999999, 1000)], 4000001)
assert esperados(199999500) == ([('homecoming-t@homecoming.app', '20261120', 199999, 1000)], 200000) and mes_k(199999) == (18693, 6)
assert esperados(95678500) == ([('homecoming-t@homecoming.app', '20261120', 95678, 1000)], 95679) and mes_k(95678) == (10000, 1)
assert esperados(95677500)[0][1] == ('homecoming-t-999912@homecoming.app', '99991220', None, 500)
assert esperados(4500)[0] == [('homecoming-t@homecoming.app', '20261120', 4, 1000), ('homecoming-t-202703@homecoming.app', '20270320', None, 500)]

ESTADOS = {'nan': (4000000500, 0, False), 'nan_medias': (4000000500, 400, False), 'anio_5_cifras': (199999500, 0, False), 'borde_10000': (95678500, 0, False),
           'borde_9999': (95677500, 0, True), 'normal': (4500, 0, True)}          # (saldo, pagado en noviembre, es control)


def estado_de(lang, saldo, p0=0):
    return N.base(lang, N.tele(saldo, CUOTA, DIA), [pago_mes('n1', 't', '2026-11-03', p0)] if p0 else [])


def avisos(ics):
    """Los VEVENT de un .ics, crudos: [{uid, dtstart, rrule, count, desc, alarmas, renglones (sin DTSTAMP)}]. No supone que las fechas estén bien."""
    plano = re.sub(r'\r\n[ \t]', '', ics or '')
    quita = lambda t: re.sub(r'\\([,;\\])', r'\1', (t or '').replace('\\n', '\n'))
    out = []
    for ev in plano.split('BEGIN:VEVENT')[1:]:
        ev = ev.split('END:VEVENT')[0]
        L = [x for x in ev.split('\r\n') if x]
        uno = lambda p: next((x[len(p):] for x in L if x.startswith(p)), None)
        cuerpo = ev.split('BEGIN:VALARM')[0]
        de = re.search(r'\r\nDESCRIPTION:([^\r\n]*)', cuerpo)
        rr = uno('RRULE:')
        cn = re.search(r'COUNT=(\d+)', rr or '')
        out.append({'uid': uno('UID:'), 'dtstart': uno('DTSTART:'), 'rrule': rr, 'count': int(cn.group(1)) if cn else None, 'desc': quita(de.group(1)) if de else None,
                    'alarmas': ev.count('BEGIN:VALARM'), 'renglones': [x for x in L if not x.startswith('DTSTAMP:')]})
    return out


def forma(ics):
    """Lo que tiene que cumplir cualquier .ics de la app: sin NaN, DTSTART de 8 cifras con una fecha que existe, UID bien hecho, BEGIN y END parejos."""
    plano = re.sub(r'\r\n[ \t]', '', ics or '')
    R, ren = {}, plano.split('\r\n')
    ds = [x for x in ren if x.startswith('DTSTART')]
    us = [x for x in ren if x.startswith('UID')]
    mal_ds = []
    for x in ds:
        m = re.fullmatch(r'DTSTART:(\d{4})(\d{2})(\d{2})T\d{6}', x)
        try:
            ok = bool(m) and bool(datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError:
            ok = False
        if not ok:
            mal_ds.append(x[:60])
    mal_us = [x[:80] for x in us if not re.fullmatch(r'UID:homecoming-[A-Za-z0-9_]+(-\d{6})?@homecoming\.app', x)]
    R['sin_NaN'] = 'NaN' not in plano and 'undefined' not in plano and 'Invalid' not in plano
    R['DTSTART_de_8_cifras'] = len(ds) > 0 and not mal_ds
    R['UID_bien_hechos'] = len(us) == len(ds) and not mal_us
    R['bien_formado'] = plano.startswith('BEGIN:VCALENDAR') and plano.rstrip('\r\n').endswith('END:VCALENDAR') and plano.count('BEGIN:VEVENT') == plano.count('END:VEVENT') == len(ds) \
        and plano.count('BEGIN:VALARM') == plano.count('END:VALARM')
    return R, {'DTSTART_malos': mal_ds, 'UID_malos': mal_us}


async def bajar(pg):
    """El archivo que baja: «Pagos de este mes» › el botón de recordatorios."""
    await cerrar_hoja(pg)
    await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
    async with pg.expect_download(timeout=8000) as dl:
        await pg.locator('#sheet [data-action=reminders]').first.click()
    with open(await (await dl.value).path(), encoding='utf-8', newline='') as fh:
        txt = fh.read()
    await cerrar_hoja(pg)
    return txt


def caso(nombre, lang):
    saldo, p0, _ctrl = ESTADOS[nombre]

    async def f(nueva):
        R = {}
        ctx, pg, errs = await abrir(nueva, estado_de(lang, saldo, p0), HOY)
        ctx0, pg0, errs0 = await abrir(nueva, estado_de(lang, 5000), HOY)          # el mismo teléfono con Tele en 5 cuotas iguales: de aquí salen «los demás avisos»
        try:
            (rem_desc,) = await textos_app(pg, 'rem_desc')
            arch, sub, ref = await bajar(pg), await pg.evaluate("()=>remindersICS(true)"), await bajar(pg0)
            esp, n = esperados(saldo, p0)
            for quien, x in (('archivo', arch), ('suscripcion', sub)):
                fo, malos = forma(x)
                for k, v in fo.items():
                    R[f'ok_{quien}_{k}'] = v
                if any(malos.values()):
                    R[f'dif_{quien}'] = malos
            A, S_, B = avisos(arch), avisos(sub), avisos(ref)
            tele = [a for a in A if (a['uid'] or '').startswith('homecoming-t')]
            R['info_avisos_de_Tele'] = [(a['uid'], a['dtstart'], a['rrule'], a['desc']) for a in tele]
            R['info_spec'] = esp
            leidos = [(a['uid'], (a['dtstart'] or '')[:-7] if (a['dtstart'] or '').endswith('T090000') else a['dtstart'], a['count'], a['desc']) for a in tele]
            R['ok_los_avisos_de_Tele_son_los_del_spec'] = leidos == [(u, d, c, N.pon(rem_desc, amount=money(x))) for u, d, c, x in esp]
            R['ok_aparte_sin_RRULE_y_el_de_siempre_con_RRULE'] = all((a['rrule'] is None) == (a['uid'] != 'homecoming-t@homecoming.app') for a in tele) and \
                sum(1 for a in tele if a['rrule']) == 1
            R['ok_dos_alarmas_cada_uno'] = bool(tele) and all(a['alarmas'] == 2 for a in tele)
            # los demás avisos del archivo no cambian
            otros = [a['renglones'] for a in A if not (a['uid'] or '').startswith('homecoming-t')]
            otros0 = [a['renglones'] for a in B if not (a['uid'] or '').startswith('homecoming-t')]
            R['info_los_demas'] = [a['uid'] for a in A if not (a['uid'] or '').startswith('homecoming-t')]
            R['ok_los_demas_avisos_siguen'] = R['info_los_demas'] == ['homecoming-r@homecoming.app', 'homecoming-v@homecoming.app', 'homecoming-payday@homecoming.app']
            R['ok_los_demas_avisos_no_cambian'] = len(otros0) == 3 and otros == otros0
            # la suscripción no se parte
            ts = [a for a in S_ if (a['uid'] or '').startswith('homecoming-t')]
            R['info_suscripcion_Tele'] = [(a['uid'], a['dtstart'], a['rrule']) for a in ts]
            R['ok_suscripcion_un_aviso_con_COUNT_N'] = [(a['uid'], a['dtstart'], a['count']) for a in ts] == [('homecoming-t@homecoming.app', '%04d%02d%02dT090000' % (YM0 + (DIA,)), n)]
            R['ok_suscripcion_sin_monto'] = '₡' not in sub
            R['errores'] = sin_errores(errs) + sin_errores(errs0)
        finally:
            await ctx.close(); await ctx0.close()
        return R
    return f


CASOS = [(f'{_n}_{_l}', caso(_n, _l)) for _n in ESTADOS for _l in ('es', 'en')]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'b3_ics_absurdo'))
