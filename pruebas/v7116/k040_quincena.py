"""k040_quincena.py · v7.116, spec 6bw (K040): el pago del mes pasado pesa en «Del 1 al 15», y el rótulo «Pagadas ✓». Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bw.3, 6bw.4 y la lista de 6bw.6. Lo esperado sale de
ref_k040.py (la cuenta de 6bw.3, escrita aquí; base: la referencia de la Revisión, /tmp/claude-0/rev6bw/ref.py, con la regla de la segunda
vuelta: sin filtro por mes y con `w` sin esos pagos). Al cargar, el modelo se compara con las cifras escritas en el spec (la tabla de 6bw.3 y los
estados de la Revisión): si no cuadran, la prueba no arranca. Además, con la regla de la v7.115 (prev = 0) el modelo tiene que dar lo mismo que la
v7.115 congelada en los 201 estados sin deudas con saldo (ok_control_modelo_igual_a_la_v7115): así el modelo y la lectura de la pantalla están bien.

Se lee la pantalla (390 px, español, reloj fijo a las 10:00 de Costa Rica): la hoja «Por quincena» (shQuin: Entra, Sale y Queda de «Del 1 al 15» y
de «Del 16 al fin de mes», y la frase «Pasá {amount} de la otra quincena.»), la cajita «Esta quincena» de Tu plata (#pfQNow), «Lo que te queda»
(#moneyCard), «Tu mes» (#payOrder) y Hoy (#view). De la app solo se usa para LLEGAR: el estado en localStorage, tab/render() y shQuin().
El estado: «Por quincena» prendido (S.pro.q = {on:true, a}), lo básico ₡400,000, te llegan ₡1,000,000.

Casos (6bw.6; SOLO=caso):
 Fallan con la v7.115:
  k040_caso      1 · 6bw.2: el 1, 2, 8 y 15 nov la hoja dice «Del 1 al 15» Sale −₡500,000 · Queda ₡0 y «Del 16…» Sale −₡200,000 · Queda ₡300,000,
                 y la cajita «₡0» con «te queda»; el 16, 20 y 29 nov, ₡0 y ₡300,000. El 31 oct y el 30 nov dan lo mismo que la v7.115.
  k040_grilla    1 · la cuadrícula: los 144 estados sin el Préstamo vivo dan lo del modelo; los 96 que cambian dan ₡0 / ₡300,000.
  k040_saltos    1 · el salto del 1 nov: vence el 20; día de pago 15 con el pago del 20 oct (vence el 20 salta; vence el 5 no); el adelanto de
                 noviembre del 31 oct (vence el 5 también salta).
  k040_dos       2 · dos deudas: el 2 nov, ₡0 / ₡300,000.
  k040_tabla     3 · pago antes de L (₡250,000 / ₡50,000), céntimos (vence el 25: ₡0 / ₡199,999 sin «Pasá»; vence el 10: −₡100,000 / ₡299,999 con
                 «Pasá ₡100,000»), primera quincena de ₡300,000 (−₡200,000 / ₡500,000, cajita «−₡200,000 te falta», «Pasá ₡200,000»), «Otros»
                 (−₡100,000 / ₡300,000, «Pasá ₡100,000») y ahorro (₡0 / ₡200,000, sin «Pasá»).
  k040_rotulo    4 · el 20 nov sin deudas con saldo: «Tus deudas · Pagadas ✓ −₡300,000»; con deudas con saldo y todas las filas pagadas, lo
                 mismo; en inglés «Paid ✓». (La v7.115 dice «Pagadas este mes ✓» / «Paid this month ✓».)
 Controles (iguales a la v7.115; cada uno con su mutante, ver abajo):
  control_5_igual    5 · el día del pago y desde el siguiente día de pago la hoja no cambia; en los 297 estados «Lo que te queda», Hoy y
                     «Tu mes» (sin el rótulo y sin la cajita #pfQNow, que está dentro de #payOrder y 6bw.3 dice que cambia) dan los
                     mismos montos que la v7.115 (desde K171; ver la nota de abajo), y Queda 1 + Queda 2 = «Lo que te queda». La cajita se compara aparte, solo donde
                     6bw.3 dice que no cambia: con deudas con saldo, del 16 en adelante, y desde el día de pago de este mes (caja_no_cambia).
  control_6_vivas    6 · los 96 estados con el Préstamo vivo (y los dos de «viva + adelanto») dan la misma hoja que la v7.115; el 2 nov,
                     ₡300,000 / ₡250,000.
  control_7_extra    7 · «Extra»: el 10 nov sigue en ₡300,000 / ₡100,000.
  control_8_adelanto 8 · un adelanto que también está en una fila de este mes que vence el 5: el 10 nov sigue en ₡200,000 / ₡100,000.
  k171_revision      K171 (29 nov, Revisión 2, revision/2026-11-29-v8-k040/INFORME.md secciones 2 y 3): los estados A, B', C' y X1 (lo esperado: el
                     modelo, que tiene que dar las cifras del informe) y los 14 del escéptico donde FILA o SINL cambian algo
                     (k171_esceptico14.jsonl, las 14 líneas con FILA o SINL de esceptico/azar_6060_250_FILA_SINL.jsonl; lo esperado: su modelo ref_mia.py; K040_AZAR=otro archivo). Mata W2, FILA, SINL, RND
                     y RND2 (copias de la app con la resta de w cambiada; lo agregó el Constructor, no un agente aparte).
 Desde K171 el control 5 compara montos («Lo que te queda», los ₡ de «Tu mes» sin la cajita y los de Hoy) y la cajita sin mayúsculas, como
 control5c_v8.py de Revisión 2 (md5 7e95cd9b): la v8 cambió los textos de esas pantallas y la comparación letra por letra no podía pasar.

Mutantes (copias de la v7.115 con un cambio en proQuin; ver el informe de la prueba): control 6 mata M1 (prev también con deudas con saldo:
₡250,000 / ₡300,000); control 7 mata M6 (prev con los «extra»: ₡200,000 / ₡200,000); control 8 mata «w sin restar» (₡100,000 / ₡200,000);
control 5 mata «el período de lo pagado empieza el día 1» (monthParts con since = día 1 del mes: cambia «Lo que te queda»).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/k040_quincena.py   (APPDIR=copia; V115=carpeta)
Tarda: cada estado se abre una vez en la app y otra en la v7.115 congelada (unos 600), con dos páginas a la vez en un solo navegador.
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, datetime as dt, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import ref_k040 as RK  # noqa: E402

RELOJ = lambda d: d + 'T10:00:00-06:00'


# ---------------------------------------------------------------- el modelo contra el spec (si no cuadra, no arranca)
def _chequeo_modelo():
    E = {nm: e for nm, e, *_ in RK.grilla()}
    E.update({nm: e for nm, e, _ in RK.otros_estados()})
    k = E['grilla P30 2026-11 vence5']
    def par(e, d, r='v116'):
        m = RK.modelo(e, d, r); return (m['q1p'], m['q2p'])
    T = [  # (estado, día, v7.115, v7.116) de 6bw.3
        (k, '2026-10-31', (0, 300000), (0, 300000)),
        *[(k, d, (300000, 0), (0, 300000)) for d in ('2026-11-01', '2026-11-02', '2026-11-08', '2026-11-15', '2026-11-16', '2026-11-20', '2026-11-29')],
        (k, '2026-11-30', (300000, 300000), (300000, 300000)),
        (E['dos deudas'], '2026-11-02', (300000, 0), (0, 300000)),
        (E['antes de L + nov vence20'], '2026-11-10', (300000, 0), (250000, 50000)),
        (E['extra + nov vence20'], '2026-11-10', (300000, 100000), (300000, 100000)),
        (E['centimos vence25'], '2026-11-09', (300000, -100001), (0, 199999)),
        (E['centimos vence10'], '2026-11-09', (200000, -1), (-100000, 299999)),
        (E['a=300000'], '2026-11-02', (100000, 200000), (-200000, 500000)),
        (E['otros 31oct'], '2026-11-02', (200000, 0), (-100000, 300000)),
        (E['fondo 100k'], '2026-11-02', (300000, -100000), (0, 200000)),
        (RK.control8(), '2026-11-10', (200000, 100000), (200000, 100000)),
    ]
    mal = [(i, par(e, d, 'v115'), a, par(e, d), b) for i, (e, d, a, b) in enumerate(T) if par(e, d, 'v115') != a or par(e, d) != b]
    assert not mal, ('el modelo no da las cifras del spec', mal)
    # «Pasá…» y la cajita de la tabla de 6bw.3
    assert RK.modelo(E['a=300000'], '2026-11-02')['move'] == 200000 and RK.modelo(E['a=300000'], '2026-11-02')['caj'] == -200000
    assert RK.modelo(E['otros 31oct'], '2026-11-02')['move'] == 100000
    assert RK.modelo(E['centimos vence25'], '2026-11-09')['move'] is None and RK.modelo(E['centimos vence25'], '2026-11-09', 'v115')['move'] == 100001
    assert RK.modelo(E['centimos vence10'], '2026-11-09')['move'] == 100000 and RK.modelo(E['centimos vence10'], '2026-11-09', 'v115')['move'] == 1
    assert RK.modelo(E['fondo 100k'], '2026-11-02')['move'] is None and RK.modelo(E['fondo 100k'], '2026-11-02', 'v115')['move'] == 100000
    assert RK.modelo(k, '2026-11-02')['caj'] == 0
    # los mutantes del spec: cada uno cambia el estado que 6bw.6 dice
    assert par(E['dos deudas'], '2026-11-02') != (RK.modelo(E['dos deudas'], '2026-11-02', mut='M2')['q1p'], RK.modelo(E['dos deudas'], '2026-11-02', mut='M2')['q2p'])
    assert (RK.modelo(E['antes de L + nov vence20'], '2026-11-10', mut='M5')['q1p']) == 150000
    assert (RK.modelo(E['extra + nov vence20'], '2026-11-10', mut='M6')['q1p']) == 200000
    assert (RK.modelo(RK.control8(), '2026-11-10', mut='WD')['q1p']) == 100000
    # la cuadrícula: cambian 96 de los 240 (64 vencen el 5 y 32 el 20), siempre de ₡300,000 / ₡0 a ₡0 / ₡300,000
    cambian = [(nm, d) for nm, e, ds, i in RK.grilla() if not i['live'] for d in ds if par(e, d, 'v115') != par(e, d)]
    assert len(cambian) == 96 and sum('vence5' in nm for nm, _ in cambian) == 64, len(cambian)
    assert all((par(E[nm], d, 'v115'), par(E[nm], d)) == ((300000, 0), (0, 300000)) for nm, d in cambian)


_chequeo_modelo()


# ---------------------------------------------------------------- el estado de la app y la lectura
def app_estado(e, lang='es'):
    ds = [C.deuda(d['id'], d['name'], d.get('type', 'card'), d['balance'], d['min'], d['due'], apr=0) for d in e['debts']]
    ps = []
    for i, p in enumerate(e['pays']):
        q = C.pago(f'p{i + 1}', p['debt'], p['date'], p['total'])
        if p.get('extra'): q['extra'] = True
        if p.get('mes'): q['mes'] = p['mes']
        ps.append(q)
    gs = [{'id': f'x{i + 1}', 'd': f, 'a': a, 'k': k, 'm': '', 'src': 'mano'} for i, (a, f, k) in enumerate(e.get('gastos', []))]
    return C.estado(ds, ps, salary=e['inc'], essentials=e['ess'], payday=e['P'], budget=e.get('budget', 100000), lang=lang,
                    fund={'balance': 0, 'monthly': e['fund']}, pro={'on': False, 'g': gs, 'q': {'on': True, 'a': e['a']}})


LEE = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const v=document.getElementById('view');return N(v?v.innerText:'')}"""
TP = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const mc=document.getElementById('moneyCard'),q=document.getElementById('pfQNow'),po=document.getElementById('payOrder');const g=(e,s)=>{const x=e&&e.querySelector(s);return x?N(x.textContent):null};
 const f=po&&po.querySelector('[data-action=pays],[data-action=month],[data-action=budget]');
 let sin='';if(po){const d=q?q.style.display:'';if(q)q.style.display='none';sin=N(po.innerText);if(q)q.style.display=d;}
 return {big:g(mc,'.big'),qn:q?{eb:g(q,'.eyebrow'),num:g(q,'.num'),sub:g(q,'.sub')}:null,caja:q?N(q.innerText):null,mes:N(po?po.innerText:''),mes_sin_caja:sin,
   fila:f?{nombre:N([...(f.querySelector('.name')||{childNodes:[]}).childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('')),chica:g(f,'.name small'),monto:g(f,'.amt')}:null}}"""
HOJA = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;return [...x.querySelectorAll('.runway')].map(r=>[N(r.children[0]&&r.children[0].textContent),N(r.children[1]&&r.children[1].textContent)])};
 const s=document.getElementById('sheet');return {c1:caja(1),c2:caja(2),texto:N(s&&s.classList.contains('open')?s.innerText:'')}}"""


