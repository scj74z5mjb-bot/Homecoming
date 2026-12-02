"""K349 · la sonda de K265 abre cada estado como la app (herramientas/sonda/abrir.js). Prueba de la sonda, no de la app.

Para cada estado: se guarda en localStorage, se abre la app de verdad (goto) y se lee S apenas termina de cargar (B). En la misma página,
__sondaAbrir(estado) (A) tiene que dar exactamente B (JSON con las claves ordenadas). Se cuenta también cuántos estados abre distinto la sonda
vieja de K265 (__sondaViejo: solo lo de load()); eso es lo que K349 dice que nadie había medido.
Cada paso hace falta: con cada uno apagado (window.__SONDA_SIN = load, bg, cap, drop, k287, ach, p69) al menos un estado da A ≠ B.
Estados: 12 dirigidos (cada uno toca un paso: k287 con un mes cerrado que el pago no cubrió, la deuda de la bienvenida que ya se anotó,
nombres de más de 40, grupos raros, achWait, el PRO apagado, saldo de menos de ₡1, sin color, aguinaldo sin año, día de pago 15.5, forma rota)
y N al azar (semilla 349; N=60 por defecto). Reloj fijo, 2 dic 2026 10:00 en Costa Rica. Solo Chromium.
Uso: desde pruebas/, python3 v8/sonda_abrir.py   (APPDIR= otra carpeta; N=; SALIDA=archivo.json). Sale con 1 si algo falla; dice «X de Y».
"""
import asyncio, copy, json, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import _c116 as C  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
ABRIR = open(os.path.join(RAIZ, 'herramientas', 'sonda', 'abrir.js'), encoding='utf-8').read()
RELOJ = '2026-12-02T10:00:00-06:00'
N = int(os.environ.get('N', '60'))
PASOS = ['load', 'bg', 'cap', 'drop', 'k287', 'ach', 'p69']

CANON = "o=>JSON.stringify(o,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)?Object.keys(v).sort().reduce((a,x)=>(a[x]=v[x],a),{}):v)"


def d(id, name, ty, bal, mn, due, apr=30, **k):
    return C.deuda(id, name, ty, bal, mn, due, apr=apr, color=k.pop('color', 0), **k)


def dirigidos():
    E = []
    # k287: el pago de noviembre no cubrió el interés; el cierre de noviembre suma lo que faltó (6v8.129)
    E.append(('k287_nov', C.estado([d('a', 'Tarjeta', 'card', 500000, 25000, 5, apr=36)], [C.pago('p1', 'a', '2026-11-05', 5000)],
                                   k287={'desde': '2026-10', 'n': [], 's': {}}, startAt='2026-10-01')))
    # k287 sin marca: la crea con desde = este mes
    E.append(('k287_nueva', C.estado([d('a', 'Tarjeta', 'card', 300000, 15000, 5)], [C.pago('p1', 'a', '2026-12-01', 15000)])))
    # la deuda de la bienvenida que ya quedó anotada entera: dropOnb la quita (6l K)
    E.append(('onb_anotada', C.estado([dict(d('o', 'Todas mis deudas', 'card', 200000, 10000, 15), onb=True),
                                       dict(d('a', 'Tarjeta', 'card', 250000, 12000, 5), b0=250000)], [])))
    E.append(('nombres_largos', C.estado([d('a', 'T' * 55, 'card', 100000, 5000, 5)], [], name='N' * 44)))
    E.append(('grupos_raros', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [], pro={'on': True, 'g': [{'k': 'nope', 'a': 5}, 7, None]})))
    E.append(('achwait', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [], achWait=['no-existe', 'first'], earned=['first'])))
    E.append(('pro_apagado', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [], pro={'on': False})))
    E.append(('sin_pro', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [])))
    E.append(('cero', C.estado([d('a', 'Tarjeta', 'card', 0.4, 5000, 5), d('b', 'Préstamo', 'loan', 90000, 9000, 9, color=None)], [])))
    E.append(('agui_dia', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [], aguinaldo=300000, payday=15.5, nudge={'x': 'y'})))
    E.append(('sin_bienvenida', C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], [], onboarded=False)))
    E.append(('forma_rota', dict(C.estado([d('a', 'Tarjeta', 'card', 100000, 5000, 5)], []), payments='no')))
    return E


