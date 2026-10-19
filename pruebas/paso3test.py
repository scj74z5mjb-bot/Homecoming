# paso3test.py · lo que el spec 6l T6 deja pendiente («probar el paso 3 del recorrido, que cambia de pestaña en medio») en la UNIÓN de t-ui (T5: candado,
# viaje oscuro, recorrido quieto) y t-txt (T6: «Ver de dónde sale ›» lleva a «Tu mes»). Ninguna de las dos ramas tenía las dos cosas juntas.
# Qué mide, con clic de verdad en «Ver de dónde sale ›» desde el paso 3 del recorrido de Hoy:
#   ok_tab_savings      terminó en Tu plata
#   ok_tour_cerrado     recorrido cerrado, capa escondida, sin hoja
#   ok_candado_suelto   body sin position:fixed, LK.on falso
#   ok_titulo_a_la_vista «Tu mes» (#payOrder) llega con el título arriba (entre 0 y 80 px del borde de arriba)
#   ok_paso_guardado    S.tourStep={t:'today',i:3}
#   ok_atras_a_hoy      el atrás del navegador vuelve a Hoy, sin candado y sin recorrido
# Uso: CHROME=... python paso3test.py [carpeta-de-la-app] ; MOTOR=chromium|webkit|ambos
import asyncio, functools, json, os, random, socket, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else (os.environ.get('APP') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app')))
CHROME = os.environ.get('CHROME') or None
MOTOR = os.environ.get('MOTOR', 'ambos')
RELOJ = '2026-10-06T10:00:00-06:00'

def puerto():
    for _ in range(200):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try: s.bind(('127.0.0.1', p)); return p
            except OSError: continue

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

srv = None
for _ in range(20):
    try: srv = ThreadingHTTPServer(('127.0.0.1', puerto()), functools.partial(H, directory=APPDIR)); break
    except OSError: continue
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}/index.html'

MEDIR = """(()=>{const po=document.getElementById('payOrder');const e=po&&(po.querySelector('.eyebrow')||po);const r=e&&e.getBoundingClientRect();
  const hd=document.querySelector('header'),hb=hd?Math.max(0,hd.getBoundingClientRect().bottom):0;
  return {tab, tourI, hidden:document.getElementById('tour').hidden, sheet:sheetOpen(), pos:getComputedStyle(document.body).position, bodyTop:document.body.style.top,
    lk:LK.on, ts:S.tourStep||null, titulo:e?e.innerText.trim():null, top:r?Math.round(r.top):null, bottom:r?Math.round(r.bottom):null, hb:Math.round(hb), vh:innerHeight, y:pgY(), sy:Math.round(scrollY)}})()"""

async def caso(p, motor, W, H, tema, dedo):
    b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
    ctx = await b.new_context(viewport={'width': W, 'height': H}, has_touch=dedo, is_mobile=dedo and motor == 'chromium',
                              service_workers='block', timezone_id='America/Costa_Rica', color_scheme='dark' if tema == 'dark' else 'light')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    await pg.goto(BASE); await pg.wait_for_timeout(500)
    await pg.evaluate("S.theme='%s';save(true);applyTheme()" % tema)
    await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(1200)
    r = {'motor': motor, 'ancho': W, 'alto': H, 'tema': tema, 'dedo': dedo}
    # paso 1 → 2 → 3, esperando lo que dura «Siguiente» (apaga 120 + viaja 550 + enciende 200)
    for _ in range(2):
        await pg.click('#tourNext'); await pg.wait_for_timeout(1300)
    r['info_paso'] = await pg.evaluate("tourI")
    # v7.64 · spec 6m.1 f 2 y 6m.2 a: la cajita «Hasta tu día de pago» es ella misma la puerta (ya no hay «Ver de dónde sale ›» adentro): lo iluminado trae el data-action
    q = await pg.evaluate("""(()=>{const L=tourEl(),e=L&&(L.matches('[data-action=until]')?L:L.querySelector('[data-action=until]'));if(!e)return null;
      const r=e.getBoundingClientRect(),h=document.getElementById('tourHole').getBoundingClientRect();
      return [r.left+r.width/2,(Math.max(r.top,h.top)+Math.min(r.bottom,h.bottom))/2,r.height,innerHeight]})()""")
    r['info_puerta'] = q
    if not q:
        r['ok_hay_puerta'] = False; r['errores'] = errs; await b.close(); return r
    r['ok_hay_puerta'] = True
    if dedo: await pg.touchscreen.tap(q[0], q[1])
    else: await pg.mouse.click(q[0], q[1])
    await pg.wait_for_timeout(1500)
    est = await pg.evaluate(MEDIR)
    r['info_estado'] = est
    r['ok_tab_savings'] = est['tab'] == 'savings'
    r['ok_tour_cerrado'] = est['tourI'] < 0 and est['hidden'] is True and est['sheet'] is False
    r['ok_candado_suelto'] = est['pos'] != 'fixed' and est['lk'] is False and not est['bodyTop']
    r['ok_titulo_a_la_vista'] = est['top'] is not None and est['top'] >= est['hb'] - 1 and est['top'] <= est['hb'] + est['vh'] / 3 and est['bottom'] <= est['vh']   # el criterio de t6a (ttxttest): el título («Tu mes») bajo el encabezado y en el tercio de arriba
    r['ok_paso_guardado'] = bool(est['ts']) and est['ts'].get('i') == 3 and est['ts'].get('t') == 'today'
    await pg.go_back(); await pg.wait_for_timeout(1200)
    atras = await pg.evaluate("({tab, tourI, pos:getComputedStyle(document.body).position, lk:LK.on, sheet:sheetOpen(), y:Math.round(scrollY)})")
    r['info_atras'] = atras
    r['ok_atras_a_hoy'] = atras['tab'] == 'today' and atras['tourI'] < 0 and atras['pos'] != 'fixed' and atras['lk'] is False and atras['sheet'] is False
    r['errores'] = errs
    await b.close(); return r