def cifra(s):
    if s is None:
        return None
    m = re.search(r'(−|-)?\s*₡\s*([\d,]+(?:\.\d+)?)', s)
    if not m:
        return None
    v = float(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


async def medir(pg, base, e, hoy, lang='es'):
    """Abre el estado en la página (mismo contexto, otro reloj) y lee Hoy, Tu plata y la hoja «Por quincena»."""
    await pg.clock.set_fixed_time(RELOJ(hoy))
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(app_estado(e, lang), ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(250)
    r = {'hoy': await pg.evaluate(LEE)}
    await pg.evaluate("()=>{tab='savings';render()}"); await pg.wait_for_timeout(200)
    r['tp'] = await pg.evaluate(TP)
    await pg.evaluate("()=>{try{shQuin()}catch(e){}}"); await pg.wait_for_timeout(250)
    r['hoja'] = await pg.evaluate(HOJA)
    return r


def leer_cajas(r):
    h = r['hoja']
    def dic(c):
        return {a: b for a, b in (c or [])}
    c1, c2 = dic(h['c1']), dic(h['c2'])
    return {'entra1': cifra(c1.get('Entra')), 'sale1': cifra(c1.get('Sale')), 'queda1': cifra(c1.get('Queda')),
            'entra2': cifra(c2.get('Entra')), 'sale2': cifra(c2.get('Sale')), 'queda2': cifra(c2.get('Queda')),
            'pasa': (re.search(r'Pasá (₡[\d,]+) de la otra quincena\.', h['texto']) or [None, None])[1],
            'caj': cifra((r['tp']['qn'] or {}).get('num')), 'caj_sub': (r['tp']['qn'] or {}).get('sub'), 'queda': cifra(r['tp']['big'])}


# ---------------------------------------------------------------- medir (la app y la v7.115), cada estado una vez, dos páginas a la vez
_MED = {('app', 'errores'): [], ('v115', 'errores'): []}


def _estados():
    E = {nm: e for nm, e, *_ in RK.grilla()}
    E.update({nm: e for nm, e, _ in RK.otros_estados()})
    E['control 8'] = RK.control8()
    return E


ESTADOS = _estados()
TODOS = [(nm, d) for nm, e, ds, _ in RK.grilla() for d in ds] + [(nm, d) for nm, e, ds in RK.otros_estados() for d in ds] + [('control 8', '2026-11-10')]


async def lote(b, pares, quienes=('app', 'v115')):
    """Mide los pares (estado, día) que falten, en la app y en la v7.115 congelada. Devuelve el diccionario de medidas."""
    for quien in quienes:
        carpeta = C.APPDIR if quien == 'app' else C.v115()
        base = C.base_de(carpeta)
        cola = [x for x in dict.fromkeys(pares) if (quien,) + x not in _MED]
        async def obrero():
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
            pg = await ctx.new_page(); errs = []; C.vigilar(pg, errs)
            while cola:
                nm, d = cola.pop(0)
                _MED[(quien, nm, d)] = await medir(pg, base, ESTADOS[nm], d)
                if errs:
                    _MED[(quien, 'errores')].extend([f'{nm} {d}: {x}' for x in errs]); errs.clear()
            await ctx.close()
        await asyncio.gather(obrero(), obrero())
    return _MED


def K(e, d, r='v116'):
    return RK.modelo(e, d, r)


def compara(R, pre, m, a, con_caj=True, con_pasa=True):
    """Compara lo leído (a, de leer_cajas) con el modelo m."""
    ok = (a['queda1'] == m['q1p'] and a['queda2'] == m['q2p'] and a['sale1'] == m['sale1'] and a['sale2'] == m['sale2']
          and a['entra1'] == m['a1'] and a['entra2'] == m['a2'])
    if con_caj:
        ok = ok and a['caj'] == m['caj'] and (m['h'] == 2 or a['caj_sub'] == ('te queda' if m['caj'] >= 0 else 'te falta'))
    if con_pasa:
        ok = ok and a['pasa'] == (C.plata(m['move']) if m['move'] is not None else None)
    C.ok(R, pre, ok, {'app': a, 'esperado': {k: m[k] for k in ('q1p', 'q2p', 'sale1', 'sale2', 'caj', 'move', 'debt', 'dA', 'dB')}})
    return ok


# ---------------------------------------------------------------- casos
async def c_caso(b):
    M = await lote(b, [(n, d) for n, d in TODOS if n == 'grilla P30 2026-11 vence5'], ('app',)); R = {}
    e = {nm: e for nm, e, *_ in RK.grilla()}['grilla P30 2026-11 vence5']
    nm = 'grilla P30 2026-11 vence5'
    for d in ('2026-11-01', '2026-11-02', '2026-11-08', '2026-11-15'):
        a = leer_cajas(M[('app', nm, d)])
        C.ok(R, f'{d}_del_1_al_15_sale_500000_queda_0_y_del_16_sale_200000_queda_300000',
             (a['sale1'], a['queda1'], a['sale2'], a['queda2']) == (-500000, 0, -200000, 300000), a)
        C.ok(R, f'{d}_cajita_0_te_queda', a['caj'] == 0 and a['caj_sub'] == 'te queda', a)
        C.ok(R, f'control_{d}_lo_que_te_queda_300000', a['queda'] == 300000, a)
    for d in ('2026-11-16', '2026-11-20', '2026-11-29'):
        a = leer_cajas(M[('app', nm, d)])
        C.ok(R, f'{d}_hoja_0_y_300000', (a['queda1'], a['queda2']) == (0, 300000), a)
        C.ok(R, f'control_{d}_cajita_300000_lo_que_te_queda', a['caj'] == 300000, a)
    for d in ('2026-10-31', '2026-11-30'):
        a = leer_cajas(M[('app', nm, d)])
        C.ok(R, f'control_{d}_hoja_como_la_v7115', (a['queda1'], a['queda2']) == ((0, 300000) if d == '2026-10-31' else (300000, 300000)), a)
    R['errores'] = [x for x in M[('app', 'errores')] if x.startswith(nm + ' ')]
    return R


async def c_grilla(b):
    M = await lote(b, [(n, d) for n, d in TODOS if n.startswith('grilla') and 'viva' not in n], ('app',)); R = {}
    malos, cambian = [], 0
    for nm, e, ds, i in RK.grilla():
        if i['live']:
            continue
        for d in ds:
            m = K(e, d); a = leer_cajas(M[('app', nm, d)])
            if K(e, d, 'v115')['q1p'] != m['q1p']:
                cambian += 1
            if not (a['queda1'] == m['q1p'] and a['queda2'] == m['q2p'] and a['sale1'] == m['sale1'] and a['sale2'] == m['sale2'] and a['caj'] == m['caj']
                    and a['pasa'] == (C.plata(m['move']) if m['move'] is not None else None)):
                malos.append([nm, d, (a['queda1'], a['queda2'], a['caj']), (m['q1p'], m['q2p'], m['caj'])])
    R['info_estados_que_cambian_segun_el_modelo'] = cambian
    C.ok(R, 'los_144_estados_sin_vivas_dan_lo_del_modelo', not malos, {'cuantos_mal': len(malos), 'primeros': malos[:8]})
    R['errores'] = [x for x in M[('app', 'errores')] if x.startswith('grilla') and ' viva ' not in x][:5]
    return R


async def c_saltos(b):
    M = await lote(b, [(n, d) for n, d in TODOS if n in ('grilla P30 2026-11 vence20', 'P15 pago 20oct vence20', 'P15 pago 20oct vence5', 'adelanto1 P30 vence5', 'adelanto1 P30 vence20')], ('app',)); R = {}
    E = {nm: e for nm, e, *_ in RK.grilla()}; E.update({nm: e for nm, e, _ in RK.otros_estados()})
    def mira(pre, nm, d, quiero):
        a = leer_cajas(M[('app', nm, d)])
        C.ok(R, pre, (a['queda1'], a['queda2']) == quiero and (a['queda1'], a['queda2']) == (K(E[nm], d)['q1p'], K(E[nm], d)['q2p']), a)
    # vence el 20: 300,000 / 0 el 31 oct y 0 / 300,000 desde el 1 nov
    mira('control_vence20_31oct_300000_0', 'grilla P30 2026-11 vence20', '2026-10-31', (300000, 0))
    mira('vence20_1nov_0_300000', 'grilla P30 2026-11 vence20', '2026-11-01', (0, 300000))
    # día de pago 15, pago del 20 oct: vence el 20 salta el 1 nov (hasta el 14); vence el 5 ya da 0 / 300,000 el 31 oct y no salta
    mira('control_P15_vence20_31oct_300000_0', 'P15 pago 20oct vence20', '2026-10-31', (300000, 0))
    mira('P15_vence20_1nov_0_300000', 'P15 pago 20oct vence20', '2026-11-01', (0, 300000))
    mira('P15_vence20_14nov_0_300000', 'P15 pago 20oct vence20', '2026-11-14', (0, 300000))
    mira('control_P15_vence5_31oct_0_300000', 'P15 pago 20oct vence5', '2026-10-31', (0, 300000))
    mira('P15_vence5_1nov_sigue_0_300000_no_salta', 'P15 pago 20oct vence5', '2026-11-01', (0, 300000))
    # el adelanto de noviembre del 31 oct, vence el 5: salta el 1 nov (no tiene fila de octubre)
    mira('control_adelanto_vence5_31oct_300000_0', 'adelanto1 P30 vence5', '2026-10-31', (300000, 0))
    mira('adelanto_vence5_1nov_0_300000', 'adelanto1 P30 vence5', '2026-11-01', (0, 300000))
    mira('adelanto_vence20_2nov_0_300000', 'adelanto1 P30 vence20', '2026-11-02', (0, 300000))
    return R


async def c_dos(b):
    M = await lote(b, [('dos deudas', '2026-11-02')], ('app',)); R = {}
    e = {nm: e for nm, e, _ in RK.otros_estados()}['dos deudas']
    a = leer_cajas(M[('app', 'dos deudas', '2026-11-02')])
    C.ok(R, '2nov_0_y_300000', (a['queda1'], a['queda2']) == (0, 300000), a)
    compara(R, '2nov_como_el_modelo', K(e, '2026-11-02'), a)
    return R


async def c_tabla(b):
    M = await lote(b, [('antes de L + nov vence20', '2026-11-10'), ('centimos vence25', '2026-11-09'), ('centimos vence10', '2026-11-09'), ('a=300000', '2026-11-02'), ('otros 31oct', '2026-11-02'), ('fondo 100k', '2026-11-02')]); R = {}
    E = {nm: e for nm, e, _ in RK.otros_estados()}
    for nm, d, quiero, pasa, caj in (('antes de L + nov vence20', '2026-11-10', (250000, 50000), None, None),
                                     ('centimos vence25', '2026-11-09', (0, 199999), None, None),
                                     ('centimos vence10', '2026-11-09', (-100000, 299999), '₡100,000', None),
                                     ('a=300000', '2026-11-02', (-200000, 500000), '₡200,000', (-200000, 'te falta')),
                                     ('otros 31oct', '2026-11-02', (-100000, 300000), '₡100,000', None),
                                     ('fondo 100k', '2026-11-02', (0, 200000), None, None)):
        a = leer_cajas(M[('app', nm, d)]); pre = re.sub(r'\W+', '_', nm)
        C.ok(R, f'{pre}_{d}_queda_{quiero[0]}_{quiero[1]}', (a['queda1'], a['queda2']) == quiero, a)
        C.ok(R, f'{pre}_{d}_pasa_{pasa}', a['pasa'] == pasa, a)
        if caj:
            C.ok(R, f'{pre}_{d}_cajita_{caj[0]}_{caj[1].replace(" ", "_")}', (a['caj'], a['caj_sub']) == caj, a)
        compara(R, f'{pre}_{d}_como_el_modelo', K(E[nm], d), a)
        C.ok(R, f'control_{pre}_{d}_lo_que_te_queda_igual_a_la_v7115', a['queda'] == leer_cajas(M[('v115', nm, d)])['queda'], a)
    return R


async def c_rotulo(b):
    R = {}
    nm = 'grilla P30 2026-11 vence5'
    e = {x: y for x, y, *_ in RK.grilla()}[nm]
    for lang, quiero in (('es', ('Tus deudas', 'Pagadas ✓', '−₡300,000')), ('en', ('Your debts', 'Paid ✓', '−₡300,000'))):
        ctx, pg, errs = await C.abrir(b, app_estado(e, lang), reloj=RELOJ('2026-11-20'), lang=lang, fijo=True)
        await pg.evaluate("()=>{tab='savings';render()}"); await C.esperar(pg, 300)
        f = (await pg.evaluate(TP))['fila']
        C.ok(R, f'{lang}_20nov_sin_deudas_con_saldo_{quiero[1].replace(" ", "_")}', f is not None and (f['nombre'], f['chica'], f['monto']) == quiero, f)
        R['errores_' + lang] = errs; await ctx.close()
    # con deudas con saldo y todas las filas del mes pagadas (como k3_las_dos de v7821/k003.py): dos deudas vivas, el pago al mes = los mínimos,
    # cada una con su mínimo pagado este mes. Precondición: la v7.115 dice «Pagadas este mes ✓» (si no, el estado no es el del spec).
    viva = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 190000, 10000, 5, apr=0), C.deuda('b', 'Préstamo del banco', 'loan', 285000, 15000, 15, apr=0)],
                    [C.pago('p1', 'a', '2026-11-03', 10000), C.pago('p2', 'b', '2026-11-03', 15000)], budget=25000, payday=30, salary=900000)
    for lang, quiero, viejo in (('es', 'Pagadas ✓', 'Pagadas este mes ✓'), ('en', 'Paid ✓', 'Paid this month ✓')):
        for quien, carpeta in (('app', C.APPDIR), ('v115', C.v115())):
            ctx, pg, errs = await C.abrir(b, viva, reloj=RELOJ('2026-11-20'), lang=lang, carpeta=carpeta, fijo=True)
            await pg.evaluate("()=>{tab='savings';render()}"); await C.esperar(pg, 300)
            f = (await pg.evaluate(TP))['fila']
            if quien == 'v115':
                C.ok(R, f'control_{lang}_vivas_la_v7115_dice_{viejo.replace(" ", "_")}', f is not None and f['chica'] == viejo, f)
            else:
                C.ok(R, f'{lang}_vivas_todas_pagadas_{quiero.replace(" ", "_")}_menos_25000', f is not None and f['chica'] == quiero and f['monto'] == '−₡25,000', f)
            R[f'errores_{lang}_{quien}_vivas'] = errs; await ctx.close()
    return R


