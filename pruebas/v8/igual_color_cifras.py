"""igual_color_cifras · K233 (la directora, 1 dic 07:37Z): las CIFRAS de la v8 contra la app de antes del color (2cad764c), con cada diferencia atribuida
a su sección del spec. Va con v7114/igual_color.py en su forma b (la punta con el color apagado); entre las dos cubren lo que medía la forma de antes.

Los estados, la referencia y las lecturas son los de la forma de antes de igual_color (v7113/igual7112.py: estados fijos, «muchas» con 7 a 25 deudas y
IGUAL_N al azar; 2cad764c con los parches de 6bn.8 b, 6bq y v7116/permitido7116.py). En la hoja de la plata extra se contesta «De otro lado» (spec 6v8.78
punto 2; Revisión 2, revision/2026-12-01-k233/INFORME.md, H1). Solo se comparan cifras:
  · pantalla (pestañas, hojas, Armá tu plan): cada renglón con número es un dato con su rótulo; la misma clave con otros números es una diferencia.
    La forma de leer es la de Revisión 2 (guiones/clasificar2.py y clasificar3.py, sin el filtro de «la cifra está en otro lado»), copiada aquí.
    «tocaba pagar el N» es la misma clave que «toca pagar el N» (6v8.86 T1, Wil 25 nov 14:34:08Z).
  · valores internos: M, sim, simO, pq, mvp, mp, free, left, quin, G, sug y nxt, tal cual.
  · después de tocar «Ya pagué» y la plata extra: las cifras de la pantalla.
Cada diferencia tiene que caer en una sección; si no, la prueba FALLA y la nombra (va a una fila nueva de PENDIENTES):
  · con interruptor (se comprueba: con el interruptor apagado en la app, la diferencia se va):
      6v8.115 K248 (Wil 1 dic 02:27:14Z) __k248 · 6v8.92 «Mostrar ₡0» (Wil 29 nov 05:55:27Z) __v8MinCero · 6v8.113 K236 (Wil 30 nov 23:27:37Z) __k236 ·
      6v8.108 K179 (Wil 29 nov 18:46:15Z) __k179, con 6v8.112 K242 punto 4 (Wil 1 dic 01:37:28Z) __k242 ·
      6v8.129 K287 (Wil 1 dic 22:30:23Z) __k287 · 6v8.121 K257 (Wil 1 dic 07:32:45Z) __k257 · 6v8.125 K258 (Wil 1 dic 16:14:44Z) __k258 ·
      6v8.126 K280–K282 (Wil 1 dic 18:49:19Z) __k280 __k281 __k282 · 6v8.116 K250 (sin tarjeta: U2 regla 2) __k250 ·
      6v8.123 K263 (Wil 1 dic 08:34:48Z) __k263 (paso 5: la fila a medias sin «cuota» o «mínimo» y la fila «Ya pagaste este mes»)
  · sin interruptor (se comprueba con una regla sobre la app):
      6v8.86 A4 (Wil 25 nov 14:34:08Z) «en N deudas»: N = deudas con saldo · 6v8.87 A7 (Wil 25 nov 14:34:12Z) «Entradas y salidas | N»: N = fundMoves() ·
      6v8.39 (Wil 17 nov 14:43:18Z) «meses de trabajo»: las dos cifras iguales en 14 cifras significativas (la cuenta en céntimos contra la de coma flotante)
  · 6bs (N3 a N5, Wil 11 nov; la referencia es de antes de cuoPlan): «faltan N» de una compra a cuotas a medias, con permitido7114.permitir_6bs (la cuenta
    de v7114/ref_6bs.py en la app); si esa cuenta encuentra algo mal, FALLA. Lo que dice de la tarjeta de Hoy (6bs.1 punto 6) no es cifra: nota_6bs_hoy.
  · no son cifra (se cuentan y se listan): fila 31 («queda en cero» / «pays it off»: el monto del mes pasó a «Este mes») y nombres («Deuda N» en otro orden)
Controles: MUTANTE=1 (la app con freeCash() + 1) tiene que dar diferencias sin sección; ATRIB=0 no apaga interruptores (las de K248, 6v8.92, K236 y K179
quedan sin sección).
Uso (desde pruebas/): CHROME=… IGUAL_N=60 python3 v8/igual_color_cifras.py   (SOLO=prefijo,…; FALLAS=archivo). Solo Chromium; no comprobado en iPhone.
"""
import asyncio, collections, copy, json, os, random, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7113')); sys.path.insert(0, os.path.join(AQUI, '..', 'v7114')); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import igual7112 as I  # noqa: E402
import igual7113 as I13  # noqa: E402
import permitido7114 as P  # noqa: E402
import permitido7116 as Q  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

