"""v796/as.py · prueba de la v7.96 (spec «## 6as, v7.96»: la deuda d1 de los datos de ejemplo se llama «Tarjeta», sin marca; K056).

Qué dice 6as: la deuda `d1` de `sample()` se llama «Tarjeta» en vez de «Tarjeta BAC»; es un dato, no una frase del diccionario, así que sale igual en
español y en inglés. No cambian los montos, la tasa, el mínimo, el día de pago ni el id; «Préstamo Popular» y «Carro» quedan igual.

Cómo se prueba: la página carga los datos de ejemplo como lo hace Ajustes (`loadDemo('base')`), con el reloj fijo (28 set 2026, 10:00 en Costa Rica),
390 × 844, de día, reducir movimiento. Se recorre cada pantalla que nombra deudas y cada hoja que se abre desde ellas (la lista de PANTALLAS, abajo),
en la app que se prueba y en una copia congelada de la v7.95 (la de antes del cambio), en ES y EN, y se compara el texto.
De la app se usa solo lo que ya existía en la v7.95 para LLEGAR (loadDemo, S, save, render, tab, closeSheet, los data-action de los botones) y para
LEER (#view, #sheet, #sheetBody: innerText, textContent, aria-label y title, y las opciones de los <select>).

Casos (SOLO=es,en,datos elige):
  es, en   por pantalla:
           - sin_BAC: «BAC» no aparece en ninguna parte del texto (innerText, textContent, aria-label, title, opciones de los <select>);
           - igual_a_la_v795: el texto visible es el de la v7.95 con «Tarjeta BAC» cambiado por «Tarjeta», y nada más (montos, fechas, horas, frases);
           - montos_iguales: los montos (₡, $, %, h) en el mismo orden que en la v7.95;
           - tarjeta_como_nombre (donde la v7.95 nombra la «Tarjeta BAC»): hay un elemento cuyo texto es exactamente «Tarjeta», y hay tantos
             como en la v7.95 había con «Tarjeta BAC» más los que ya decían «Tarjeta» solo (el rótulo del tipo, que no es el nombre);
           - prestamo_y_carro: «Préstamo Popular» y «Carro» salen las mismas veces que en la v7.95 (como texto y como elemento entero);
           - cero errores de consola.
  datos    S.debts después de loadDemo('base'): nombres «Tarjeta», «Préstamo Popular», «Carro»; ids, tipo, saldo, tasa, mínimo, día y póliza
           iguales a los de la v7.95; en ES y EN el nombre es el mismo.
ok_control_* pasan con la v7.95 y con la v7.96 (prueban el montaje: que la pantalla o la hoja se abrió, que la v7.95 de referencia es la v7.95 y nombra
la «Tarjeta BAC» en esa pantalla, que hay tres deudas de ejemplo d1, d2, d3); los demás ok_* son lo nuevo y fallan con la v7.95 en lo del nombre
(montos_iguales, prestamo_y_carro y datos_*_ids_tipo_saldo… pasan con las dos: son «lo que no cambia»; una copia de la v7.96 con la d1 en
«Tarjeta Uno» y ₡620,001 hace fallar el nombre en las 15 pantallas que la nombran, montos_iguales en 8 y los datos).

Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v796/as.py [carpeta de la app]   (por defecto ../app; o APP=)
      V795=<carpeta> usa esa copia de la v7.95 (si no, se saca de git: app/ en 891993e1, el último commit de la v7.95).
"""
import asyncio, atexit, json, os, re, shutil, subprocess, sys, tempfile, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (abrir, esperar, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA)  # noqa: E402

RELOJ = '2026-09-28T10:00:00-06:00'
LANGS = ['es', 'en']
VIEJO, NUEVO = 'Tarjeta BAC', 'Tarjeta'
OTRAS = ['Préstamo Popular', 'Carro']
V795_COMMIT = '891993e1'

# ---------------------------------------------------------------- la v7.95 congelada
_V795 = {}


