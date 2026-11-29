"""p130_ejemplos.py · P130 (spec 6bx.2): los datos de ejemplo de la app sin marcas, salvo «Riteve».

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.2 (la tabla de los tres nombres, la lista de marcas,
«Riteve» permitido, «Lo guardado no se toca»). De la app se usa solo lo que ya existía en la v7.115 para LEER: DEMOS, demoData(k), sample(), I18N,
S, dataSig(), localStorage. Lo que «no cambia» se compara con la v7.115 congelada (app/ del commit a6787f8f, con git archive; V115=carpeta para otra).

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos):
  sin_marcas        · FALLA con la v7.115: ningún nombre de deuda ni de gasto del año de demoData(k) (todos los DEMOS, base incluido) ni de sample()
                      contiene una marca de la lista, como palabra entera y sin distinguir mayúsculas. Con la v7.115: «Préstamo Popular» (base),
                      «Tarjeta Credix» y «Celular en Gollo» (cuotas).
  nombres_nuevos    · FALLA con la v7.115: base d2 «Préstamo del banco», cuotas k1 «Tarjeta de crédito», cuotas k2 «Celular», con el mismo id, saldo, tasa,
                      cuota y día en que vence que la v7.115 (demoData y sample() con la app en español).
  por_idioma        · FALLA con la v7.115 (116-Q42): con S.lang 'en' antes de cargar (loadDemo(k), lo que hace Ajustes › Datos de ejemplo; base es sample()),
                      cada escenario trae los nombres EN de la tabla de 6bx.2, deudas por id y gastos del año por su nombre ES; con 'es', los ES. En los
                      dos: mismos id, orden y cifras que la v7.115 cargada en español (deudas, gastos del año, pagos, ahorro), lo guardado en localStorage
                      igual a S, S.lang sin cambiar, S.demoSig === dataSig(), sin nombres repetidos ni marcas. Marchamo, Riteve y «Asociación
                      solidarista» quedan igual en inglés.
  cambiar_idioma    · FALLA con la v7.115: se carga house y cuotas en inglés y se cambia a español en Ajustes (y al revés): los nombres de S, los
                      guardados y los que muestra Deudas siguen siendo los del idioma con que se cargó.
  ctrl_nada_mas     · CONTROL: fuera de esos tres nombres, demoData(k) y sample() son iguales a los de la v7.115, dato por dato (reloj fijo; con la regla 6v8.87 A7 en el ahorro de ejemplo, K175); «Riteve»
                      sigue en los gastos del año de ejemplo y en st_year_b y yearly_empty; I18N conserva las claves de la v7.115 (menos las 8 que la v8 quitó a propósito: QUITADAS_V8, K175) y ninguna clave nueva
                      tiene como texto un nombre de ejemplo (ES o EN: son datos, no I18N, 116-Q42); los nombres no chocan dentro del escenario ni los
                      tres nuevos son una frase entera de I18N. Pasa con la v7.115.
  ctrl_guardado     · CONTROL (116-Q34): el ejemplo cargado con la v7.115 («Préstamo Popular») se abre con la app y sigue igual, y S.demoSig === dataSig().
                      Pasa con la v7.115.
App: APPDIR=carpeta o el primer argumento (sin nada, ../../app). Reloj fijo: 14 nov 2026, 10:00 en Costa Rica. Solo Chromium.
"""
import asyncio, atexit, functools, json, os, re, shutil, subprocess, sys, tempfile, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
if APPDIR.endswith('.html'):
    APPDIR = os.path.dirname(APPDIR)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-11-14T10:00:00-06:00'
V115_REV = 'a6787f8f'

# spec 6bx.2, tal cual
MARCAS = ['BAC', 'BCR', 'BN', 'Credomatic', 'Popular', 'Davivienda', 'Promerica', 'Lafise', 'Credix', 'Gollo', 'Monge', 'Importadora', 'Coopenae',
          'Coopeservidores', 'Walmart', 'Pequeño Mundo']
