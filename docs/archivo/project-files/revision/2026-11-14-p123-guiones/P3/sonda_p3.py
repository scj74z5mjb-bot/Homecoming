# Sonda de P3 (con assert). Sin deudas quitadas (g=0) y con el pago al mes con céntimos:
#  1. La parte de cada deuda en F5 A (f5Base: monthSplit sobre la base con bud1) es la de «Cuánto va a cada deuda» (spec F5 A: «la del plan con la base del mes,
#     como en "Cuánto va a cada deuda"»; 6bh.3: «el total de las partes sigue siendo el mismo de hoy (el pago del mes al colón)»), y la del modelo del revisor (partes_mes).
#  2. Pagar EXACTO lo que pide la fila (por la interfaz, «Ya pagué» con la hoja sin tocar) no es pagar de más: la base de F5 A queda igual a la del modelo (base_f5a)
#     y sin plata extra (xc).
#  3. Lo que se ve: caso A, «Lo de más va a» de Tu plan = nombres_b del modelo; caso B, Progreso › «Con tu plan te ahorrás» y «Solo el mínimo» = lo que la app
#     misma calcula con la base del modelo (minVsPlan con f5Base cambiada por la base del modelo, solo en esa cuenta).
# Uso: APP=/ruta/index.html python3 sonda_p3.py   (sale con 1 si algo falla). Con la app tal cual tiene que fallar; con bud1 al colón tiene que pasar.
import asyncio, json, os, sys, re
from decimal import Decimal as D
from playwright.async_api import async_playwright
import h
sys.path.insert(0, os.path.join(h.AQUI, '..', 'tree', 'pruebas', 'rev761', 'ronda5')); import modelo as M
APP = os.path.abspath(os.environ.get('APP', h.APP_ORIG)); YM = h.HOY[:7]
T = "s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}"

CASOS = [
    dict(nombre='A · umbral (₡45,698.68, bola de nieve; q3_umbral semilla 7 caso 225, sin redondeo guardado)', budget=45698.68, method='snowball', pagar='x', ver='lo_de_mas', debts=[
        dict(id='x', onb=False, name='Tarjeta Roja', type='card', balance=20193, apr=30, min=5000, due=20, ins=0),
        dict(id='y', onb=False, name='Banco Azul', type='card', balance=27494, apr=0, min=5000.3, due=22, ins=0),
        dict(id='z', onb=False, name='Moto Verde', type='loan', balance=496000, apr=24, min=20000.7, due=25, ins=0)]),
    dict(nombre='B · .50 exacto (₡187,129.50, avalancha; q3_buscar semilla 5 caso 504)', budget=187129.5, method='avalanche', pagar='d2', ver='intereses', debts=[
        dict(id='d0', onb=False, name='Tarjeta Roja', type='loan', balance=141626.37, apr=12, min=7000.9, due=25, ins=0),
        dict(id='d1', onb=False, name='Banco Azul', type='card', balance=85626.45, apr=30, min=5000.25, due=15, ins=0),
        dict(id='d2', onb=False, name='Moto Verde', type='card', balance=594466.37, apr=30, min=18000.01, due=25, ins=0),
        dict(id='d3', onb=False, name='Casa Gris', type='cuotas', balance=14250.8, apr=0, min=7125.4, due=15, ins=0)]),
]

def lista(nombres):  # «A», «A y B», «A, B y C»
    return nombres[0] if len(nombres) == 1 else ', '.join(nombres[:-1]) + ' y ' + nombres[-1]