I.REF = os.environ.get('REF', '2cad764c')
N = int(os.environ.get('IGUAL_N', '60'))
MUT = os.environ.get('MUTANTE', '')
ATRIB = os.environ.get('ATRIB', '1') != '0'
S_VIEJO_68 = "L.unshift({k:'agui',"
import igual_color as IC  # noqa: E402  (la forma b: sus estados «muchas» y el toque de «De otro lado» en la hoja de la plata extra, 6v8.78 punto 2)
assert IC.XOTRO and IC.OTRO_JS in I.LEER, 'igual_color tiene que contestar «De otro lado» (IGUAL_XOTRO no puede ser 0 aquí)'
acciones = IC.acciones


# ---------------------------------------------------------------- cifras por rótulo (de Revisión 2, guiones/clasificar2.py y clasificar3.py)
NUM = re.compile(r'[−-]?\d[\d,]*(?:\.\d+)?')
LET = re.compile(r'[a-záéíóúñü]', re.I)
INTERNOS = ('M', 'sim', 'simO', 'pq', 'mvp', 'mp', 'free', 'left', 'quin', 'G', 'sug', 'nxt')


def norm(s):
    s = re.sub(r'\s+', ' ', s.replace(' ', ' ')).strip().lower()
    return s.replace('tocaba pagar el', 'toca pagar el').replace('was due the', 'due the').replace('due on the', 'due the')   # 6v8.86 T1


def items(txt):
    d = collections.defaultdict(list); rot = ''
    for ln in (txt or '').split('\n'):
        l = norm(ln)
        if not l: continue
        ns = NUM.findall(l)
        if not ns:
            if LET.search(l): rot = l[:60]
            continue
        tpl = NUM.sub('#', l)
        key = tpl if LET.search(tpl) else (rot + ' | ' + tpl)
        d[key].append(tuple(x.replace(',', '').replace('−', '-') for x in ns))
        if LET.search(tpl): rot = tpl[:60]
    return d


def cifras(a, b):
    """[[dónde, rótulo, cifras de la referencia, cifras de la app]] para cada rótulo que está en las dos pantallas con otras cifras."""
    out = []
    for g in ('tabs', 'hojas', 'wiz'):
        for t in sorted(set(a.get(g) or {}) | set(b.get(g) or {})):
            x, y = (a.get(g) or {}).get(t), (b.get(g) or {}).get(t)
            if x == y or x is None or y is None: continue
            ia, ib = items(x), items(y)
            for k in sorted(set(ia) & set(ib)):
                if set(ia[k]) != set(ib[k]): out.append([g + '_' + t, k, ib[k], ia[k]])
    return out


def cifras_texto(x, y, donde):
    ia, ib = items(x), items(y)
    return [[donde, k, ib[k], ia[k]] for k in sorted(set(ia) & set(ib)) if set(ia[k]) != set(ib[k])]


def internos(a, b):
    return sorted(c for c in INTERNOS if a.get(c) != b.get(c))

# ---------------------------------------------------------------- las secciones
NO_CIFRA = [('nombres', r'^deuda #$', 'no es cifra: nombres «Deuda N» en otro orden'),
            ('fila31', r'pays it off|queda en cero', 'no es cifra: fila 31, el monto del mes pasó a «Este mes» y el de la derecha es el saldo')]
CON_INT = [('K248', r'meses antes que pagando|months sooner than paying', ['__k248'], '6v8.115 K248 (Wil 1 dic 02:27:14Z)'),
           ('6v8.92', r'^(pago mínimo|installment a month|minimum payment|installment|cuota del mes) \| ₡#$', ['__v8MinCero'], '6v8.92 «Mostrar ₡0» (Wil 29 nov 05:55:27Z)')]
SIN_INT = [('A4', r'^(across # debts\.|en # deudas\.)$', '6v8.86 A4 (Wil 25 nov 14:34:08Z)'),
           ('A7', r'^(entradas y salidas|money in and out) \| #$', '6v8.87 A7 (Wil 25 nov 14:34:12Z)'),
           ('6v8.39', r'meses de trabajo|months of work', '6v8.39 (Wil 17 nov 14:43:18Z)')]
ESTADO = [('K236', ['__k236'], '6v8.113 K236 (Wil 30 nov 23:27:37Z)'), ('K179', ['__k179'], '6v8.108 K179 (Wil 29 nov 18:46:15Z)'),
          ('K179+K242', ['__k179', '__k242'], '6v8.108 K179 con 6v8.112 K242 punto 4 (Wil 1 dic 01:37:28Z)'),
          ('K287', ['__k287'], '6v8.129 K287 (Wil 1 dic 22:30:23Z)'),
          ('K257', ['__k257'], '6v8.121 K257 (Wil 1 dic 07:32:45Z)'),
          ('K258', ['__k258'], '6v8.125 K258 (Wil 1 dic 16:14:44Z)'),
          ('K280-K282', ['__k280', '__k281', '__k282'], '6v8.126 K280, K281 y K282 (Wil 1 dic 18:49:19Z)'),
          ('K250', ['__k250'], '6v8.116 K250 (sin tarjeta: U2 regla 2, Wil 6 oct)'),
          ('K263', ['__k263'], '6v8.123 K263 (Wil 1 dic 08:34:48Z y 08:43:19Z)')]