def sin_rotulo(s):
    return (s or '').replace('Pagadas este mes ✓', '«R»').replace('Pagadas ✓', '«R»')


# K171 (29 nov): en la v8 los textos de Hoy y de «Tu mes» cambiaron (mayúsculas, «Lo que te queda» ya no es fila de «Tu mes»), así que el control 5
# compara lo que 6bw.3 dice que no cambia: los montos, como control5c_v8.py de Revisión 2 (revision/2026-11-29-v8-k040/guiones/, md5 7e95cd9b).
AMT = re.compile(r'[−-]?[₡$][\d,]+(?:\.\d+)?')


def montos(s):
    import collections
    return collections.Counter(AMT.findall(sin_rotulo(s or '')))


def igual5(a, v):
    """«Lo que te queda» igual; los montos de «Tu mes» sin la cajita (la v7.115 traía «Lo que te queda» como fila) y los de Hoy, iguales."""
    return (a['tp']['big'] == v['tp']['big'] and montos(a['tp']['mes_sin_caja']) == montos(re.sub(r'Lo que te queda [₡$][\d,]+(?:\.\d+)?', '', v['tp']['mes_sin_caja'] or ''))
            and montos(a['hoy']) == montos(v['hoy']))


def caja_no_cambia(e, d):
    """6bw.3: la cajita «Esta quincena» solo puede cambiar del 1 al 15, sin deudas con saldo, y antes del siguiente día de pago (si el último
    día de pago ya es de este mes, prev = 0). Del 16 en adelante es «Lo que te queda» (6bl.1); con deudas con saldo nada cambia (116-Q28)."""
    h = dt.date.fromisoformat(d)
    return e['live'] or h.day >= 16 or RK.last_payday(h, e['P']) >= h.replace(day=1)


