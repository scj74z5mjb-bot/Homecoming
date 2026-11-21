"""v7113/k040_pagadas.py · K040 (fila de fable-cierre/decisiones.md): «Pagadas este mes ✓» de «Tu mes» (Tu plata) cuando ya no hay deudas con saldo.
La cuenta sigue la regla escrita y esta prueba la fija; el RÓTULO («Pagadas este mes») NO se toca aquí: lo decide Wilmer (tanda 3 del cierre).
v7.116 · 6bw.4 (opción 13): Wil decidió «Pagadas ✓» / «Paid ✓»; la prueba fija ese texto exacto (ROTULO) y falla con la v7.115.

La regla escrita (spec):
  · 6l R6 a / 6n.4 a / 6y.1 (línea 985 del spec): «Sin deudas con saldo dice lo pagado con «Pagadas este mes ✓»… y abre «Historial de pagos»… Si la última se
    pagó después del día de pago y antes de fin de mes, la fila sigue diciendo «este mes» hasta el siguiente día de pago: el «mes» es el período, como en el recibo.»
  · 6aj.2 punto 5 («Desde cuándo»): «el mes en que pagás la última deuda, «Tu mes» sigue con la fila «Tus deudas · Pagadas este mes ✓»… La línea [mn_free_b, «Ya no tenés
    deudas: te quedan {amount} más cada mes…»] sale desde el siguiente día de pago, cuando ya no queda nada de deudas en el mes.»
  · 6bh.2 (K065): lo pagado desde el último día de pago cuenta; «Historial de pagos» lista los pagos con su fecha real (fecha larga: «31 de octubre» / «October 31»;
    v7.51), sin importar el período.
  · 6l R: «Lo que te queda» = «Te llega al mes» − lo básico − lo de deudas − el ahorro; sin deudas con saldo, lo de deudas es lo pagado (sin «extra») en el período.

Datos: «Visa» (tarjeta) en ₡0 con un pago de ₡50,000 anotado el 31 oct 2026; salario ₡900,000, lo básico ₡400,000, sin ahorro (los de `estado()` de la lista 6l).
Día de pago 24 (el 31 oct es después del día de pago; el siguiente es el 24 nov) y, en otro caso, día de pago 30 (el 31 oct es el día después del pago; el siguiente
es el 30 nov, el mismo día del último reloj). Relojes (10:00 en Costa Rica): 31 oct, 2 nov, 20 nov y 30 nov.
Esperado por reloj (calculado aquí desde la regla, no leído de la app):
  | reloj  | día de pago 24 (período 24 oct–24 nov; el 30 nov ya es otro)       | día de pago 30 (período 30 oct–30 nov; el 30 nov ya es otro)       |
  | 31 oct | fila «Tus deudas · Pagadas este mes ✓ −₡50,000»; queda ₡450,000    | igual                                                              |
  | 2 nov  | igual                                                              | igual                                                              |
  | 20 nov | igual (la hoja dice «31 de octubre»: es la fecha real del pago)    | igual                                                              |
  | 30 nov | sin la fila; sale «Ya no tenés deudas: te quedan ₡100,000 más…»; queda ₡500,000; el pago sigue en Progreso › Historial de pagos con «31 de octubre» | igual |
En todos: la hoja de la fila es «Historial de pagos» con el pago de la Visa, ₡50,000 y la fecha larga del 31 de octubre; ES («31 de octubre») y EN («October 31»).
NOTA para quien lea: el 20 nov la fila dice «este mes» y la hoja «31 de octubre». Es lo que dice la regla escrita (el «mes» es el período), no un error de la cuenta.

Prueba de que puede fallar (copias de app/index.html con UN cambio; APPDIR=carpeta; v7.113 d3c3c650, Chromium 1243):
  | mutante | cambio (en monthParts) | resultado |
  | M1 | `since=localISO(paydays().last),now=localISO()` → `since=localISO().slice(0,8)+'01',now=localISO()` (el «mes» pasa a ser el del calendario) | falla pago24 y pago30: sin la fila el 2 y el 20 nov (ES y EN) |
  | M2 | `since=localISO(paydays().last)` → `since='2000-01-01'` (el pago nunca deja de contar) | falla pago24 y pago30: el 30 nov sigue la fila, sin la línea «Ya no tenés deudas», queda ₡450,000 |
Con la v7.113 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome ;  python v7113/k040_pagadas.py   (APPDIR=/ruta/copia; SOLO=pago24,pago30)
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k import (abrir, ir, esperar, ok, correr, async_playwright, CHROME, cifra, plata)  # noqa: E402
from _comun import deuda, estado, pago  # noqa: E402

PAGO = 50000
SAL, ESS, BUDGET = 900000, 400000, 100000
FECHA_LARGA = {'es': '31 de octubre', 'en': 'October 31'}
ROTULO = {'es': 'Pagadas ✓', 'en': 'Paid ✓'}   # v7.116 · 6bw.4 (opción 13): Wil decidió el rótulo; «Pagadas este mes ✓» / «Paid this month ✓» ya no
RELOJES = ['2026-10-31', '2026-11-02', '2026-11-20', '2026-11-30']

LEER_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const v=document.getElementById('view');
  const fila=v&&v.querySelector('[data-action=pays]');
  const mc=document.getElementById('moneyCard');
  return {fila:fila?{texto:N(fila.innerText),nombre:N((fila.querySelector('.name')||{}).childNodes&&[...fila.querySelector('.name').childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('')),
      chica:N((fila.querySelector('.name small')||{}).textContent),monto:N((fila.querySelector('.amt')||{}).textContent)}:null,
    libre:(document.getElementById('mnFree')||{}).innerText?N(document.getElementById('mnFree').innerText):null,
    queda:mc?N((mc.querySelector('.big')||{}).textContent):null,vista:N(v?v.innerText:''),
    t:{done:t('mn_o_debts_done'),debts:t('mn_o_debts'),libre:t('mn_free_b',{amount:'@@'}).split('@@')}}}"""
HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet');if(!s)return null;
  const filas=[...s.querySelectorAll('.row-btn[data-action=dhist]')].map(r=>({nombre:N((r.querySelector('.name')||{}).childNodes&&[...r.querySelector('.name').childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('')),
    fecha:N((r.querySelector('.name small')||{}).textContent),monto:N([...(r.querySelector('.amt')||{childNodes:[]}).childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(''))}));
  return {abierta:s.classList.contains('open'),texto:N(s.innerText),filas,titulo:t('history')}}"""


def esperado(payday, hoy):
    """Lo que dice la regla escrita para (día de pago, reloj): ¿sigue la fila «Pagadas este mes ✓»? El pago es del 31 oct; el período de hoy empieza en
    el último día de pago <= hoy; el pago cuenta si es de ese día en adelante (6bh.2)."""
    y, m, d = (int(x) for x in hoy.split('-'))
    L = (y, m, payday) if d >= payday else ((y, m - 1, payday) if m > 1 else (y - 1, 12, payday))
    cuenta = (2026, 10, 31) >= L
    return {'fila': cuenta, 'queda': SAL - ESS - (PAGO if cuenta else 0)}


async def uno(b, lang, payday, hoy):
    d = deuda('v', 'Visa', 'card', 0, 20000, 10)
    e = estado([d], [pago('p1', 'v', '2026-10-31', PAGO)], payday=payday, budget=BUDGET, salary=SAL, essentials=ESS, lang=lang)
    ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang, reloj=hoy + 'T10:00:00-06:00')
    await ir(pg, 'savings')
    V = await pg.evaluate(LEER_JS)
    return ctx, pg, errs, V


async def c_control(b):
    R = {}
    ok(R, 'control_pago24_31oct_2nov_20nov_cuentan_30nov_no', [esperado(24, h)['fila'] for h in RELOJES] == [True, True, True, False], [esperado(24, h) for h in RELOJES])
    ok(R, 'control_pago30_31oct_2nov_20nov_cuentan_30nov_no', [esperado(30, h)['fila'] for h in RELOJES] == [True, True, True, False], [esperado(30, h) for h in RELOJES])
    ok(R, 'control_queda_450000_o_500000', {esperado(24, h)['queda'] for h in RELOJES} == {450000, 500000})
    return R


async def caso(b, payday):
    R = {}
    for lang in ('es', 'en'):
        for hoy in RELOJES:
            pre = f'{lang}_{hoy[5:]}'
            E = esperado(payday, hoy)
            ctx, pg, errs, V = await uno(b, lang, payday, hoy)
            T = V['t']
            if E['fila']:
                f = V['fila']
                ok(R, f'{pre}_hay_fila', f is not None, V['vista'][:200])
                ok(R, f'{pre}_fila_Pagadas_este_mes_con_visto', f is not None and f['chica'] == T['done'] == ROTULO[lang], f)   # v7.116 · 6bw.4: el texto exacto, no solo el de la clave
                ok(R, f'{pre}_fila_Tus_deudas', f is not None and f['nombre'] == T['debts'], f)
                ok(R, f'{pre}_fila_menos_50000', f is not None and f['monto'] == '−' + plata(PAGO), f)
                ok(R, f'{pre}_sin_la_linea_de_ya_no_tenes_deudas', V['libre'] is None, V['libre'])
                ok(R, f'{pre}_lo_que_te_queda_450000', cifra(V['queda']) == E['queda'] == 450000, V['queda'])
                H = None
                if f is not None:
                    await pg.click('#view [data-action=pays]'); await esperar(pg, 800)
                    H = await pg.evaluate(HOJA_JS)
                ok(R, f'{pre}_hoja_abre', H is not None and H['abierta'] and H['titulo'] in H['texto'], H and H['texto'][:80])
                ok(R, f'{pre}_hoja_un_pago_Visa_31_oct_50000', H is not None and H['filas'] == [{'nombre': 'Visa', 'fecha': FECHA_LARGA[lang], 'monto': plata(PAGO)}], H and H['filas'])
            else:
                ok(R, f'{pre}_sin_la_fila_Tus_deudas', V['fila'] is None and T['done'] not in V['vista'] and ROTULO[lang] not in V['vista'], V['fila'])   # v7.116 · 6bw.4
                ok(R, f'{pre}_sale_la_linea_Ya_no_tenes_deudas_con_100000', V['libre'] is not None and V['libre'].startswith(T['libre'][0].strip()) and plata(BUDGET) in V['libre'], V['libre'])
                ok(R, f'{pre}_lo_que_te_queda_500000', cifra(V['queda']) == E['queda'] == 500000, V['queda'])
                await ir(pg, 'progress')
                bt = pg.locator('#view [data-action=pays]')
                ok(R, f'control_{pre}_progreso_tiene_el_historial', await bt.count() > 0)
                if await bt.count():
                    await bt.first.click(); await esperar(pg, 800)
                    H = await pg.evaluate(HOJA_JS)
                    ok(R, f'{pre}_el_pago_sigue_en_el_historial_con_su_fecha', H is not None and H['filas'] == [{'nombre': 'Visa', 'fecha': FECHA_LARGA[lang], 'monto': plata(PAGO)}], H and H['filas'])
            if errs:
                R.setdefault('errores_' + pre, []).extend(errs[:3])
            await ctx.close()
    return R


async def c_pago24(b):
    return await caso(b, 24)


async def c_pago30(b):
    return await caso(b, 30)


CASOS = [('control', c_control), ('pago24', c_pago24), ('pago30', c_pago30)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v7113/k040_pagadas.py (K040, spec 6y.1, 6aj.2 y 6bh.2)'))