def azar(rng, i):
    ds = []
    for j in range(rng.randint(1, 4)):
        ty = rng.choice(['card', 'loan', 'cuotas'])
        bal = rng.choice([0, 0.3, rng.randint(20, 900) * 1000])
        k = {}
        if rng.random() < .3:
            k['color'] = rng.choice([None, 13, 2.5, 'x'])
        else:
            k['color'] = rng.randint(0, 11)
        nm = rng.choice(['Tarjeta', 'Préstamo', 'Celular', 'X' * rng.randint(38, 50)])
        dd = d(f'd{j}', nm, ty, bal, max(1000, round(bal * .05)) if bal else 5000, rng.randint(1, 31), apr=0 if ty == 'cuotas' else rng.choice([0, 24, 36]), **k)
        if k['color'] is None:
            dd.pop('color')
        if rng.random() < .3:
            dd['b0'] = bal
        ds.append(dd)
    if rng.random() < .25:
        ds.insert(0, dict(d('o', rng.choice(['Todas mis deudas', 'Faltan de anotar']), 'card', rng.randint(50, 500) * 1000, 8000, 15), onb=True))
    pays = []
    for q in range(rng.randint(0, 5)):
        x = rng.choice(ds)
        m = rng.choice(['2026-10', '2026-11', '2026-12'])
        pays.append(C.pago(f'p{q}', x['id'], f"{m}-0{rng.randint(1, 2 if m == '2026-12' else 9)}", rng.choice([1000, 5000, 20000, 60000]), interest=rng.choice([0, 0, 1500])))
    e = C.estado(ds, pays, budget=rng.randint(20, 200) * 1000)
    if rng.random() < .5:
        e['k287'] = {'desde': rng.choice(['2026-10', '2026-11']), 'n': [], 's': {}}
    if rng.random() < .3:
        e['pro'] = rng.choice([{'on': False}, {'on': True, 'g': [{'k': 'zz'}]}, {'on': True}])
    if rng.random() < .2:
        e['achWait'] = ['first', 'zz']; e['earned'] = ['first']
    if rng.random() < .2:
        e['aguinaldo'] = 250000
    if rng.random() < .15:
        e['onboarded'] = False
    if rng.random() < .2:
        e['name'] = 'Ñ' * rng.randint(25, 40)
    if rng.random() < .3:
        e['payday'] = rng.choice([15.5, 0, 40])
    return (f'azar_{i}', e)


LEER = """([abrir,sin,canon])=>{const C=eval(canon);window.__SONDA_SIN=sin;eval(abrir);const B=C(S),o=JSON.parse(window.__crudo);
  const A=window.__sondaAbrir(o),V=window.__sondaViejo(o);return {B,A:A&&A.__forma?'forma':C(A),V:badShape(o)?'forma':C(V),forma:badShape(o)}}"""


async def una(pg, base, nom, e, sin=''):
    txt = json.dumps(dict(e, lang='es', theme='light'), ensure_ascii=False)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, txt])
    await pg.add_init_script(f"window.__crudo={json.dumps(txt)}")
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>typeof S==='object'&&S&&document.getElementById('view')&&document.getElementById('view').children.length>0")
    r = await pg.evaluate(LEER, [ABRIR, sin, CANON])
    return r


async def main():
    from playwright.async_api import async_playwright
    rng = random.Random(349)
    E = dirigidos() + [azar(rng, i) for i in range(N)]
    base = C.base_de(C.APPDIR)
    pasan, fallas, viejo_distinto, info = 0, [], [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)

        async def pagina():
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
            pg = await ctx.new_page(); errs = []; C.vigilar(pg, errs)
            await pg.clock.set_fixed_time(RELOJ)
            return ctx, pg, errs

        # 1. con todos los pasos: A = B en cada estado
        for nom, e in E:
            ctx, pg, errs = await pagina()
            r = await una(pg, base, nom, e)
            if r['A'] == r['B'] or (r['forma'] and r['A'] == 'forma'):
                pasan += 1
            else:
                fallas.append((nom, 'la sonda no abre como la app', r['A'][:300], r['B'][:300]))
            if not r['forma'] and r['V'] != r['B']:
                viejo_distinto.append(nom)
            if errs:
                fallas.append((nom, 'errores de consola', errs[:2]))
            await ctx.close()
        # 2. cada paso hace falta: apagado, algún estado da A ≠ B
        for paso in PASOS:
            n = 0
            for nom, e in E[:12] + E[12:12 + 20]:
                ctx, pg, errs = await pagina()
                r = await una(pg, base, nom, e, paso)
                if not r['forma'] and r['A'] != r['B']:
                    n += 1
                await ctx.close()
            info[f'sin_{paso}_distintos'] = n
            if n > 0:
                pasan += 1
            else:
                fallas.append((f'sin_{paso}', 'apagar el paso no cambia nada: no se ve que haga falta'))
        await b.close()
    y = pasan + len([f for f in fallas if f[1] != 'errores de consola'])
    out = {'estados': len(E), 'viejo_distinto_de_la_app': len(viejo_distinto), 'viejo_distinto_cuales': viejo_distinto[:40], **info, 'fallas': fallas[:10]}
    if os.environ.get('SALIDA'):
        json.dump(out, open(os.environ['SALIDA'], 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    print(f'sonda_abrir: {pasan} de {y}' + (' · PASA' if not fallas else ' · FALLA'))
    sys.exit(1 if fallas else 0)


asyncio.run(main())
