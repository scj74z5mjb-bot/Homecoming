"""Revisión v7.111 · puntos 1 y 2: la tarjeta «Tus intereses» de Progreso contra la hoja «Tus intereses», al colón, en estados al azar.
Los pagos de cada mes se anotan con la interfaz («Ya pagué», «¿Pagaste todo?», «Me cayó plata extra»), así salen céntimos, `red`, `cero` y `all`
como en la app. Además hay pagos viejos de este año armados a mano (con céntimos, `red`, pólizas, deudas quitadas), uno de 2025 y uno con fecha
después de hoy. Casos buscados: «no termina» (deuda con mínimo ≤ interés), ahorro ₡0 (presupuesto = mínimos), tasas supuestas (aprUnknown, onb al 20 %),
sin plan, sin deudas con pagos, inglés, fin y principio de año.
Por cada medida: abre Progreso, lee la tarjeta, toca «Ver tus intereses ›», lee la hoja, abre «Historial de pagos».
Comprueba (cada una puede fallar):
  t1 tarjeta grande = hoja grande (texto)         t2 fila del ahorro de la tarjeta ⇔ número del ahorro de la hoja, y el mismo texto
  t3 sin fila en la tarjeta cuando la hoja dice int_same / int_never / nada   t4 suma de las filas por deuda de la hoja = total
  t5 total = cuenta propia en Python desde S.payments (round(total − póliza) − round(capital + red), > 0, este año, hasta hoy)
  t6 sin pólizas ni pagos de otros años: «Intereses» del Historial de pagos = total de la tarjeta
  t7 la nota int_from+int_def no sale en «no termina»; sale cuando hay filas de comparación   t8 la línea de tasa supuesta sale ⇔ hay deuda con saldo y tasa supuesta
Guarda cada estado medido para comparar después con la v7.110 (comparar110.py).
Uso: python tarjeta.py N MESES SEMILLA SALIDA.json"""
import asyncio, json, math, os, random, sys, time, copy
from playwright.async_api import async_playwright
from base import *
import h3

