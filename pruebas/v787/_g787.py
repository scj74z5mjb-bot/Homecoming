"""_g787.py · lo que comparte gratis.py (v7.87, spec 6ad: anotar gastos y ver cuánto te queda pasan a gratis). No es una prueba.

Regla 12: la escribió un agente que NO construyó la v7.87, solo desde el texto de «## 6ad, v7.87» del spec y de lo que 6ad nombra (6u.2 B0 a B9,
6q.3 N6 a N10), sin mirar el diff de los commits 79838d29 y a52528d2 ni el código nuevo de bgState, proQuin y bgCard. De la app se usa solo el
contrato que 6ad y 6u nombran para LLEGAR y LEER:
  bgState(), leftNow(), freeCash(), monthParts(), proQuin(), #bgCard, #bgCard .big, #moneyCard .big, #bgMore, #pfQuin, #pfQ1, #pfQ2, #untilCard,
  S, save(), render(), tab, loadDemo, I18N, y los textos de 6ad.5 (que se leen del diccionario).
Los números esperados salen del modelo de abajo (`modelo87`, `quincena87`), escrito desde 6ad.2 y 6u.2, nunca de la pantalla.

Se apoya en lo que ya existía de la prueba de la v7.80 (pruebas/v780/_v780.py: el reloj fijo, el lector de pantalla LEER_JS, el comparador `comparar`
para «Lo que te queda», «Por día», Hoy y «Tu mes», y los estados base). Lo que 6ad cambia (cuándo hay tarjeta, la cuenta sin grupos, la quincena
con qh − G) está en `modelo87`, no en _v780.modelo.
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import asyncio, datetime, json, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
import _v780 as V  # noqa: E402
from _v780 import (IDS, OTROS, COLORES, COLOR_DE_FABRICA, NOMBRE_CLAVE, Dif, MENOS, din, sg, a_num, norm, tokens, hay, periodo, grp_valida,  # noqa: E402,F401
                   gasto, grp_de, est_base, gastos_de, hoy_de, iso, jsround, esperar, diccionario, tx, partes, leer, leer_hoy, comparar,
                   hacer_nueva, async_playwright, CHROME, RELOJ, FUENTE, deuda, estado)
import _ui780 as U  # noqa: E402,F401
from _rev780 import aplicar_estado  # noqa: E402

TEXTOS_6AD5 = {
    'pf_row': ('Presupuesto por grupo', 'Budget by group'),
    'pp_off_1': ('Repartí lo básico en grupos y mirá cuánto te queda en cada uno.', "Split your basics into groups and see what's left in each."),
    'pp_off_price': ('US$4.99 al mes o US$29.99 al año. En la beta es gratis.', 'US$4.99 a month or US$29.99 a year. Free during the beta.'),
    'bg_all_row': ('Lo que anotaste', 'What you logged'),
    'pp_off_t': ('Presupuesto PRO', 'PRO budget'),   # «(igual)»
}


def tx6(D, lang, k, **v):
    """El texto de la clave `k`: los de 6ad.5 salen de la tabla escrita desde el spec (no del diccionario de la app, así una app vieja no los trae y falla en vez de caerse);
    el resto, del diccionario."""
    if k in TEXTOS_6AD5:
        s = TEXTOS_6AD5[k][0 if lang == 'es' else 1]
        for a, b in v.items():
            s = s.replace('{' + a + '}', str(b))
        return norm(s)
    return tx(D, lang, k, **v)


CNT = [0]   # cuántas comprobaciones se han hecho (cada ok(), cada verifica() de un Dif)


VACIA = {'big': None, 'texto': '', 'cajas': [], 'barras_grande': [], 'botones': []}


def card_de(rd):
    """La tarjeta leída, o una vacía (para que una app sin tarjeta falle en la comprobación y no con una excepción de la prueba)."""
    return rd['card'] or VACIA


class DifC(Dif):
    """Un Dif que cuenta cada verificación (para el total de comprobaciones)."""
    def verifica(self, aspecto, cond, msg):
        CNT[0] += 1
        super().verifica(aspecto, cond, msg)

    def mal(self, aspecto, msg):
        CNT[0] += 1
        super().mal(aspecto, msg)


def ok(R, clave, cond, info=None):
    """Una comprobación. R['ok_<clave>'] queda verdadero solo si TODAS las de esa clave pasaron; las 3 primeras que fallan van en R['info_<clave>']."""
    CNT[0] += 1
    k = 'ok_' + clave
    R[k] = bool(R.get(k, True)) and bool(cond)
    if not cond and info is not None:
        lst = R.setdefault('info_' + clave, [])
        if len(lst) < 3:
            lst.append(info() if callable(info) else info)
    return bool(cond)


def volcar(R, dif, prefijo):
    """Pasa un Dif a R: ok_<prefijo>_<aspecto> falso y las 3 primeras diferencias."""
    for asp, lst in dif.d.items():
        R[f'ok_{prefijo}_{asp}'] = False
        R[f'info_{prefijo}_{asp}_n'] = len(lst)
        R[f'info_{prefijo}_{asp}_primeras'] = lst[:3]


# K134 (24 nov) · Sin PRO (spec 6v8.45; Wil 19 nov 23:26Z «ya el PRO como tal no existe»; la coordinadora lo pasó a prueba el 24 nov 14:18Z): el eje
# «PRO prendido / apagado» ya no existe. Un estado guardado con pro.on false (o sin S.pro) se ve prendido: el modelo toma on = true siempre, y la fila
# «Presupuesto PRO · Activo ›» / «Presupuesto por grupo ›» de Tu plata se mide como ausente. Ninguna cifra cambia: G, X, M, Sg y O ya no dependían de on
# salvo por «ok», que ahora sale de los grupos solos. SIN_PRO = False vuelve a la prueba de la v7.87 (para correrla contra una app de antes de la capa 69).
SIN_PRO = os.environ.get('SIN_PRO', '1') != '0'


# K134 · los toques de la v8 por donde la persona llega (o, si no hay camino, como en el recorrido del PRO, el precedente de K110 en _v780.leer)
async def como_en_el_recorrido(pg):
    """Fila 35: deja #bgCard y «Pegar lo del banco» como se ven en el recorrido del PRO (sin .tp-fuera) hasta el próximo render. None si no estaban fuera."""
    return await pg.evaluate("""()=>{const b=document.getElementById('bgCard');if(!b||!b.classList.contains('tp-fuera'))return null;
      const p=b.nextElementSibling&&b.nextElementSibling.classList.contains('pf-paste')?b.nextElementSibling:null;const junto=!p||p.classList.contains('tp-fuera');
      b.classList.remove('tp-fuera');if(p)p.classList.remove('tp-fuera');return {junto}}""")