def v795():
    if 'p' in _V795:
        return _V795['p']
    p = os.environ.get('V795')
    if p:
        _V795['p'] = os.path.abspath(p) if os.path.isfile(os.path.join(p, 'index.html')) else None
        return _V795['p']
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='v796-v795-')
    try:
        a = subprocess.run(['git', '-C', repo, 'archive', V795_COMMIT, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V795['p'] = os.path.join(tmp, 'app') if os.path.isfile(os.path.join(tmp, 'app', 'index.html')) else None
    except Exception:
        _V795['p'] = None
    if _V795['p'] is None:
        shutil.rmtree(tmp, True)
    else:
        atexit.register(shutil.rmtree, tmp, True)
    return _V795['p']


# ---------------------------------------------------------------- montar: los datos de ejemplo como los carga Ajustes
MONTAR = """(a)=>{S.lang=a.lang;loadDemo('base');S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};
  save(true);try{if(sheetOpen())closeSheet(true)}catch(e){}tab=a.tab;render();window.scrollTo(0,0);return true}"""

# Cada pantalla: (clave, pestaña, toques en orden, qué se lee, ¿la v7.95 nombra ahí la «Tarjeta BAC»?)
# Un toque es un selector CSS (el primero que calza) o ('llenar', selector, valor).
PANTALLAS = [
    ('hoy', 'today', [], 'view', True),
    ('hoy_hoja_pagos_del_mes', 'today', ['#view [data-action=month]'], 'sheet', True),
    ('hoy_hoja_pago_extra', 'today', ['#view [data-action=extra]'], 'sheet', True),
    ('hoy_hoja_ya_pague', 'today', ['#view [data-action=pay]'], 'sheet', False),
    ('deudas', 'debts', [], 'view', True),
    ('deudas_tu_plan', 'debts', [], '#planCard, #splitCard', True),
    ('deudas_hoja_deuda_por_deuda', 'debts', ['#view [data-action=total]'], 'sheet', True),
    ('deudas_hoja_de_la_tarjeta', 'debts', ['#dcar [data-action=dhist][data-id=d1]'], 'sheet', True),
    ('deudas_lista', 'debts', ['#view [data-action=dmode]'], 'view', True),
    ('deudas_lista_hoja_de_la_tarjeta', 'debts', ['#view [data-action=dmode]', '#debtsBlk [data-action=dhist][data-id=d1]'], 'sheet', True),
    ('tu_plan_hoja_cuanto_va_tarjeta', 'debts', ['#splitCard [data-action=dhist][data-id=d1]'], 'sheet', True),
    ('tu_plan_hoja_y_si', 'debts', ['#view [data-action=whatif]', ('llenar', '#sheetBody input', '1000000')], 'sheet', True),
    ('tu_plan_hoja_cambiar_mi_pago', 'debts', ['#view [data-action=budget]'], 'sheet', False),
    ('tu_plata', 'savings', [], 'view', False),
    ('tu_plata_hoja_cuando_te_pagan', 'savings', ['#view [data-action=month]'], 'sheet', True),
    ('progreso', 'progress', [], 'view', True),
    ('progreso_hoja_historial_de_la_tarjeta', 'progress', ['#paysCard [data-action=dhist][data-id=d1]'], 'sheet', True),
    ('progreso_hoja_todos_los_pagos', 'progress', ['#view [data-action=pays]'], 'sheet', True),
]

LEE_JS = r"""(sel)=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/[ \t]+/g,' ').replace(/ *\n[\n ]*/g,'\n').trim();
  const sh=document.getElementById('sheet');
  let raices;
  if(sel==='view')raices=[document.getElementById('view')];
  else if(sel==='sheet')raices=[sh];
  else raices=[...document.querySelectorAll(sel)];
  raices=raices.filter(Boolean);
  const todos=raices.flatMap(r=>[r,...r.querySelectorAll('*')]);
  const exacto=s=>todos.filter(e=>N(e.textContent)===s&&![...e.children].some(c=>N(c.textContent)===s)).length;
  const atributos=todos.flatMap(e=>['aria-label','title','placeholder','alt'].map(a=>e.getAttribute(a)).filter(Boolean));
  const opciones=todos.filter(e=>e.tagName==='OPTION').map(e=>N(e.textContent));
  return {n:raices.length,abierta:!!sh&&sh.classList.contains('open'),
    texto:raices.map(r=>N(r.innerText)).join('\n----\n'),
    crudo:raices.map(r=>r.textContent).join(' '),atributos,opciones,
    exactos:{viejo:exacto('Tarjeta BAC'),nuevo:exacto('Tarjeta'),prestamo:exacto('Préstamo Popular'),carro:exacto('Carro')}}}"""


def renglones(texto, x):
    """Cuántos renglones del texto visible son exactamente x (innerText parte cada bloque en su renglón: la fila de una deuda lleva el nombre solo)."""
    return sum(1 for l in (texto or '').split('\n') if l.strip() == x)

RE_MONTO = re.compile(r'[−-]?[₡$]\s?\d[\d,]*(?:\.\d+)?|\d[\d,]*(?:\.\d+)?\s?(?:%|h\b)')


async def ver(b, carpeta, lang, tab, toques, sel):
    ctx, pg, errs = await abrir(b, 390, 844, None, 'light', lang=lang, carpeta=carpeta, reloj=RELOJ)
    try:
        await pg.evaluate(MONTAR, {'lang': lang, 'tab': tab}); await esperar(pg, 700)
        hechos = []
        for t_ in toques:
            if isinstance(t_, tuple):
                _, s, v = t_
                loc = pg.locator(s).first
                if await loc.count():
                    await loc.fill(v); await loc.dispatch_event('input'); await esperar(pg, 350)
                    hechos.append(True)
                else:
                    hechos.append(False)
                continue
            loc = pg.locator(t_).first
            if await loc.count():
                await loc.scroll_into_view_if_needed(); await loc.click(); await esperar(pg, 750)
                hechos.append(True)
            else:
                hechos.append(False)
        d = await pg.evaluate(LEE_JS, sel)
        d['toques'] = hechos
        d['tab'] = await pg.evaluate("()=>tab")
        return d, list(errs)
    finally:
        await ctx.close()


def cuenta(s, x):
    return (s or '').count(x)


def orden_6bb3(R, pre, cur):
    """v7.102 · spec 6bb.3: en toda vista del historial de pagos, «Pagaste en total» / «Total paid» va DEBAJO del número grande (antes, rótulo gris arriba del número, como en la v7.95). Se comprueba el orden nuevo (el renglón de arriba es solo un monto) y se vuelve al orden de la v7.95 para que lo demás se siga comparando entero con ella."""
    L = cur['texto'].split('\n')
    solo_monto = lambda x: bool(re.fullmatch(r'[−-]?[₡$]\s?\d[\d,]*(?:\.\d+)?', x.strip()))
    baja = ('Bajó la deuda', 'Lowered the debt')
    # solo el rótulo del historial (después del título «Historial de pagos» y seguido de «Bajó la deuda», con o sin el monto en medio): «Total paid» también es un rótulo de la hoja «Ya pagué», que 6bb.3 no toca
    idx = [k for k, x in enumerate(L) if x in ('Pagaste en total', 'Total paid') and any(y in ('Historial de pagos', 'Payment history') for y in L[:k]) and (L[k + 1] in baja or (k + 2 < len(L) and L[k + 2] in baja))]
    if not idx:
        return cur
    ok(R, f'{pre}_6bb3_pagaste_en_total_debajo_del_numero', all(k > 0 and solo_monto(L[k - 1]) for k in idx), [L[max(0, k - 1):k + 1] for k in idx])
    for k in idx:
        if k > 0 and solo_monto(L[k - 1]):
            L[k - 1], L[k] = L[k], L[k - 1]
    return dict(cur, texto='\n'.join(L))


def sin_titular(R, pre, cur, ref):
    """v7.101 · spec 6ba.7: «Pagos de este mes» trae arriba un titular que la v7.95 no tenía: el rótulo «Por pagar» / «To pay», el monto grande y la línea «Pagaste {monto}» / «You paid {monto}», entre el título y las filas. Se quita de `cur['texto']` de forma explícita y se comprueba que sea lo que dice 6ba.7: son tres renglones seguidos y los dos montos suman lo mismo que las filas de la v7.95 (por pagar + pagado = el pago del mes). Si el titular no está, el texto queda igual (y la comparación con la v7.95 decide)."""
    L = cur['texto'].split('\n')
    num = lambda x: float(re.sub(r'[^0-9.]', '', x) or 0)
    # «Todos los pagos» (shPays, 6ba.7): «Pagaste en total» / «Total paid» con el monto, la barra con dos renglones («Bajó la deuda», «Intereses…»), «Horas a casa» y «Pagos anotados»: diez renglones entre el título y la lista. Se comprueba que el total, lo que bajó la deuda más los intereses, las horas y la cuenta salen de las filas de la v7.95
    j = next((k for k, x in enumerate(L) if x in ('Pagaste en total', 'Total paid')), None)
    if j is not None and j + 9 < len(L) and L[j] not in ref['texto'].split('\n'):   # solo si la v7.95 no lo traía: la hoja de cada deuda ya tenía esos rótulos en sus cajitas y se compara entera
        t = L[j:j + 10]
        montos = [num(m) for m in RE_MONTO.findall(ref['texto']) if '₡' in m or '$' in m]
        horas = [num(m) for m in RE_MONTO.findall(ref['texto']) if m.endswith('h')]
        ok(R, f'{pre}_titular_6ba7_suma_las_filas', abs(num(t[1]) - sum(montos)) < 1 and abs(num(t[3]) + num(t[5]) - num(t[1])) < 1 and abs(num(t[7]) - sum(horas)) < 1 and num(t[9]) == len(montos),
           {'titular': t, 'filas_v795': montos, 'horas_v795': horas})
        return '\n'.join(L[:j] + L[j + 10:])
    i = next((k for k, x in enumerate(L) if x in ('Por pagar', 'To pay')), None)
    if i is None or any(x.startswith(('Pagaste ', 'You paid ')) for x in ref['texto'].split('\n')) or i + 2 >= len(L) or not (L[i + 2].startswith('Pagaste ') or L[i + 2].startswith('You paid ')):
        return cur['texto']
    por, pagado = num(L[i + 1]), num(L[i + 2])
    filas = sum(num(m) for m in RE_MONTO.findall(ref['texto']) if '₡' in m or '$' in m)
    ok(R, f'{pre}_titular_6ba7_suma_las_filas', abs((por + pagado) - filas) < 1, {'por_pagar': por, 'pagaste': pagado, 'filas_v795': filas, 'titular': L[i:i + 3]})
    return '\n'.join(L[:i] + L[i + 3:])


def revisar(R, pre, cur, ref, sel, nombra):
    # ---- montaje (pasa con las dos)
    if sel == 'sheet':
        ok(R, f'control_{pre}_la_hoja_se_abre', cur['abierta'] and all(cur['toques']) and ref['abierta'] and all(ref['toques']),
           [cur['abierta'], cur['toques'], ref['abierta'], ref['toques']])
    else:
        ok(R, f'control_{pre}_la_pantalla_se_ve', cur['n'] >= 1 and all(cur['toques']) and bool(cur['texto']) and ref['n'] >= 1 and bool(ref['texto']),
           [cur['n'], cur['toques'], ref['n']])
    ok(R, f'control_{pre}_la_v795_sin_otra_cosa_con_BAC', cuenta(ref['texto'], 'BAC') == cuenta(ref['texto'], VIEJO), cuenta(ref['texto'], 'BAC'))
    if nombra:
        ok(R, f'control_{pre}_la_v795_nombra_la_tarjeta_bac', cuenta(ref['texto'], VIEJO) > 0 and (ref['exactos']['viejo'] + renglones(ref['texto'], VIEJO)) > 0,
           [cuenta(ref['texto'], VIEJO), ref['exactos']['viejo'], renglones(ref['texto'], VIEJO), ref['texto'][:300]])
    # ---- 6as: el nombre
    donde = {'texto': cur['texto'], 'textContent': cur['crudo'], 'atributos': ' | '.join(cur['atributos']), 'opciones': ' | '.join(cur['opciones'])}
    con_bac = {k: v for k, v in donde.items() if 'BAC' in (v or '')}
    ok(R, f'{pre}_sin_BAC', not con_bac, {k: v[max(0, v.find('BAC') - 60):v.find('BAC') + 40] for k, v in con_bac.items()})
    cur = orden_6bb3(R, pre, cur)   # v7.102 · 6bb.3
    esperado = ref['texto'].replace(VIEJO, NUEVO)
    cur = dict(cur, texto=sin_titular(R, pre, cur, ref)) if sel == 'sheet' else cur   # v7.101 · spec 6ba.7: el titular de «Pagos de este mes» (sale del texto y se comprueba aparte)
    # v7.100 (spec 6az.8): «Pegar lo del banco» está escondido en la beta; la v7.95 lo traía. Puesto al día por el hilo de App
    esperado = '\n'.join(x for x in esperado.split('\n') if x not in ('Pegar lo del banco', 'Paste from your bank'))
    if cur['texto'] != esperado:
        i = next((k for k, (x, y) in enumerate(zip(cur['texto'], esperado)) if x != y), min(len(cur['texto']), len(esperado)))
        info = {'aqui': cur['texto'][max(0, i - 80):i + 80], 'v795_con_el_nombre_nuevo': esperado[max(0, i - 80):i + 80]}
    else:
        info = None
    ok(R, f'{pre}_igual_a_la_v795_con_el_nombre_cambiado', cur['texto'] == esperado, info)
    if nombra:
        # como elemento entero (<strong>Tarjeta</strong> en una frase, el nombre de una fila) y como renglón entero; cada uno, tantos como en la v7.95
        # había «Tarjeta BAC» más los que ya decían «Tarjeta» solo (el rótulo del tipo de deuda en español, que no es el nombre)
        e_esp = ref['exactos']['viejo'] + ref['exactos']['nuevo']
        r_cur = renglones(cur['texto'], NUEVO)
        r_esp = renglones(ref['texto'], VIEJO) + renglones(ref['texto'], NUEVO)
        ok(R, f'{pre}_tarjeta_como_nombre', (cur['exactos']['nuevo'] + r_cur) > 0 and cur['exactos']['nuevo'] == e_esp and r_cur == r_esp
           and cur['exactos']['viejo'] == 0 and renglones(cur['texto'], VIEJO) == 0,
           {'elementos': [cur['exactos'], ref['exactos']], 'renglones': [r_cur, r_esp]})
    # ---- lo que no cambia
    m_cur, m_ref = RE_MONTO.findall(cur['texto']), RE_MONTO.findall(ref['texto'])
    ok(R, f'{pre}_montos_iguales', m_cur == m_ref, {'aqui': m_cur[:30], 'v795': m_ref[:30]})
    ok(R, f'{pre}_prestamo_y_carro',
       all(cuenta(cur['texto'], x) == cuenta(ref['texto'], x) for x in OTRAS)
       and cur['exactos']['prestamo'] == ref['exactos']['prestamo'] and cur['exactos']['carro'] == ref['exactos']['carro'],
       {x: [cuenta(cur['texto'], x), cuenta(ref['texto'], x)] for x in OTRAS} | {'exactos': [cur['exactos'], ref['exactos']]})


def fin(R, errs, nombre):
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


def hacer_caso_idioma(lang):
    async def caso(b):
        R = {}
        ref_dir = v795()
        ok(R, 'control_hay_copia_de_la_v795', ref_dir is not None, ref_dir)
        if ref_dir is None:
            return R
        sw = open(os.path.join(ref_dir, 'sw.js'), encoding='utf-8').read()
        ok(R, 'control_la_copia_es_la_v795', "'homecoming-v7.95'" in sw, re.findall(r"const CACHE='([^']+)'", sw))
        vistas_con_nombre = 0
        for clave, tab, toques, sel, nombra in PANTALLAS:
            pre = f'{lang}_{clave}'
            cur, e1 = await ver(b, None, lang, tab, toques, sel)
            ref, e2 = await ver(b, ref_dir, lang, tab, toques, sel)
            revisar(R, pre, cur, ref, sel, nombra)
            fin(R, e1, pre)
            fin(R, [x for x in e2 if x], pre + '_v795')
            vistas_con_nombre += 1 if nombra else 0
        ok(R, f'control_{lang}_pantallas_que_nombran_la_tarjeta', vistas_con_nombre >= 12, vistas_con_nombre)
        return R
    return caso


DATOS_JS = """(l)=>{S.lang=l;loadDemo('base');save(true);return {demo:S.demo,lang:S.lang,
  debts:S.debts.map(d=>({id:d.id,name:d.name,type:d.type,balance:d.balance,apr:d.apr,min:d.min,due:d.due,ins:d.ins}))}}"""


async def c_datos(b):
    R = {}
    ref_dir = v795()
    ok(R, 'control_hay_copia_de_la_v795', ref_dir is not None, ref_dir)
    if ref_dir is None:
        return R
    nombres = {}
    for lang in LANGS:
        res = {}
        for quien, carpeta in (('aqui', None), ('v795', ref_dir)):
            ctx, pg, errs = await abrir(b, 390, 844, None, 'light', lang=lang, carpeta=carpeta, reloj=RELOJ)
            res[quien] = await pg.evaluate(DATOS_JS, lang)
            fin(R, errs, f'datos_{lang}_{quien}')
            await ctx.close()
        a, v = res['aqui'], res['v795']
        sin_nombre = lambda ds: [{k: x for k, x in d.items() if k != 'name'} for d in ds]
        ok(R, f'control_datos_{lang}_tres_deudas_de_ejemplo', [d['id'] for d in a['debts']] == ['d1', 'd2', 'd3'] and a['demo'] == 'base' and a['lang'] == lang,
           [a['demo'], a['lang'], [d['id'] for d in a['debts']]])
        ok(R, f'control_datos_{lang}_la_v795_se_llama_tarjeta_bac', [d['name'] for d in v['debts']] == [VIEJO] + OTRAS, [d['name'] for d in v['debts']])
        ok(R, f'datos_{lang}_ids_tipo_saldo_tasa_minimo_dia_y_poliza_como_la_v795', sin_nombre(a['debts']) == sin_nombre(v['debts']),
           [sin_nombre(a['debts']), sin_nombre(v['debts'])])
        ok(R, f'datos_{lang}_nombres', [d['name'] for d in a['debts']] == [NUEVO] + OTRAS, [d['name'] for d in a['debts']])
        nombres[lang] = [d['name'] for d in a['debts']]
    ok(R, 'datos_el_nombre_es_el_mismo_en_es_y_en', nombres.get('es') == nombres.get('en') == [NUEVO] + OTRAS, nombres)
    return R


# ================================================================ correr
CASOS = [('es', hacer_caso_idioma('es')), ('en', hacer_caso_idioma('en')), ('datos', c_datos)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v796' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:40]) + (f' (y {len(malos) - 40} más)' if len(malos) > 40 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:20])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            infos = [k for k in salida if k.startswith('info_')]
            for k in infos[16:]:
                del salida[k]
            for k in infos[:16]:
                salida[k] = json.dumps(salida[k], ensure_ascii=False, default=str)[:400]
            for k in [k for k in salida if k.startswith('ok_') and not salida[k]][40:]:
                del salida[k]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'v795': v795(), 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v796/as.py (spec 6as)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v796/as.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
