# v760fix.py · arreglos de la revisión de v7.60 (adversario, revisor de entrega, revisor del iPhone; 8 oct)
# Cada caso falla con la versión anterior al arreglo (e4c98d0) por un valor, no por una excepción. Usa assert al final: sale con código 1 si algo falla.
#
# Uso:  CHROME=/ruta/chromium python v760fix.py [carpeta-de-la-app]    (sin argumento: ../app)
#       SOLO=ime-01 python v760fix.py        (los casos cuyo id contiene el texto; coma para varios)
#       MOTORES=chromium,webkit              (por defecto los dos; los casos de composición de teclado corren solo en chromium: usan CDP)
# Reloj fijo: sábado 3 de octubre de 2026, 10:00 (-06:00). Puertos al azar entre 20000 y 60000.
#
# ime-*   H2 (adversario): un teclado que compone los dígitos (Samsung, SwiftKey, IME asiáticos, dictado) perdía la composición cuando la app ponía la coma de miles
#         en medio de ella, y el texto que confirmaba el teclado se insertaba otra vez («1234» quedaba «12,341,234»). Ahora la coma se pone al terminar la composición.
#         Se simula con CDP (Input.imeSetComposition + Input.insertText). No comprobado en un teclado real de Android ni en Safari.
# ime-08  lo mismo en la bienvenida (onbIn guarda el borrador en cada input; con la versión anterior el borrador guardaba 520052000520000500000).
# ime-07  el orden de los eventos al confirmar (Safari: compositionend antes del último input; Chromium: después): la coma no se deshace.
# fill-*  hueco de v760test que el revisor y el constructor señalaron: escribir o pegar «18000» sobre «18,000» ya formateado. Con la regla de «Borrar sobre una coma se
#         lleva el número de al lado» corriendo sin mirar el inputType quedaba «1,000» (v750-5 lo veía; v760test no). Falla si la regla se quita de su guarda.
import asyncio, functools, json, os, random, re, socket, sys, threading, traceback
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')
CARPETA = os.path.abspath(_arg) if _arg else os.path.join(AQUI, '..', 'app')
if CARPETA.endswith('.html'): CARPETA = os.path.dirname(CARPETA)
CHROME = os.environ.get('CHROME') or ('/opt/pw-browsers/chromium-1194/chrome-linux/chrome' if os.path.exists('/opt/pw-browsers/chromium-1194/chrome-linux/chrome') else None)
RELOJ = '2026-10-03T10:00:00-06:00'
KEY = re.search(r"const KEY='([^']+)'", open(os.path.join(CARPETA, 'index.html'), encoding='utf8').read()).group(1)


def _puerto():
    for _ in range(300):
        p = random.randint(20000, 60000)
        with socket.socket() as s:
            try: s.bind(('127.0.0.1', p)); return p
            except OSError: pass
    raise RuntimeError('sin puerto libre')


class _H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


for _ in range(20):
    try:
        _SRV = ThreadingHTTPServer(('127.0.0.1', _puerto()), functools.partial(_H, directory=CARPETA)); break
    except OSError: continue