async def anotar_un_gasto(pg):
    """Fila 26 (6v8.1): «Anotar a mano» salió de Tu plata (lg-oculto); la persona llega por «Anotar» de la barra › «Anotar un gasto». True si abrió la hoja de anotar."""
    if not await pg.evaluate("()=>!!document.querySelector('#nav [data-lg-anotar]')"):
        return await U.tocar(pg, 'Anotar a mano', exacto=False, dentro='#view')
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 250)
    await pg.click('#nav [data-lg-anotar]'); await esperar(pg, 500)
    f = pg.locator('#sheet .an-fila[data-an=hand]')
    if await f.count() != 1:
        return False
    await f.click(); await esperar(pg, 900)
    return await pg.evaluate("()=>sheetOpen()&&SHCUR&&SHCUR.k!=='anotar'")


async def tocar_pegar(pg):
    """«Pegar lo del banco» (escondido en la beta, 6az.8; las pruebas lo encienden con HC_PEGAR). Con la fila 35 se va de la pantalla con la tarjeta y no tiene
    otra entrada (lo anotó K110 en v780/c06 para Diseño): se toca como en el recorrido del PRO."""
    await como_en_el_recorrido(pg)
    return await U.tocar(pg, 'Pegar lo del banco', exacto=False, dentro='#view')


async def tocar_lo_anotado(pg):
    """«Lo que anotaste ›» (#bgAll). Con la fila 35, la fila que lo copia en la hoja «Lo básico» si está (con grupos); si no (sin grupos la hoja trae
    «Lo gastado» y «Otros», 6v8.60), como en el recorrido del PRO."""
    if await U.tarjeta_fuera(pg):
        await U.abrir_lo_basico(pg)
        f = pg.locator('#sheetBody [data-tp-src="#bgCard #bgAll"]')
        if await f.count() == 1:
            await f.scroll_into_view_if_needed(); await f.click(); await esperar(pg, 600)
            return True
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 250)
        await como_en_el_recorrido(pg)
    return await U.tocar(pg, 'Lo que anotaste', exacto=False, dentro='#view')


# ---------------------------------------------------------------- el modelo (6ad.2, 6u.2 B0 a B9)
def modelo87(est, hoy, mp):
    """6ad.2: hay tarjeta con inc > 0 y ess > 0, con el PRO prendido o apagado. Con el PRO prendido y grupos válidos (B0) todo igual a 6u;
    en cualquier otro caso con tarjeta, un solo grupo del tamaño de lo básico: M = ess, Sg = Σ a de los 5 grupos, O = Σ a de «Otros»,
    X = M − Sg, G = máx(0, Sg − M) + O. Sin tarjeta, G = 0."""
    pro = est.get('pro') if isinstance(est.get('pro'), dict) else {}
    on = True if SIN_PRO else pro.get('on') is True      # K134 · Sin PRO (spec 6v8.45; Wil 19 nov 23:26Z): la capa 69 prende el PRO de todos, también al que lo guardó apagado
    inc, ess = mp['inc'], mp['ess']
    free = inc - ess - mp['debt'] - mp['fund'] - mp['yr']
    L, N, dias = periodo(hoy, est.get('payday', 1))
    cur = est.get('cur') or '₡'
    st = 100 if cur == '₡' else 1
    card = inc > 0 and ess > 0
    grp = pro.get('grp')
    valida = grp_valida(grp)
    ok_ = bool(on and card and valida and sum(x['a'] for x in grp) == ess)            # B0
    gastos = pro.get('g') if isinstance(pro.get('g'), list) else []
    Li, hi = iso(L), iso(hoy)
    cuenta = [x for x in gastos if Li <= x['d'] <= hi]                                  # B4 · L ≤ d ≤ hoy
    s = {i: sum(x['a'] for x in cuenta if x['k'] == i) for i in IDS}                    # B5
    O = sum(x['a'] for x in cuenta if x['k'] == OTROS)
    Sg = sum(s.values())
    M = sum(x['a'] for x in grp) if ok_ else ess
    X = M - Sg
    G = (max(0, Sg - M) + O) if card else 0
    # 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z «Arreglalo ok»): G1 = G con los gastos de L a mín(hoy, día 15 de este mes) (L después del 15: ventana vacía, G1 = 0),
    # G2 = G − G1; del 1 al 15, G1 = G y G2 = 0
    c1 = [x for x in cuenta if x['d'] <= iso(min(hoy, hoy.replace(day=15)))]
    O1 = sum(x['a'] for x in c1 if x['k'] == OTROS)
    Sg1 = sum(x['a'] for x in c1 if x['k'] in IDS)
    G1 = (max(0, Sg1 - M) + O1) if card else 0
    m = {'on': on, 'card': card, 'hay': card, 'ok': ok_, 'inc': inc, 'ess': ess, 'free': free, 'L': L, 'N': N, 'dias': dias, 'cur': cur, 'st': st,
         'b0': bool(card and not ok_), 'b1b': bool(on and not card), 'grp': grp, 'O': O, 'Sg': Sg, 'M': M, 'X': X, 'G': G, 'G1': G1, 'G2': G - G1, 'O1': O1, 'O2': O - O1, 's': s, 'cuenta': cuenta,
         'gastos': gastos, 'sin_grupos': bool(card and not ok_), 'n_cuenta': len(cuenta)}
    if ok_:
        a = {x['id']: x['a'] for x in grp}
        m.update(a=a, r={i: a[i] - s[i] for i in IDS}, n_gastos={i: len([x for x in cuenta if x['k'] == i]) for i in IDS})
    m['queda'] = free - G
    q = m['queda']
    m['pordia'] = (math.floor(math.floor(q / dias) / st) * st) if (q > 0 and ess > 0) else 0   # B7 + 6o.1
    return m


