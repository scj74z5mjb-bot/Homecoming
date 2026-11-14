# Prueba del revisor (15 oct): C7 con el motor de la app, no solo con el modelo aparte. fechaquieta_ref.py prueba los casos de banco contra su propio bucle (caso_banco);
# ninguna prueba los pasa por simulate() de la app. Aquí: (a) como lo escribiría la persona (mínimo = cuota con céntimos; pago = el menor que acepta la app, C4) los meses tienen que
# ser el plazo del banco; (b) la cuota exacta (mínimo entero + céntimos como lo de más) deja el resto que dice el banco; (c) los intereses de la app = los de modelo.py al céntimo.
# Uso: CHROME=... APP=/ruta/index.html python3 banco.py
# Nota (12 nov): el caso «53500000 al 7.5% x240 cuota 430992.36» falla por ₡0.01 (la app 49,937,964.87 y el modelo .88) y NO se tapa: es la app.
# En el mes 212 el saldo es ₡11,398,781.60 y el interés exacto ₡71,242.385; la app lo calcula en coma flotante (71242.38499…) y cents() lo baja a
# .38; el modelo, con decimales exactos, lo sube a .39 (C3, «.5 sube»). Los otros dos empates del plan (meses 34 y 113) suben en los dos.
# Es lo que el spec deja abierto en 8d, «Sigue abierto: el medio céntimo» («Da ₡0.01 menos en 20 años en un préstamo de ₡53.5 millones»).
# La tolerancia de (c) sigue en ₡0.005: esta prueba queda roja hasta que el motor cuente en céntimos enteros o Wilmer decida otra cosa.
# K078 (13 nov): ese rojo es el límite conocido K014 (spec 6y.3: «queda para después de la beta, como nota»); el mensaje del assert lo dice. No cambia lo que se mide.
import asyncio, os, sys, json, re, random, threading, functools, shutil, tempfile
from decimal import Decimal as D
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import modelo as M
APP = os.path.abspath(os.environ['APP']); CARPETA = tempfile.mkdtemp(prefix='banco-')
shutil.copytree(os.path.dirname(APP), CARPETA, dirs_exist_ok=True); shutil.copyfile(APP, os.path.join(CARPETA, 'index.html'))
class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
while True:
    port = random.randint(20000, 60000)
    try: srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = f'http://127.0.0.1:{port}'
# (monto, tasa, cuota del banco, plazo, resto del extracto o None): los mismos de fechaquieta_ref.pruebas_banco (spec C7)
CASOS = [(5310000, 17, '108514.12', 84, '0.65'), (531000, 27, '28875.90', 24, '0.02'), (1062000, 17, '96859.45', 12, None), (1062000, 17, '26393.44', 60, None),
         (53500000, 7.5, '430992.36', 240, None), (10000, 24, '287.68', 60, None), (3000, 28, '206.02', 18, None), (2000000, 16.52, '98423.87', 24, None), (4000, 18.4, '200.47', 24, None)]
JS = "([bal,apr,mn,bud])=>{const R=simulate([{id:'x',name:'x',type:'loan',balance:bal,apr:apr,min:mn,ins:0,due:15}],bud,'snowball');return {ok:R.ok,short:!!R.short,months:R.months,interest:R.interest}}"
async def main():
    fallas = []; filas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME']); pg = await b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(600)
        for monto, tasa, cuota, plazo, resto in CASOS:
            q = D(cuota); techo = int(M.techo(q)); piso = int(q)
            d = dict(balance=monto, apr=tasa, min=float(q), ins=0, type='loan')
            a = await pg.evaluate(JS, [monto, tasa, float(q), techo])                       # (a) como lo escribe la persona
            ma = M.simular([d], techo, 'snowball')
            e = await pg.evaluate(JS, [monto, tasa, piso, float(q)])                          # (b) la cuota exacta del banco
            me = M.simular([dict(d, min=piso)], q, 'snowball')
            banco_int = q * plazo - monto + (D(resto) if resto else 0)                        # lo que cobra el banco en el plazo (+ el resto que queda)
            fila = dict(caso=f'{monto} al {tasa}% x{plazo} cuota {cuota}', a_meses=a['months'], a_int=round(a['interest'], 2), modelo_a=[ma['meses'], float(ma['interes'])],
                        exacta_meses=e['months'], exacta_int=round(e['interest'], 2), modelo_exacta=[me['meses'], float(me['interes'])])
            f = []
            if a['months'] != plazo: f.append(f'(a) la app termina en {a["months"]} meses y el banco en {plazo}')
            if a['months'] != ma['meses'] or abs(D(str(a['interest'])) - ma['interes']) > D('0.005'): f.append(f'(c) la app {a["months"]} m / {a["interest"]:.2f} y el modelo {ma["meses"]} m / {ma["interes"]}')
            if e['months'] != me['meses'] or abs(D(str(e['interest'])) - me['interes']) > D('0.005'): f.append(f'(c) cuota exacta: la app {e["months"]} m / {e["interest"]:.2f} y el modelo {me["meses"]} m / {me["interes"]}')
            # (b): con la cuota exacta, los intereses del plazo son los del banco; si queda resto, la app paga un mes más (el resto y su interés)
            queda = me['saldos'][plazo - 1][0] if len(me['saldos']) >= plazo else D(0)      # lo que queda después del mes del plazo (C7: menos de 1)
            fila['resto_modelo'] = float(queda)
            if resto and queda != D(resto): f.append(f'(b) el resto del modelo es {queda} y el extracto dice {resto}')
            ok_b = queda < 1 and e['months'] == (plazo + 1 if queda > 0 else plazo)
            int_plazo = sum(M.interes(s, tasa) for s in [D(monto)] + [x[0] for x in me['saldos'][:plazo - 1]])
            fila['int_plazo_modelo'] = float(int_plazo); fila['int_banco'] = float(banco_int - (D(resto) if resto else 0))
            if not ok_b: f.append(f'(b) con la cuota exacta la app termina en {e["months"]} meses (banco {plazo}{" + resto " + resto if resto else ""})')
            fila['fallas'] = f; filas.append(fila); fallas += f; print(json.dumps(fila, ensure_ascii=False))
        await b.close()
    print('RESUMEN', len(CASOS), 'casos,', len(fallas), 'fallas', 'errores:', errs)
    k014 = [x for fl in filas if fl['caso'].startswith('53500000 al 7.5%') for x in fl['fallas'] if x.startswith('(c)')]   # el caso del medio céntimo (K014)
    assert not fallas and not errs, ('banco.py: ' + str(len(fallas)) + ' fallas' + (' (límite conocido K014, el medio céntimo: spec 8d y 6y.3, para después de la beta; ver la nota de arriba)' if fallas and len(k014) == len(fallas) else '')
                                     + ': ' + ' | '.join(fallas) + (' | errores: ' + str(errs) if errs else ''))
asyncio.run(main())
