"""p130_ejemplos.py · P130 (spec 6bx.2): los datos de ejemplo de la app sin marcas, salvo «Riteve».

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.2 (la tabla de los tres nombres, la lista de marcas,
«Riteve» permitido, «Lo guardado no se toca»). De la app se usa solo lo que ya existía en la v7.115 para LEER: DEMOS, demoData(k), sample(), I18N,
S, dataSig(), localStorage. Lo que «no cambia» se compara con la v7.115 congelada (app/ del commit a6787f8f, con git archive; V115=carpeta para otra).

Casos (cada uno imprime un JSON; ok_* tienen que ser verdaderos):
  sin_marcas        · FALLA con la v7.115: ningún nombre de deuda ni de gasto del año de demoData(k) (todos los DEMOS, base incluido) ni de sample()
                      contiene una marca de la lista, como palabra entera y sin distinguir mayúsculas. Con la v7.115: «Préstamo Popular» (base),
                      «Tarjeta Credix» y «Celular en Gollo» (cuotas).
  nombres_nuevos    · FALLA con la v7.115: base d2 «Préstamo del banco», cuotas k1 «Tarjeta de crédito», cuotas k2 «Celular», con el mismo id, saldo, tasa,
                      cuota y día en que vence que la v7.115; iguales con la app en inglés.
  ctrl_nada_mas     · CONTROL: fuera de esos tres nombres, demoData(k) y sample() son iguales a los de la v7.115, dato por dato (reloj fijo); «Riteve»
                      sigue en los gastos del año de ejemplo y en st_year_b y yearly_empty; I18N tiene las mismas claves; los nombres no chocan dentro
                      del escenario ni son una frase entera de I18N. Pasa con la v7.115.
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
NUEVOS = [('base', 'd2', 'Préstamo Popular', 'Préstamo del banco'), ('cuotas', 'k1', 'Tarjeta Credix', 'Tarjeta de crédito'),
          ('cuotas', 'k2', 'Celular en Gollo', 'Celular')]
CAMPOS = ('id', 'type', 'balance', 'apr', 'min', 'due', 'ins')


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
 const keys={};for(const L of Object.keys(I18N))keys[L]=Object.keys(I18N[L]).sort();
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
    for lang in ('es', 'en'):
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
    R['ok_I18N_mismas_claves_que_la_v7115'] = L['keys'] == V['keys']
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


CASOS = [('sin_marcas', sin_marcas), ('nombres_nuevos', nombres_nuevos), ('ctrl_nada_mas', ctrl_nada_mas), ('ctrl_guardado', ctrl_guardado)]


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