def quincena87(est, hoy, mp, m):
    """6q.3 N6 a N10 con 6ad.2 (decidido 1 nov 00:17:46Z): la cajita de hoy es qh − G (el mismo G de «Lo que te queda»); la otra, su q del plan.
    Hay cajitas con `q.on`, 0 < a < inc, inc > 0 y tarjeta, con el PRO prendido o apagado (6ad.1: la quincena es gratis). Sin deudas
    (dA = dB = 0) los valores son exactos; con deudas solo se exige la suma (`exacta` False). None si no hay cajitas."""
    pro = est.get('pro') if isinstance(est.get('pro'), dict) else None
    if not pro:
        return None
    q = pro.get('q') if isinstance(pro.get('q'), dict) else {}
    inc, ess = mp['inc'], mp['ess']
    if not (q.get('on') is True and isinstance(q.get('a'), (int, float)) and 0 < q['a'] < inc and inc > 0 and m['card']):
        return None
    a1 = min(jsround(q['a']), inc); a2 = inc - a1
    e1 = ess // 2; e2 = ess - e1
    y1 = mp['yr'] // 2; y2 = mp['yr'] - y1
    exacta = mp['debt'] == 0
    q1 = a1 - (e1 + y1); q2 = a2 - (e2 + y2 + mp['fund'])
    h = 1 if hoy.day <= 15 else 2
    G, G1, G2 = m['G'], m['G1'], m['G2']
    qh = q1 if h == 1 else q2
    # 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z «Arreglalo ok»): cada cajita resta lo suyo: q1' = q1 − G1 y q2' = q2 − G2 (del 1 al 15, G1 = G y G2 = 0: lo de siempre).
    # La frase es pl(q1', q2') todos los días; «Esta quincena no alcanza…» solo del 1 al 15, como siempre. Siguen sumando free − G.
    q1p, q2p = q1 - G1, q2 - G2
    qhp = q1p if h == 1 else q2p       # la cajita de hoy

    def pl(u, v):
        return -u if (u < 0 and v >= -u) else (-v if (v < 0 and u >= -v) else None)
    move = pl(q1p, q2p)
    short = (-qhp) if (h == 1 and move is None and qh >= 0 and qhp < 0 and q2p >= 0) else None  # spec 6an.6: del 1 al 15 también q2' >= 0
    # lo que decía la regla A (2883cd89: desde el 16 q1 y q2 - G) y la B (2b880849), solo para medir la cobertura de la prueba
    move_A = pl(q1, q2 - G) if h == 2 else move
    move_viejo = pl(q1p, q2) if (G > 0 and h == 1) else pl(q1, q2)
    short_viejo = (-(qh - G)) if (move_viejo is None and qh >= 0 and qh - G < 0) else None
    return dict(a1=a1, a2=a2, e1=e1, e2=e2, q1=q1, q2=q2, h=h, G=G, G1=G1, G2=G2, O1=m['O1'], O2=m['O2'], O=m['O'], qh=qh, qhp=qhp, q1p=q1p, q2p=q2p, move=move, short=short,
                move_A=move_A, move_viejo=move_viejo, short_viejo=short_viejo, suma=q1 + q2, exacta=exacta, queda=m['queda'])


def nombre_g(m, D, lang, k=None):
    """El nombre de la fila de G (B7): «Otros», «Lo que te pasaste» u «Otros y lo que te pasaste». Con k = 1 o 2 (nota E, la hoja de la quincena) el de esa
    quincena, calculado con su parte (G1 y O1, o G2 y O2)."""
    G, O = (m['G'], m['O']) if k is None else ((m['G1'], m['O1']) if k == 1 else (m['G2'], m['O2']))
    exceso = G - O
    clave = 'bg_more_row' if (O > 0 and exceso > 0) else ('bg_other' if O > 0 else 'bg_over_row')
    return tx(D, lang, clave)