MEAS = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim(),g=id=>document.getElementById(id);
 const runs=el=>el?[...el.querySelectorAll('.runway')].map(r=>({l:N((r.querySelector('span')||{}).innerText),v:N((r.querySelector('strong')||{}).innerText)})):null;
 try{closeSheet(true)}catch(e){}
 tab='progress';render(true);
 const o={};const c=g('intCard');
 o.card=c?{big:N(c.querySelector('.big').innerText),hint:N((c.querySelector('.hint')||{}).innerText),runs:runs(c),eb:N((c.querySelector('.eyebrow')||{}).innerText)}:null;
 const ir=g('intRow');o.row=ir?N((ir.querySelector('.val')||{}).innerText):null;
 const door=document.querySelector('#view [data-action=intereses]');o.door=!!door;
 if(door)door.click();else shInt();
 const sh=g('sheetBody');
 o.sheet={open:g('sheet').classList.contains('open'),h3:N((sh.querySelector('h3')||{}).innerText),hero:g('intHero')?N(g('intHero').querySelector('.big').innerText):null,
   heroLab:g('intHero')?N((g('intHero').querySelector('.hint,.mx-lab')||{}).innerText):null,rows:runs(g('intRows'))||[],
   save:g('intSave')?N(g('intSave').querySelector('.big').innerText):null,same:!!g('intSame'),never:g('intNever')?N(g('intNever').innerText):null,
   cmp:runs(g('intCmp')),note:sh.querySelector('.int-note')?N(sh.querySelector('.int-note').innerText):null,guess:g('intGuess')?N(g('intGuess').innerText):null};
 const Y=yearInt(),V=minVsPlan();
 o.fn={T:Y.T,n:Y.n,rows:Y.rows.map(r=>[r.id,r.v]),V:V?{A:V.A,B:V.B,save:V.save,mA:V.mA,mB:V.mB,later:V.later,never:V.never||[]}:null,mT:money(Y.T),mS:V&&V.save!=null?money(V.save):null,
   guess:S.debts.filter(d=>d.balance>.005&&aprAssumed(d)).map(d=>d.id),hoy:localISO()};
 try{closeSheet(true)}catch(e){}
 const pr=document.querySelector('#view #paysRow [data-action=pays]');o.paysDoor=!!pr;
 if(pr)pr.click();else if(S.payments.length)shPays();
 const h=g('paysHero');o.pays=h?{T:N(h.querySelector('.big').innerText),keys:[...document.querySelectorAll('#sheetBody .mx-key')].map(k=>({l:N(k.querySelector('span').innerText),v:N(k.querySelector('strong').innerText)}))}:null;
 try{closeSheet(true)}catch(e){}
 o.I={paid_y:(I18N[S.lang]||I18N.es).int_paid_y,saves:(I18N[S.lang]||I18N.es).int_saves,cost:(I18N[S.lang]||I18N.es).dh_cost};
 o.S=JSON.parse(JSON.stringify(S));return o;}"""


def jr(x):
    """Math.round de JS (mitad hacia +∞)."""
    return math.floor(x + 0.5)


def red_of(p):
    z = p.get('red')
    return z if isinstance(z, (int, float)) and 0 < z < 1 else 0


def cap_of(p):
    r = red_of(p)
    return max(0, p['total'] - p['interest'] - p['ins'] - r) + r


def py_year(S, hoy):
    T = 0; by = {}
    for p in S['payments']:
        d = p.get('date')
        if not isinstance(d, str) or d[:4] != hoy[:4] or d[:10] > hoy:
            continue
        k = jr((p.get('total') or 0) - (p.get('ins') or 0)) - jr(cap_of(p))
        if k > 0:
            T += k; by[p['debt']] = by.get(p['debt'], 0) + k
    return T, by


def money(n, cur='₡'):
    v = jr(n)
    return ('-' if v < 0 else '') + cur + f'{abs(v):,}' if v < 0 else cur + f'{v:,}'


def num(s):
    if s is None: return None
    t = s.replace('₡', '').replace(',', '').replace('−', '-').strip()
    try: return float(t)
    except ValueError: return None


def gen2(rng, k):
    st, ym0 = h3.gen(rng, k)
    ds = st['debts']
    for d in ds:
        if d['type'] != 'cuotas' and rng.random() < .1:
            d['aprUnknown'] = True
    extra = 0
    if rng.random() < .18:   # «no termina» con solo el mínimo: el mínimo no pasa del interés
        bal = rng.choice([900000, 1500000.4, 2400000.75]); apr = rng.choice([48, 51.51, 36.48])
        mn = math.floor(bal * apr / 1200 * rng.choice([1, .9, 1.0]))
        ds.append({'id': f'nv{k}', 'onb': False, 'name': 'Tarjeta Larga', 'type': 'card', 'balance': bal, 'min': mn, 'apr': apr, 'due': rng.randint(1, 28), 'ins': 0})
        extra += mn + rng.choice([20000, 60000, 150000])
    if rng.random() < .08:   # la deuda de la bienvenida al 20 % (tasa supuesta)
        ds.append({'id': 'onbX', 'onb': True, 'name': 'Faltan de anotar', 'type': 'loan', 'balance': rng.randint(50, 900) * 1000 + rng.choice([0, .5]),
                   'apr': 20, 'min': rng.randint(5, 40) * 1000, 'due': 15, 'ins': 0})
    mins = sum(h3.up(min(d['min'], d['balance'] + d['balance'] * d['apr'] / 1200 + d['ins'])) for d in ds)
    r = rng.random()
    st['budget'] = mins if r < .22 else (mins + rng.choice([1, 999, 15000.5, 60000, 250000]) if r < .9 else mins - rng.choice([1, 5000]))
    if extra and r >= .22: st['budget'] += extra * 0  # el presupuesto ya cubre el mínimo de la deuda larga
    # pagos viejos de este año (y de 2025, y uno con fecha después de hoy)
    y = int(ym0[:4]); mo0 = int(ym0[5:7])
    pays = []; n = 0
    for d in ds:
        for mo in range(1, mo0):
            if rng.random() < .35:
                n += 1
                it = rng.choice([0, cents(d['balance'] * d['apr'] / 1200), jr(d['balance'] * d['apr'] / 1200), cents(d['balance'] * d['apr'] / 1200) + .49])
                tot = cents(max(it + d.get('ins', 0) + 1, d['min'] + rng.choice([0, 0, .5, .49, .51, 1234.25])))
                p = {'id': f'v{k}_{n}', 'debt': d['id'], 'date': f'{y}-{mo:02d}-{rng.randint(1, 28):02d}', 'total': tot, 'interest': it, 'ins': d.get('ins', 0)}
                if rng.random() < .1:
                    p['red'] = rng.choice([.5, .49, .51, .25, .99, .01])
                if rng.random() < .06:
                    p = {'id': f'v{k}_{n}', 'debt': d['id'], 'date': p['date'], 'total': cents(rng.randint(1000, 50000) + .5), 'interest': 0, 'ins': 0, 'extra': True}
                pays.append(p)
    if rng.random() < .4:
        n += 1; pays.append({'id': f'q{k}', 'debt': f'gone{k}', 'date': f'{y}-{max(1, mo0 - 1):02d}-03', 'total': 20000.5, 'interest': 4567.89, 'ins': 0, 'name': 'Tarjeta vieja'})
    if rng.random() < .3:
        pays.append({'id': f'a{k}', 'debt': ds[0]['id'], 'date': f'{y - 1}-12-20', 'total': 10000, 'interest': 3333.5, 'ins': 0})
    if rng.random() < .2:
        pays.append({'id': f'f{k}', 'debt': ds[0]['id'], 'date': f'{y + 1}-01-20', 'total': 10000, 'interest': 2222, 'ins': 0})
    pays.sort(key=lambda p: p['date'])
    st['payments'] = pays
    return st, ym0


async def un_estado(pg, st, ym0, k, rng, meses, out, errs):
    for m in range(meses):
        ym = mes_mas(ym0, m); u = ultimo(ym)
        day = rng.choice([1, 2, 10, 15, 16, 28, u, u])
        hoy = f'{ym}-{day:02d}'
        await cargar(pg, st, hoy)
        await pg.evaluate(h3.JS_SEED, 7000 + k * 10 + m)
        rows = await pg.evaluate("()=>monthPayments().filter(x=>!x.paid&&!x.d.gone).map(x=>({id:x.d.id,amount:x.amount}))")
        for r in rows:
            a = rng.random()
            if a < .5:
                await pg.evaluate(JS_PAY, [r['id'], None, None, False])
            elif a < .62:
                await pg.evaluate(JS_PAY, [r['id'], max(1, cents(jr(r['amount']) * rng.choice([.3, .5, .9]) + rng.choice(FRAC))), None, rng.random() < .4])
            elif a < .7:
                await pg.evaluate(JS_PAY, [r['id'], cents(jr(r['amount']) + rng.choice([.5, 1, 5000, 40000.25])), None, False])
        if rng.random() < .15:
            await pg.evaluate(JS_EXTRA, [rng.uniform(.02, .6)])
        if rng.random() < .07:
            await pg.evaluate(h3.JS_QUITA)
        if m == meses - 1 and rng.random() < .05:   # sin deudas, con pagos
            await pg.evaluate("()=>{S.payments.forEach(p=>{const d=S.debts.find(x=>x.id===p.debt);if(d&&!p.name)p.name=d.name;});S.debts=[];save(true);}")
        try:
            o = await pg.evaluate(MEAS)
        except Exception as e:
            errs.append(f'k{k} m{m}: {str(e)[:200]}'); return
        o['k'] = k; o['m'] = m; o['hoy'] = hoy
        out.append(o)
        st = o['S']


class Med:
    def __init__(s): s.f = {}

    def ver(s, key, ok, ej):
        e = s.f.setdefault(key, {'n': 0, 'fallan': 0, 'ejs': []})
        e['n'] += 1
        if not ok:
            e['fallan'] += 1
            if len(e['ejs']) < 5: e['ejs'].append(ej)


def revisar(M, o, cat):
    c, sh, fn = o['card'], o['sheet'], o['fn']
    ej = {'k': o['k'], 'm': o['m'], 'hoy': o['hoy']}
    S = o['S']
    hayCard = bool(S['debts'] or S['payments'])
    M.ver('t0 la tarjeta sale si hay deudas o pagos', (c is not None) == hayCard, ej)
    V = fn['V']
    kind = 'sin V' if not V else 'no termina' if V['never'] else 'ahorro>0' if V['save'] > 0 else ('ahorro 0 (int_same)' if V['save'] == 0 and V['mA'] > 1 and V['later'] else 'ahorro 0 sin frase' if V['save'] == 0 else 'ahorro<0')
    cat[kind] = cat.get(kind, 0) + 1
    if fn['n'] == 0: cat['sin pagos este año'] = cat.get('sin pagos este año', 0) + 1
    if fn['guess']: cat['con tasa supuesta'] = cat.get('con tasa supuesta', 0) + 1
    if S['lang'] == 'en': cat['inglés'] = cat.get('inglés', 0) + 1
    if not S['debts'] and S['payments']: cat['sin deudas, con pagos'] = cat.get('sin deudas, con pagos', 0) + 1
    if any(red_of(p) for p in S['payments']): cat['con red'] = cat.get('con red', 0) + 1
    if any(abs(p['total'] - round(p['total'])) > .001 for p in S['payments']): cat['con céntimos'] = cat.get('con céntimos', 0) + 1
    if not c:
        return
    M.ver('t1 tarjeta grande = hoja grande', c['big'] == sh['hero'], {**ej, 'card': c['big'], 'hoja': sh['hero']})
    M.ver('t1b tarjeta grande = money(yearInt().T)', c['big'] == fn['mT'], {**ej, 'card': c['big'], 'fn': fn['mT']})
    sav = [r for r in (c['runs'] or []) if r['l'] == o['I']['saves']]
    M.ver('t2 fila del ahorro ⇔ número de la hoja', bool(sav) == bool(sh['save']), {**ej, 'card': sav, 'hoja': sh['save'], 'kind': kind})
    if sav and sh['save']:
        M.ver('t2b mismo ahorro, al colón', sav[0]['v'] == sh['save'], {**ej, 'card': sav[0]['v'], 'hoja': sh['save']})
    if sh['same'] or sh['never']:
        M.ver('t3 sin fila cuando la hoja dice int_same o int_never', not sav, {**ej, 'kind': kind})
    if sh['rows']:
        M.ver('t4 suma de filas de la hoja = total', sum(num(r['v']) for r in sh['rows']) == num(sh['hero']), {**ej, 'rows': sh['rows'], 'hero': sh['hero']})
    T, by = py_year(S, o['hoy'])
    M.ver('t5 total = cuenta propia (Python)', num(c['big']) == T, {**ej, 'card': c['big'], 'py': T})
    if sh['rows']:
        M.ver('t5b filas = cuenta propia por deuda', sorted(num(r['v']) for r in sh['rows']) == sorted(by.values()), {**ej, 'rows': sh['rows'], 'py': by})
    otros = [p for p in S['payments'] if p['date'][:4] != o['hoy'][:4] or p['date'][:10] > o['hoy']]
    pol = [p for p in S['payments'] if (p.get('ins') or 0) > 0]
    if o['pays'] and not otros and not pol:
        cost = [x for x in o['pays']['keys'] if x['l'] == o['I']['cost']]
        M.ver('t6 «Intereses» del Historial = tarjeta (sin pólizas ni otros años)', bool(cost) and cost[0]['v'] == c['big'], {**ej, 'hist': o['pays']['keys'], 'card': c['big']})
    if V:
        if V['never']:
            M.ver('t7 sin nota en «no termina»', sh['note'] is None and sh['cmp'] is None, {**ej, 'note': sh['note']})
        else:
            M.ver('t7b con filas de comparación, la nota sale', sh['note'] is not None and sh['cmp'] is not None and len(sh['cmp']) == 2, {**ej, 'note': sh['note'], 'cmp': sh['cmp']})
    else:
        M.ver('t7c sin V: ni ahorro, ni filas, ni nota', sh['save'] is None and sh['cmp'] is None and sh['note'] is None and not sh['same'] and sh['never'] is None, ej)
    if V:
        M.ver('t8 línea de tasa supuesta ⇔ deuda con saldo y tasa supuesta', bool(sh['guess']) == bool(fn['guess']), {**ej, 'guess': fn['guess'], 'linea': sh['guess']})
    M.ver('t9 rótulo de la tarjeta', c['hint'] == o['I']['paid_y'], {**ej, 'hint': c['hint']})


async def main():
    N, MES, SEM, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    url = servir(V111)
    res = []; errs = []
    t0 = time.time()
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)

        async def worker(ks):
            ctx, pg, e = await abrir(br, url)
            for k in ks:
                rng = random.Random(SEM * 100000 + k)
                st, ym0 = gen2(rng, k)
                await un_estado(pg, st, ym0, k, rng, MES, res, errs)
            errs.extend(e)
            await ctx.close()
        W = 3
        await asyncio.gather(*[worker(list(range(i, N, W))) for i in range(W)])
        await br.close()
    M = Med(); cat = {}
    for o in res:
        revisar(M, o, cat)
    json.dump([{'k': o['k'], 'm': o['m'], 'hoy': o['hoy'], 'S': o['S'], 'card': o['card'], 'sheet': o['sheet'], 'fn': o['fn'], 'row': o['row'], 'pays': o['pays']} for o in res],
              open(out.replace('.json', '_estados.json'), 'w'), ensure_ascii=False)
    r = {'n_medidas': len(res), 'seg': round(time.time() - t0), 'errores': errs[:20], 'casos': cat, 'f': M.f}
    json.dump(r, open(out, 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({'n': len(res), 'seg': r['seg'], 'errores': errs[:5], 'casos': cat}, ensure_ascii=False))
    for kk, v in sorted(M.f.items()):
        print(f"{kk:70s} {v['n']:5d}  fallan {v['fallan']}")
        for e in v['ejs'][:2]:
            print('     ', json.dumps(e, ensure_ascii=False)[:300])

if __name__ == '__main__':
    asyncio.run(main())
