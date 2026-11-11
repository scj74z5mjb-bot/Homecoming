"""aguinaldo · v7.114 · toda cifra del aguinaldo tiene una prueba que puede fallar (regla del proyecto, regla 12).

Qué se mide: lo que la app muestra del aguinaldo en la hoja «Lo que te llega al mes» (spec 6o.2): la fila «Aguinaldo» (a: este año o «—», C32),
«Cada mes» y «Día de pago» (C12, C13) y la sugerencia «A tu ahorro» / «A {deuda}» / «Para vos» (c: C15, C33, 24 A), más que el aguinaldo no mueva
Hoy ni Tu plata (C8). La app no calcula el aguinaldo: la persona escribe el monto.

La referencia está escrita APARTE, desde el texto de 6o.2 c (no desde el JS de la app), con fracciones exactas (sin decimales binarios):
    A = round(aguinaldo);  ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 1/2)));  resto = A − ahorro
    deuda = min(round(saldo de la deuda), round(resto × 7/10), lo que falta);  «Para vos» = resto − deuda;  «A {deuda}» no sale si da ₡0 (24 A).
    «lo que falta» (6bn.7, «restando»; v7.114) = saldo + interés del mes − su fila del mes, calculado AQUÍ por cuenta propia (sin leer la app): su fila es
    el mínimo más lo que le queda del pago al mes después de terminar las deudas anteriores del camino; el interés es saldo × tasa ÷ 1200. El spec dice
    «al colón» para el interés y no dice cómo se redondea lo que falta cuando tiene céntimos: se calculan las seis variantes (interés exacto o al
    colón × redondeo al más cercano, hacia abajo o hacia arriba). Si dan lo mismo, esa es la referencia; si no, el escenario del azar se descarta
    (queda sin medir) y en «especiales» basta con que la pantalla coincida con alguna variante. Sin póliza: los escenarios no las traen.
    «round» = el medio sube (la regla de money()). La deuda que se nombra (C33) es la que «Me cayó plata extra» sugiere: la primera del camino
    (bola de nieve: menor saldo; avalancha: mayor tasa) que el plan de este mes no termina (6o.2 c C33, F6): después de los mínimos, lo de más
    del pago al mes va en ese orden y una deuda que queda pagada pasa la suerte a la siguiente.

Casos (SOLO=nombre corre uno):
  azar        · 168 escenarios con semilla fija 7114: saldos, mínimos, lo básico, ahorro, aguinaldo, con y sin deudas, colones y dólares, 11 cifras,
                ES y EN, cuatro anchos, día y noche, fechas de nov y dic; cada número de la hoja contra la referencia, al colón; las tres filas suman
                el aguinaldo; la deuda nombrada es la del modelo (incluye cascada de deudas que el plan ya termina).
  fechas      · cada día del 1 al 31 de diciembre de 2026 (con aguinaldo anotado), el 10 de nov, el paso «Tu aguinaldo» de Hoy (6f: 1 nov–20 dic)
                y el cambio de año: anotado el 15 dic 2026, el 31 dic, el 1 y el 5 de enero de 2027 (C32: «—», sin sugerencia, el dato no se borra).
  diseno      · ES y EN, 320 y 440, día y noche: nada fuera de pantalla en la hoja (cerrada y con «Cambiar»), sin NaN, undefined, Infinity ni «₡-0», sin
                errores de consola; con 11 cifras, céntimos y un nombre de deuda de 40 letras (el tope al cargar).
  c8          · Hoy y Tu plata muestran los mismos montos con y sin aguinaldo (dic 15 y nov 10; colones y dólares).
  especiales  · casos del spec: los dos ejemplos de C15, céntimos con el 24 A, sin deudas, sin lo básico, ahorro lleno, C33 con Visa y Banco.
  empate_medio · (corre siempre desde 6bn.1; falla con la v7.113) montos donde round(resto × 0,7) cae justo en x,5 (resto = 45, 85, 165…): en JS
                45 × 0,7 da 31,499999999999996 y Math.round da 31; con la cuenta exacta del spec da 32. Hoy la app pierde ₡1 en «A {deuda}» y
                lo regala a «Para vos» (suman igual). Es una diferencia entre la app y la fórmula escrita del spec: decide quien lleva el spec.
Los escenarios de «azar» dejan fuera esos empates (que la app falla) y dejan los que la app resuelve bien (resto = 15, 25, 35…): así «quitar un
Math.round» sí se ve.
Usa assert; imprime un JSON por caso; SOLO=caso corre uno. Reloj fijo (pg.clock). App: primer argumento (carpeta o index.html) o APP=.
"""
import asyncio, json, math, os, random, re, sys
from fractions import Fraction as F

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import (estado, deuda, tx, poner, a_pestana, tocar_texto, texto_hoja, cerrar_hoja, abrir_ajustes, reloj_de, fecha, esperar,  # noqa: E402,F401
                   plano, cargar_ejemplo)
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos, EXTRA_INIT  # noqa: E402,F401
from _comun import FUENTE  # noqa: E402

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
N_AZAR = int(os.environ.get('N_AZAR', '168'))