# ---------------------------------------------------------------- la hoja de la quincena, caja por caja (nota E de 6ad.2)
HOJA_CAJAS_JS = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 return [1,2].map(k=>{const bx=document.getElementById('pfQB'+k);return bx?[...bx.querySelectorAll('.runway')].map(r=>[N(r.querySelector('span')&&r.querySelector('span').textContent),N(r.querySelector('strong')&&r.querySelector('strong').textContent)]):null})}"""


async def hoja_cajas(pg):
    """Las filas [nombre, monto] de las dos cajas (#pfQB1, #pfQB2) de la hoja de la quincena abierta, o None donde no hay caja."""
    return await pg.evaluate(HOJA_CAJAS_JS)


def revisar_hoja_cajas(R, cajas, m, Q, D, etq, pref='hoja', lang='es'):
    """6ad.2 nota E: cada quincena lleva en la hoja su fila de G (con el nombre de B7 calculado con su parte: G1 y O1 la primera, G2 y O2 la segunda) solo si
    es más de 0, y «Queda» con q1' o q2'. Entra − Sale − (G) = Queda en cada caja. Del 1 al 15, G2 = 0: la segunda no trae la fila."""
    nombres = {tx(D, lang, 'bg_other'), tx(D, lang, 'bg_over_row'), tx(D, lang, 'bg_more_row')}
    for k in (1, 2):
        filas = cajas[k - 1] if cajas and len(cajas) >= k else None
        ok(R, f'{pref}_hay_caja_{k}', filas is not None, f'{etq}la hoja no tiene la caja {k} (#pfQB{k})')
        if filas is None:
            continue
        Gk, qk, ak = (Q['G1'], Q['q1p'], Q['a1']) if k == 1 else (Q['G2'], Q['q2p'], Q['a2'])
        nums = [a_num(f[1]) for f in filas]
        n = 4 if Gk > 0 else 3
        ok(R, f'{pref}_filas_caja_{k}', len(filas) == n, lambda: f'{etq}caja {k}: {len(filas)} filas ({filas}) y G{k} = {Gk} pide {n}')
        if len(filas) != n:
            continue
        ok(R, f'{pref}_entra_caja_{k}', nums[0] == ak, lambda: f'{etq}caja {k}: Entra {filas[0]} ≠ {ak}')
        ok(R, f'{pref}_queda_caja_{k}', nums[-1] == qk, lambda: f'{etq}caja {k}: Queda {filas[-1]} ≠ {sg(qk)} (la cajita)')
        ok(R, f'{pref}_cuenta_caja_{k}', sum(nums[:-1]) == nums[-1], lambda: f'{etq}caja {k}: Entra − Sale − G no da Queda: {filas}')
        gf = [f for f in filas if f[0] in nombres]
        if Gk > 0:
            ok(R, f'{pref}_fila_G_caja_{k}', len(gf) == 1 and gf[0][0] == nombre_g(m, D, lang, k) and a_num(gf[0][1]) == -Gk,
               lambda: f'{etq}caja {k}: fila de G {gf} y debe ser «{nombre_g(m, D, lang, k)}» −{Gk}')
        else:
            ok(R, f'{pref}_sin_fila_G_caja_{k}', gf == [], lambda: f'{etq}caja {k}: con G{k} = 0 sale una fila de G: {gf}')


# ---------------------------------------------------------------- lectores extra (solo leen)
LEER2_JS = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
 const v=document.getElementById('view'),bc=document.getElementById('bgCard');
 /* K134 · v8, fila 35 (spec 6v8.1; como _v780.leer, K110): #bgCard y «Pegar lo del banco» de debajo salen de la pantalla (.tp-fuera) salvo en el recorrido
    del PRO. Se leen como se ven ahí y se vuelven a esconder; junto: los dos se esconden juntos */
 const pe=bc&&bc.nextElementSibling&&bc.nextElementSibling.classList.contains('pf-paste')?bc.nextElementSibling:null,v8f=!!bc&&bc.classList.contains('tp-fuera'),junto=!v8f||!pe||pe.classList.contains('tp-fuera');
 if(v8f){bc.classList.remove('tp-fuera');if(pe)pe.classList.remove('tp-fuera')}
 const btns=v?[...v.querySelectorAll('button,[data-action]')].filter(b=>vis(b)||b.matches('[data-action=pf-hand].lg-oculto')).map(b=>({t:N(b.textContent),a:b.getAttribute('data-action'),r:R(b),en:bc?bc.contains(b):false,oc:b.classList.contains('lg-oculto')})):[]; /* K134 · fila 26: «Anotar a mano» sigue en la página, escondido (lg-oculto); su entrada es «Anotar» de la barra */
 const q=document.getElementById('pfQuin');
 const bar=bc?bc.querySelector('.bg-big'):null;
 const vista=v?N(v.innerText):'';
 /* v7.95 · spec 6an: la frase ya no va debajo de la cajita; vive en la hoja de la quincena (shQuin), que se abre y se lee aquí. `fuera` es todo lo que hay en #pfQuin (no debe traer frase) */
 let frase=null,fuera=null;
 if(q){fuera=N(q.textContent);frase='';const abrio=!sheetOpen();if(abrio)shQuin();
   if(abrio||document.getElementById('pfQB1')){const ph=document.querySelector('#sheetBody p.body');frase=ph?N(ph.textContent):''}
   if(abrio)closeSheet(true)}
 const out={btns,frase,fuera,barra:bar?R(bar):null,card:bc?R(bc):null,vista,v8f,junto};
 if(v8f){bc.classList.add('tp-fuera');if(pe)pe.classList.add('tp-fuera')}
 return out}"""


async def leer2(pg):
    return await pg.evaluate(LEER2_JS)


# ---------------------------------------------------------------- comparar una pantalla de Tu plata con el modelo de 6ad
def frases_en(texto, D, lang):
    """Qué frases de la quincena hay en el texto: 'move' y/o 'short' con su monto."""
    out = {}
    for clave, nom in (('pp_move', 'move'), ('pf_q_short', 'short')):
        pat = re.escape(tx(D, lang, clave, amount='\x00')).replace('\x00', r'(' + MENOS + r'?[₡$][\d,]+)')
        mm = re.search(pat, texto or '')
        if mm:
            out[nom] = a_num(mm.group(1))
    return out


def comparar87(dif, m, Q, rd, r2, hoy_rd, D, lang, e=''):
    """Compara la pantalla (rd = leer(), r2 = leer2(), hoy_rd = leer_hoy()) con el modelo de 6ad."""
    cur = m['cur']
    T = lambda k, **v: tx6(D, lang, k, **v)   # noqa: E731
    # --- lo que no cambia de forma: «Lo que te queda», «Por día», Hoy y «Tu mes» (el comparador de la v7.80, con el modelo nuevo)
    mm = dict(m); mm['on'] = True; mm['b1b'] = False; mm['b0'] = bool(m['card'] and not m['ok'])
    if not m['card']:
        mm['ok'] = False; mm['b0'] = False
    d2 = DifC()
    comparar(d2, mm, rd, D, lang, hoy_rd, con_barras=True, etiqueta=e)
    if m['ok']:
        quitar = {'bgState'}
    else:
        quitar = {'bgState', 'tarjeta', 'cajitas', 'colores', 'barras', 'otros'}
    for asp, lst in d2.d.items():
        if asp in quitar:
            continue
        for x in lst:
            dif.mal(asp, x)
    # --- bgState() (6ad.2): on, ok, card, M, Sg, O, X, G
    bs = rd['bgState']
    if not isinstance(bs, dict) or 'error' in bs:
        dif.mal('bgState', f'{e}bgState() devolvió {bs!r}')
    else:
        for k, esp in (('on', m['on']), ('ok', m['ok']), ('card', m['card']), ('M', m['M']), ('Sg', m['Sg']), ('O', m['O']), ('X', m['X']), ('G', m['G'])):
            dif.verifica('bgState', bs.get(k) == esp and type(bs.get(k)) is type(esp), lambda k=k, esp=esp: f"{e}bgState().{k} = {bs.get(k)!r} ≠ {esp!r}")
        if m['ok']:
            gr = {x.get('id'): x for x in (bs.get('grp') or [])}
            for i in IDS:
                x = gr.get(i, {})
                dif.verifica('bgState', x.get('a') == m['a'][i] and x.get('s') == m['s'][i] and x.get('r') == m['r'][i],
                             lambda i=i, x=x: f"{e}bgState().grp[{i}] = {x} ≠ a {m['a'][i]} s {m['s'][i]} r {m['r'][i]}")
    # --- Lo que te queda en bgState/leftNow: lo lee la prueba como número en pantalla (arriba), aquí además la función
    # --- la tarjeta
    card = rd['card']
    btns = r2['btns']
    en_vista = lambda frag: [b for b in btns if frag.casefold() in b['t'].casefold()]   # noqa: E731
    if not m['card']:
        dif.verifica('tarjeta', card is None, f'{e}hay #bgCard sin salario o sin lo básico (inc {m["inc"]}, ess {m["ess"]})')
        dif.verifica('tarjeta', not en_vista(T('bg_all_row')), f'{e}«{T("bg_all_row")}» sin tarjeta')
        dif.verifica('tarjeta', not en_vista(T('pf_paste')), f'{e}«Pegar lo del banco» sin tarjeta')
        dif.verifica('tarjeta', not en_vista(T('pf_hand')), f'{e}«{T("pf_hand")}» sin tarjeta')
        dif.verifica('tarjeta', rd['mes'] is None or rd['mes']['hint'] is None, f'{e}la frase del ✓ de «Tu mes» sin tarjeta (6ad.3)')
        dif.verifica('tarjeta', rd['mes'] is None or rd['mes']['bgMore'] is None, f'{e}fila −G sin tarjeta')
    else:
        if not m['ok']:
            if card is None:
                dif.mal('tarjeta', f'{e}falta #bgCard con tarjeta (inc {m["inc"]}, ess {m["ess"]}, PRO {"sí" if m["on"] else "no"}, sin grupos válidos)')
            else:
                dif.verifica('tarjeta', card['big'] == sg(m['X'], cur), lambda: f"{e}#bgCard .big {card['big']!r} ≠ {sg(m['X'], cur)} (M {m['M']}, Sg {m['Sg']})")
                sub = T('bg_over_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_of', amount=din(m['M'], cur))
                dif.verifica('tarjeta', hay(sub, card['texto']), lambda: f"{e}falta «{sub}» en {card['texto'][:120]!r}")
                otro = T('bg_of', amount=din(m['M'], cur)) if m['X'] < 0 else T('bg_over_of', amount=din(m['M'], cur))
                dif.verifica('tarjeta', not hay(otro, card['texto']), f'{e}dice «{otro}» sin tocarle')
                dif.verifica('tarjeta', hay(T('bg_title'), card['texto']), f"{e}falta el título «{T('bg_title')}»")
                dif.verifica('tarjeta', not card['cajas'], f"{e}sin grupos y la tarjeta trae {len(card['cajas'])} cajitas")
                dif.verifica('tarjeta', rd['otros'] is None, f"{e}sin grupos y hay #bgOther")
                dif.verifica('tarjeta', not hay(T('bg_hint'), card['texto']), f'{e}sin grupos y dice la frase de las cajitas «{T("bg_hint")}»')
                bg = card['barras_grande']
                esp = min(1.0, m['Sg'] / m['M']) if m['M'] > 0 else 0.0
                if not bg:
                    dif.mal('barras', f'{e}no encontré la barra grande de la tarjeta sin grupos')
                else:
                    b = bg[0]
                    dif.verifica('barras', b['ratio'] is not None and abs(b['ratio'] - esp) <= 0.013, lambda: f"{e}barra grande {b['ratio']} ≠ {esp:.3f}")
                    if esp > 0:
                        dif.verifica('barras', b.get('color') == rd['cta'], lambda: f"{e}la barra grande es {b.get('color')} y --cta es {rd['cta']}")
                # «Lo que anotaste · {Sg + O} ›» debajo de la barra, solo si hay algo anotado en el período
                anotado = m['Sg'] + m['O']
                filas = [b for b in btns if T('bg_all_row').casefold() in b['t'].casefold()]
                if anotado > 0:
                    dif.verifica('anotaste', len(filas) == 1, lambda: f'{e}«{T("bg_all_row")}» sale {len(filas)} veces con {anotado} anotado')
                    if filas:
                        f0 = filas[0]
                        dif.verifica('anotaste', din(anotado, cur) in tokens(f0['t']), lambda: f"{e}la fila dice {f0['t']!r} y no {din(anotado, cur)}")
                        dif.verifica('anotaste', '›' in f0['t'], f"{e}la fila no trae «›»")
                        dif.verifica('anotaste', f0['en'], f"{e}la fila no está dentro de #bgCard")
                        if r2['barra']:
                            dif.verifica('anotaste', f0['r'][1] >= r2['barra'][3] - 1, f"{e}la fila no está debajo de la barra")
                else:
                    dif.verifica('anotaste', not filas, f'{e}«{T("bg_all_row")}» sale sin nada anotado')
                # la puerta «Repartí lo básico en grupos ›»: solo con el PRO prendido sin grupos
                puerta = en_vista(T('bg_start'))
                if m['on']:
                    dif.verifica('puerta', len(puerta) >= 1, f'{e}PRO prendido sin grupos y falta «{T("bg_start")} ›»')
                else:
                    dif.verifica('puerta', not puerta, f'{e}PRO apagado y sale «{T("bg_start")} ›»')
        # «Pegar lo del banco» debajo de la tarjeta; «Anotar a mano» al final; la fila del PRO
        pegar = en_vista(T('pf_paste'))
        dif.verifica('botones', len(pegar) == 1, lambda: f'{e}«{T("pf_paste")}» sale {len(pegar)} veces')
        if pegar and r2['card']:
            dif.verifica('botones', pegar[0]['r'][1] >= r2['card'][3] - 1, f'{e}«Pegar lo del banco» no está debajo de la tarjeta')
        mano = en_vista(T('pf_hand'))
        dif.verifica('botones', len(mano) == 1, lambda: f'{e}«{T("pf_hand")}» sale {len(mano)} veces')
        if mano and pegar and not mano[0].get('oc'):      # K134 · con la fila 26 «Anotar a mano» no se ve en Tu plata: no hay orden que medir
            dif.verifica('botones', mano[0]['r'][1] > pegar[0]['r'][1], f'{e}«Anotar a mano» no está al final (debajo de lo pegado)')
        # la frase del ✓ debajo del total de «Tu mes»
        mes = rd['mes']
        dif.verifica('tumes', mes is not None and mes['hint'] is not None, f'{e}falta la frase del ✓ de «Tu mes» con tarjeta (6ad.3)')
    # la fila del PRO al final de Tu plata (apagado: «Presupuesto por grupo ›»; prendido: «Presupuesto PRO · Activo ›»)
    if SIN_PRO:
        # K134 · Sin PRO (6v8.45 punto 3): la fila del PRO sale de Tu plata; ni «Presupuesto PRO · Activo ›» ni «Presupuesto por grupo ›» que lleve a la hoja del PRO
        f = [b for b in btns if b['a'] == 'pf-pro' or T('pp_off_t').casefold() in b['t'].casefold()]   # «Presupuesto PRO» / «PRO budget» (pf_active solo, «On», cae dentro de «month»)
        dif.verifica('filaPro', not f, lambda: f"{e}sin el PRO sigue la fila del PRO: {[b['t'] for b in f]}")
        dif.verifica('filaPro', not any('Anotá lo que gastás' in b['t'] or 'Log what you spend' in b['t'] for b in btns), f'{e}sigue la fila vieja «Anotá lo que gastás»')
        dif.verifica('fila35', r2.get('junto', True), f'{e}fila 35: #bgCard salió de la pantalla y «Pegar lo del banco» no salió con ella')
    elif m['on']:
        f = [b for b in btns if b['a'] == 'pf-pro' or T('pp_off_t').casefold() in b['t'].casefold()]
        dif.verifica('filaPro', any(T('pf_active').casefold() in b['t'].casefold() and T('pp_off_t').casefold() in b['t'].casefold() for b in f),
                     lambda: f"{e}PRO prendido y falta «{T('pp_off_t')} · {T('pf_active')} ›»: {[b['t'] for b in f]}")
    else:
        f = [b for b in btns if T('pf_row').casefold() in b['t'].casefold()]
        dif.verifica('filaPro', len(f) >= 1, f'{e}PRO apagado y falta la fila «{T("pf_row")} ›»')
        dif.verifica('filaPro', not any('Anotá lo que gastás' in b['t'] or 'Log what you spend' in b['t'] for b in btns), f'{e}sigue la fila vieja «Anotá lo que gastás»')
    # --- la quincena
    q = rd['quin']
    if Q is None:
        if m['card']:      # sin tarjeta (sin salario o sin lo básico) el spec no dice si hay cajitas: no se exige nada
            dif.verifica('quincena', q is None, lambda: f'{e}hay cajitas de la quincena y el modelo dice que no: {q}')
            dif.verifica('quincena', r2['frase'] is None, f"{e}hay #pfQuin sin cajita")
    else:
        if q is None:
            dif.mal('quincena', f'{e}falta la cajita de la quincena (#pfQNow) o las dos cajas de su hoja (#pfQB1, #pfQB2)')
        else:
            v1, v2 = a_num(q['q1']), a_num(q['q2'])
            if Q['exacta']:
                dif.verifica('quincena', v1 == Q['q1p'], lambda: f"{e}Primera dice {q['q1']} y el modelo {sg(Q['q1p'], cur)} (h {Q['h']}, G {Q['G']}, q1 {Q['q1']})")
                dif.verifica('quincena', v2 == Q['q2p'], lambda: f"{e}Segunda dice {q['q2']} y el modelo {sg(Q['q2p'], cur)} (h {Q['h']}, G {Q['G']}, q2 {Q['q2']})")
            dif.verifica('suma', v1 is not None and v2 is not None and abs((v1 + v2) - Q['queda']) <= 0.5,
                         lambda: f"{e}las cajitas suman {v1}+{v2}={None if v1 is None or v2 is None else v1 + v2} y «Lo que te queda» es {Q['queda']}")
            # v7.95 · spec 6an: las cajas de la hoja dicen «Del 1 al 15» / «Del 16 al fin de mes» y «Queda»; afuera, la cajita de hoy dice «Esta quincena · …» y «te queda» / «te falta»
            dif.verifica('quincena', hay(T('pp_q1'), q['t1']) and hay(T('pp_q2'), q['t2']), f"{e}las cajas de la hoja no dicen Del 1 al 15 / Del 16 al fin de mes: {q['t1']!r} {q['t2']!r}")
            dif.verifica('quincena', hay(T('pp_rest'), q['t1']) and hay(T('pp_rest'), q['t2']), f"{e}las cajas de la hoja no dicen «{T('pp_rest')}»")
            ah = q.get('ahora') or {}
            # v7.95 · spec 6an.4.1 (Wilmer, 3 nov 14:29:15Z, «A · Arrastra lo que faltó»): del 16 en adelante la cajita es la caja de la segunda más mín(0, la de la primera)
            # v7.97 · spec 6an.5: del 1 al 15 también arrastra lo que falta de la segunda: la caja de la primera más mín(0, la de la segunda)
            # v7.113 · spec 6bl.1 (Wilmer eligió «L», 10 nov 02:20:17Z): del 16 al fin de mes la cajita es «Lo que te queda» (Q['queda'], el modelo, no las cajas de la hoja);
            # el 6an.4 de arriba ya no vale del 16 en adelante. Del 1 al 15 sigue lo de 6an.5.
            vh = (None if v1 is None or v2 is None else v1 + min(0, v2)) if Q['h'] == 1 else Q['queda']
            dif.verifica('quincena', ah.get('eb') == T('pf_qn1' if Q['h'] == 1 else 'pf_qn2'), lambda: f"{e}la cajita de hoy dice {ah.get('eb')!r} (h {Q['h']})")
            dif.verifica('quincena', a_num(ah.get('num')) == vh and ah.get('sub') == T('pf_q_falta' if (vh is not None and vh < 0) else 'pf_q_queda'),
                         lambda: f"{e}la cajita de hoy dice {ah.get('num')} / {ah.get('sub')!r} y la regla esperada (6an.5 del 1 al 15; 6bl.1 «Lo que te queda» del 16 en adelante) {vh}")
            dif.verifica('quincena', not frases_en(r2.get('fuera') or '', D, lang), lambda: f"{e}hay una frase de la quincena fuera de la hoja: {r2.get('fuera')!r}")
            if Q['exacta']:
                fr = frases_en(r2['frase'], D, lang)
                esp = {}
                if Q['move'] is not None:
                    esp['move'] = Q['move']
                elif Q['short'] is not None:
                    esp['short'] = Q['short']
                dif.verifica('frase', fr == esp, lambda: f"{e}la frase de la quincena dice {fr} ({r2['frase']!r}) y el modelo {esp} (h {Q['h']}, G {Q['G']}, q1' {Q['q1p']}, q2' {Q['q2p']}, qh {Q['qh']})")


# ---------------------------------------------------------------- revisar una pantalla entera
async def revisar87(pg, est, reloj, D, con_hoy=True, etiqueta='', aplicar=True, tab='savings'):
    """Pone `est` (o usa el S de la página si aplicar=False), dibuja Tu plata (y lee Hoy) y compara todo con el modelo de 6ad. Devuelve (dif, m, Q, rd, r2, hoy_rd)."""
    hoy = hoy_de(reloj)
    if aplicar:
        await aplicar_estado(pg, est, reloj, tab=tab)
    else:
        est = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}tab='savings';render(true)}")
        await esperar(pg, 120)
    lang = est.get('lang', 'es')
    hoy_rd = await leer_hoy(pg) if con_hoy else None
    for intento in (0, 1):
        mp = await partes(pg)
        rd = await leer(pg, D, lang)
        r2 = await leer2(pg)
        m = modelo87(est, hoy, mp)
        Q = quincena87(est, hoy, mp, m)
        dif = DifC()
        dif.verifica('control', mp['dias'] == m['dias'] and mp['last'] == iso(m['L']), lambda: f"{etiqueta}paydays() {mp['last']}/{mp['dias']} ≠ {iso(m['L'])}/{m['dias']}")
        dif.verifica('control', mp['ess'] == jsround(est['essentials']) and mp['inc'] == jsround(est['salary']), f'{etiqueta}monthParts() ess/inc ≠ el estado')
        comparar87(dif, m, Q, rd, r2, hoy_rd, D, lang, etiqueta)
        if 'barras' not in dif.d:
            break
        await esperar(pg, 500)
    return dif, m, Q, rd, r2, hoy_rd, est


# ---------------------------------------------------------------- estados al azar (semilla fija)
def estado_azar87(rng, i, forzar=None):
    """Un estado completo (con la forma que guarda la app) y el reloj. `forzar`: dict con claves a fijar: on, grp ('valida'|'suma'|'ninguno'|'cero'), pro (False = sin S.pro),
    q (True/False), deudas (True/False), tarjeta (True/False), gastos_n."""
    f = forzar or {}
    dolar = rng.random() < 0.10
    k = 1000 if not dolar else 2
    lang = 'en' if rng.random() < 0.25 else 'es'
    payday = rng.choice([15, 15, 24, 24, 30, 30, 31, 1, 5, 10, 28, 29, rng.randint(1, 31)])
    hoy = datetime.date(2026, 9, 1) + datetime.timedelta(days=rng.randint(0, 220))
    reloj = f'{hoy.isoformat()}T10:00:00-06:00'
    con_tarjeta = f.get('tarjeta', rng.random() > 0.10)
    if con_tarjeta:
        salary = rng.randint(500, 3200) * k + rng.choice([0, 0, 0, 137, 500])
        ess = int(salary * rng.uniform(0.25, 0.9)) or 1
        if rng.random() < 0.5:
            ess = max(1, (ess // k) * k)
    else:
        modo = rng.choice(['sin_sal', 'sin_ess', 'nada'])
        salary = 0 if modo in ('sin_sal', 'nada') else rng.randint(500, 3200) * k
        ess = 0 if modo in ('sin_ess', 'nada') else rng.randint(100, 2000) * k
    debts, budget = [], 0
    if f.get('deudas', rng.random() < 0.20) and salary:
        nd = rng.randint(1, 2)
        for j in range(nd):
            bal = rng.randint(50, 3000) * k
            mn = max(1, int(bal * rng.uniform(0.03, 0.06)))
            debts.append(deuda(f'd{j}', f'Deuda {j}', rng.choice(['card', 'loan']), bal, mn, rng.randint(1, 28), apr=rng.choice([0, 12, 24, 36])))
        budget = sum(d['min'] for d in debts) + rng.choice([0, rng.randint(1, 60) * k])
    fund = rng.choice([0, 0, rng.randint(1, 15) * 10 * (k // 10 if k >= 10 else 1) if not dolar else rng.randint(1, 100)])
    yearly = [{'id': f'y{j}', 'name': f'Gasto {j}', 'amount': rng.randint(12, 360) * k, 'month': rng.randint(1, 12)} for j in range(rng.choice([0, 0, 1]))]
    e = estado(debts, [], fund={'balance': 0, 'monthly': fund, 'log': []}, yearly=yearly, salary=salary, essentials=ess, payday=payday,
               budget=budget, name='Ana', lang=lang, theme='light', cur='$' if dolar else '₡')
    e['tips'] = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
    e['toured'] = True
    if f.get('pro', True) is False or (f.get('pro') is None and rng.random() < 0.08):
        return e, reloj, hoy                                          # sin S.pro (quien nunca abrió el PRO)
    on = f['on'] if 'on' in f else (rng.random() < 0.5)
    pro = {'on': on, 'g': [], 'q': {'on': False, 'a': 0}}
    forma = f.get('grp') or rng.choices(['valida', 'suma', 'ninguno', 'cero'], [0.45, 0.17, 0.28, 0.10])[0]
    if forma == 'valida' and ess > 0:
        pro['grp'] = _grupos(rng, _partir(rng, ess, 5, 0.2))
    elif forma == 'suma' and ess > 0:
        a = _partir(rng, max(1, int(ess * rng.choice([0.5, 0.9, 1.1, 1.5]))), 5, 0.2)
        if sum(a) == ess:
            a[0] += 1
        pro['grp'] = _grupos(rng, a)
    elif forma == 'cero':
        pro['grp'] = _grupos(rng, [0, 0, 0, 0, 0])
    L, N, dias = periodo(hoy, payday)
    base = max(ess, 1000 if not dolar else 5)
    n = f.get('gastos_n', rng.choice([0, 0, 3, 8, 15, 25]))
    for j in range(n):
        r = rng.random()
        if r < 0.66:
            d = L + datetime.timedelta(days=rng.randint(0, max(0, (hoy - L).days)))
        elif r < 0.88:
            d = L - datetime.timedelta(days=rng.randint(1, 38))
        else:
            d = hoy + datetime.timedelta(days=rng.randint(1, 8))
        k_ = rng.choice(IDS) if rng.random() > 0.2 else OTROS
        a_ = max(1, int(base / 5 * rng.uniform(0.02, 1.8)))
        pro['g'].append({'id': f'x{j}', 'd': d.isoformat(), 'a': a_, 'k': k_, 'm': rng.choice(['', 'AUTOMERCADO', 'Taxi']), 'src': rng.choice(['mano', 'pegado'])})
    quin = f['q'] if 'q' in f else (rng.random() < 0.45)
    if quin and salary > 1:
        pro['q'] = {'on': True, 'a': rng.randint(1, max(1, salary - 1))}
    e['pro'] = pro
    return e, reloj, hoy


def _partir(rng, total, n=5, ceros=0.2):
    if total <= 0:
        return [0] * n
    vivos = [i for i in range(n) if rng.random() > ceros] or [rng.randrange(n)]
    cortes = sorted(rng.randint(0, total) for _ in range(len(vivos) - 1))
    partes_ = [b - a for a, b in zip([0] + cortes, cortes + [total])]
    out = [0] * n
    for i, p in zip(vivos, partes_):
        out[i] = p
    return out


def _grupos(rng, a):
    return [{'id': i, 'n': '', 'a': a[j], 'c': rng.choice(COLORES)} for j, i in enumerate(IDS)]


def con_valida(est, rng=None):
    """Copia de `est` con 5 grupos válidos que suman lo básico (si hay lo básico), PRO prendido."""
    import copy
    e = copy.deepcopy(est)
    ess = jsround(e['essentials'])
    rng = rng or random.Random(ess)
    pro = e.get('pro') if isinstance(e.get('pro'), dict) else {'g': [], 'q': {'on': False, 'a': 0}}
    pro['on'] = True
    pro['grp'] = _grupos(rng, _partir(rng, ess, 5, 0.2))
    e['pro'] = pro
    return e


# ---------------------------------------------------------------- regla 6: lo que escribe quien usa la app se escapa con esc()
XSS_IMG = '<img src=x onerror=window.__xss=1>'
XSS_B = '<b>x</b>'


def gastos_hostiles(desde=900, d='2026-10-27'):
    """Dos gastos del período con nombres que son HTML (1000 y 2000): `bgRow` y la hoja del gasto tienen que mostrarlos como texto."""
    return [gasto(desde, d, 1000, OTROS, XSS_IMG), gasto(desde + 1, d, 2000, 'comida', XSS_B)]


XSS_JS = r"""([img, b])=>{const sh=document.getElementById('sheet'); if(!sh)return {abierta:false};
  const t=sh.innerText||'';
  return {abierta:sh.classList.contains('open'), xss:(window.__xss===undefined?null:window.__xss),
          imgs:sh.querySelectorAll('img[src="x"]').length, negritas:[...sh.querySelectorAll('b')].filter(e=>e.textContent==='x').length,
          ve_img:t.includes(img), ve_b:t.includes(b)}}"""


async def leer_xss(pg):
    return await pg.evaluate(XSS_JS, [XSS_IMG, XSS_B])


def xss_ok(v, ver_img=True, ver_b=True):
    """Nada se ejecutó ni se dibujó como etiqueta, y el texto se ve tal cual (los dos, en la lista; el que toque, en la hoja del gasto)."""
    return bool(v.get('abierta')) and v.get('xss') is None and v.get('imgs') == 0 and v.get('negritas') == 0 and (v.get('ve_img') or not ver_img) and (v.get('ve_b') or not ver_b)
