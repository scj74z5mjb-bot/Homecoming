"""bu_igual.py · v7.116, spec 6bu.15 puntos 19, 24 y 25 y 6bu.10: ninguna cifra cambia, lo viejo no se toca, archivos y respaldo. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.10 y 6bu.15. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.

Casos (SOLO=caso):
 Controles (pasan con la v7.115 y con la v7.116):
  c19_<ejemplo>  con cada ejemplo de «Datos de ejemplo» (DEMOS: base, cards, small, house, tight, split, cuotas): el texto de las cuatro pestañas
                 (Tu plan va en Deudas), de «Debés en total» (shTotal), de la hoja de cada deuda y del paso 5 de Armá tu plan es el mismo, carácter
                 por carácter, en la app y en la v7.115. Única diferencia permitida (6bu.8): en la pestaña Deudas, la fila de una deuda cuyo mínimo
                 pasa de lo que se debe; se tapan los dos montos (minUp y dueMin) de esa fila y se anota cuál fue. Mutante: la hora con S.hours + 1.
                 Puesta al día (16 nov), dos cambios aprobados de la v7.116, escritos en el texto de la v7.115 antes de comparar (al_dia_116):
                 · spec 6bx.2 (P130, 116-Q42): los tres nombres nuevos de los ejemplos, «Préstamo Popular» → «Préstamo del banco», «Tarjeta Credix» →
                   «Tarjeta de crédito», «Celular en Gollo» → «Celular» (los ejemplos se cargan en español); nada más cambia.
                 · spec 6bz.2: en Deudas, la fila de una deuda con su fila del mes pagada (monthPayments de la app, la misma condición y la misma
                   fecha) dice «pagado el {día}» en vez de «toca pagar el N»; se cambia esa fila, que puede estar una vez por deuda pagada o ninguna.
                   Un pago de otro mes no se permite (no está en estos datos; si aparece, falla y se nombra).
                 El recorrido de journey.py y mathcheck.py se corren aparte (ya existen).
                 Puesta al día con la v8 (K233, 1 dic): c19_* y c24_abre comparan contra la v7.115 de beta-prueba (4aacf93d) con las
                 capas de la v8 de la rama (v115_v8(); V115_FLECHA=carpeta usa otra), como flechita_q51b.py; y al_dia_v8 escribe en el
                 texto de la v7.115 lo votado que cambia estas pantallas: 6v8.86 T1 («tocaba pagar el N») y A4 («En N deudas.» solo con
                 saldo), 6v8.87 A7 (entradas del ahorro del ejemplo hasta el saldo) y 6v8.112 (con «y pólizas» se tapa el monto; lo mide
                 v8/k228.py). Con la punta 1afc4474 pasan los 12; sin al_dia_v8 fallan 5 c19; con «tocaba» vuelto a «toca» falla c19_base.
  c24_abre       S.salary = 1e17, S.budget = 5,056,000 con deudas de ₡1,120,000 y una deuda con min 60,000,000 y apr 360, puestos antes de cargar:
                 la app abre sin cambiar ningún dato (localStorage igual) y Hoy, Tu plata y Progreso se ven igual que en la v7.115.
  c24_sin_tocar  «Lo que te llega al mes» → «Guardar» sin tocar → S igual, sin aviso.   Mutante: un tope revisado en un campo sin tocar.
  c24_nombre     cambiarle el nombre a la deuda de 60,000,000 y 360% en su hoja y en Armá tu plan → se guarda el nombre, sin aviso ni pregunta, y
                 lo demás de la deuda igual.                                              Mutante: la pregunta de la tasa con la tasa sin tocar.
  c25_archivo    restaurar un archivo con salario de 17 cifras, un saldo de ₡9,000,000,000 y una tasa de 360 → S igual que en la v7.115.
 Falla con la v7.115 (si la v7.115 guarda budUp tal cual):
  c25_budUp      el mismo archivo con budUp roto («texto», {b0:-1,b1:5}, {b0:1e999,b1:1}) se acepta y la deuda no queda con ese budUp.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_igual.py   (APPDIR=copia; V115=carpeta)
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
TABS = ['today', 'debts', 'savings', 'progress']
VIEW = "()=>document.getElementById('view').innerText"
SHEET = "()=>document.getElementById('sheet').innerText"
# v7.116 · spec 6bz.2: por deuda, la fecha del pago que deja pagada su fila del mes (monthPayments), o null
PAGADO_JS = "()=>{try{const mp=monthPayments();return S.debts.map(d=>{const x=mp.find(y=>!y.d.gone&&y.d.id===d.id);return [d.id,d.name,x&&x.paid?x.paid.date:null]})}catch(e){return null}}"
NOMBRES_6BX2 = [('Préstamo Popular', 'Préstamo del banco'), ('Tarjeta Credix', 'Tarjeta de crédito'), ('Celular en Gollo', 'Celular')]   # spec 6bx.2, la tabla
MASCARA = "()=>S.debts.filter(d=>d.balance>.005&&Math.abs(minUp(d)-dueMin(d))>.004).map(d=>({id:d.id,a:money(minUp(d)),b:money(dueMin(d))}))"


async def textos(b, carpeta, demo):
    ctx, pg, errs = await C.abrir(b, K.base(), carpeta=carpeta)
    await pg.evaluate(f"()=>{{loadDemo('{demo}');S.toured=true;S.tips={{today:true,debts:true,money:true,savings:true,progress:true}};save(true)}}")
    await C.recargar(pg)
    out = {}
    masc = await pg.evaluate(MASCARA)
    out['_pagado'] = await pg.evaluate(PAGADO_JS)   # v7.116 · 6bz.2 (solo se usa el de la app)
    out['_n_saldo'] = await pg.evaluate("()=>S.debts.filter(d=>d.balance>.005).length")   # K233 · 6v8.86 A4 (solo se usa el de la v7.115)
    out['_fondo'] = await pg.evaluate("()=>S.demo?{log:S.fund.log,balance:S.fund.balance}:null")   # K233 · 6v8.87 A7, solo en los ejemplos
    for tab in TABS:
        await C.ir(pg, tab)
        t = C.norm(await pg.evaluate(VIEW))
        if tab == 'debts':
            for m in masc:
                t = t.replace(m['a'], '¤').replace(m['b'], '¤')
        out[tab] = t
    await K.ev(pg, "()=>{closeSheet(true);shTotal()}", 600)
    out['total'] = C.norm(await pg.evaluate(SHEET))
    for i in await pg.evaluate("()=>S.debts.map(d=>d.id)"):
        await K.ev(pg, f"()=>{{closeSheet(true);shDebt('{i}')}}", 500)
        out['deuda_' + i] = C.norm(await pg.evaluate(SHEET))
    await K.ev(pg, "()=>closeSheet(true)", 300)
    try:
        await K.wiz_al(pg, 5)
        out['paso5'] = C.norm(await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:''}"))
    except Exception as ex:
        out['paso5'] = 'excepción: ' + str(ex)[:120]
    await ctx.close()
    return out, masc, errs


def al_dia_116(v, pagado, R):
    """El texto de la v7.115 con lo aprobado en la v7.116 (spec 6bx.2 y 6bz.2), escrito de forma explícita; lo demás queda igual."""
    v = dict(v); cambios = []
    for k in v:
        if isinstance(v[k], str):
            for viejo, nuevo in NOMBRES_6BX2:
                if viejo in v[k]:
                    v[k] = v[k].replace(viejo, nuevo); cambios.append([k, viejo])
    R['info_nombres_6bx2'] = cambios
    t = v['debts']; hechos = {}
    for i, nombre, f in (pagado or []):
        if not f:
            continue
        if f[:7] != '2026-11':   # el reloj de C.abrir: 13 nov 2026
            hechos[i] = 'pago de otro mes: ' + f   # no se permite aquí
            continue
        rx = re.compile(re.escape(nombre) + r' ([^›]{0,80}?· )toca pagar el \d+')   # el texto viene en una línea (C.norm): «Nombre cuota ₡… · 12% · toca pagar el 8»
        n = len(rx.findall(t))
        if n > 1:
            hechos[i] = 'filas: %d' % n
            continue
        t = rx.sub(lambda m: nombre + ' ' + m.group(1) + 'pagado el %d' % int(f[8:10]), t); hechos[i] = 'ok, %d fila' % n   # 0: la deuda no tiene fila con «toca pagar» (una compra dentro de «Tus cuotas»)
    v['debts'] = t
    R['info_pagado_6bz2'] = hechos
    return v, all(x.startswith('ok') for x in hechos.values())


_V8 = {}


def v115_v8():
    """K233 (1 dic): la v7.115 de beta-prueba (4aacf93d) con las capas de la v8 de esta rama (herramientas/armar_v8.py y v8/), como
    flechita_q51b.py (V115_FLECHA). Sin las capas, el reskin de la v8 (6v8 y 6v8.8: rótulos en mayúscula) cambia cada pestaña.
    V115_FLECHA=carpeta usa otra (correr.sh de la corrida de cierre la arma así)."""
    if 'p' in _V8:
        return _V8['p']
    p = os.environ.get('V115_FLECHA')
    if p:
        _V8['p'] = os.path.abspath(p); return _V8['p']
    import atexit, shutil, subprocess, tempfile
    tmp = tempfile.mkdtemp(prefix='bu-igual-v115v8-')
    atexit.register(shutil.rmtree, tmp, True)
    a = subprocess.run(['git', '-C', C.RAIZ, 'archive', '4aacf93d', 'app'], capture_output=True, check=True).stdout
    subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
    os.makedirs(os.path.join(tmp, 'herramientas'))
    shutil.copy(os.path.join(C.RAIZ, 'herramientas', 'armar_v8.py'), os.path.join(tmp, 'herramientas'))
    shutil.copytree(os.path.join(C.RAIZ, 'v8'), os.path.join(tmp, 'v8'))
    subprocess.run([sys.executable, os.path.join(tmp, 'herramientas', 'armar_v8.py')], capture_output=True, check=True)
    _V8['p'] = os.path.join(tmp, 'app')
    return _V8['p']


POLIZAS_6V8_112 = re.compile(r'₡[\d,]+ menos de intereses(?: y pólizas)?')


def al_dia_v8(v, a, R):
    """K233 (1 dic): el texto de la v7.115 con lo votado en la v8 que cambia estas pantallas, escrito de forma explícita; lo demás queda igual.
    · 6v8.86 punto 2 (T1; Wil 25 nov 14:34:08Z, «Sí, los dos»): «toca pagar el {day}» con el día ya pasado dice «tocaba pagar el {day}»
      (reloj de C.abrir: 13 nov, así que los días 1 a 12).
    · 6v8.86 punto 1 (A4; la misma tarjeta): «En {count} deudas.» cuenta solo las deudas con saldo y sale solo si son más de una.
    · 6v8.87 punto 2 (A7; Wil 25 nov 14:34:12Z, «Sí, los dos»): en los ejemplos, las entradas del ahorro se agregan de la más vieja a la más
      nueva solo mientras su suma no pasa el saldo; «Entradas y salidas {n}» dice cuántas quedan.
    · 6v8.112 (K228; Wil 30 nov 21:12:02Z y 21:36:46Z): al comparar los órdenes se suman las pólizas. El monto no se reescribe aquí: donde
      la app dice «y pólizas», se tapa el monto en las dos (lo mide v8/k228.py)."""
    v = dict(v); R['info_al_dia_v8'] = hechos = []
    n = v.pop('_n_saldo'); fondo = v.pop('_fondo')
    for k in list(v):
        if not isinstance(v[k], str):
            continue
        t = re.sub(r'\btoca pagar el (\d+)', lambda m: ('tocaba' if int(m.group(1)) < 13 else 'toca') + ' pagar el ' + m.group(1), v[k])
        if t != v[k]:
            hechos.append([k, '6v8.86 T1']); v[k] = t
        if k == 'debts':
            t = re.sub(r' En \d+ deudas\.', (' En %d deudas.' % n) if n > 1 else '', v[k])
            if t != v[k]:
                hechos.append([k, '6v8.86 A4: %d' % n]); v[k] = t
        if k == 'progress' and fondo:
            log = sorted(fondo['log'], key=lambda x: x['date']); s = 0; quedan = 0
            for x in log:
                if s + x['amount'] > fondo['balance'] + .005:
                    break
                s += x['amount']; quedan += 1
            t = v[k].replace('Entradas y salidas %d ›' % len(log), 'Entradas y salidas %d ›' % quedan)
            if t != v[k]:
                hechos.append([k, '6v8.87 A7: %d de %d' % (quedan, len(log))]); v[k] = t
        if 'y pólizas' in (a.get(k) or ''):
            a[k] = POLIZAS_6V8_112.sub('¤ menos de intereses', a[k]); v[k] = POLIZAS_6V8_112.sub('¤ menos de intereses', v[k])
            hechos.append([k, '6v8.112 tapado'])
    return v


def c19(demo):
    async def fn(b):
        R = {}
        a, ma, ea = await textos(b, C.APPDIR, demo)
        v, mv, ev = await textos(b, v115_v8(), demo)   # K233 · la v7.115 con las capas de la v8
        pagado = a.pop('_pagado'); v.pop('_pagado'); a.pop('_n_saldo'); a.pop('_fondo')
        v, ok6bz = al_dia_116(v, pagado, R)   # v7.116 · spec 6bx.2 y 6bz.2
        v = al_dia_v8(v, a, R)   # K233 · 6v8.86, 6v8.87 y 6v8.112
        C.ok(R, 'control_pagado_6bz2_una_fila_como_mucho', ok6bz and pagado is not None, R['info_pagado_6bz2'])
        R['info_filas_tapadas_6bu8'] = ma
        for k in sorted(set(a) | set(v)):
            if a.get(k) != v.get(k):
                i = next((j for j in range(min(len(a.get(k) or ''), len(v.get(k) or ''))) if a[k][j] != v[k][j]), 0)
                R[f'info_{k}_difiere'] = {'app': (a.get(k) or '')[max(0, i - 60):i + 80], 'v115': (v.get(k) or '')[max(0, i - 60):i + 80]}
            C.ok(R, f'control_{k}_igual_a_la_v7115', a.get(k) == v.get(k) and bool(a.get(k)))
        R['errores'] = ea + ev
        return R
    return fn


def viejo():
    e = C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 400000, 20000, 5, apr=36), C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000),
                  C.deuda('z', 'Préstamo Raro', 'loan', 1000000, 60000000, 25, apr=360)],
                 budget=5056000, salary=1e17, essentials=400000, pro={'on': False, 'g': [], 'q': {'on': False, 'a': 0}})   # pro: el que pone ingSave
    return e


LS = f"()=>{{const o=JSON.parse(localStorage.getItem('{C.KEY}'));delete o.bkAt;delete o.nudge;(o.debts||[]).forEach(d=>delete d.color);return JSON.stringify(o)}}"   # color: lo pone la app al abrir, no es un dato que cambie


async def c24_abre(b):
    R = {}
    out = {}
    for quien, carpeta in (('app', C.APPDIR), ('v115', v115_v8())):   # K233 · la v7.115 con las capas de la v8 (sin ellas, el reskin 6v8 y 6v8.8)
        ctx, pg, errs = await C.abrir(b, viejo(), carpeta=carpeta)
        await C.esperar(pg, 800)
        e = viejo(); s = json.loads(await pg.evaluate(LS))
        cambio = {k: [e.get(k), s.get(k)] for k in ('salary', 'budget', 'debts', 'essentials', 'payday', 'hours') if e.get(k) != s.get(k)}
        cambio.pop('debts', None) if [{k: d.get(k) for k in e['debts'][0]} for d in s.get('debts', [])] == e['debts'] else None
        C.ok(R, f'control_{quien}_abre_sin_cambiar_datos', not cambio, cambio)
        out[quien] = {}
        for tab in ('today', 'savings', 'progress'):
            await C.ir(pg, tab); out[quien][tab] = C.norm(await pg.evaluate(VIEW))
        R['errores_' + quien] = errs; await ctx.close()
    for tab in ('today', 'savings', 'progress'):
        C.ok(R, f'control_{tab}_igual_a_la_v7115', out['app'][tab] == out['v115'][tab], {'app': out['app'][tab][:200], 'v115': out['v115'][tab][:200]})
    return R


async def c24_sin_tocar(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, viejo())
    s0 = await pg.evaluate(LS)
    await K.ev(pg, "()=>{closeSheet(true);shIng(true)}", 550)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=ing-save]', 700)
    av = await C.toasts(pg, t0); s1 = await pg.evaluate(LS)
    a0, a1 = json.loads(s0), json.loads(s1)
    C.ok(R, 'control_S_igual', s0 == s1, {k: [a0.get(k), a1.get(k)] for k in set(a0) | set(a1) if a0.get(k) != a1.get(k)})
    C.ok(R, 'control_sin_aviso', not any(C.tx(k) in (a or '') for a in av for k in ('sal_range', 'num_big', 'num_bad')), av)
    R['errores'] = errs; await ctx.close()
    return R


DIALOGO = "()=>document.getElementById('confirm').classList.contains('open')"


async def c24_nombre(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, viejo())
    await K.ev(pg, "()=>{closeSheet(true);shDebt('z')}", 550)
    await pg.fill('#dName', 'Préstamo de la casa')
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=debt-save]', 700)
    preg = await pg.evaluate(DIALOGO); l = await C.linea(pg, 'dErr'); av = await C.toasts(pg, t0)
    d = await pg.evaluate("()=>S.debts.find(d=>d.id==='z')")
    C.ok(R, 'control_hoja_sin_pregunta_ni_aviso', not preg and not l and not any(C.tx(k) in (a or '') for a in av for k in ('num_big', 'rate_big')), {'pregunta': preg, 'dErr': l, 'toasts': av})
    C.ok(R, 'control_hoja_guarda_el_nombre_y_lo_demas_igual', d and d['name'] == 'Préstamo de la casa' and d['min'] == 60000000 and d['apr'] == 360 and d['balance'] == 1000000, d)
    if preg:
        await K.clic(pg, '#confirmNo', 400)
    await K.wiz_al(pg, 1)
    i = await pg.evaluate("()=>wiz.debts.findIndex(d=>d.min===60000000)")
    await K.clic(pg, f'.wiz [data-action=wiz-edit][data-i="{i}"]', 450)
    await pg.fill('#wName', 'Préstamo Viejo')
    await K.clic(pg, '.wiz [data-action=wiz-add]', 450)
    preg = await pg.evaluate(DIALOGO); l = await C.linea(pg, 'wErr')
    w = await pg.evaluate("()=>wiz.debts.find(d=>d.min===60000000)")
    C.ok(R, 'control_plan_sin_pregunta_ni_aviso', not preg and not l, {'pregunta': preg, 'wErr': l})
    C.ok(R, 'control_plan_guarda_el_nombre_y_lo_demas_igual', w and w['name'] == 'Préstamo Viejo' and w['apr'] == 360 and w['balance'] == 1000000, w)
    R['errores'] = errs; await ctx.close()
    return R


def archivo(budup=None):
    e = viejo(); e['salary'] = 12345678901234567; e['debts'][1]['balance'] = 9000000000
    t = json.dumps(e, ensure_ascii=False)
    if budup is not None:
        t = t.replace('"id": "a",', '"id": "a", "budUp": %s,' % budup, 1)
    return t


async def restaurar(b, carpeta, texto):
    ctx, pg, errs = await C.abrir(b, K.base(), carpeta=carpeta)
    await pg.evaluate("(t)=>restoreFromFile(new File([t],'homecoming.json',{type:'application/json'}))", texto)
    await C.esperar(pg, 600)
    preg = await pg.evaluate(DIALOGO)
    if preg:
        await K.clic(pg, '#confirmYes', 1000)
    s = json.loads(await pg.evaluate(LS))
    await ctx.close()
    return preg, s, errs


async def c25_archivo(b):
    R = {}
    pa, sa, ea = await restaurar(b, C.APPDIR, archivo())
    pv, sv, ev = await restaurar(b, C.v115(), archivo())
    clave = lambda s: {k: s.get(k) for k in ('salary', 'debts', 'budget')}
    C.ok(R, 'control_se_acepta_como_en_la_v7115', pa and pv and clave(sa) == clave(sv) and sa.get('salary') >= 1e16,
         {'app': clave(sa), 'v115': clave(sv)})
    R['errores'] = ea + ev
    return R


async def c25_budup(b):
    R = {}
    for nm, bu in (('texto', '"texto"'), ('negativo', '{"b0": -1, "b1": 5}'), ('infinito', '{"b0": 1e999, "b1": 1}')):
        p, s, errs = await restaurar(b, C.APPDIR, archivo(bu))
        d = next((x for x in s.get('debts', []) if x.get('id') == 'a'), None)
        C.ok(R, f'control_{nm}_se_acepta', p and (s.get('salary') or 0) >= 1e16, {'pregunta': p, 'salary': s.get('salary')})
        C.ok(R, f'{nm}_budUp_roto_ignorado', d is not None and (d.get('budUp') is None), d and d.get('budUp'))
        R['errores_' + nm] = errs
    return R


CASOS = [(f'c19_{d}', c19(d)) for d in DEMOS] + [('c24_abre', c24_abre), ('c24_sin_tocar', c24_sin_tocar), ('c24_nombre', c24_nombre),
                                                ('c25_archivo', c25_archivo), ('c25_budUp', c25_budup)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_igual.py (spec 6bu.10; 6bu.15 puntos 19, 24 y 25)')