threading.Thread(target=_SRV.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{_SRV.server_address[1]}'

LISTA_JS = "()=>{try{return typeof S!=='undefined'&&!!S&&typeof render==='function'&&typeof num==='function'}catch(e){return false}}"


def estado(**k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000,
         'payday': 30, 'budget': 100000, 'method': 'snowball', 'planDone': True, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [],
         'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'pro': True, 'progress': True, 'progress2': True},
         'debts': [{'id': 'd1', 'onb': False, 'name': 'Tarjeta', 'type': 'card', 'balance': 500000, 'apr': 30, 'min': 20000, 'due': 15, 'ins': 0}]}
    e.update(k); return e


async def abrir(browser, est, W=390, H=844):
    ctx = await browser.new_context(viewport={'width': W, 'height': H}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(BASE + '/index.html')
    try: await pg.wait_for_function(LISTA_JS, timeout=30000)
    except Exception: pass
    await pg.wait_for_timeout(900)
    return ctx, pg, errs


async def campo(pg, id='fAmt'):
    """Abre la hoja del ahorro («Lo del ahorro») y deja el campo vacío y con el foco."""
    await pg.evaluate("()=>shFund('add')"); await pg.wait_for_timeout(500)
    await pg.evaluate("(id)=>{const e=document.getElementById(id);e.focus();e.value='';}", id)


async def leer(pg, id='fAmt'):
    return await pg.evaluate("(id)=>{const e=document.getElementById(id);return {v:e.value,c:e.selectionStart,n:num(id)}}", id)


CASOS = []


def caso(id, solo_chromium=False):
    def d(fn): CASOS.append((id, solo_chromium, fn)); return fn
    return d


async def componer(cdp, pg, textos, confirmar):
    """Un teclado que compone: cada paso reemplaza el texto en composición; al final lo confirma."""
    for t in textos:
        await cdp.send('Input.imeSetComposition', {'text': t, 'selectionStart': len(t), 'selectionEnd': len(t)}); await pg.wait_for_timeout(50)
    if confirmar is not None:
        await cdp.send('Input.insertText', {'text': confirmar}); await pg.wait_for_timeout(80)


@caso('ime-01', True)
async def ime_01(b, errs_out):
    """Componer 1234 y después 56: «1,234» y «123,456» (antes: «12,341,234» y siguientes)."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg); await campo(pg)
    await componer(cdp, pg, ['1', '12', '123', '1234'], '1234'); a = await leer(pg)
    await componer(cdp, pg, ['5', '56'], '56'); z = await leer(pg)
    await ctx.close()
    assert a['v'] == '1,234' and a['n'] == 1234, f'tras componer 1234: {a}'
    assert z['v'] == '123,456' and z['n'] == 123456, f'tras componer 56 más: {z}'
    return {'tras_1234': a, 'tras_56': z}


@caso('ime-02', True)
async def ime_02(b, errs_out):
    """Componer con punto decimal: 12.5 queda «12.5»; y 1500.50 queda «1,500.50»."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg); await campo(pg)
    await componer(cdp, pg, ['1', '12', '12.', '12.5'], '12.5'); a = await leer(pg)
    await pg.evaluate("()=>{const e=document.getElementById('fAmt');e.value='';e.focus();}")
    await componer(cdp, pg, ['1', '15', '150', '1500', '1500.', '1500.5', '1500.50'], '1500.50'); z = await leer(pg)
    await ctx.close()
    assert a['v'] == '12.5' and a['n'] == 12.5, f'12.5: {a}'
    assert z['v'] == '1,500.50' and z['n'] == 1500.5, f'1500.50: {z}'
    return {'12.5': a, '1500.50': z}


@caso('ime-03', True)
async def ime_03(b, errs_out):
    """Componer 5678 en medio de «1,000» (después del 1): «15,678,000» y el cursor después del 8 (seis lugares: «15,678»)."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg); await campo(pg)
    await pg.keyboard.type('1000'); a0 = await leer(pg)
    await pg.evaluate("()=>{const e=document.getElementById('fAmt');e.setSelectionRange(1,1);}")
    await componer(cdp, pg, ['5', '56', '567', '5678'], '5678'); a = await leer(pg)
    await ctx.close()
    assert a0['v'] == '1,000', a0
    assert a['v'] == '15,678,000' and a['n'] == 15678000 and a['c'] == 6, f'5678 en medio: {a}'
    return {'antes': a0, 'despues': a}


@caso('ime-04', True)
async def ime_04(b, errs_out):
    """CONTROL (no falla con ningún mutante: Chromium confirma la composición al salir y dispara compositionend; ime-06 prueba el vaciado propio de la app): salir con la composición abierta deja el campo con su coma."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg); await campo(pg)
    await componer(cdp, pg, ['1', '12', '123', '1234'], None)
    await pg.evaluate("()=>document.getElementById('fAmt').blur()"); await pg.wait_for_timeout(200)
    a = await leer(pg)
    await ctx.close()
    assert a['v'] == '1,234' and a['n'] == 1234, f'blur con composición: {a}'
    return a


@caso('ime-06')
async def ime_06(b, errs_out):
    """Un teclado cuyo compositionend no llega (o llega tarde): mientras compone el campo no se toca («1234»), y al salir queda «1,234».
    Es una prueba de la app con eventos escritos a mano (InputEvent con isComposing), por eso corre también en WebKit."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    await campo(pg)
    durante = await pg.evaluate("""()=>{const e=document.getElementById('fAmt');
      for(const t of ['1','12','123','1234']){e.dispatchEvent(new InputEvent('beforeinput',{bubbles:true,inputType:'insertCompositionText',data:t,isComposing:true}));
        e.value=t;e.dispatchEvent(new InputEvent('input',{bubbles:true,inputType:'insertCompositionText',data:t,isComposing:true}));}
      return e.value;}""")
    await pg.evaluate("()=>document.getElementById('fAmt').blur()"); await pg.wait_for_timeout(200)
    despues = await leer(pg)
    await ctx.close()
    assert durante == '1234', f'durante la composición el campo no se toca: {durante!r}'
    assert despues['v'] == '1,234' and despues['n'] == 1234, f'al salir: {despues}'
    return {'durante': durante, 'despues': despues}


@caso('ime-07')
async def ime_07(b, errs_out):
    """El orden de los eventos al confirmar cambia de un navegador a otro (Safari manda compositionend ANTES del último input, que ya no es de composición;
    Chromium, después). Con los dos órdenes el campo queda «1,234» y la coma no se deshace (un oyente que compara «1234» con «1,234» ve una coma tecleada).
    Eventos escritos a mano (InputEvent/CompositionEvent), por eso corre también en WebKit. No comprobado en Safari real.
    Ojo: Chromium no acepta «insertFromComposition» en un InputEvent escrito a mano (queda sin inputType) y WebKit sí; con ese tipo la app lo lee como pegado y no deshace la coma,
    así que el mutante «compositionend sin f._bv=null» solo lo atrapa Chromium (visto)."""
    r = {}
    for orden in ('antes_beforeinput_compositionend_input', 'compositionend_beforeinput_input', 'chromium_input_compositionend'):
        ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
        await campo(pg)
        r[orden] = await pg.evaluate("""(orden)=>{const e=document.getElementById('fAmt');
          const bi=(c)=>e.dispatchEvent(new InputEvent('beforeinput',{bubbles:true,inputType:c?'insertCompositionText':'insertFromComposition',data:'1234',isComposing:c}));
          const inp=(c)=>e.dispatchEvent(new InputEvent('input',{bubbles:true,inputType:c?'insertCompositionText':'insertFromComposition',data:'1234',isComposing:c}));
          const fin=()=>e.dispatchEvent(new CompositionEvent('compositionend',{bubbles:true,data:'1234'}));
          for(const t of ['1','12','123','1234']){bi(true);e.value=t;inp(true);}
          if(orden==='antes_beforeinput_compositionend_input'){bi(false);fin();inp(false);}
          else if(orden==='compositionend_beforeinput_input'){fin();bi(false);inp(false);}
          else{fin();}
          return {v:e.value,n:num('fAmt')};}""", orden)
        await ctx.close()
    for orden, x in r.items():
        assert x['v'] == '1,234' and x['n'] == 1234, f'{orden}: {x}'
    return r


@caso('ime-08', True)
async def ime_08(b, errs_out):
    """El mismo teclado que compone en la bienvenida (otro camino: onbIn guarda el borrador en cada input) y en Armá tu plan (wBudget): «520000» queda «520,000», el borrador guarda 520000 y al recargar el campo trae «520,000»."""
    r = {}
    ctx, pg, errs = await abrir(b, estado(onboarded=False, debts=[], planDone=False)); errs_out.extend(errs)
    cdp = await ctx.new_cdp_session(pg)
    await pg.evaluate("()=>{onbStep=2;render();}"); await pg.wait_for_timeout(600)
    await pg.evaluate("()=>{const e=document.getElementById('onbIn');e.focus();e.value='';}")
    await componer(cdp, pg, ['5', '52', '520', '5200', '52000', '520000'], '520000')
    r['bienvenida'] = await leer(pg, 'onbIn'); r['borrador'] = await pg.evaluate("()=>onbData.debt")
    await pg.reload(); await pg.wait_for_function(LISTA_JS); await pg.wait_for_timeout(900)
    r['recargado'] = await pg.evaluate("()=>[onbStep,document.getElementById('onbIn')&&document.getElementById('onbIn').value]")
    await ctx.close()
    assert r['bienvenida']['v'] == '520,000' and r['bienvenida']['n'] == 520000, r
    assert r['borrador'] == 520000, r
    assert r['recargado'] == [2, '520,000'], r
    return r


@caso('ime-05', True)
async def ime_05(b, errs_out):
    """Control: escribir tecla a tecla (sin composición) sigue igual: 1234567 → «1,234,567», el cursor al final, y Borrar quita un número."""
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    await campo(pg)
    await pg.keyboard.type('1234567'); a = await leer(pg)
    await pg.keyboard.press('Backspace'); z = await leer(pg)
    await ctx.close()
    assert a['v'] == '1,234,567' and a['c'] == 9, a
    assert z['v'] == '123,456' and z['n'] == 123456, z
    return {'escrito': a, 'borrado': z}


async def _fill_sobre_formateado(b, errs_out, motor):
    ctx, pg, errs = await abrir(b, estado()); errs_out.extend(errs)
    await campo(pg)
    r = {}
    await pg.keyboard.type('18000'); r['tecleado'] = await leer(pg)
    await pg.keyboard.press('Control+A'); await pg.keyboard.insert_text('18000'); r['insert_text_sobre_seleccion'] = await leer(pg)
    await pg.fill('#fAmt', '18000'); r['fill'] = await leer(pg)
    await pg.fill('#fAmt', '1250000'); r['fill_otro'] = await leer(pg)
    await pg.keyboard.press('Control+A'); await pg.keyboard.insert_text('1.250.000'); r['pegado_con_puntos'] = await leer(pg)
    await ctx.close()
    for k in ('tecleado', 'insert_text_sobre_seleccion', 'fill'):
        assert r[k]['v'] == '18,000' and r[k]['n'] == 18000, f'{motor} {k}: {r[k]}'
    assert r['fill_otro']['v'] == '1,250,000' and r['fill_otro']['n'] == 1250000, r['fill_otro']
    assert r['pegado_con_puntos']['v'] == '1,250,000' and r['pegado_con_puntos']['n'] == 1250000, r['pegado_con_puntos']
    return r


@caso('fill-01')
async def fill_01(b, errs_out):
    """Escribir o pegar «18000» sobre «18,000» ya formateado queda «18,000» (no «1,000»)."""
    return await _fill_sobre_formateado(b, errs_out, getattr(b, '_motor', '?'))


async def principal():
    solo = [s for s in os.environ.get('SOLO', '').split(',') if s]
    motores = [m for m in os.environ.get('MOTORES', 'chromium,webkit').split(',') if m]
    malos = []; n = 0
    async with async_playwright() as p:
        for motor in motores:
            b = await (p.webkit.launch() if motor == 'webkit' else p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']))
            b._motor = motor
            for id, solo_chromium, fn in CASOS:
                if solo and not any(s in id for s in solo): continue
                if solo_chromium and motor != 'chromium': continue
                errs = []
                try:
                    r = await fn(b, errs)
                    if errs: raise AssertionError('errores de consola: ' + ' | '.join(errs[:3]))
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'PASA', 'datos': r}, ensure_ascii=False)); n += 1
                except AssertionError as e:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'FALLA', 'por': str(e)[:500]}, ensure_ascii=False)); malos.append((id, motor)); n += 1
                except Exception:
                    print(json.dumps({'caso': id, 'motor': motor, 'res': 'EXCEPCION', 'por': traceback.format_exc()[-600:]}, ensure_ascii=False)); malos.append((id, motor)); n += 1
            await b.close()
    print(f'--- {n} corridas, {len(malos)} con problema: {malos}')
    assert n > 0, 'ningún caso corrió'
    assert not malos, f'fallaron: {malos}'


asyncio.run(principal())