async def control(p, motor, W, H):
    b = await (p.chromium.launch(executable_path=CHROME) if motor == 'chromium' else p.webkit.launch())
    ctx = await b.new_context(viewport={'width': W, 'height': H}, service_workers='block', timezone_id='America/Costa_Rica')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(BASE); await pg.wait_for_timeout(500)
    await pg.click('[data-action=onb-demo]'); await pg.wait_for_timeout(1200)
    await pg.evaluate("endTour(true)"); await pg.wait_for_timeout(500)   # sin recorrido: es el clic de siempre en la puerta de Hoy
    q = await pg.evaluate("(()=>{const e=document.querySelector('#untilCard[data-action=until]');e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
    await pg.wait_for_timeout(300); await pg.mouse.click(q[0], q[1]); await pg.wait_for_timeout(1500)
    est = await pg.evaluate(MEDIR); await b.close()
    return {'control': True, 'motor': motor, 'ancho': W, 'info_estado': est, 'errores': errs,
            'ok_titulo_a_la_vista': est['top'] is not None and est['top'] >= est['hb'] - 1 and est['top'] <= est['hb'] + est['vh'] / 3 and est['bottom'] <= est['vh']}

async def main():
    out = []
    async with async_playwright() as p:
        motores = ['chromium', 'webkit'] if MOTOR == 'ambos' else [MOTOR]
        for m in motores:
            for (W, H) in ((390, 844), (360, 640), (320, 568)):
                for tema in ('light', 'dark'):
                    for dedo in ((False, True) if m == 'chromium' and W == 390 else (False,)):
                        try: r = await caso(p, m, W, H, tema, dedo)
                        except Exception as e: r = {'motor': m, 'ancho': W, 'tema': tema, 'excepcion': str(e)[:300]}
                        out.append(r); print(json.dumps(r, ensure_ascii=False))
        for m in motores:
            for (W, H) in ((390, 844), (320, 568)):
                r = await control(p, m, W, H); out.append(r); print(json.dumps(r, ensure_ascii=False))
    malos = [r for r in out if 'excepcion' in r or r.get('errores') or any(k.startswith('ok_') and v is not True for k, v in r.items())]
    print('CASOS', len(out), 'MALOS', len(malos))
    for r in malos: print('MAL', json.dumps({k: v for k, v in r.items() if k.startswith('ok_') and v is not True} | {'id': [r.get('motor'), r.get('ancho'), r.get('tema'), r.get('dedo')], 'estado': r.get('info_estado'), 'errores': r.get('errores'), 'exc': r.get('excepcion')}, ensure_ascii=False))
    sys.exit(1 if malos else 0)

asyncio.run(main())
