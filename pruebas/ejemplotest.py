#!/usr/bin/env python3
"""Prueba: los pagos de los datos de ejemplo (sample()) cuadran con la regla de interés de «Ya pagué» (spec U2).

Se escribió ANTES de construir el arreglo de PROPUESTA.md (21 oct): con la app de hoy tiene que fallar en los 5 pagos.

Qué hace:
  1. Abre la app real en Chromium (reloj fijo, 390 px), toca «Ver con datos de ejemplo» en la bienvenida, como un usuario,
     y lee lo que quedó guardado en el teléfono (localStorage).
  2. Para cada pago del ejemplo calcula, con las funciones de la propia app:
       app_regla     = payInt(deuda, total, póliza, mes).est sobre lo guardado: interés del saldo de ese mes
                       (saldo de hoy + capital de los pagos de esa deuda desde el día 1 de ese mes en adelante).
       app_ya_pague  = lo que pondría «Ya pagué» (payInt(...).field) si los pagos se anotaran uno por uno en orden de fecha,
                       arrancando del saldo de hoy más todo el capital guardado; al final los saldos tienen que dar los de hoy.
  3. Lo mismo en Python, sin la app (check.py, misma carpeta):
       py_regla      = formula_sobre_lo_guardado (la misma regla, escrita aparte)
       py_cuadra     = resolver_hacia_atras: el único entero i con i = round(tasa/1200 × (saldo del mes con i adentro))
  4. Imprime JSON por pago y termina con assert: guardado == app_regla == app_ya_pague == py_regla == py_cuadra,
     app_regla == py_regla siempre (la app y Python leen igual la regla), saldos que cierran y sin errores de consola.
  5. Lo guardado es sample(): los pagos enteros y las deudas campo por campo, menos `color`, que sample() no trae.
     El color se comprueba aparte (v7.114, spec 6bp.1 reglas 4 y 5, y 6bp.4.1 y 4): cada deuda guardada tiene `color`
     entero y la deuda número i de la lista tiene el color i (el primero, en el orden del anillo, que nadie usa); con eso
     son distintos entre sí y van de 0 a n-1. Si la app es anterior a la v7.114 (lo dice el caché de sw.js) el color no
     aplica y ninguna deuda debe traerlo; desde la v7.114 es obligatorio: sin color, FALLA.

Uso (desde cualquier carpeta):
  python3 ejemplotest.py [carpeta de la app]      # o APP=carpeta python3 ejemplotest.py
  Sin carpeta: usa app/ de esta misma rama (la carpeta de al lado de pruebas/). Antes estaba en docs/investigacion/2026-10-21/intereses-ejemplo/.
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome por defecto.
"""
import asyncio, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7662'))
import ejemplo_check as check  # noqa: E402  (solo funciones; check.main() no corre al importar)

from playwright.async_api import async_playwright  # noqa: E402

CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
RELOJ = '2026-10-21T14:09:00-06:00'


def carpeta_app():
    if len(sys.argv) > 1:
        return os.path.abspath(sys.argv[1]), 'argumento'
    if os.environ.get('APP'):
        return os.path.abspath(os.environ['APP']), 'APP'
    return os.path.join(os.path.dirname(AQUI), 'app'), 'app/ de esta rama'


def version_app(app_dir):
    """El número N de 'homecoming-v7.N' en sw.js, o None si no se puede leer."""
    try:
        m = re.search(r"homecoming-v7\.(\d+)", open(os.path.join(app_dir, 'sw.js'), encoding='utf-8').read())
        return int(m.group(1)) if m else None
    except OSError:
        return None


def revisar_color(deudas, version):
    """spec 6bp.1 reglas 4 y 5 (v7.114): devuelve (estado, fallas). Sin versión legible se exige color."""
    cols = [d.get('color') for d in deudas]
    if version is not None and version < 114:
        if all('color' not in d for d in deudas):
            return 'no aplica: app anterior a la v7.114, ninguna deuda trae color', []
        return 'FALLA', [f'app v7.{version}, anterior a la v7.114, y hay deudas con color: {cols}']
    fallas = []
    for i, d in enumerate(deudas):
        c = d.get('color')
        if type(c) is not int:
            fallas.append(f"color: la deuda {i} ({d.get('id')}) no tiene color entero: {c!r}")
        elif c != i:
            fallas.append(f"color: la deuda {i} ({d.get('id')}) tiene el color {c}, tenía que ser {i} (el primero que nadie usa, en el orden de la lista)")
    if len(set(map(repr, cols))) != len(cols):
        fallas.append(f'color: hay colores repetidos entre las deudas: {cols}')
    return ('OK' if not fallas else 'FALLA'), fallas