async def c_control5(b):
    M = await lote(b, TODOS); R = {}
    dif, inv, hoja_pago, caja, n_caja = [], [], [], [], 0
    for nm, e, ds, i in RK.grilla():
        for d in ds:
            a, v = M[('app', nm, d)], M[('v115', nm, d)]
            if not igual5(a, v):
                dif.append([nm, d])
            la = leer_cajas(a)
            if la['queda1'] is not None and la['queda1'] + la['queda2'] != la['queda']:
                inv.append([nm, d, la])
            if caja_no_cambia(e, d):
                n_caja += 1
                if (a['tp']['caja'] or '').casefold() != (v['tp']['caja'] or '').casefold():  # la v8 pone el rótulo en mayúsculas
                    caja.append([nm, d, a['tp']['caja'], v['tp']['caja']])
            # el día del pago (X) y desde el siguiente día de pago: la hoja igual
            N = RK.payday_in(i['y'], i['m'], i['P']).isoformat()
            if d == i['X'] or d >= N:
                if a['hoja'] != v['hoja']:
                    hoja_pago.append([nm, d])
    for nm, e, ds in RK.otros_estados():
        for d in ds:
            a, v = M[('app', nm, d)], M[('v115', nm, d)]
            if not igual5(a, v):
                dif.append([nm, d])
            la = leer_cajas(a)
            if la['queda1'] is not None and la['queda1'] + la['queda2'] != la['queda']:
                inv.append([nm, d, la])
            if caja_no_cambia(e, d):
                n_caja += 1
                if (a['tp']['caja'] or '').casefold() != (v['tp']['caja'] or '').casefold():  # la v8 pone el rótulo en mayúsculas
                    caja.append([nm, d, a['tp']['caja'], v['tp']['caja']])
    C.ok(R, 'control_297_estados_montos_de_hoy_tu_mes_y_lo_que_te_queda_iguales_a_la_v7115', not dif, {'cuantos': len(dif), 'primeros': dif[:6]})
    R['info_estados_con_la_cajita_comparada'] = n_caja
    C.ok(R, 'control_la_cajita_igual_a_la_v7115_donde_6bw3_dice_que_no_cambia', not caja and n_caja > 0, {'cuantos': len(caja), 'primeros': caja[:6]})
    C.ok(R, 'control_297_estados_queda1_mas_queda2_es_lo_que_te_queda', not inv, {'cuantos': len(inv), 'primeros': inv[:4]})
    C.ok(R, 'control_dia_del_pago_y_desde_el_siguiente_pago_la_hoja_igual', not hoja_pago, {'cuantos': len(hoja_pago), 'primeros': hoja_pago[:6]})
    # el modelo con la regla vieja da lo mismo que la v7.115 congelada (los 201 estados sin vivas): el modelo y la lectura están bien
    mal = []
    for nm, e, ds in [(x, y, z) for x, y, z, _ in RK.grilla()] + RK.otros_estados():
        if e['live']:
            continue
        for d in ds:
            m = K(e, d, 'v115'); a = leer_cajas(M[('v115', nm, d)])
            if (a['queda1'], a['queda2'], a['caj'], a['pasa']) != (m['q1p'], m['q2p'], m['caj'], C.plata(m['move']) if m['move'] is not None else None):
                mal.append([nm, d, (a['queda1'], a['queda2'], a['caj'], a['pasa']), (m['q1p'], m['q2p'], m['caj'], m['move'])])
    C.ok(R, 'control_modelo_igual_a_la_v7115', not mal, {'cuantos': len(mal), 'primeros': mal[:5]})
    R['errores_app'] = M[('app', 'errores')][:5]; R['errores_v115'] = M[('v115', 'errores')][:5]
    return R