PERMITIDA = 'Riteve'
QUITADAS_V8 = {'pp_off_price', 'ach_miss_amt', 'ach_miss_pay_one', 'ach_miss_pay', 'ach_miss_h_one', 'ach_miss_h', 'ach_miss_mo_one', 'ach_miss_mo'}
NUEVOS = [('base', 'd2', 'Préstamo Popular', 'Préstamo del banco'), ('cuotas', 'k1', 'Tarjeta Credix', 'Tarjeta de crédito'),
          ('cuotas', 'k2', 'Celular en Gollo', 'Celular')]
CAMPOS = ('id', 'type', 'balance', 'apr', 'min', 'due', 'ins')

# spec 6bx.2, tabla ES/EN (116-Q42): deudas por escenario e id; gastos del año por su nombre en español
TABLA = {
    'base': {'d1': ('Tarjeta', 'Card'), 'd2': ('Préstamo del banco', 'Bank loan'), 'd3': ('Carro', 'Car')},
    'cards': {'c1': ('Préstamo de la cooperativa', 'Co-op loan'), 'c2': ('Tarjeta principal', 'Main card'), 'c3': ('Préstamo familiar', 'Family loan'),
              'c4': ('Préstamo personal', 'Personal loan')},
    'small': {'s1': ('Crédito en la tienda', 'Store credit'), 's2': ('Mueblería', 'Furniture store'), 's3': ('Préstamo del celular', 'Phone loan'),
              's4': ('Tarjeta', 'Card'), 's5': ('Préstamo de mi hermana', 'Loan from my sister')},
    'house': {'h1': ('Hipoteca', 'Mortgage'), 'h2': ('Carro', 'Car'), 'h3': ('Asociación solidarista', 'Asociación solidarista'), 'h4': ('Tarjeta', 'Card'),
              'h5': ('Microcrédito', 'Microloan')},
    'tight': {'t1': ('Tarjeta 1', 'Card 1'), 't2': ('Tarjeta 2', 'Card 2'), 't3': ('Préstamo con póliza', 'Loan with insurance')},
    'split': {'p1': ('Préstamo del celular', 'Phone loan'), 'p2': ('Tarjeta', 'Card'), 'p3': ('Préstamo personal', 'Personal loan')},
    'cuotas': {'k1': ('Tarjeta de crédito', 'Credit card'), 'k2': ('Celular', 'Phone'), 'k3': ('Refri', 'Fridge'), 'k4': ('Zapatos', 'Shoes'),
               'k5': ('Lentes', 'Glasses')},
}
GASTOS = {'Marchamo': ('Marchamo', 'Marchamo'), 'Riteve': ('Riteve', 'Riteve'), 'Regalos de diciembre': ('Regalos de diciembre', 'December gifts'),
          'Útiles escolares': ('Útiles escolares', 'School supplies'), 'Seguro de la casa': ('Seguro de la casa', 'Home insurance')}


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


_SRV = {}


def base_de(carpeta):
    if carpeta not in _SRV:
        srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(_H, directory=carpeta))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        _SRV[carpeta] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _SRV[carpeta]


_V = {}


def v115():
    if 'p' not in _V:
        p = os.environ.get('V115')
        if p:
            _V['p'] = os.path.abspath(p)
        else:
            tmp = tempfile.mkdtemp(prefix='p130-v115-')
            atexit.register(shutil.rmtree, tmp, True)
            a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/'], capture_output=True, check=True).stdout
            subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
            _V['p'] = os.path.join(tmp, 'app')
    return _V['p']


def con_marca(nombre):
    """Las marcas de la lista que el nombre contiene como palabra entera (sin distinguir mayúsculas). «Riteve» no está en la lista."""
    n = (nombre or '').casefold()
    out = []
    for m in MARCAS:
        pat = r'(^|[^\w])' + re.escape(m.casefold()) + r'($|[^\w])'
        if re.search(pat, n):
            out.append(m)
    return out


