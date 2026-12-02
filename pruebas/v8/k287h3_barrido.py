"""spec 6v8.129 punto 3, H3 (voto de Wil 2 dic 05:35:50Z, «2. Guardar la hora ya») con (a'), (b) y (c): barrido contra la app de antes de H3.
El voto cambia solo el mismo día; fuera de eso, la app tiene que decir lo mismo que antes (orden de la directora, 2 dic 05:39Z).
Estados al azar (semilla fija), abiertos como la app (localStorage y recarga, reloj fijo): una o dos deudas (tarjeta o préstamo con o sin póliza),
de 0 a 3 pagos normales en noviembre (con o sin interés, con o sin «Sí, era todo»), con o sin la hora en que se anotaron (a veces anotados días
después de su fecha), y un saldo escrito a mano en noviembre (antes, el mismo día o después del último pago, o ninguno), con o sin su hora.
Cada estado se abre el 30 nov y el 1 dic en la app nueva y en la de antes (VIEJA=carpeta, por defecto la punta 56bcb3ab en /tmp/claude-0/h3/viejo).
Falla si:
  fuera  una deuda que no está en el caso votado (sin saldo escrito, o con el día del saldo distinto de la fecha de su último pago, o sin alguna
         de las horas) da otro saldo o otras notas el 1 dic, u otro saldo el 30 nov; o un estado con todas fuera da otro «Terminás»;
  dentro el mismo día con las horas: saldo escrito después del último pago anotado da otra cosa que la app de antes (gana lo escrito); saldo escrito
         antes da otra cosa que la app nueva con ese saldo sin balAt (se suma, como si no lo hubiera escrito);
  hay errores de consola;
  quedan menos de N3A÷2 deudas de 3 a (K338: el saldo escrito días después del último pago y ese pago anotado más tarde que el saldo).
K338 (2 dic): cada pago de un préstamo con póliza la trae dentro (Wil 2 dic 05:33:34Z); N3A estados más (30) fuerzan el caso 3 a.
Uso (desde pruebas/): CHROME=… python3 v8/k287h3_barrido.py · N=120 · N3A=30 · SEMILLA=3 · APPDIR= otra app. Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, copy, datetime, json, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C  # noqa: E402
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
VIEJA = os.environ.get('VIEJA') or '/tmp/claude-0/h3/viejo/app'
N = int(os.environ.get('N', '120')); SEMILLA = int(os.environ.get('SEMILLA', '3'))
N3A = int(os.environ.get('N3A', '30'))   # K338: estados de 3 a forzados, aparte de los N al azar
D30, D1 = '2026-11-30T10:00:00-06:00', '2026-12-01T10:00:00-06:00'
CR = datetime.timezone(datetime.timedelta(hours=-6))
LEER = """()=>{const R=plan(),mp=monthPayments(),P=R&&R.ok?planEndQ(S.debts,S.budget,S.method,R,mp):null;
 return {bal:S.debts.map(d=>d.balance),n:((S.k287&&S.k287.n)||[]).map(n=>[n.d,n.ym,n.a]).sort(),fin:P&&R.ok&&Number.isFinite(P.m)?monthShort(P.m,P.sh):null}}"""


def ms(dia, hora, minuto):
    return int(datetime.datetime(2026, 11, dia, hora, minuto, tzinfo=CR).timestamp() * 1000)


def genera(rng, forzar3a=False):
    ds, pays = [], []
    for k, i in enumerate(['a', 'b'][:rng.choice([1, 1, 2])]):
        ty = rng.choice(['card', 'card', 'loan']); bal = float(rng.randint(50, 800) * 1000)
        d = C.deuda(i, 'Deuda ' + i, ty, bal, float(max(5000, round(bal * rng.uniform(.02, .08) / 100) * 100)), rng.randint(1, 28),
                    apr=rng.choice([12, 24, 30, 36, 36]), ins=(rng.randint(1, 20) * 500 if ty == 'loan' and rng.random() < .5 else 0))
        d['b0'] = bal
        dias = sorted(rng.sample(range(1, 26), rng.choice([1, 1, 2, 3]))) if forzar3a and k == 0 else sorted(rng.sample(range(1, 29), rng.choice([0, 1, 1, 2, 3])))
        for j, dia in enumerate(dias):
            tot = rng.randint(1, 15) * 1000 if rng.random() < .6 else rng.randint(2, 60) * 1000   # pagos chicos: que haya interés sin cubrir
            # K338 (2 dic): un préstamo con póliza la trae dentro de cada pago (Wil 2 dic 05:33:34Z: en Costa Rica se paga sí o sí)
            pi = d['ins'] if d['ins'] else 0; tot = max(tot, pi + 1000)
            p = C.pago(f'{i}{j}', i, '2026-11-%02d' % dia, tot, interest=(0 if rng.random() < .8 else min(tot - pi, rng.randint(1, 10) * 500)), ins=pi)
            if rng.random() < .5: p['all'] = 1
            if rng.random() < .75:
                otro = dia if rng.random() < .6 else min(30, dia + rng.randint(1, 8))   # a veces anotado días después de su fecha
                p['anotT'] = ms(otro, rng.randint(7, 21), rng.randint(0, 59))
            pays.append(p)
        if forzar3a and k == 0:   # K338, 3 a (H3): el saldo escrito días después del último pago, y ese pago anotado más tarde que el saldo
            u = dias[-1]; dia = min(30, u + rng.randint(1, 5)); d['balAt'] = '2026-11-%02d' % dia; d['balT'] = ms(dia, rng.randint(7, 12), rng.randint(0, 59))
            ult = [p for p in pays if p['debt'] == i and p['date'] == '2026-11-%02d' % u][-1]
            ult['anotT'] = ms(min(30, dia + rng.randint(0, 3)), rng.randint(13, 21), rng.randint(0, 59))
        elif rng.random() < .55:
            u = dias[-1] if dias else rng.randint(1, 28)
            dia = rng.choice([u, u, u, max(1, u - 1), min(30, u + 1), min(30, u + 3), rng.randint(1, 30)])
            d['balAt'] = '2026-11-%02d' % dia
            if rng.random() < .75:
                d['balT'] = ms(dia, rng.randint(7, 21), rng.randint(0, 59))
        ds.append(d)
    e = C.estado(ds, pays, budget=sum(d['min'] for d in ds) + rng.randint(0, 40) * 1000)
    e['k287'] = {'desde': '2026-11', 'n': [], 's': {}}
    return e


def es_3a(e, d):
    """3 a (H3): el saldo escrito otro día, después del último pago de noviembre, con su hora, y algún pago anotado más tarde que el saldo."""
    ps = [p for p in e['payments'] if p['debt'] == d['id']]
    if not ps or 'balAt' not in d or 'balT' not in d: return False
    return d['balAt'] > max(p['date'] for p in ps) and any((p.get('anotT') or 0) > d['balT'] for p in ps)


def dentro(e, d):
    """El caso votado: el día del saldo escrito igual a la fecha del último pago de noviembre, con las dos horas. Devuelve None o (escrito_despues)."""
    ps = [p for p in e['payments'] if p['debt'] == d['id']]
    if not ps or 'balAt' not in d: return None
    u = max(p['date'] for p in ps)
    if d['balAt'] != u or 'balT' not in d: return None
    T = [p.get('anotT') for p in ps if p['date'] == u]
    if any(t is None for t in T): return None
    return d['balT'] > max(T)


async def leer(b, e, reloj, carpeta, errs_all):
    ctx, pg, errs = await C.abrir(b, e, reloj=reloj, fijo=True, carpeta=carpeta)
    r = await pg.evaluate(LEER); await ctx.close(); errs_all += errs[:2]; return r


def de(r, i, id_):
    return (r['bal'][i], [n for n in r['n'] if n[0] == id_])


async def main():
    from playwright.async_api import async_playwright
    rng = random.Random(SEMILLA); malos, errs = [], []; cuenta = {'fuera': 0, 'dentro_despues': 0, 'dentro_antes': 0, 'con_nota_nueva': 0, 'con_nota_vieja': 0, 'fuera_3a': 0}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for k in range(N + N3A):
            e = genera(rng, forzar3a=k >= N)
            n1, v1 = await leer(b, e, D1, APPDIR, errs), await leer(b, e, D1, VIEJA, errs)
            n30, v30 = await leer(b, e, D30, APPDIR, errs), await leer(b, e, D30, VIEJA, errs)
            todas_fuera = True; sin = None
            for i, d in enumerate(e['debts']):
                x = dentro(e, d)
                cuenta['con_nota_nueva'] += bool(de(n1, i, d['id'])[1]); cuenta['con_nota_vieja'] += bool(de(v1, i, d['id'])[1])
                if x is None:
                    cuenta['fuera'] += 1; cuenta['fuera_3a'] += es_3a(e, d)
                    if de(n1, i, d['id']) != de(v1, i, d['id']) or n30['bal'][i] != v30['bal'][i]:
                        malos.append((k, d['id'], 'fuera: otra cosa que antes', de(n1, i, d['id']), de(v1, i, d['id']), n30['bal'][i], v30['bal'][i]))
                    continue
                todas_fuera = False
                if x:
                    cuenta['dentro_despues'] += 1
                    if de(n1, i, d['id']) != de(v1, i, d['id']):
                        malos.append((k, d['id'], 'dentro, escrito después: no gana lo escrito', de(n1, i, d['id']), de(v1, i, d['id'])))
                else:
                    cuenta['dentro_antes'] += 1
                    if sin is None:
                        e2 = copy.deepcopy(e)
                        for d2 in e2['debts']:
                            if dentro(e, d2) is False: d2.pop('balAt', None); d2.pop('balT', None)
                        sin = await leer(b, e2, D1, APPDIR, errs)
                    if de(n1, i, d['id']) != de(sin, i, d['id']):
                        malos.append((k, d['id'], 'dentro, escrito antes: no suma como sin saldo escrito', de(n1, i, d['id']), de(sin, i, d['id'])))
            if todas_fuera and (n1['fin'] != v1['fin'] or n30['fin'] != v30['fin']):
                malos.append((k, 'fin', 'fuera: otro «Terminás»', n1['fin'], v1['fin'], n30['fin'], v30['fin']))
        await b.close()
    if cuenta['fuera_3a'] < N3A // 2: malos.append(('3a', f'solo {cuenta["fuera_3a"]} deudas de 3 a (pago con fecha antes del saldo escrito y anotado después); el barrido no lo vería'))
    malos += [('consola', x) for x in errs[:3]]
    for x in malos[:12]: print('MAL', json.dumps(x, ensure_ascii=False))
    print(f'k287h3_barrido: {N} estados al azar y {N3A} de 3 a (semilla {SEMILLA}); deudas fuera del caso votado {cuenta["fuera"]} (de 3 a {cuenta["fuera_3a"]}), el mismo día con horas: escrito después '
          f'{cuenta["dentro_despues"]}, escrito antes {cuenta["dentro_antes"]}; deudas con nota el 1 dic: nueva {cuenta["con_nota_nueva"]}, de antes '
          f'{cuenta["con_nota_vieja"]}; {len(malos)} malos' + (' · FALLA' if malos else ' · PASA'))
    sys.exit(1 if malos else 0)

asyncio.run(main())