async def c_control6(b):
    M = await lote(b, [(n, d) for n, d in TODOS if ESTADOS[n]['live']]); R = {}
    dif = []
    vivas = [(nm, e, ds) for nm, e, ds, i in RK.grilla() if i['live']] + [(nm, e, ds) for nm, e, ds in RK.otros_estados() if e['live']]
    n = 0
    for nm, e, ds in vivas:
        for d in ds:
            n += 1
            if M[('app', nm, d)]['hoja'] != M[('v115', nm, d)]['hoja'] or M[('app', nm, d)]['tp']['qn'] != M[('v115', nm, d)]['tp']['qn']:
                dif.append([nm, d, leer_cajas(M[('app', nm, d)]), leer_cajas(M[('v115', nm, d)])])
    R['info_estados_vivos'] = n
    C.ok(R, 'control_96_vivos_y_los_dos_viva_adelanto_igual_a_la_v7115', n == 98 and not dif, {'cuantos': len(dif), 'primeros': dif[:4]})
    a = leer_cajas(M[('app', 'grilla P30 2026-11 vence5 viva', '2026-11-02')])
    C.ok(R, 'control_vivo_2nov_300000_y_250000', (a['queda1'], a['queda2']) == (300000, 250000), a)
    return R


async def c_control7(b):
    M = await lote(b, [('extra + nov vence20', '2026-11-10')], ('app',)); R = {}
    a = leer_cajas(M[('app', 'extra + nov vence20', '2026-11-10')])
    C.ok(R, 'control_extra_10nov_300000_y_100000', (a['queda1'], a['queda2']) == (300000, 100000), a)
    return R