# ---------------------------------------------------------------- textos del spec (6o.7), tal cual
T = {
    'es': {'brk': 'Te llega al mes', 'fila_agui': 'Aguinaldo', 'sug_h': 'Con tu aguinaldo, te sugiero', 'fund': 'A tu ahorro', 'debt': 'A {name}',
           'you': 'Para vos', 'month': 'Cada mes', 'payday': 'Día de pago', 'set_row': 'Lo que te llega al mes', 'edit': 'Cambiar'},
    'en': {'brk': 'Monthly income', 'fila_agui': 'Aguinaldo', 'sug_h': 'With your aguinaldo, I suggest', 'fund': 'To your savings', 'debt': 'To {name}',
           'you': 'For you', 'month': 'Each month', 'payday': 'Payday', 'set_row': 'What comes in each month', 'edit': 'Change'},
}


# ---------------------------------------------------------------- la referencia (exacta, desde 6o.2 c y C12/C13/C32)
def rnd(x):
    """El medio sube: floor(x + 1/2), con fracciones exactas."""
    return math.floor(F(x) + F(1, 2))


def cur_txt(cur, n):
    return cur + f'{rnd(n):,}'


def ref_sug(agu, ess, fund, saldo, fal=None):
    """6o.2 c, C15 y 6bn.7. Entradas en fracciones exactas. saldo=None: sin deuda a la que ir. fal: lo que falta (entero) o None sin tope. Devuelve (ahorro, deuda, vos)."""
    A = rnd(agu)
    ah = rnd(min(max(F(0), 3 * F(ess) - F(fund)), F(rnd(F(A) * F(1, 2)))))
    resto = A - ah
    de = 0 if saldo is None else min(rnd(saldo), rnd(F(resto) * F(7, 10)), *([] if fal is None else [fal]))
    return ah, de, resto - de


def ref_float(agu, ess, fund, saldo, fal=None):
    """Lo mismo con decimales binarios, solo para saber si un escenario cae en un empate que la aritmética de JS resuelve distinto (ver empate_medio)."""
    fl = lambda x: math.floor(x + .5)
    A = fl(float(agu)); ah = fl(min(max(0, float(ess) * 3 - float(fund)), fl(A * .5))); resto = A - ah
    de = 0 if saldo is None else min(fl(float(saldo)), fl(resto * .7), *([] if fal is None else [fal]))
    return ah, de, resto - de


def nombrada(debts, budget, method):
    """C33: la deuda que sugiere «Me cayó plata extra»: la primera del camino que el plan de este mes no termina. debts = [(id, name, cents bal, cents min,
    apr)], budget en céntimos. None si no hay; 'dudosa' si el modelo no es seguro (saldo muy cerca de lo que se paga: lo decide el interés)."""
    live = [d for d in debts if d[2] > 0]
    if not live:
        return None
    if method == 'snowball':
        key = lambda d: d[2]
        # la app ordena la bola de nieve por el saldo DESPUÉS del interés y el mínimo del mes (8e.9); este modelo ordena por el saldo de hoy. Si los dos órdenes no
        # coinciden, el escenario no se mide (la prueba no decide esa regla).
        despues = lambda d: F(d[2], 100) + F(d[2], 100) * F(str(d[4])) / 1200 - F(min(d[3], d[2]), 100)
        if [d[0] for d in sorted(live, key=key)] != [d[0] for d in sorted(live, key=despues)]:
            return 'dudosa'
    else:
        key = lambda d: -d[4]
    ks = [key(d) for d in live]
    if len(set(ks)) != len(ks):
        return 'dudosa'
    order = sorted(live, key=key)
    extra = F(budget, 100) - sum(F(min(d[3], d[2]), 100) for d in live)
    if extra < 0:
        return 'dudosa'
    for d in order:
        bal, mn = F(d[2], 100), F(min(d[3], d[2]), 100)
        need = bal + bal * F(str(d[4])) / 1200 - mn
        marg = max(F(2), need * F(3, 100), bal * F(3, 100))
        if need <= 0:
            if need > -marg or d[4] > 0:
                return 'dudosa'
            continue
        if abs(extra - need) < marg:
            return 'dudosa'
        if extra >= need:
            if d[4] > 0:     # con tasa, la app a veces deja la deuda como «no terminada» por un resto (ver informe: 42,52 % da «A Carro» aunque el plan la termina)
                return 'dudosa'
            extra -= need
            continue
        return d
    return 'dudosa'   # todo queda pagado este mes: la app tiene otra regla (C33, excepción); fuera de la prueba


def falta_vars(sc):
    """6bn.7: las variantes de «lo que falta» de la deuda nombrada (enteros), calculadas desde los datos del escenario; None si no hay deuda nombrada.
    sc['fal'] (lista) la fija a mano en los casos del spec donde el modelo de `nombrada` no aplica."""
    if sc.get('saldo') is None:
        return None
    if 'fal' in sc:
        return sc['fal']
    live = [d for d in sc['deb'] if d[2] > 0]
    key = (lambda d: d[2]) if sc['method'] == 'snowball' else (lambda d: -d[4])
    extra = F(sc['budget'], 100) - sum(F(min(d[3], d[2]), 100) for d in live)
    extra = max(F(0), extra)
    for d in sorted(live, key=key):
        bal, mn, apr = F(d[2], 100), F(min(d[3], d[2]), 100), F(str(d[4]))
        if d[1] == sc['nom']:
            row = mn + extra
            out = set()
            for inte in (bal * apr / 1200, F(rnd(bal * apr / 1200))):
                raw = bal + inte - row
                for fn in (rnd, math.floor, math.ceil):
                    out.add(max(0, fn(raw)))
            return sorted(out)
        extra = max(F(0), extra - max(F(0), bal + bal * apr / 1200 - mn))
    raise ValueError('la deuda nombrada no está en el escenario')


