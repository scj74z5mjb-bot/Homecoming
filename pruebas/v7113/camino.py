"""v7113/camino.py · spec 6bl.2 (v7.113, K063; Wilmer eligió «Hacia abajo, como cada deuda», 10 nov 02:20:20Z): «Cuánto del camino llevás» se
redondea HACIA ABAJO, igual en los tres lugares donde se muestra, y el «{pct}% pagado» de cada deuda en Deudas usa la misma cuenta exacta.

Regla (del spec; la referencia está escrita aquí con fracciones exactas, sin números de coma flotante):
  deuda de partida = suma de saldos de hoy + capital ya pagado (suma de «total − intereses − póliza» de todos los pagos);
  sin deuda de partida: 0;  si queda alguna deuda con saldo > ₡0.005: mín(99, piso(pagado × 100 ÷ partida));  si no queda ninguna: 100.
  Por deuda (Deudas, «{pct}% pagado»): saldo ≤ ₡0.005 → 100; si no, mín(99, piso(pagado de esa deuda × 100 ÷ (pagado + saldo))).
Lugares que se comparan con la referencia (el número y el ancho de la barra, que usa ese mismo entero):
  hoy      la cajita «Cuánto del camino llevás» de Hoy (#wayMini). Solo sale si no hay «Se va primero»: para forzarlo, cada deuda lleva
           mínimo ₡1 con tasa 36 % y el plan no termina nunca (así hoyFirst cae en la cajita del camino). Si en un caso no sale, se anota
           «hoy: no sale» y no cuenta.
  progreso la fila «Cuánto del camino llevás» de Progreso (su número y el ancho de su barra, data-w);
  hoja     la hoja de esa fila (shWay): «{pct}% pagado» y el ancho de su barra;
  deudas   cada deuda en Deudas: «{pct}% pagado» y el ancho de la barra de su tarjeta.

Casos (spec 6bl.2, los seis de decisiones.md más míos):
  c1  ₡301,000 de partida, ₡300,000 pagados (queda ₡1,000): 99  (v7.112: Hoy y Progreso dicen 100)
  c2  0.5 % pagado (₡500 de ₡100,000): 0
  c3  queda ₡0.004: 100 (sin saldo de más de ₡0.005)
  c4  queda ₡0.006: 99
  c5  ₡5,190,000 al 36 %, mínimo ₡100,000, pago extra ₡190,000 (saldo ₡5,000,000; 3.66 %): 3  (v7.112: 4 en Hoy, Progreso y la hoja)
  c6  ₡290 pagados de ₡1,000: 29 en la deuda y en el camino  (v7.112: Deudas dice 28)
  c7  dos deudas que juntas son ₡290 de ₡1,000 (116 de 400 y 174 de 600): 29 en el camino y en cada deuda
  c8  una deuda ya pagada (₡100,000) y otra con ₡50,000 pagados y ₡200,000 de saldo: camino 42; deudas 100 y 20
  c9  todo pagado (saldo ₡0): 100
  c10 una deuda sin ningún pago: 0
  c11 sin deudas ni pagos: 0 (la fila de Progreso, si sale; si no sale se anota)
  c12 un pago con intereses y póliza en céntimos: ₡76,858.59 − ₡29,319.83 − ₡778.76 = ₡46,760 de capital (a mano), saldo ₡70,140 → 40 % exacto (46,760 ÷ 116,900);
      la resta con coma flotante da ruido (46759.99999999999 o 46760.00000000001) y, sin pasar a céntimos enteros con Math.round, saldría 39
  c13 lo mismo con ₡45,240.77 − ₡16,343.34 − ₡347.43 = ₡28,550 de capital y saldo ₡85,650 → 25 % exacto (28,550 ÷ 114,200)
  (c12 y c13 cierran el hueco mc4 de la Revisión del 10 nov: «sin Math.round al pasar a céntimos» en pctDown tiene que hacer fallar la prueba)
Cómo se anota el pago (c5 y los demás; c12 y c13 con intereses y póliza, sin «extra»): como lo hace «Me cayó plata extra» de la app: {debt, date, total: monto, interest: 0, ins: 0, extra: true}.

Falla con la v7.112 en c1, c5 y c6 (spec). Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/camino.py          SOLO=c1,c5 python v7113/camino.py          APP=/ruta/index.html …
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, math, os, re, sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7112'))
from _k063cifras import estado, deuda, ok, correr  # noqa: E402

CERO = F('0.005')


# ---------------------------------------------------------------- la referencia (fracciones exactas)
def cap_(p):
    """Capital de un pago (debt, total[, intereses[, póliza]]) = total − intereses − póliza, con fracciones exactas (spec 6bh.3 b)."""
    return F(str(p[1])) - (F(str(p[2])) if len(p) > 2 else 0) - (F(str(p[3])) if len(p) > 3 else 0)


def ref_camino(debts, pays):
    paid = sum((cap_(p) for p in pays), F(0))
    bal = sum((F(str(d[2])) for d in debts), F(0))
    start = bal + paid
    if start <= 0:
        return 0
    if not any(F(str(d[2])) > CERO for d in debts):
        return 100
    return min(99, math.floor(paid * 100 / start))


def ref_deuda(d, pays):
    bal = F(str(d[2]))
    if not bal > CERO:
        return 100
    p = sum((cap_(x) for x in pays if x[0] == d[0]), F(0))
    tt = p + bal
    return min(99, math.floor(p * 100 / tt)) if tt > 0 else 0


# deudas: (id, nombre, saldo, apr); pagos: (id de deuda, monto). Todas con mínimo ₡1 salvo c5 (mínimo ₡100,000), para que el plan no termine.
CASOS_DATOS = {
    'c1': ([('A', 'Tarjeta', 1000, 36)], [('A', 300000)]),
    'c2': ([('A', 'Tarjeta', 99500, 36)], [('A', 500)]),
    'c3': ([('A', 'Tarjeta', 0.004, 36)], [('A', 1000)]),     # el saldo se pone con S.debts[…].balance después de cargar (INYECTAR)
    'c4': ([('A', 'Tarjeta', 0.006, 36)], [('A', 1000)]),
    'c5': ([('A', 'Tarjeta', 5000000, 36)], [('A', 190000)]),
    'c6': ([('A', 'Tarjeta', 710, 36)], [('A', 290)]),
    'c7': ([('A', 'Tarjeta', 284, 36), ('B', 'Préstamo', 426, 36)], [('A', 116), ('B', 174)]),
    'c8': ([('A', 'Tarjeta', 0, 36), ('B', 'Préstamo', 200000, 36)], [('A', 100000), ('B', 50000)]),
    'c9': ([('A', 'Tarjeta', 0, 36)], [('A', 1000)]),
    'c10': ([('A', 'Tarjeta', 1000, 36)], []),
    'c11': ([], []),
    'c12': ([('A', 'Tarjeta', 70140, 36)], [('A', 76858.59, 29319.83, 778.76)]),
    'c13': ([('A', 'Tarjeta', 85650, 36)], [('A', 45240.77, 16343.34, 347.43)]),
}


# La app redondea los saldos al céntimo al CARGAR (un saldo de ₡0.004 o ₡0.006 guardado entra como ₡0), así que c3 y c4 se arman con ₡1 de saldo y
# el saldo de verdad se pone en memoria (S.debts[…].balance) y se redibuja. Es un estado que la app no guarda ni produce sola: no comprobado
# que la pantalla real lo alcance; el spec (6bl.2) lo nombra como borde de la cuenta.
INYECTAR = {'c3': {'A': 0.004}, 'c4': {'A': 0.006}}


def estado_c(id_, lang='es', tema='light'):
    debts, pays = CASOS_DATOS[id_]
    if id_ in INYECTAR:
        debts = [(i, n, 1, a) for (i, n, b, a) in debts]
    mn = 100000 if id_ == 'c5' else 1
    ds = [deuda(i, n, b, mn, 10, type='card' if i == 'A' else 'loan', apr=a) for (i, n, b, a) in debts]
    e = estado(ds, mn if ds else 0, lang=lang, tema=tema)
    e['payments'] = [{'id': f'p{k}', 'debt': q[0], 'date': '2026-10-10', 'total': q[1], 'interest': q[2] if len(q) > 2 else 0, 'ins': q[3] if len(q) > 3 else 0, 'extra': len(q) <= 2}
                     for k, q in enumerate(pays)]
    return e


LEER_HOY = """()=>{const N=s=>String(s==null?'':s).replace(/\\s+/g,' ').trim();const q=document.getElementById('wayMini');
 return {way:q?N(q.querySelector('.num')&&q.querySelector('.num').innerText):null,first:!!document.getElementById('firstMini')}}"""
LEER_PROG = """()=>{const N=s=>String(s==null?'':s).replace(/\\s+/g,' ').trim();const b=document.querySelector('#jarHero [data-action=way]');
 const i=b&&b.querySelector('.bar i');return {val:b&&b.querySelector('.val')?N(b.querySelector('.val').innerText):null,
   dw:i?i.getAttribute('data-w'):null,sw:i?i.style.width:null,hay:!!b}}"""
LEER_HOJA = """()=>{const N=s=>String(s==null?'':s).replace(/\\s+/g,' ').trim();const s=document.getElementById('sheetBody')||document.getElementById('sheet');
 const i=s&&s.querySelector('.bar i'),p=s&&s.querySelector('p.body');return {texto:p?N(p.innerText):null,sw:i?i.style.width:null}}"""
# v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» muestra solo la lista; se quitaron el carrusel y su barrita con «% pagado». El «{pct}% pagado» de cada
# deuda y su barrita siguen en la tarjeta de muestra de la hoja «Color de {debt}» (spec 6bp.1 regla 11): Deudas › la fila de la deuda › «Color ›».
# Antes se leían de las tarjetas del carrusel ('.dcar-card' en #view).
LEER_MUESTRA = """()=>{const N=s=>String(s==null?'':s).replace(/\\s+/g,' ').trim();const c=document.querySelector('#sheet .dc-prev .dcar-card');if(!c)return null;
 const i=c.querySelector('.dcar-bar i'),p=c.querySelector('.dcar-pct');return {pct:p?N(p.innerText):null,sw:i?i.style.width:null}}"""
SIN_CARRUSEL = "()=>!!document.querySelector('#view #dList')&&!document.querySelector('#view #dcar,#view .dcar-card,#view .dcar-pct,#view [data-action=dmode]')"


async def leer_deudas(pg, ids):
    """{id: {pct, sw}} leído en la tarjeta de muestra de «Color de {debt}» de cada deuda (None si su fila o «Color ›» no están)."""
    out = {}
    for i in ids:
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(250)
        f = pg.locator(f'#view #dList .row-btn[data-action=dhist][data-id="{i}"]')
        if not await f.count():
            continue
        await f.first.click(); await pg.wait_for_timeout(600)
        c = pg.locator('#sheet [data-action=dcol]')
        if not await c.count():
            continue
        await c.first.click(); await pg.wait_for_timeout(600)
        m = await pg.evaluate(LEER_MUESTRA)
        if m is not None:
            out[i] = m
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(250)
    return out


def entero(txt):
    m = re.search(r'(\d+)\s*%', txt or '')
    return int(m.group(1)) if m else None


def ancho(w):
    m = re.search(r'([\d.]+)\s*%', w or '')
    return float(m.group(1)) if m else None


async def un_caso(N, R, id_, lang='es', tema='light', W=390, H=844):
    debts, pays = CASOS_DATOS[id_]
    esp = ref_camino(debts, pays)
    pg = await N.abrir(estado_c(id_, lang, tema), W=W, H=H, caso=id_)
    k = f'{id_}_{lang}_{tema}_{W}'
    if id_ in INYECTAR:
        await pg.evaluate("m=>{for(const d of S.debts)if(m[d.id]!==undefined)d.balance=m[d.id];render()}", INYECTAR[id_])
        await pg.wait_for_timeout(300)
    vistos = {'esperado': esp}
    sufijo = '% pagado' if lang == 'es' else '% paid'

    def cmp(nombre, valor, esperado, extra=None):
        vistos[nombre] = valor
        ok(R, f'{k}_{nombre}', valor == esperado, {'visto': valor, 'esperado': esperado, **(extra or {})})

    # Hoy
    await pg.locator('#nav [data-tab=today]').first.click(); await pg.wait_for_timeout(450)
    h = await pg.evaluate(LEER_HOY)
    # v7.114 · spec 6bq.5b 2 (M2): Hoy con 2 cajitas; se quitaron «Se va primero» y «Tu camino» (#firstMini, #wayMini), que siguen en Progreso
    ok(R, f'{k}_hoy_sin_tu_camino_6bq5b', h['way'] is None and not h['first'], h)
    if h['way'] is not None:
        cmp('hoy', entero(h['way']), esp)
    else:
        vistos['hoy'] = 'no sale (hay «Se va primero» o no hay deudas)'
    # Progreso: fila y barra
    await pg.locator('#nav [data-tab=progress]').first.click(); await pg.wait_for_timeout(600)
    p = await pg.evaluate(LEER_PROG)
    if p['hay']:
        cmp('progreso_num', entero(p['val']), esp)
        cmp('progreso_barra', ancho(p['dw'] or p['sw']), float(esp), {'data-w': p['dw'], 'style': p['sw']})
        await pg.locator('#jarHero [data-action=way]').click(); await pg.wait_for_timeout(700)
        j = await pg.evaluate(LEER_HOJA)
        cmp('hoja_num', entero(j['texto']), esp, {'texto': (j['texto'] or '')[:120]})
        cmp('hoja_barra', ancho(j['sw']), float(esp), {'style': j['sw']})
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(300)
    else:
        vistos['progreso'] = 'la fila no sale'
        ok(R, f'{k}_progreso_hay', id_ == 'c11', {'nota': 'la fila del camino no salió y hay deudas'})
    # Deudas
    await pg.locator('#nav [data-tab=debts]').first.click(); await pg.wait_for_timeout(600)
    ok(R, f'{k}_deudas_solo_lista_6bq5b', await pg.evaluate(SIN_CARRUSEL), {'nota': 'queda carrusel, «% pagado» o el botón del modo en Deudas (spec 6bq.5b 1)'})
    cards = await leer_deudas(pg, [d[0] for d in debts])
    vistos['deudas'] = {i: (c['pct'], c['sw']) for i, c in cards.items()}
    for d in debts:
        c = cards.get(d[0])
        e = ref_deuda(d, pays)
        ok(R, f'{k}_deuda_{d[0]}_hay', c is not None, {'cards': list(cards)})
        if c is not None:
            cmp(f'deuda_{d[0]}_num', entero(c['pct']), e, {'texto': c['pct']})
            cmp(f'deuda_{d[0]}_barra', ancho(c['sw']), float(e), {'style': c['sw']})
    R['visto_' + k] = vistos


def caso(id_, extra=()):
    async def f(N, R):
        await un_caso(N, R, id_)
        for (lang, tema, W, H) in extra:
            await un_caso(N, R, id_, lang, tema, W, H)
    return f


EXTRA = {'c12': [('en', 'dark', 320, 568)], 'c1': [('en', 'dark', 320, 568)], 'c5': [('en', 'dark', 320, 568)], 'c6': [('en', 'light', 390, 844)], 'c8': [('en', 'dark', 320, 568)]}
CASOS = [(i, caso(i, EXTRA.get(i, ()))) for i in CASOS_DATOS]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'camino'))