LEER = """()=>{const lang=S.lang;const r={};const nombres=o=>({debts:(o.debts||[]).map(d=>({...d})),yearly:(o.yearly||[]).map(y=>({...y}))});
 for(const k of DEMOS){r[k]=JSON.parse(JSON.stringify(demoData(k)));}
 r.__sample=JSON.parse(JSON.stringify(sample()));
 const keys={};for(const L of Object.keys(I18N)){keys[L]={};for(const k of Object.keys(I18N[L]))keys[L][k]=typeof I18N[L][k]==='string'?I18N[L][k]:null;}
 const txt={};for(const L of Object.keys(I18N))txt[L]={st_year_b:I18N[L].st_year_b,yearly_empty:I18N[L].yearly_empty,
   vals:Object.values(I18N[L]).filter(v=>typeof v==='string')};
 return {demos:DEMOS.slice(),r,keys,txt}}"""


async def abrir(b, carpeta, lang='es'):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                              locale='en-US' if lang == 'en' else 'es-CR', reduced_motion='reduce')
    pg = await ctx.new_page()
    pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: pg.errs.append('console: ' + m.text[:200]) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(base_de(carpeta) + '/index.html')
    await pg.wait_for_function("()=>typeof demoData==='function'&&typeof S==='object'")
    await pg.wait_for_timeout(300)
    if lang == 'en':
        await pg.evaluate("()=>{S.lang='en';save(true);}")
    return ctx, pg


async def leer(b, carpeta, lang='es'):
    ctx, pg = await abrir(b, carpeta, lang)
    L = await pg.evaluate(LEER)
    errs = list(pg.errs)
    await ctx.close()
    return L, errs


def todos_los_nombres(L):
    out = []
    for k, o in L['r'].items():
        for d in o.get('debts') or []:
            out.append((k, 'deuda', d.get('id'), d.get('name')))
        for y in o.get('yearly') or []:
            out.append((k, 'gasto del año', y.get('id'), y.get('name')))
    return out


async def sin_marcas(b):
    R = {}
    L, errs = await leer(b, APPDIR)
    R['info_escenarios'] = L['demos']
    R['ok_base_esta_en_DEMOS'] = 'base' in L['demos']
    malos = [(k, t, i, n, con_marca(n)) for k, t, i, n in todos_los_nombres(L) if con_marca(n)]
    R['info_con_marca'] = malos
    R['ok_ningun_nombre_con_marca'] = not malos
    R['info_riteve'] = [(k, t, n) for k, t, i, n in todos_los_nombres(L) if PERMITIDA.casefold() in (n or '').casefold()]
    R['errores'] = errs
    return R


async def nombres_nuevos(b):
    R = {}
    V, e1 = await leer(b, v115())
    for lang in ('es',):
        L, e2 = await leer(b, APPDIR, lang)
        for esc, did, viejo, nuevo in NUEVOS:
            fuentes = [esc] + (['__sample'] if esc == 'base' else [])
            for f in fuentes:
                d = next((x for x in L['r'][f]['debts'] if x.get('id') == did), None)
                v = next((x for x in V['r'][f]['debts'] if x.get('id') == did), None)
                tag = f'{lang}_{f}_{did}'
                R[f'info_{tag}'] = {'app': d and d.get('name'), 'v7115': v and v.get('name')}
                R[f'ok_pre_{tag}_en_la_v7115_era_{viejo}'] = bool(v) and v.get('name') == viejo
                R[f'ok_{tag}_se_llama_{nuevo}'] = bool(d) and d.get('name') == nuevo
                R[f'ok_{tag}_mismos_datos_que_la_v7115'] = bool(d) and bool(v) and all(d.get(c) == v.get(c) for c in CAMPOS)
                R[f'ok_{tag}_mismo_lugar'] = [x.get('id') for x in L['r'][f]['debts']] == [x.get('id') for x in V['r'][f]['debts']]
        R['errores_' + lang] = e2
    R['errores'] = e1
    return R