async def un_caso(b, base, key, c):
    fallas = []; ds = c['debts']
    ctx, pg = await h.abrir(b, base, key, h.estado(ds, c['budget'], c['method'], []))
    o = await pg.evaluate(h.PARTES)
    plan = {r['id']: r['plan'] for r in o['rows']}
    modelo = M.partes_mes(M.base_f1(ds, [], YM), c['budget'], c['method'])
    for i, d in enumerate(ds):
        if d['id'] in plan and o['f5'][i] != plan[d['id']]:
            fallas.append(f"1 · {d['name']}: F5 A le da ₡{o['f5'][i]:,} y «Cuánto va» ₡{plan[d['id']]:,} (modelo partes_mes ₡{int(modelo[i]):,}); bud1 = {o['bud1']}")
    fila = next(r for r in o['rows'] if r['id'] == c['pagar'])
    await pg.evaluate("([id,a])=>shPay(id,a)", [c['pagar'], fila['amount']]); await pg.wait_for_timeout(400)
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    await h.recargar(pg)
    st = await pg.evaluate("k=>JSON.parse(localStorage.getItem(k))", key)
    o2 = await pg.evaluate(h.PARTES)
    Em = M.base_f5a(st['debts'], st['payments'], YM, st['budget'], st['method'])
    for i, d in enumerate(st['debts']):
        ea, xa, em = D(str(o2['E'][i]['bal'])), D(str(o2['E'][i]['xc'])), Em[i]['balance']
        if abs(ea - em) > D('0.005') or xa > D('0.005'):
            fallas.append(f"2 · {d['name']} pagó exacto su fila (₡{fila['amount']:,}): la base de F5 A es ₡{ea} con xc ₡{xa}; el modelo (base_f5a) da ₡{em} sin pagado de más")
    if c['ver'] == 'lo_de_mas':
        await pg.click('#nav [data-tab=debts]'); await pg.wait_for_timeout(400)
        tp = await pg.evaluate(T, '#planCard')
        nm = [st['debts'][i]['name'] for i in M.nombres_b(st['debts'], st['payments'], YM, st['budget'], st['method'])]
        quiero = 'Lo de más va a ' + lista(nm) + '.'
        if quiero not in (tp or ''):
            m = re.search(r'Lo de más va a [^.]*\.', tp or ''); fallas.append(f"3 · Tu plan dice «{m.group(0) if m else '—'}» y el modelo «{quiero}»")
    else:
        Ejs = json.dumps([float(e['balance']) for e in Em])
        esp = await pg.evaluate("Eb=>{const f0=f5Base;try{f5Base=function(ds,b,m,g,mn){return monthBase(ds).map((d,i)=>{const nb=Eb[i];return {...d,balance:nb,xc:cents((d.xc||0)+d.balance-nb)};});};return minVsPlan();}finally{f5Base=f0;}}", json.loads(Ejs))
        await pg.click('#nav [data-tab=progress]'); await pg.wait_for_timeout(400)
        card = await pg.evaluate(T, '#intCard')
        await pg.evaluate("()=>shInt()"); await pg.wait_for_timeout(400); hoja = await pg.evaluate(T, '#sheetBody')
        quiero = 'te ahorrás ₡{:,}'.format(esp['save'])
        if quiero not in (card or ''):
            m = re.search(r'te ahorrás ₡[\d,]+', card or ''); fallas.append(f"3 · Progreso dice «{m.group(0) if m else '—'}» y con la base del modelo «{quiero}»")
        quiero2 = 'Solo el mínimo terminás en {} ₡{:,}'
        m2 = re.search(r'Solo el mínimo terminás en [^₡]*₡([\d,]+)', hoja or '')
        if not m2 or int(m2.group(1).replace(',', '')) != esp['B']:
            fallas.append(f"3 · la hoja de intereses dice «Solo el mínimo … ₡{m2.group(1) if m2 else '—'}» y con la base del modelo ₡{esp['B']:,}")
    errs = pg.errs; await ctx.close()
    if errs: fallas.append('errores de consola: ' + '; '.join(errs))
    return fallas

async def main():
    base, key, _ = h.servir(APP); total = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=h.CHROME)
        for c in CASOS:
            f = await un_caso(b, base, key, c); total += len(f)
            print(('PASA  ' if not f else 'FALLA ') + c['nombre']); [print('   ', x) for x in f]
        await b.close()
    print(json.dumps(dict(app=APP, casos=len(CASOS), fallas=total), ensure_ascii=False))
    assert total == 0, f'{total} fallas'
asyncio.run(main())