async def c_control8(b):
    M = await lote(b, [('control 8', '2026-11-10')], ('app',)); R = {}
    a = leer_cajas(M[('app', 'control 8', '2026-11-10')])
    C.ok(R, 'control_adelanto_en_fila_vence5_10nov_200000_y_100000', (a['queda1'], a['queda2']) == (200000, 100000), a)
    return R


async def c_resta(b):
    R = {}
    pago_viejo = RK.base(30, [dict(debt='v', date='2026-10-31', total=200000), dict(debt='v', date='2026-11-03', total=100000)])
    prestamo = dict(id='p', name='Préstamo del banco', type='loan', balance=0, min=50000, due=20)
    quitada = RK.base(10, [dict(debt='vieja', date='2026-10-12', total=150000, mes='2026-11'),
                           dict(debt='p', date='2026-11-03', total=100000)], debts=[prestamo])
    for nm, e, d, esperado in (('pago_viejo_misma_deuda', pago_viejo, '2026-11-05', (0, 300000)),
                               ('deuda_quitada', quitada, '2026-11-05', (150000, 200000))):
        ESTADOS[nm] = e
        M = await lote(b, [(nm, d)], ('app',))
        a = leer_cajas(M[('app', nm, d)])
        C.ok(R, nm + '_sin_contar_dos_veces', (a['queda1'], a['queda2']) == esperado, a)
    return R