EN_APP = """()=>{
  const S0=S, cp=x=>JSON.parse(JSON.stringify(x));
  /* a) la regla sobre lo guardado: payInt con el estado tal como quedó */
  const regla={};
  for(const p of S0.payments){const d=S0.debts.find(x=>x.id===p.debt);const r=payInt(d,p.total,p.ins,p.date.slice(0,7));regla[p.id]={est:r.est,pend:r.pend};}
  /* b) «Ya pagué» hacia adelante: saldo de hoy + capital guardado, y se anotan los pagos en orden con el campo que trae payInt */
  const T=cp(S0),pays=[...T.payments].sort((a,b)=>a.date.localeCompare(b.date)||a.id.localeCompare(b.id));
  T.debts.forEach(d=>{d.balance=cents(d.balance+pays.filter(p=>p.debt===d.id&&!p.extra).reduce((a,p)=>a+principalOf(p),0));});
  T.payments=[];S=T;const ya={};
  try{for(const p of pays){const d=S.debts.find(x=>x.id===p.debt),r=payInt(d,p.total,p.ins,p.date.slice(0,7));
      const rec={...p,interest:r.field};S.payments.push(rec);d.balance=cents(d.balance-principalOf(rec));ya[p.id]={field:r.field,key:r.key};}
  }finally{S=S0;}
  return {regla,ya,fin:Object.fromEntries(T.debts.map(d=>[d.id,d.balance])),hoy:Object.fromEntries(S0.debts.map(d=>[d.id,d.balance]))};
}"""


async def correr(app_dir):
    url = 'file://' + os.path.join(app_dir, 'index.html')
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR',
                                  timezone_id='America/Costa_Rica')
        pg = await ctx.new_page()
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
        await pg.clock.set_fixed_time(RELOJ)
        await pg.goto(url)
        await pg.wait_for_timeout(400)
        # como un usuario: la bienvenida trae «Ver con datos de ejemplo»
        await pg.locator('[data-action="onb-demo"]').click()
        await pg.wait_for_timeout(400)
        guardado = json.loads(await pg.evaluate("localStorage.getItem(KEY)"))
        # las deudas se comparan sin `color` (v7.114: la app se lo pone al guardar, sample() no lo trae); el color va aparte
        igual_sample = await pg.evaluate("""()=>{const sin=L=>JSON.stringify(L.map(d=>{const c={...d};delete c.color;return c;}));
          return JSON.stringify(sample().payments)===JSON.stringify(S.payments)&&sin(sample().debts)===sin(S.debts);}""")
        r = await pg.evaluate(EN_APP)
        await ctx.close()
        await b.close()
    return guardado, igual_sample, r, errs


def main():
    app_dir, origen = carpeta_app()
    guardado, igual_sample, r, errs = asyncio.run(correr(app_dir))
    pays = guardado['payments']
    debts = {d['id']: dict(name=d['name'], bal=d['balance'], apr=d['apr'], ins=d.get('ins', 0)) for d in guardado['debts']}
    py_regla = check.formula_sobre_lo_guardado(pays, debts)
    py_cuadra = check.resolver_hacia_atras(pays, debts)
    got_py, bal_py = check.reproducir_hacia_adelante(pays, debts)

    filas, fallas = [], []
    for p in sorted(pays, key=lambda p: (p['debt'], p['date'])):
        i = p['id']
        f = dict(id=i, deuda=debts[p['debt']]['name'], fecha=p['date'], total=p['total'], poliza=p['ins'],
                 guardado=p['interest'], app_regla=r['regla'][i]['est'], app_ya_pague=r['ya'][i]['field'],
                 py_regla=py_regla[i][1], py_cuadra=py_cuadra[i]['interest'], py_ya_pague=got_py[i])
        f['ok'] = len({f['guardado'], f['app_regla'], f['app_ya_pague'], f['py_regla'], f['py_cuadra'], f['py_ya_pague']}) == 1
        filas.append(f)
        if not f['ok']:
            fallas.append(f"{i} ({f['deuda']}, {f['fecha']}): guardado {f['guardado']}, app {f['app_regla']} / «Ya pagué» {f['app_ya_pague']}, Python {f['py_regla']} / cuadra {f['py_cuadra']}")
        if f['app_regla'] != f['py_regla']:
            fallas.append(f"{i}: la app ({f['app_regla']}) y Python ({f['py_regla']}) no leen igual la regla")
    for k in debts:
        if abs(r['fin'][k] - r['hoy'][k]) > .005:
            fallas.append(f"{k}: «Ya pagué» hacia adelante termina en {r['fin'][k]}, el saldo de hoy es {r['hoy'][k]}")
    if not igual_sample:
        fallas.append('lo guardado después de «Ver con datos de ejemplo» no es sample() (pagos, o deudas sin contar `color`)')
    version = version_app(app_dir)
    color, f_color = revisar_color(guardado['debts'], version)
    fallas += f_color
    if errs:
        fallas.append(f'errores de consola: {errs}')
    malos = [f['id'] for f in filas if not f['ok']]
    out = dict(app=app_dir, origen=origen, reloj=RELOJ, pagos=filas,
               saldos_fin_ya_pague=r['fin'], saldos_hoy=r['hoy'], saldos_fin_python=bal_py,
               guardado_es_sample=igual_sample, version_app=version, color=color,
               colores=[d.get('color') for d in guardado['debts']], errores_consola=errs, pagos_que_no_cuadran=malos,
               resultado='OK' if not fallas else 'FALLA', fallas=fallas)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    assert pays, 'el ejemplo no trae pagos'
    assert not fallas, 'FALLA:\n- ' + '\n- '.join(fallas)


if __name__ == '__main__':
    main()
