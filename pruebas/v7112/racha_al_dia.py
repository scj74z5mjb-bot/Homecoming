"""v7112/racha_al_dia.py · punto 5 del pedido de App (7 nov; Revisión del inventario K063, sección 1b): la racha de pagos a tiempo
(`onTimeStreak`, los logros «Al día») no tenía una prueba en verde que la mirara con un modelo propio (achtest la mira y está roja; v759 y
v764 son de otro carril y no se tocan).

Lo que dice el spec:
  · 6h: «Al día (1, 2, 3, 6 y 12 meses seguidos con todas las deudas pagadas dentro del mes)». «“Al día” cuenta meses consecutivos hacia
    atrás (incluido el actual si ya está completo) en los que cada deuda con saldo tuvo un pago del mes registrado; los pagos extra no
    cuentan como pago del mes.»
  · 6h y §9 (v7.25): lo ganado no se pierde (S.earned); aquí cada caso arranca con S.earned vacío.
  · Lo que se ve: el álbum (Progreso › «Tu álbum»): la cajita de cada logro ganado lleva el sticker; la de uno no ganado, «{have} de {need}
    meses» debajo (L32 13b-c, 6m: «sigue lo de hoy», `ach_prog_m`; el texto se copia de la v7.64, no del diccionario de hoy).
  · «cada deuda con saldo»: se lee como las deudas que hoy tienen saldo (una ya saldada no pide pagos en los meses de antes). El spec no
    dice qué pasa con una deuda que hoy está en cero y en un mes de antes tenía saldo: el caso «saldada» mira solo la lectura de arriba y
    queda anotado como lectura, no como regla escrita.
Lo esperado: la racha contada aquí, mes por mes, con los pagos que escribe la prueba; de ella, qué logros «Al día» están ganados (racha ≥ n)
y el «{have} de {need} meses» de los que no. Nada sale de funciones de la app.

Casos (SOLO=id,id), reloj miércoles 28 oct 2026 salvo «anio_nuevo» (20 ene 2027); dos deudas con saldo (Visa y Préstamo):
  tres           agosto, setiembre y octubre las dos pagadas → 3
  incompleto     octubre solo Visa (el mes de hoy no está completo: no cuenta, pero no corta) → 2
  hueco          junio, julio, setiembre y octubre las dos; agosto solo Visa → 2 (agosto corta)
  extra          setiembre: Préstamo solo con un pago extra → setiembre no cuenta → 1
  saldada        una tercera deuda ya en cero, con un pago en julio y nada después → no pide pagos: 3
  cinco, seis    junio (o mayo) a octubre → 5 y 6: el borde de ontime6 («5 de 6 meses» / ganado)
  once           diciembre 2025 a octubre 2026 → 11 (cruza el año; ontime12 «11 de 12 meses»)
  doce           noviembre 2025 a octubre 2026 → 12 (los cinco ganados)
  anio_nuevo     EN: noviembre y diciembre 2026 y enero 2027 → 3 («3 of 6 months»)
  sin_pagos      ningún pago → 0

Prueba de que puede fallar (copias de app/index.html con UN cambio, APP=copia; 7 nov 2026, v7.112 5bbf58c0, Chromium 1243):
  | mutante (en onTimeStreak o ACH)                                                    | falla                          |
  | `if(paidIn(cur,cov))streak++;` → `streak++;` (el mes de hoy cuenta siempre)         | incompleto                     |
  | sin `!p.extra` (un pago extra cuenta como pago del mes)                             | extra                          |
  | `if(paidIn(ym))streak++;else break;` → sin `else break` (un hueco no corta)         | extra, hueco                   |
  | `.every(d=>d.balance<=0||…` → `.every(d=>…` (una deuda saldada pide pagos)           | saldada                        |
  | `if(m<0){m=11;y--;}` → `if(m<0){m=11;}` (al cruzar el año no baja el año)           | once, doce, anio_nuevo         |
  | ontime6 `>=6` → `>=7`                                                               | seis                           |
  | ontime6 `>=6` → `>=5`                                                               | cinco                          |
Con la v7.112 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7112/racha_al_dia.py          APP=/ruta/copia/index.html python v7112/racha_al_dia.py          SOLO=hueco
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _k063cifras as K  # noqa: E402
from _k063cifras import (deuda, estado, norm, ok, hoja, correr)  # noqa: E402

UMBRALES = [1, 2, 3, 6, 12]
PROG = {'es': '{have} de {need} meses', 'en': '{have} of {need} months'}
BASE = [deuda('v1', 'Visa', 400000, 20000, 10, apr=30), deuda('p1', 'Préstamo', 1500000, 60000, 20, type='loan', apr=18)]


def meses(desde, hasta):
    """['2026-08', …] de desde a hasta, los dos incluidos."""
    y, m = map(int, desde.split('-')); out = []
    while f'{y:04d}-{m:02d}' <= hasta:
        out.append(f'{y:04d}-{m:02d}'); m += 1
        if m > 12:
            y, m = y + 1, 1
    return out


def pagos_de(lista):
    """lista de (debt, 'AAAA-MM', extra) → pagos (día 8, salvo que el mes sea el de hoy y el día ya haya pasado: igual el 8)."""
    out = []
    for k, (d, ym, ex) in enumerate(lista):
        p = {'id': f'x{k}', 'debt': d, 'date': f'{ym}-08', 'total': 20000, 'interest': 0, 'ins': 0}
        if ex:
            p['extra'] = True
        out.append(p)
    return out


def ambas(ms):
    return [(d, ym, False) for ym in ms for d in ('v1', 'p1')]


def racha(debts, pagos, hoy_ym):
    """6h: meses seguidos hacia atrás desde hoy; el de hoy suma solo si está completo (y si no, no corta)."""
    vivas = [d['id'] for d in debts if d['balance'] > 0]
    if not pagos or not debts:
        return 0
    def completo(ym):
        return all(any(p['debt'] == i and not p.get('extra') and p['date'].startswith(ym) for p in pagos) for i in vivas)
    y, m = map(int, hoy_ym.split('-')); n = 1 if completo(hoy_ym) else 0
    primero = min(p['date'][:7] for p in pagos)
    for _ in range(60):
        m -= 1
        if m < 1:
            y, m = y - 1, 12
        ym = f'{y:04d}-{m:02d}'
        if ym < primero or not completo(ym):
            break
        n += 1
    return n


ALBUM_JS = """()=>[...document.querySelectorAll('#sheet .ach-row')].map(r=>{const b=r.querySelector('.ach-slot');const em=r.querySelector('em');
  return {id:b?b.dataset.id:'',on:!!(b&&b.classList.contains('on')),em:em?em.textContent:''}}).filter(x=>/^ontime/.test(x.id))"""


async def un_caso(N, R, tg, lista, debts=BASE, lang='es', tema='light', W=390, reloj=None, esperada=None):
    hoy_ym = (reloj or K.RELOJ)[:7]
    pagos = pagos_de(lista)
    n = racha(debts, pagos, hoy_ym)
    ok(R, f'{tg}_modelo', esperada is None or n == esperada, {'modelo': n, 'escrita_a_mano': esperada})
    e = estado(debts, 200000, lang, tema)
    e['payments'] = pagos; e['earned'] = []
    viejo = K.RELOJ
    try:
        if reloj:
            K.RELOJ = reloj
        pg = await N.abrir(e, W, caso=tg)
    finally:
        K.RELOJ = viejo
    await hoja(pg, 'shAlbum()')
    A = {x['id']: x for x in await pg.evaluate(ALBUM_JS)}
    R[f'info_{tg}'] = {'racha_modelo': n, 'album': A}
    for u in UMBRALES:
        x = A.get(f'ontime{u}') or {}
        ok(R, f'{tg}_ontime{u}_ganado', bool(x.get('on')) == (n >= u), {'visto': x, 'racha': n})
        if n < u and u > 1:
            esp = PROG[lang].replace('{have}', str(n)).replace('{need}', str(u))
            ok(R, f'{tg}_ontime{u}_avance', norm(x.get('em')) == esp, {'visto': x.get('em'), 'esperado': esp})


async def c_tres(N, R):
    await un_caso(N, R, 'tres', ambas(meses('2026-08', '2026-10')), esperada=3)


async def c_incompleto(N, R):
    await un_caso(N, R, 'incompleto', ambas(meses('2026-08', '2026-09')) + [('v1', '2026-10', False)], esperada=2)


async def c_hueco(N, R):
    L = ambas(['2026-06', '2026-07', '2026-09', '2026-10']) + [('v1', '2026-08', False)]
    await un_caso(N, R, 'hueco', L, tema='dark', W=320, esperada=2)


async def c_extra(N, R):
    L = ambas(['2026-08', '2026-10']) + [('v1', '2026-09', False), ('p1', '2026-09', True)]
    await un_caso(N, R, 'extra', L, esperada=1)


async def c_saldada(N, R):
    D = BASE + [deuda('z0', 'Ya saldada', 0, 10000, 5, apr=24)]
    await un_caso(N, R, 'saldada', ambas(meses('2026-08', '2026-10')) + [('z0', '2026-07', False)], debts=D, esperada=3)


async def c_cinco(N, R):
    await un_caso(N, R, 'cinco', ambas(meses('2026-06', '2026-10')), esperada=5)


async def c_seis(N, R):
    await un_caso(N, R, 'seis', ambas(meses('2026-05', '2026-10')), tema='dark', esperada=6)


async def c_once(N, R):
    await un_caso(N, R, 'once', ambas(meses('2025-12', '2026-10')), esperada=11)


async def c_doce(N, R):
    await un_caso(N, R, 'doce', ambas(meses('2025-11', '2026-10')), esperada=12)


async def c_anio_nuevo(N, R):
    await un_caso(N, R, 'anio_nuevo', ambas(meses('2026-11', '2027-01')), lang='en', tema='dark', reloj='2027-01-20T10:00:00-06:00', esperada=3)


async def c_sin_pagos(N, R):
    await un_caso(N, R, 'sin_pagos', [], esperada=0)


CASOS = [('tres', c_tres), ('incompleto', c_incompleto), ('hueco', c_hueco), ('extra', c_extra), ('saldada', c_saldada), ('cinco', c_cinco),
         ('seis', c_seis), ('once', c_once),
         ('doce', c_doce), ('anio_nuevo', c_anio_nuevo), ('sin_pagos', c_sin_pagos)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'racha_al_dia'))