# ---------------------------------------------------------------- K171 (29 nov): los estados de Revisión 2 que matan W2, FILA, SINL, RND y RND2
# Fuente: revision/2026-11-29-v8-k040/INFORME.md, sección 3 (A, B', C' y X1, con sus cifras) y esceptico/azar_6060_250_FILA_SINL.jsonl (los estados
# donde FILA o SINL dan otra cosa). Todos sin deudas con saldo. Lo esperado: el modelo (ref_k040.py) y, para A, B', C' y X1, también las cifras
# escritas en el informe; si el modelo y el informe no cuadran, el caso falla (no se mide la app contra un modelo que no cuadra).
_DV = lambda i, due: dict(id=i, name={'v': 'Visa', 'p': 'Préstamo', 't': 'Tarjeta'}[i], balance=0, min=10000, due=due)  # noqa: E731
REV = {
    'A': (RK.base(30, [dict(debt='v', date='2026-10-05', total=50000), dict(debt='v', date='2026-11-03', total=50000),
                       dict(debt='p', date='2026-10-20', total=100000), dict(debt='p', date='2026-10-31', total=100000, mes='2026-11')],
                  debts=[_DV('v', 5), _DV('p', 20)]), '2026-11-10', (150000, 300000, 150000)),
    "B'": (RK.base(30, [dict(debt='v', date='2026-10-05', total=60000), dict(debt='t', date='2026-10-10', total=60000),
                        dict(debt='v', date='2026-10-31', total=100000, mes='2026-11'), dict(debt='t', date='2026-10-31', total=50000, mes='2026-11')],
                   debts=[_DV('v', 5), _DV('t', 10)]), '2026-11-03', (150000, 300000, 150000)),
    "C'": (RK.base(30, [dict(debt='v', date='2026-10-05', total=60000), dict(debt='v', date='2026-10-31', total=150000, mes='2026-11'),
                        dict(debt='v', date='2026-11-03', total=50000), dict(debt='p', date='2026-11-08', total=100000)],
                   debts=[_DV('v', 5), _DV('p', 20)]), '2026-11-10', (100000, 200000, None)),
    'X1': (RK.base(30, [dict(debt='v', date='2026-10-05', total=50000), dict(debt='p', date='2026-10-20', total=50000),
                        dict(debt='v', date='2026-10-31', total=100000.40, mes='2026-11'), dict(debt='p', date='2026-10-31', total=50000.30)],
                   debts=[_DV('v', 5), _DV('p', 20)]), '2026-11-05', (150000, 299999, None)),
}
_JSONL = os.environ.get('K040_AZAR', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k171_esceptico14.jsonl'))  # las 14 líneas con FILA o SINL de revision/2026-11-29-v8-k040/esceptico/azar_6060_250_FILA_SINL.jsonl


def _azar_rev():
    """Los estados del escéptico donde FILA o SINL cambian algo. Sin el archivo, el caso falla: no se da por bueno sin medirlos."""
    if not os.path.exists(_JSONL):
        return None
    out = {}
    for l in open(_JSONL, encoding='utf-8'):
        x = json.loads(l)
        if x.get('mut_FILA') or x.get('mut_SINL'):
            e = dict(x['estado']); e['pays'] = [{k: v for k, v in p.items() if k != 'id'} for p in e['pays']]
            e.setdefault('budget', 100000); e.setdefault('live', any(d['balance'] > .005 for d in e['debts']))
            out['azar %d' % x['i']] = (e, x['hoy'], {k: x['ref'][k] for k in ('q1p', 'q2p', 'caj', 'move')})  # ref_mia.py del escéptico (ref_k040 no sabe de deudas quitadas)
    return out


async def c_revision(b):
    R = {}; az = _azar_rev()
    C.ok(R, 'control_estados_del_esceptico_leidos', bool(az) and len(az) >= 10, {'archivo': _JSONL, 'cuantos': len(az or {})})
    todos = dict(REV); todos.update(az or {})
    for nm, (e, d, _) in todos.items():
        ESTADOS[nm] = e
    M = await lote(b, [(nm, d) for nm, (e, d, _) in todos.items()], ('app',))
    for nm, (e, d, inf) in todos.items():
        if isinstance(inf, dict):  # estado del escéptico: lo esperado es su modelo
            a = leer_cajas(M[('app', nm, d)])
            C.ok(R, f'k171_{nm}', (a['queda1'], a['queda2'], a['caj'], a['pasa']) == (inf['q1p'], inf['q2p'], inf['caj'], C.plata(inf['move']) if inf['move'] is not None else None),
                 {'app': {k: a[k] for k in ('queda1', 'queda2', 'caj', 'pasa')}, 'esperado': inf})
            continue
        m = K(e, d)
        if inf is not None:  # el modelo tiene que dar las cifras del informe
            C.ok(R, f'control_modelo_{nm}_como_el_informe', (m['q1p'], m['q2p']) == inf[:2] and (inf[2] is None or m['caj'] == inf[2]),
                 {'modelo': (m['q1p'], m['q2p'], m['caj']), 'informe': inf})
        compara(R, f'k171_{nm}', m, leer_cajas(M[('app', nm, d)]))
    R['errores_app'] = M[('app', 'errores')][:5]
    return R


CASOS = [('k040_caso', c_caso), ('k040_grilla', c_grilla), ('k040_saltos', c_saltos), ('k040_dos', c_dos), ('k040_tabla', c_tabla),
         ('k040_rotulo', c_rotulo), ('control_5_igual', c_control5), ('control_6_vivas', c_control6), ('control_7_extra', c_control7),
         ('control_8_adelanto', c_control8), ('k040_resta', c_resta), ('k171_revision', c_revision)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/k040_quincena.py (K040, spec 6bw)')