# spec 6bs (N3 a N5, Wil 11 nov): la referencia 2cad764c es de antes de cuoPlan. permitido7114.permitir_6bs comprueba en la app los números de las compras a
# cuotas de las tres clases contra la cuenta del spec (v7114/ref_6bs.py) y los tapa en copias; la diferencia que se va con eso es de 6bs, si la cuenta no
# encontró nada mal. Lo que permitir_6bs dice de la tarjeta de Hoy (6bs.1 punto 6) no es cifra: se lista aparte, no falla aquí.
SEIS_BS = '6bs (N3, N4 y N5, Wil 11 nov): compras a cuotas a medias, la cuenta de v7114/ref_6bs.py'
SECCION = {'6bs': SEIS_BS, **{n: d for n, _, d in NO_CIFRA}, **{n: d for n, _, _, d in CON_INT}, **{n: d for n, _, d in SIN_INT}, **{n: d for n, _, d in ESTADO}}


def regla_sin_int(g, e, ctx):
    """La regla de cada sección sin interruptor, sobre la app (ctx: deudas con saldo, fundMoves)."""
    app = {x for t in e[3] for x in t}; ref = {x for t in e[2] for x in t}
    if g == 'A4': return app == {str(ctx['con_saldo'])}
    if g == 'A7': return app == {str(ctx['fondo'])}
    if g == '6v8.39':
        try:
            pa = sorted(float(x) for x in app); pr = sorted(float(x) for x in ref)
            return len(pa) == len(pr) and all(abs(u - v) <= 1e-13 * max(abs(u), abs(v), 1) for u, v in zip(pa, pr))
        except ValueError:
            return False
    return False