def sin_los_tres(o, esc):
    o = json.loads(json.dumps(o))
    for e, did, viejo, nuevo in NUEVOS:
        if e == esc or (e == 'base' and esc == '__sample'):
            for d in o.get('debts') or []:
                if d.get('id') == did:
                    d['name'] = '«nombre de ejemplo»'
    return o


async def ctrl_nada_mas(b):
    R = {}
    V, e1 = await leer(b, v115())
    L, e2 = await leer(b, APPDIR)
    R['ok_mismos_escenarios'] = L['demos'] == V['demos']
    dif = [k for k in V['r'] if json.dumps(sin_los_tres(L['r'].get(k), k), sort_keys=True) != json.dumps(sin_los_tres(V['r'][k], k), sort_keys=True)]
    R['info_escenarios_distintos_sin_A7'] = list(dif)
    # K175: la regla 6v8.87 A7 se aplica a lo de la v7.115 (a7, arriba); con eso, todo lo demás tiene que ser igual.
    dif = [k for k in V['r'] if json.dumps(sin_los_tres(L['r'].get(k), k), sort_keys=True) != json.dumps(sin_los_tres(a7(V['r'][k]), k), sort_keys=True)]
    R['info_escenarios_distintos'] = dif
    R['ok_fuera_de_los_tres_nombres_todo_igual'] = not dif
    for lang in sorted(V['txt']):
        for k in ('st_year_b', 'yearly_empty'):
            if PERMITIDA in (V['txt'][lang].get(k) or ''):
                R[f'ok_{lang}_{k}_sigue_con_Riteve'] = PERMITIDA in (L['txt'].get(lang, {}).get(k) or '')
    rv = [(k, y.get('id')) for k, o in V['r'].items() for y in o.get('yearly') or [] if y.get('name') == PERMITIDA]
    rl = [(k, y.get('id')) for k, o in L['r'].items() for y in o.get('yearly') or [] if y.get('name') == PERMITIDA]
    R['info_riteve_en_gastos'] = rl
    R['ok_riteve_sigue_en_los_gastos_del_anio'] = bool(rv) and rl == rv
    # 116-Q42: los nombres son datos de los ejemplos, no claves de I18N. Otras partes de la v7.116 sí agregan claves (6bu.11), así que se
    # revisa que ninguna clave nueva (que la v7.115 no tenía) tenga como texto un nombre de ejemplo, ES o EN.
    ejemplos = {n for t in TABLA.values() for par in t.values() for n in par} | {n for par in GASTOS.values() for n in par}
    nuevas = {f'{lang}.{k}': v for lang, d in L['keys'].items() for k, v in d.items() if k not in V['keys'].get(lang, {})}
    R['info_claves_nuevas_de_I18N'] = len(nuevas)
    con_nombre = {k: v for k, v in nuevas.items() if isinstance(v, str) and v.strip() in ejemplos}
    R['info_claves_nuevas_con_nombre_de_ejemplo'] = con_nombre
    R['ok_ningun_nombre_de_ejemplo_es_clave_nueva_de_I18N'] = not con_nombre
    # K175 (29 nov; Revisión, revision/2026-11-29-v8-tanda4-sin-mate/INFORME.md, K069): la v8 quitó a propósito 8 claves de la v7.115:
    # pp_off_price (spec 6v8.63 punto 2, Sin PRO) y las 7 ach_miss_* (K069, tanda 4 de Kimi, 39db05b5; nadie las llamaba). Solo esas pueden faltar.
    faltan = sorted({k for lang, d in V['keys'].items() for k in d if k not in L['keys'].get(lang, {})})
    R['info_claves_de_la_v7115_que_la_v8_quito'] = faltan
    R['ok_I18N_tiene_las_claves_de_la_v7115'] = all(k in QUITADAS_V8 for k in faltan)
    rep = {}
    for k, o in L['r'].items():
        ns = [d.get('name') for d in o.get('debts') or []]
        if len(ns) != len(set(ns)):
            rep[k] = ns
    R['ok_nombres_sin_repetir_en_cada_escenario'] = not rep
    R['info_repetidos'] = rep
    frases = {v.strip() for lang in L['txt'] for v in L['txt'][lang]['vals']}
    R['ok_los_nombres_nuevos_no_son_frase_de_I18N'] = not any(n in frases for _, _, _, n in NUEVOS)
    R['errores'] = e1 + e2
    return R