# ---------------------------------------------------------------- escenarios al azar
NOMBRES = ['Tarjeta', 'Visa', 'Préstamo', 'Moto', 'Banco', 'Carro', 'Coope', 'Súper', 'Casa', 'Tienda', 'Pyme', 'Beca']
FEOS = ['Tarjeta <b>Visa</b> & Co', 'Niño "Ñandú"', "O'Brien & Hijos"]


def cents(rng, lo, hi):
    """Un monto entero de céntimos, log-uniforme entre lo y hi (en unidades), con céntimos el 60 % de las veces."""
    v = math.exp(rng.uniform(math.log(lo), math.log(hi)))
    c = int(v * 100)
    if rng.random() > .6:
        c -= c % 100
    return max(c, 1)


def gen(rng, i):
    """Un escenario válido (la deuda que se nombra está clara) o None."""
    dolares = i % 3 == 1
    grande = i % 9 == 4          # 11 cifras
    f = (1 / 520 if dolares else 1)
    lo = lambda x: max(1, x * f)
    topes = 99999999999.0
    sal = cents(rng, lo(250000), lo(6000000))
    ess = 0 if i % 13 == 6 else cents(rng, lo(80000), lo(2500000))
    nd = rng.choice([0, 1, 1, 2, 2, 3, 4]) if i % 17 else 0
    nd = 0 if (i % 17 == 0) else max(nd, 1)
    deb = []
    for k in range(nd):
        bal = cents(rng, lo(40000), lo(30000000))
        if rng.random() < .15:
            bal = cents(rng, 1, 3 * lo(10000))        # una chica, para que el plan la termine
        mn = max(100, min(bal, int(bal * rng.uniform(.02, .08))))
        apr = rng.choice([0, 12, 18, 24, 30, 36, 42, 49]) + rng.randint(0, 99) / 100 if rng.random() < .85 else 0
        nm = rng.choice(FEOS) if i % 11 == 5 and k == 0 else rng.choice(NOMBRES) + ('' if k == 0 else f' {k + 1}')
        if grande:
            bal = int(bal * rng.uniform(300, 4000))
            bal = min(bal, int(topes * 100))
            mn = max(100, int(bal * rng.uniform(.01, .05)))
        if i % 3 == 2:     # «limpio»: montos enteros y tasas con interés entero, para que «lo que falta» no tenga céntimos y el tope de 6bn.7 se pueda medir
            bal = max(10000, bal - bal % 10000); mn = max(100, min(bal, mn - mn % 100)); apr = rng.choice([0, 12, 24, 36])
        deb.append((f'd{k}', nm, bal, mn, round(apr, 2)))
    method = rng.choice(['snowball', 'avalanche'])
    smin = sum(min(d[3], d[2]) for d in deb)
    extra = rng.choice([0, 0, int(smin * .3), int(smin * 1.2), int(smin * 3)]) if deb else 0
    if i % 3 == 2:
        extra -= extra % 100
    budget = (smin + extra) if deb else cents(rng, lo(50000), lo(400000))
    if len(deb) >= 2 and rng.random() < .4 and method == 'snowball':    # cascada: el plan termina la más chica y lo que sobra va a la siguiente
        deb = [(d[0], d[1], d[2], d[3], 0) for d in deb]
        pr = min(deb, key=lambda d: d[2])
        budget = smin + (pr[2] - min(pr[3], pr[2])) + int(smin * rng.uniform(.2, 2))
        if i % 3 == 2:
            budget -= budget % 100
    nom = nombrada(deb, budget, method) if deb else None
    if nom == 'dudosa':
        return None
    # aguinaldo, ahorro, lo básico
    base = nom[2] if nom else cents(rng, lo(100000), lo(3000000))
    agu = int(max(1, base * math.exp(rng.uniform(math.log(.3), math.log(9)))))
    if grande:
        agu = min(int(topes * 100) + 50, int(agu * rng.uniform(100, 5000)))
        ess = min(max(ess, 0) * rng.randint(300, 3000), int(topes * 100) // 3) if ess else 0
        sal = min(sal * rng.randint(300, 3000), int(topes * 100))
    if rng.random() < .35:
        agu -= agu % 100
    fund = rng.choice([0, 0, int(3 * ess * rng.uniform(.1, .9)), int(3 * ess * rng.uniform(1, 2)), int(3 * ess)])
    if grande and fund:
        fund = min(fund, int(topes * 100))
    saldo = F(nom[2], 100) if nom else None
    return dict(dolares=dolares, grande=grande, sal=sal, ess=ess, deb=deb, budget=budget, method=method, agu=agu, fund=fund, saldo=saldo,
                nom=nom[1] if nom else None, payday=rng.choice([1, 5, 15, 20, 28, 30, 31]), i=i)


def modelos(sc):
    """Los resultados distintos de la referencia según las variantes de «lo que falta» (ver el docstring)."""
    fv = falta_vars(sc)
    out = {ref_sug(F(sc['agu'], 100), F(sc['ess'], 100), F(sc['fund'], 100), sc['saldo'], f) for f in (fv if fv else [None])}
    return sorted(out)


def modelo(sc):
    """La referencia (tupla) si todas las variantes coinciden; si no, la lista de candidatas."""
    ms = modelos(sc)
    return ms[0] if len(ms) == 1 else ms


def modelo_sin_tope(sc):
    """La fórmula de C15 sin el tope de 6bn.7 (los números literales del spec 6o.2 c)."""
    return ref_sug(F(sc['agu'], 100), F(sc['ess'], 100), F(sc['fund'], 100), sc['saldo'])


def modelo_f(sc):
    fv = falta_vars(sc)
    return ref_float(F(sc['agu'], 100), F(sc['ess'], 100), F(sc['fund'], 100), sc['saldo'], fv[0] if fv else None)


def a_estado(sc, lang, tema, agu_year=2026):
    c = sc['agu'] / 100
    e = estado([deuda(d[0], d[1], 'loan' if k % 2 else 'card', d[2] / 100, d[3] / 100, 10 + 5 * k, apr=d[4]) for k, d in enumerate(sc['deb'])],
               salary=sc['sal'] / 100, essentials=sc['ess'] / 100, budget=sc['budget'] / 100, method=sc['method'], payday=sc['payday'],
               fund={'balance': sc['fund'] / 100, 'monthly': 0}, aguinaldo=c, aguiYear=agu_year, lang=lang, theme=tema, cur='$' if sc['dolares'] else '₡',
               name='Ana', hours=173, tips={'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}, toured=True)
    return e


# ---------------------------------------------------------------- leer la hoja
LEE_HOJA = r"""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;
  const n=x=>x.replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const rw=[...s.querySelectorAll('.runway')].filter(e=>e.getClientRects().length).map(e=>n(e.innerText));
  const sg=[...s.querySelectorAll('#ingSug .ing-r')].map(e=>({l:n(e.querySelector('span').innerText),v:n(e.querySelector('strong').innerText)}));
  const h=s.querySelector('#ingSug .ing-sh');
  return {runway:rw,sug:sg,sugH:h?n(h.innerText):null,texto:n((document.getElementById('sheetBody')||s).innerText)}}"""

DESBORDE = r"""()=>{const W=innerWidth,de=document.documentElement,s=document.getElementById('sheet'),bad=[];
  for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width&&!r.height)continue;const cs=getComputedStyle(e);
    if(cs.visibility==='hidden'||cs.display==='none')continue;if(r.left<-.5||r.right>W+.5)bad.push(e.tagName+'.'+(e.className||'')+' '+Math.round(r.left)+'..'+Math.round(r.right))}
  const sr=s.getBoundingClientRect();
  return {W,doc:de.scrollWidth,cli:de.clientWidth,body:document.body.scrollWidth,sheet:[Math.round(sr.left),Math.round(sr.right)],sheetSW:s.scrollWidth,sheetCW:s.clientWidth,bad:bad.slice(0,6)}}"""
MALO = re.compile(r'NaN|undefined|Infinity|₡-0|\$-0|\[object|null')


async def abrir_hoja(pg, lang):
    """La hoja desde «Te llega al mes» de Tu plata; si esa fila no está, desde Ajustes."""
    await a_pestana(pg, 'savings')
    if await tocar_texto(pg, T[lang]['brk'], 'empieza', 'view', 800):
        return 'tu-plata'
    await abrir_ajustes(pg)
    ok = await tocar_texto(pg, T[lang]['set_row'], 'empieza', 'view', 800)
    return 'ajustes' if ok else None


def num(s):
    return int(re.sub(r'[^\d-]', '', s)) if s and re.search(r'\d', s) else None


def comparar(L, sc, lee, esperado_agui, cur, esp):
    """Compara lo leído de la hoja con la referencia. Devuelve la lista de diferencias (vacía = bien). esp puede ser una lista de candidatas (6bn.7): pasa si alguna cuadra."""
    if isinstance(esp, list):
        todas = [comparar(L, sc, lee, esperado_agui, cur, e) for e in esp]
        return min(todas, key=len)
    malos = []
    if lee is None:
        return ['hoja sin abrir']
    t = T[L]
    # filas de arriba: «Cada mes» (C12) y «Día de pago» (C13), «Aguinaldo» (a)
    cada = next((r for r in lee['runway'] if r.startswith(t['month'])), None)
    if cada != f"{t['month']} {cur_txt(cur, F(sc['sal'], 100))}":
        malos.append(f'cada_mes: {cada!r} != {cur_txt(cur, F(sc["sal"], 100))}')
    dia = next((r for r in lee['runway'] if r.startswith(t['payday'])), None)
    if dia != f"{t['payday']} {sc['payday']}":
        malos.append(f'dia: {dia!r} != {sc["payday"]}')
    ag = next((r for r in lee['runway'] if r.startswith(t['fila_agui'])), None)
    if ag is None or not ag.endswith(esperado_agui):
        malos.append(f'fila_aguinaldo: {ag!r} no termina en {esperado_agui!r}')
    if esp is None:
        if lee['sug'] or lee['sugH']:
            malos.append('hay sugerencia y no debía')
        return malos
    ah, de, vos = esp
    if lee['sugH'] != t['sug_h']:
        malos.append(f'sugH {lee["sugH"]!r}')
    esperadas = [(t['fund'], cur_txt(cur, ah))]
    if de > 0:
        esperadas.append((t['debt'].replace('{name}', sc['nom']), cur_txt(cur, de)))
    esperadas.append((t['you'], cur_txt(cur, vos)))
    vistas = [(x['l'], x['v']) for x in lee['sug']]
    if vistas != esperadas:
        malos.append(f'filas {vistas} != {esperadas}')
    suma = sum(num(v) for _, v in vistas)
    if suma != rnd(F(sc['agu'], 100)):
        malos.append(f'suma {suma} != aguinaldo {rnd(F(sc["agu"], 100))}')
    if min(num(v) for _, v in vistas) < 0:
        malos.append('monto negativo')
    return malos


# ---------------------------------------------------------------- casos
def escenarios():
    rng = random.Random(7114)
    out, tries, empates = [], 0, []
    while len(out) < N_AZAR and tries < 20000:
        tries += 1
        i = len(out)
        sc = gen(rng, i)
        if sc is None:
            continue
        # empates de 0,7 o del ahorro donde JS y la cuenta exacta no coinciden: van a empate_medio, no aquí
        if not isinstance(modelo(sc), tuple):      # «lo que falta» con céntimos y las variantes no coinciden: sin medir
            continue
        if modelo(sc) != modelo_f(sc):
            empates.append(sc)
            continue
        # empate que JS sí resuelve bien (resto = 15, 25, 35…): se fuerza en uno de cada 6 para que «quitar un Math.round» se vea
        if i % 6 == 3 and sc['saldo'] is not None:
            for k in range(1, 400):
                s2 = dict(sc, agu=sc['agu'] + k * 100)
                m2 = modelo(s2)
                if not isinstance(m2, tuple):
                    continue
                _, de2, vos2 = m2
                resto = de2 + vos2
                if resto % 10 == 5 and F(resto) * F(7, 10) < s2['saldo'] and isinstance(modelo(s2), tuple) and modelo(s2) == modelo_f(s2) and de2 == rnd(F(resto) * F(7, 10)):
                    sc = s2; break
        out.append(sc)
    return out, empates


def hoyes(rng_i):
    """Fecha de cada escenario: nov o dic de 2026, antes y después del 20 (el aguinaldo cuenta todo el año)."""
    fs = ['2026-11-03', '2026-11-18', '2026-12-01', '2026-12-15', '2026-12-20', '2026-12-21', '2026-12-31', '2026-11-30']
    return fs[rng_i % len(fs)]


async def caso_azar(nueva):
    R = {'info_escenarios': 0}
    escs, empates = escenarios()
    anchos = [(320, 640), (375, 667), (390, 844), (440, 956)]
    malos_todos = {}
    ctxs = {}
    stats = dict(con_deuda=0, sin_deuda=0, dolares=0, grande=0, empate_ok=0, cascada=0, cap=0, sin_ess=0, ahorro_lleno=0, avalancha=0)
    for k, sc in enumerate(escs):
        L = 'es' if k % 2 == 0 else 'en'
        W, H = anchos[(k // 2) % 4]
        tema = 'dark' if (k // 3) % 2 else 'light'
        if L not in ctxs:
            ctxs[L] = await nueva(W, H, locale='es-CR' if L == 'es' else 'en-US', reloj=reloj_de(fecha('2026-12-05')))
        ctx, pg, errs = ctxs[L]
        await pg.set_viewport_size({'width': W, 'height': H})
        await pg.clock.set_fixed_time(reloj_de(fecha(hoyes(k))))
        cur = '$' if sc['dolares'] else '₡'
        await poner(pg, a_estado(sc, L, tema), espera=300)
        via = await abrir_hoja(pg, L)
        lee = await pg.evaluate(LEE_HOJA)
        esp = modelo(sc)
        dif = comparar(L, sc, lee, cur_txt(cur, F(sc['agu'], 100)), cur, esp)
        mal = MALO.search(lee['texto']) if lee else None
        if mal:
            dif.append(f'texto malo: {mal.group(0)}')
        if dif:
            malos_todos[f'{k}'] = {'L': L, 'W': W, 'tema': tema, 'hoy': hoyes(k), 'via': via, 'sc': {a: (str(b) if isinstance(b, F) else b) for a, b in sc.items()}, 'dif': dif,
                                   'lee': lee and {'sug': lee['sug'], 'runway': lee['runway']}, 'esp': esp}
        stats['con_deuda' if sc['deb'] else 'sin_deuda'] += 1
        stats['dolares'] += sc['dolares']; stats['grande'] += sc['grande']; stats['sin_ess'] += sc['ess'] == 0
        stats['avalancha'] += sc['method'] == 'avalanche'
        stats['ahorro_lleno'] += sc['fund'] >= 3 * sc['ess']
        if sc['saldo'] is not None:
            ah, de, vos = esp
            resto = de + vos
            if resto % 10 == 5 and de == rnd(F(resto) * F(7, 10)):
                stats['empate_ok'] += 1
            if de < rnd(F(resto) * F(7, 10)):
                stats['cap'] += 1          # el tope de 6bn.7 (o el saldo) actúa
            if sc['nom'] and sc['deb'] and sc['nom'] != min(sc['deb'], key=lambda d: (d[2] if sc['method'] == 'snowball' else -d[4]))[1]:
                stats['cascada'] += 1
    for c in ctxs.values():
        R.setdefault('errores', []).extend(c[2])
        await c[0].close()
    R['info_escenarios'] = len(escs)
    R['info_stats'] = stats
    R['info_empates_aparte'] = len(empates)
    R['ok_n_escenarios'] = len(escs) >= 150
    R['ok_todos_cuadran'] = not malos_todos
    if malos_todos:
        R['diferencias'] = dict(list(malos_todos.items())[:8])
        R['info_n_con_diferencia'] = len(malos_todos)
    # el azar tiene que haber tocado lo que dice: si no, la prueba no mide
    R['ok_cubre_cascada'] = stats['cascada'] >= 3
    R['ok_cubre_empate_bueno'] = stats['empate_ok'] >= 6
    R['ok_cubre_tope_deuda'] = stats['cap'] >= 15      # el tope de «lo que falta» (6bn.7) actúa en al menos 15 escenarios
    R['ok_cubre_sin_deudas_y_dolares_y_grandes'] = stats['sin_deuda'] >= 5 and stats['dolares'] >= 30 and stats['grande'] >= 12
    return R


async def caso_fechas(nueva):
    R = {}
    sc = dict(dolares=False, grande=False, sal=45231748, ess=40000000, deb=[('d0', 'Tarjeta', 30000050, 1000000, 36.0), ('d1', 'Préstamo', 150000000, 2000000, 20.0)],
              budget=10000000, method='snowball', agu=65000050, fund=10000000, saldo=F(30000050, 100), nom='Tarjeta', payday=31, i=0)
    esp = modelo(sc)
    R['info_esperado'] = esp
    R['ok_modelo_ejemplo'] = esp == (325001, 227500, 97500)
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    dias = ['2026-11-10'] + [f'2026-12-{d:02d}' for d in range(1, 32)]
    malos = {}
    pasos = {}
    for f in dias:
        await pg.clock.set_fixed_time(reloj_de(fecha(f)))
        await poner(pg, a_estado(sc, 'es', 'light'), espera=250)
        await abrir_hoja(pg, 'es')
        lee = await pg.evaluate(LEE_HOJA)
        d = comparar('es', sc, lee, cur_txt('₡', F(sc['agu'], 100)), '₡', esp)
        if d:
            malos[f] = d
        # Hoy: con el aguinaldo anotado este año el paso no sale (6f)
        await cerrar_hoja(pg); await a_pestana(pg, 'today')
        pasos[f] = await pg.evaluate("()=>document.querySelectorAll('[data-step=agui]').length")
    R['info_dias'] = len(dias)
    R['ok_dias_cuadran'] = not malos
    if malos:
        R['diferencias'] = malos
    R['ok_paso_no_sale_con_aguinaldo'] = all(v == 0 for v in pasos.values())
    # el paso «Tu aguinaldo» de Hoy sin monto (6f: del 1 de nov al 20 de dic; 6o.2 d dice «octubre»: el spec se contradice, no se prueba el 31 de oct)
    esperado_paso = {}
    obs = {}
    ex = dict(a_estado(sc, 'es', 'light'), aguinaldo=0)
    ex['yearly'] = []
    for f in ['2026-11-01', '2026-11-10', '2026-12-01', '2026-12-15', '2026-12-20', '2026-12-21', '2026-12-31', '2027-01-05']:
        await pg.clock.set_fixed_time(reloj_de(fecha(f)))
        await poner(pg, ex, espera=250)
        await a_pestana(pg, 'today')
        pasos_js = await pg.evaluate("()=>({dom:document.querySelectorAll('[data-step=agui]').length,lista:stepsList().map(s=>s.k)})")
        obs[f] = pasos_js
        esperado_paso[f] = 1 if ('2026-11-01' <= f <= '2026-12-20') else 0
    R['info_paso_sin_monto'] = {f: v['dom'] for f, v in obs.items()}
    R['info_paso_lista'] = {f: v['lista'] for f, v in obs.items()}
    # la lista tiene el paso en las fechas de 6f (el paso visible depende de los pasos de antes, E1 del inventario: eso no se prueba)
    R['ok_paso_en_lista_segun_6f'] = all(('agui' in v['lista']) == (esperado_paso[f] == 1) for f, v in obs.items())
    # cambio de año, por la interfaz: anotarlo el 15 dic 2026 y mirarlo el 31 dic, el 1 y el 5 de enero de 2027
    ex2 = dict(a_estado(sc, 'es', 'light'), aguinaldo=0)
    await pg.clock.set_fixed_time(reloj_de(fecha('2026-12-15')))
    await poner(pg, ex2, espera=250)
    await abrir_hoja(pg, 'es')
    await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 350)
    await pg.fill('#sAgui', '650000.50'); await pg.click('#sheet [data-action=ing-save]'); await esperar(pg, 450)
    lee = await pg.evaluate(LEE_HOJA)
    R['ok_anotado_15dic'] = not comparar('es', sc, lee, '₡650,001', '₡', esp)
    anio = {}
    for f, quiere_sug in [('2026-12-31', True), ('2027-01-01', False), ('2027-01-05', False)]:
        await pg.clock.set_fixed_time(reloj_de(fecha(f)))
        await pg.reload(); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 500)
        await abrir_hoja(pg, 'es')
        lee = await pg.evaluate(LEE_HOJA)
        guardado = await pg.evaluate("()=>({m:S.aguinaldo,y:S.aguiYear})")
        if quiere_sug:
            anio[f] = comparar('es', sc, lee, '₡650,001', '₡', esp)
        else:
            anio[f] = comparar('es', sc, lee, '—', '₡', None)
        R['info_guardado_' + f] = guardado
        R['ok_no_se_borra_' + f] = guardado['m'] == 650000.5
        # 66-Q5: con «Cambiar» el campo del aguinaldo de otro año sale vacío
        if not quiere_sug:
            await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 350)
            R['ok_campo_vacio_' + f] = (await pg.evaluate("()=>document.getElementById('sAgui').value")) == ''
    for f, d in anio.items():
        R['ok_cambio_de_anio_' + f] = not d
        if d:
            R['dif_' + f] = d
    R['errores'] = errs; await ctx.close()
    return R


async def caso_diseno(nueva):
    R = {}
    nombre = 'Tarjeta de crédito del Banco Nacional de Costa Rica'[:40]   # la app recorta los nombres a 40 al cargar el estado (v7.50)
    sc = dict(dolares=False, grande=True, sal=9999999999950, ess=3333333333300, deb=[('d0', nombre, 9999999999950, 99999999900, 36.0)], budget=99999999900, method='snowball',
              agu=9999999999950, fund=123456, saldo=F(9999999999950, 100), nom=nombre, payday=31, i=0)
    sc2 = dict(sc, dolares=True)
    esp = modelo(sc)
    malos = {}
    errs_todos = []
    for W, H in [(320, 568), (440, 956)]:
        for L in ('es', 'en'):
            for tema in ('light', 'dark'):
                for nom_sc, s in (('colones', sc), ('dolares', sc2)):
                    ctx, pg, errs = await nueva(W, H, locale='es-CR' if L == 'es' else 'en-US', reloj=reloj_de(fecha('2026-12-05')))
                    await poner(pg, a_estado(s, L, tema), espera=300)
                    cur = '$' if s['dolares'] else '₡'
                    await abrir_hoja(pg, L)
                    lee = await pg.evaluate(LEE_HOJA)
                    d = comparar(L, s, lee, cur_txt(cur, F(s['agu'], 100)), cur, modelo(s))
                    for etapa in ('cerrada', 'cambiar'):
                        if etapa == 'cambiar':
                            await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 400)
                            lee = await pg.evaluate(LEE_HOJA)
                        ds = await pg.evaluate(DESBORDE)
                        if ds['doc'] > ds['W'] or ds['cli'] > ds['W'] or ds['body'] > ds['W'] or ds['bad'] or ds['sheetSW'] > ds['sheetCW'] + 1:
                            d.append(f'{etapa} desborde {ds}')
                        m = MALO.search(lee['texto'])
                        if m:
                            d.append(f'{etapa} texto malo {m.group(0)}')
                    if d:
                        malos[f'{W}-{L}-{tema}-{nom_sc}'] = d
                    errs_todos += errs
                    await ctx.close()
    R['ok_sin_desbordes_ni_basura'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs_todos
    R['info_combinaciones'] = 2 * 2 * 2 * 2
    return R


def numeros(txt):
    return re.findall(r'[₡$]-?[\d,]+(?:\.\d+)?|\d[\d,]*(?:\.\d+)?', txt.replace(' ', ' ').replace(' ', ' '))


async def caso_c8(nueva):
    R = {}
    base = dict(dolares=False, grande=False, sal=90000000, ess=40000000, deb=[('d0', 'Tarjeta', 30000000, 1000000, 36.0), ('d1', 'Préstamo', 150000000, 2000000, 20.0)],
                budget=10000000, method='snowball', agu=0, fund=10000000, saldo=None, nom=None, payday=30, i=0)
    usd = dict(base, dolares=True, sal=180000, ess=80000, deb=[('d0', 'Card', 60000, 2000, 36.0), ('d1', 'Loan', 300000, 4000, 20.0)], budget=20000, fund=20000)
    malos = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-15')))
    for nm, sc in (('colones', base), ('dolares', usd)):
        for f in ('2026-12-15', '2026-11-10', '2026-12-31'):
            await pg.clock.set_fixed_time(reloj_de(fecha(f)))
            res = {}
            for agu in (0, 65000050, 9999999999950):
                s = dict(sc, agu=agu)
                await poner(pg, a_estado(s, 'es', 'light'), espera=300)
                lectura = {}
                for tab in ('today', 'savings'):
                    await a_pestana(pg, tab)
                    t = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ')")
                    lectura[tab] = numeros(t)
                res[agu] = lectura
            for tab in ('today', 'savings'):
                if not (res[0][tab] == res[65000050][tab] == res[9999999999950][tab]):
                    malos[f'{nm}-{f}-{tab}'] = {str(k): v[tab] for k, v in res.items()}
            R[f'info_{nm}_{f}_n'] = {t: len(res[0][t]) for t in res[0]}
    R['ok_hoy_y_tu_plata_iguales_con_y_sin_aguinaldo'] = not malos
    if malos:
        R['diferencias'] = malos
    R['ok_control_hay_numeros'] = all(R[k][t] >= 4 for k in R if k.startswith('info_') for t in R[k])
    R['errores'] = errs; await ctx.close()
    return R


def sc_simple(**k):
    d = dict(dolares=False, grande=False, sal=90000000, ess=40000000, deb=[], budget=6000000, method='snowball', agu=0, fund=0, saldo=None, nom=None, payday=30, i=0)
    d.update(k); return d


async def caso_especiales(nueva):
    R = {}
    D = lambda n, nm, bal, mn, apr=30: (n, nm, bal, mn, apr)
    casos = {
        # los dos ejemplos del spec (C15)
        'c15_meta_50': sc_simple(agu=10000000, ess=80000000, saldo=F(1000050, 100), nom='Meta', deb=[D('m', 'Meta', 1000050, 500000)], budget=500000),
        'c15_mitad': sc_simple(agu=227044661, ess=100000000, saldo=F(280503150, 100), nom='Préstamo', deb=[D('m', 'Préstamo', 280503150, 6000000, 20)], budget=6000000),
        'ejemplo_inventario': sc_simple(agu=65000000, ess=40000000, fund=10000000, saldo=F(30000000, 100), nom='Tarjeta',
                                        deb=[D('t', 'Tarjeta', 30000000, 1000000, 36), D('p', 'Préstamo', 150000000, 2000000, 20)], budget=10000000),
        'sin_basico': sc_simple(agu=65000000, ess=0, saldo=F(30000000, 100), nom='Tarjeta', deb=[D('t', 'Tarjeta', 30000000, 1500000)]),
        'ahorro_lleno': sc_simple(agu=65000000, ess=10000000, fund=30000000, saldo=F(30000000, 100), nom='Tarjeta', deb=[D('t', 'Tarjeta', 30000000, 1500000)]),
        'sin_deudas': sc_simple(agu=65000000, ess=20000000),
        'saldo_cero': sc_simple(agu=65000000, ess=20000000, deb=[D('t', 'Tarjeta', 0, 1500000)]),
        'chico': sc_simple(agu=122, ess=100, fund=250, saldo=F(50, 100), nom='Meta', deb=[D('m', 'Meta', 50, 50)], budget=50, fal=[0]),   # su fila (₡0.50) deja ₡0.0125: menos de ₡1 cuenta 0 (6bn.2)
        'visa_banco_c33': sc_simple(agu=40000000, ess=10000000, saldo=F(50000000, 100), nom='Banco', budget=6000000,
                                    deb=[D('v', 'Visa', 3000000, 500000), D('b', 'Banco', 50000000, 2000000, 20)]),
        'avalancha_alta_tasa': sc_simple(agu=40000000, ess=10000000, method='avalanche', saldo=F(50000000, 100), nom='Banco', budget=6000000,
                                         deb=[D('v', 'Visa', 3000000, 500000, 20), D('b', 'Banco', 50000000, 2000000, 45)]),
        'enorme': sc_simple(agu=9999999999999, ess=9999999999999 // 3, saldo=F(9999999999999, 100), nom='Tarjeta', deb=[D('t', 'Tarjeta', 9999999999999, 1000000)], budget=1000000),
        'nombre_con_html': sc_simple(agu=65000000, ess=40000000, saldo=F(30000000, 100), nom='<img src=x onerror=1> & "Co"', deb=[D('t', '<img src=x onerror=1> & "Co"', 30000000, 1500000)]),
    }
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos = {}
    for nm, sc in casos.items():
        for L in ('es', 'en'):
            await poner(pg, a_estado(sc, L, 'light'), espera=300)
            await abrir_hoja(pg, L)
            lee = await pg.evaluate(LEE_HOJA)
            esp = modelo(sc)
            d = comparar(L, sc, lee, cur_txt('₡', F(sc['agu'], 100)), '₡', esp)
            if nm == 'sin_deudas' or nm == 'saldo_cero' or nm == 'chico':
                if any(x['l'].startswith(('A ', 'To ')) and 'ahorro' not in x['l'] and 'savings' not in x['l'] for x in lee['sug']):
                    d.append('fila de deuda donde no hay')
            if d:
                malos[f'{nm}-{L}'] = d
            R[f'info_{nm}_{L}'] = esp
    R['ok_modelo_c15_meta_50'] = modelo_sin_tope(casos['c15_meta_50']) == (50000, 10001, 39999)          # spec 6o.2 c (sin el tope de 6bn.7): 50,000 + 10,001 + 39,999
    R['ok_modelo_c15_mitad'] = modelo_sin_tope(casos['c15_mitad'])[:2] == (1135224, 794656)              # spec 6o.2 c: ₡1,135,224 y ₡794,656
    R['ok_especiales_cuadran'] = not malos
    if malos:
        R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


async def caso_empate_medio(nueva):
    """round(resto × 0,7) en x,5 exacto (spec: el medio sube). Hoy falla con la app real: ver el docstring."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(fecha('2026-12-05')))
    malos = {}
    for rest in (45, 85, 165, 175, 325, 645):
        sc = sc_simple(agu=2 * rest * 100, ess=100000000, saldo=F(90000000, 100), nom='Tarjeta', deb=[('t', 'Tarjeta', 90000000, 1500000, 30)], budget=1500000)
        sc['agu'] = 2 * rest * 100        # ahorro = mitad, resto = rest
        esp = modelo(sc)
        await poner(pg, a_estado(sc, 'es', 'light'), espera=300)
        await abrir_hoja(pg, 'es')
        lee = await pg.evaluate(LEE_HOJA)
        d = comparar('es', sc, lee, cur_txt('₡', F(sc['agu'], 100)), '₡', esp)
        R[f'info_resto_{rest}'] = {'esperado': esp, 'visto': lee and [x['v'] for x in lee['sug']]}
        if d:
            malos[f'resto_{rest}'] = d
    R['ok_empate_medio_sube'] = not malos
    R['errores'] = errs; await ctx.close()
    return R


# v7.114 · spec 6bn.1: «el caso empate_medio pasa a correr siempre» (falla con la v7.113: ₡1 de menos en «A {name}»)
CASOS = [('azar', caso_azar), ('fechas', caso_fechas), ('diseno', caso_diseno), ('c8', caso_c8), ('especiales', caso_especiales),
         ('empate_medio', caso_empate_medio)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'aguinaldo v7.114'))