async def main():
    nuevo_txt = open(I.HTML, encoding='utf-8').read()
    if MUT == '1':
        k = 'function freeCash('
        assert nuevo_txt.count(k) == 1, 'el mutante 1 no aplicó'
        nuevo_txt = nuevo_txt.replace(k, 'function freeCash(...a){return freeCash0(...a)+1;}\nfunction freeCash0(', 1)
    vs = I.git('show', I.REF + ':app/index.html').decode('utf-8')
    assert vs.count(S_VIEJO_68) == 1 and vs.count(I13.H_VIEJO) == 1, 'la referencia no tiene el paso del aguinaldo como se esperaba'
    v68 = Q.parchear(vs.replace(S_VIEJO_68, I13.S_SPEC).replace(I13.H_VIEJO, I13.H_SPEC))
    viejo = P.parchear_ref(v68).encode('utf-8')
    rng = random.Random(I.SEMILLA)
    F = I.fijos() + IC.muchas(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    if os.environ.get('SOLO'):
        quiero = tuple(os.environ['SOLO'].split(','))
        casos = [(k, c) for k, c in enumerate(casos) if c[0].startswith(quiero)]
    else:
        casos = list(enumerate(casos))
    cuenta = P.cuenta_nueva(); CQ = Q.cuenta_nueva()
    R = {'resumen': 'igual_color_cifras', 'ref': I.REF, 'mutante': MUT or None, 'atrib': ATRIB, 'casos': 0, 'acciones': 0,
         'por_seccion': collections.defaultdict(list), 'sin_seccion': [], 'estados_con_cifra': 0, 'nota_6bs_hoy': [], 'mal_6bs': []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pn = await I.abrir(br, nuevo_txt.encode('utf-8'), False, 'app', F0); pv = await I.abrir(br, viejo, True, 'ref', F0)

        async def leer_app(st, dia, wiAmt, xAmt, nom, apagar=()):
            await pn.evaluate("(xs)=>{for(const x of xs)window[x]=false}", list(apagar))
            try:
                a = await I.cargar_leer(pn, st, dia, wiAmt, xAmt, F0, nom)
                ctx = await pn.evaluate("()=>({con_saldo:S.debts.filter(d=>d.balance>.005).length,fondo:(typeof fundMoves==='function'?fundMoves():null)})")
            finally:
                await pn.evaluate("(xs)=>{for(const x of xs)delete window[x]}", list(apagar))
            Q.normaliza(a, CQ); P.normaliza(a, cuenta)
            return a, ctx

        async def tocar(pg, ch, apagar=()):
            await pg.evaluate("(xs)=>{for(const x of xs)window[x]=false}", list(apagar))
            try:
                await pg.evaluate(I.SEMBRAR); return await acciones(pg, ch)
            finally:
                await pg.evaluate("(xs)=>{for(const x of xs)delete window[x]}", list(apagar))

        for k, (nom, st, dia, con, enorme) in casos:
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            b = P.normaliza_ref(await I.cargar_leer(pv, st, dia, wiAmt, xAmt, F0, nom))
            a, ctx = await leer_app(st, dia, wiAmt, xAmt, nom)
            difs = cifras(a, b); ints = internos(a, b)
            a6, b6 = copy.deepcopy(a), copy.deepcopy(b)
            m6 = P.permitir_6bs(a6, b6, cuenta)
            m6_mal = [x for x in m6 if 'hoy_ultima_cuota' not in x]
            R['nota_6bs_hoy'] += [dict(x, caso=nom) for x in m6 if 'hoy_ultima_cuota' in x]
            R['mal_6bs'] += [dict(x, caso=nom) for x in m6_mal]
            d6 = cifras(a6, b6) if difs and not m6_mal else None
            hacer = k < nf or k % I.ACC == 0
            A = B = None
            if hacer:
                R['acciones'] += 1
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                B = await tocar(pv, ch); A = await tocar(pn, ch)
                tb = next((x for x in B if isinstance(x, str) and not x.startswith('[[')), '')
                ta = next((x for x in A if isinstance(x, str) and not x.startswith('[[')), '')
                difs += cifras_texto(ta, tb, 'despues_de_tocar')
            if difs or ints:
                R['estados_con_cifra'] += 1
            cache = {}

            async def con_apagado(cfg):
                key = tuple(cfg)
                if key not in cache:
                    a2, _ = await leer_app(st, dia, wiAmt, xAmt, nom, cfg)
                    d2 = cifras(a2, b); i2 = internos(a2, b)
                    if hacer:
                        A2 = await tocar(pn, ch, cfg)
                        ta2 = next((x for x in A2 if isinstance(x, str) and not x.startswith('[[')), '')
                        d2 += cifras_texto(ta2, tb, 'despues_de_tocar')
                    cache[key] = (d2, i2)
                return cache[key]
            for e in difs:
                g = next((n for n, pat, _ in NO_CIFRA if re.search(pat, e[1])), None)
                if g is None:
                    g = next((n for n, pat, _ in SIN_INT if re.search(pat, e[1]) and regla_sin_int(n, e, ctx)), None)
                if g is None and d6 is not None and not any(x[0] == e[0] and x[1] == e[1] for x in d6): g = '6bs'
                if g is None and ATRIB:
                    for n, pat, cfg, _ in CON_INT:
                        if re.search(pat, e[1]):
                            d2, _ = await con_apagado(cfg)
                            if not any(x[0] == e[0] and x[1] == e[1] for x in d2): g = n
                            break
                if g is None and ATRIB:   # las de un estado entero (K236, K179, K179 con K242): con el interruptor apagado la diferencia se va
                    for n, cfg, _ in ESTADO:
                        d2, _ = await con_apagado(cfg)
                        if not any(x[0] == e[0] and x[1] == e[1] for x in d2): g = n; break
                if g is None: R['sin_seccion'].append({'caso': nom, 'donde': e[0], 'rotulo': e[1], 'ref': e[2], 'app': e[3]})
                else: R['por_seccion'][g].append(nom)
            for c in ints:
                g = None
                if ATRIB:
                    for n, cfg, _ in ESTADO:
                        _, i2 = await con_apagado(cfg)
                        if c not in i2: g = n; break
                if g is None: R['sin_seccion'].append({'caso': nom, 'interno': c, 'app': str(a.get(c))[:200], 'ref': str(b.get(c))[:200]})
                else: R['por_seccion'][g + ' (interno)'].append(nom)
        await br.close()
    for d in I.TMP:
        shutil.rmtree(d, True)
    R['por_seccion'] = {g: {'seccion': SECCION.get(g.split(' ')[0], '?'), 'estados': sorted(set(v)), 'n': len(set(v))} for g, v in sorted(R['por_seccion'].items())}
    R['errores_consola'] = I.ERRS[:10]
    if os.environ.get('FALLAS'):
        json.dump(R, open(os.environ['FALLAS'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    R['sin_seccion_n'] = len(R['sin_seccion']); R['sin_seccion'] = R['sin_seccion'][:12]
    R['pasa'] = not R['sin_seccion_n'] and not I.ERRS and not R['mal_6bs']
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print(f"igual_color_cifras: {R['casos']} estados, {R['estados_con_cifra']} con alguna cifra distinta; diferencias sin sección {R['sin_seccion_n']}; 6bs mal {len(R['mal_6bs'])}; errores {len(I.ERRS)}")
    assert R['pasa'], 'igual_color_cifras: %d diferencias sin sección; errores %d' % (R['sin_seccion_n'], len(I.ERRS))


if __name__ == '__main__':
    asyncio.run(main())