async def ctrl_guardado(b):
    """Se carga el ejemplo de siempre con la v7.115 (loadDemo('base'), como Ajustes › Datos de ejemplo) y lo guardado se abre con la app."""
    R = {}
    ctx, pg = await abrir(b, v115())
    await pg.evaluate("()=>{loadDemo('base');save(true);}")
    await pg.wait_for_timeout(300)
    ls = await pg.evaluate("()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
    v = await pg.evaluate("()=>({d2:(S.debts.find(d=>d.id==='d2')||{}).name,sig:S.demoSig===dataSig()})")
    R['info_v7115'] = v
    R['ok_pre_la_v7115_guarda_Prestamo_Popular'] = v['d2'] == 'Préstamo Popular' and v['sig'] is True
    e1 = list(pg.errs)
    await ctx.close()
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', locale='es-CR', reduced_motion='reduce')
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    base = base_de(APPDIR)
    await pg.goto(base + '/manifest.webmanifest')
    await pg.evaluate("o=>{localStorage.clear();for(const k in o)localStorage.setItem(k,o[k])}", ls)
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>typeof dataSig==='function'&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(600)
    a = await pg.evaluate("()=>({d2:(S.debts.find(d=>d.id==='d2')||{}).name,sig:S.demoSig===dataSig(),nombres:S.debts.map(d=>d.name),"
                          "vista:(document.getElementById('view').innerText||'').includes('Préstamo Popular')})")
    await pg.reload()
    await pg.wait_for_function("()=>typeof dataSig==='function'&&document.getElementById('view').children.length>0")
    await pg.wait_for_timeout(400)
    g = await pg.evaluate("k=>{try{return JSON.parse(localStorage.getItem(k)).debts.map(d=>d.name)}catch(e){return null}}", 'homecoming.v7.proto')
    R['info_app'] = a
    R['info_guardado_al_recargar'] = g
    R['ok_sigue_Prestamo_Popular'] = a['d2'] == 'Préstamo Popular' and bool(g) and 'Préstamo Popular' in g
    R['ok_demoSig_igual_a_dataSig'] = a['sig'] is True
    R['errores'] = e1 + errs
    await ctx.close()
    return R


CARGAR = """k=>{loadDemo(k);save(true);let g=null;try{g=JSON.parse(localStorage.getItem(KEY))}catch(e){}
 const c=o=>o&&{lang:o.lang,debts:o.debts,yearly:o.yearly,payments:o.payments,fund:o.fund};
 return {S:JSON.parse(JSON.stringify(c(S))),guardado:c(g),sig:S.demoSig===dataSig()}}"""


def a7(o):
    """K175 (29 nov): spec 6v8.87 A7 (K154, votos del 25 nov): las entradas de ejemplo del ahorro se agregan de la más vieja a la más nueva
    solo mientras su suma no pasa el saldo. Se aplica a lo de la v7.115 antes de compararlo con la v8."""
    o = json.loads(json.dumps(o)); f = (o or {}).get('fund') or {}
    if isinstance(f.get('log'), list):
        tot, keep = 0, []
        for x in sorted(f['log'], key=lambda x: x.get('date') or ''):
            if tot + (x.get('amount') or 0) > (f.get('balance') or 0) + .005:
                break
            tot += x.get('amount') or 0; keep.append(x.get('id'))
        f['log'] = [x for x in f['log'] if x.get('id') in keep]
    return o


def sin_nombres(o):
    o = json.loads(json.dumps(o or {}))
    o.pop('lang', None)
    for k in ('debts', 'yearly'):
        for x in o.get(k) or []:
            x.pop('name', None)
    return o


def esperados(k, ref, i):
    """Los nombres que manda la tabla, en el orden de la v7.115 (ref: lo cargado con la v7.115 en español). i: 0 ES, 1 EN."""
    deudas = [(TABLA.get(k, {}).get(d['id']) or (None, None))[i] for d in ref['debts'] or []]
    gastos = [(GASTOS.get(y['name']) or (None, None))[i] for y in ref['yearly'] or []]
    return deudas, gastos


async def cargar_todo(b, carpeta, lang):
    ctx, pg = await abrir(b, carpeta, lang)
    out = {}
    for k in await pg.evaluate("()=>DEMOS.slice()"):
        await pg.evaluate("l=>{S.lang=l;save(true)}", lang)
        out[k] = await pg.evaluate(CARGAR, k)
    errs = list(pg.errs)
    await ctx.close()
    return out, errs


async def por_idioma(b):
    R = {}
    V, e1 = await cargar_todo(b, v115(), 'es')
    R['ok_pre_la_tabla_cubre_la_v7115'] = all(d['id'] in TABLA.get(k, {}) for k, o in V.items() for d in o['S']['debts']) and \
        all(y['name'] in GASTOS for o in V.values() for y in o['S']['yearly'] or [])
    errs = list(e1)
    for lang, i in (('es', 0), ('en', 1)):
        L, e2 = await cargar_todo(b, APPDIR, lang)
        errs += e2
        R[f'ok_{lang}_mismos_escenarios'] = sorted(L) == sorted(V)
        for k, ref in V.items():
            a = L.get(k)
            tag = f'{lang}_{k}'
            if not a:
                R[f'ok_{tag}_existe'] = False
                continue
            d_esp, g_esp = esperados(k, ref['S'], i)
            d_app = [d.get('name') for d in a['S']['debts'] or []]
            g_app = [y.get('name') for y in a['S']['yearly'] or []]
            R[f'ok_{tag}_deudas_con_los_nombres_de_la_tabla'] = d_app == d_esp
            R[f'ok_{tag}_gastos_con_los_nombres_de_la_tabla'] = g_app == g_esp
            if d_app != d_esp or g_app != g_esp:
                R[f'info_{tag}'] = {'deudas': d_app, 'esperadas': d_esp, 'gastos': g_app, 'esperados': g_esp}
            R[f'ok_{tag}_mismos_ids_orden_y_cifras_que_la_v7115'] = json.dumps(sin_nombres(a['S']), sort_keys=True) == json.dumps(sin_nombres(a7(ref['S'])), sort_keys=True)
            R[f'ok_{tag}_lo_guardado_es_lo_mismo'] = json.dumps(a['guardado'], sort_keys=True) == json.dumps(a['S'], sort_keys=True)
            R[f'ok_{tag}_idioma_sigue_{lang}'] = a['S']['lang'] == lang
            R[f'ok_{tag}_demoSig_igual_a_dataSig'] = a['sig'] is True
            R[f'ok_{tag}_sin_nombres_repetidos'] = len(d_app) == len(set(d_app))
            R[f'ok_{tag}_sin_marcas'] = not any(con_marca(n) for n in d_app + g_app)
            if lang == 'en':
                R[f'ok_{tag}_marchamo_riteve_y_asociacion_iguales'] = \
                    [n for n in g_app if n in ('Marchamo', 'Riteve')] == [y['name'] for y in ref['S']['yearly'] or [] if y['name'] in ('Marchamo', 'Riteve')] and \
                    (k != 'house' or 'Asociación solidarista' in d_app)
    R['errores'] = errs
    return R


VISTA_DEUDAS = """async()=>{closeSheet(true);const t=document.querySelector('.tabs [data-tab=debts]');if(t)t.click();await new Promise(r=>setTimeout(r,500));
 return (document.getElementById('view').innerText||'')}"""
VISTA_CUOTAS = """()=>{const c=document.querySelector('#view [data-action=cuotas]');if(c&&c.checkVisibility())c.click();const s=document.querySelector('#sheet.open');return s?s.innerText:''}"""
LEER_NOMBRES = """()=>{let g=null;try{g=JSON.parse(localStorage.getItem(KEY))}catch(e){}
 return {lang:S.lang,S:[S.debts.map(d=>d.name),(S.yearly||[]).map(y=>y.name)],guardado:g&&[g.debts.map(d=>d.name),(g.yearly||[]).map(y=>y.name)]}}"""


async def cambiar_idioma(b):
    R = {}
    errs = []
    for de, a in (('en', 'es'), ('es', 'en')):
        for k in ('house', 'cuotas'):
            tag = f'{de}_a_{a}_{k}'
            ctx, pg = await abrir(b, APPDIR, de)
            await pg.evaluate("l=>{S.lang=l;save(true)}", de)
            await pg.evaluate(CARGAR, k)
            await pg.evaluate("()=>{try{endTour&&endTour()}catch(e){}S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);render(true)}")
            await pg.wait_for_timeout(300)
            antes = await pg.evaluate(LEER_NOMBRES)
            v1 = await pg.evaluate(VISTA_DEUDAS) + await pg.evaluate(VISTA_CUOTAS)
            i = 0 if de == 'es' else 1
            esp = [TABLA[k][did][i] for did in TABLA[k]]
            R[f'ok_pre_{tag}_cargo_con_los_nombres_{de}'] = antes['S'][0] == esp
            # el cambio de idioma como la persona: Ajustes › Idioma › el otro
            await pg.evaluate("()=>{shSettings();shSetField('lang')}")
            await pg.wait_for_timeout(300)
            await pg.locator(f'[data-action=lang][data-l={a}]').first.click()
            await pg.wait_for_timeout(400)
            despues = await pg.evaluate(LEER_NOMBRES)
            v2 = await pg.evaluate(VISTA_DEUDAS) + await pg.evaluate(VISTA_CUOTAS)
            R[f'ok_pre_{tag}_el_idioma_cambio'] = despues['lang'] == a
            R[f'ok_{tag}_S_sin_cambiar'] = despues['S'] == antes['S']
            R[f'ok_{tag}_lo_guardado_sin_cambiar'] = despues['guardado'] == antes['guardado'] == antes['S']
            R[f'ok_{tag}_Deudas_muestra_los_mismos_nombres'] = all(n in v1 and n in v2 for n in antes['S'][0])
            if not (despues['S'] == antes['S'] and all(n in v2 for n in antes['S'][0])):
                R[f'info_{tag}'] = {'antes': antes, 'despues': despues, 'no_se_ven': [n for n in antes['S'][0] if n not in v2]}
            errs += pg.errs
            await ctx.close()
    R['errores'] = errs
    return R


CASOS = [('sin_marcas', sin_marcas), ('nombres_nuevos', nombres_nuevos), ('por_idioma', por_idioma), ('cambiar_idioma', cambiar_idioma),
         ('ctrl_nada_mas', ctrl_nada_mas), ('ctrl_guardado', ctrl_guardado)]


async def main():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'p130_' in l][-3:]}
            m = [k for k, v in R.items() if k.startswith('ok_') and not v] + (['excepcion'] if 'excepcion' in R else []) + \
                (['errores de consola'] if any(R.get(k) for k in R if k.startswith('errores')) else [])
            R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m)
            print(json.dumps({'caso': nombre, 'app': APPDIR, **R}, ensure_ascii=False, indent=1))
            sys.stdout.flush()
            if m:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'p130_ejemplos', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'p130_ejemplos falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
