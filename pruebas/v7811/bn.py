"""v7.81.1 · spec 6x.3 (aviso de débito del BN, opción A) con R2 de 6q.2. Escrita desde el texto del spec, SIN leer app/index.html (regla 12).
Caja negra, como una persona: Tu plata, PRO encendido, app en colones, «Pegar lo del banco», se escribe el texto en el cuadro (#pfTxt), se toca «Anotar»
y se lee el monto y el título de la hoja del gasto que se abre (o que se abre «Anotar a mano» con «No encontramos el monto…», y que no se anotó nada).
Todos los datos son inventados (cuenta «XX111-1»).

Casos (SOLO=a1 o SOLO=a1,b2 corre algunos):
  a1 aviso inventado del spec                       -> ₡8,500 y «SODA LA ESQUINA»
  a2 «Débito» con tilde                              -> igual
  a3 todo en minúsculas                              -> igual (el comercio sale en mayúsculas)
  a4 «8.500,00 col» (miles con punto, decimales con coma) -> igual
  a5 «col.» al final                                 -> igual
  a6 espacios de más (al principio, entre palabras, antes de «col», dentro del comercio) y «8,500.00col» sin espacio -> igual
  a7 comercio de más de 60 letras                    -> 60 letras
  a8 comercio con HTML: sale como texto (esc()), no corre
  b1 «col 500»  b2 «colmado 500»  b3 «Colima 500»  b4 «escolar 500»   -> sin monto: «Anotar a mano», nada anotado
  b5 «500 colmado»  b6 «500 Colima»  b7 «500 escolar» (la marca no va pegada a letras tampoco por detrás) -> sin monto
  c1 «… POLLOS EN LA BRASA Debito …»                 -> ₡4,000 y «POLLOS EN LA BRASA» (entero)
  d1 «BN informa» sin «Debito» (con « en »)          -> regla de « en »: ₡3,200 y «SODA CENTRAL»
  d2 «BN informa SODA LA ESQUINA Credito …» sin « en » -> el monto sale por «col» (₡8,500) pero el comercio NO es «SODA LA ESQUINA»
  d3 el texto no empieza con «BN informa»            -> el comercio NO es «SODA LA ESQUINA» (ver duda 3)
  e1..e4 avisos que ya se leían                      -> igual que antes (₡3 200 en SODA; AUTOMERCADO PASEO COLON 2; CRC 6,450.00 en SODA X; ₡3 200 en BUS)
Cada caso imprime un JSON con `ok` y lo medido; al final un resumen y `assert` (salida != 0 si algo falla).

Dudas del spec (se eligió lo más razonable):
  1. «col.» al final: se prueba «…por 8,500.00 col.» (sin fecha) y, aparte, «…8,500.00 col. el 02/10/2026…» (a5b). Si la app exigiera algo más, a5b lo diría.
  2. «Con espacios de más»: el spec dice «sin importar espacios de más» para «BN informa»; se ponen también entre las palabras del comercio y antes de «col».
  3. «Si el texto empieza con BN informa»: d3 supone que un texto que NO empieza así (aunque lo traiga adentro) no usa la regla nueva. Es una lectura literal; si Wilmer
     quisiera «BN informa» en cualquier parte, d3 sobra.
  4. «Marca no pegada a letras»: el spec lo dice para «colmado», «Colima» y «escolar» (letras después y antes). b5 a b7 (letras DESPUÉS del número, «500 colmado») extienden
     eso a la regla de R2 («no empieza ni termina pegado a otra letra»); no son del texto de 6x.3 palabra por palabra.
  5. d2 (sin «Debito», sin « en ») no dice cuál es el título de la hoja cuando no hay comercio; solo se exige que no sea «SODA LA ESQUINA».
  6. «Hasta 60» se mide en el texto del título (textContent), no en lo que se ve (el CSS puede recortarlo con puntos).
  7. Los casos con « en » dentro de un comercio que sí tiene «Debito» después (c1) están en el spec; un «BN informa Compra por ₡3,200 en X Debito…» no, y no se prueba.
Contra la copia congelada sin el arreglo (APP_DIR=/tmp/claude-0/s7811-base/app) tiene que fallar; los controles (e1..e4) tienen que pasar en las dos.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP_DIR=/ruta/a/app python v7811/bn.py        (sin APP_DIR: ../app)
Chromium sin service worker, reloj fijo (28 oct 2026, 10:00 en Costa Rica), 440×956 con toque.
"""
import asyncio, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import v781test as T
from playwright.async_api import async_playwright

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
URL = ''
SODA = 'SODA LA ESQUINA'
N = "s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()"
LISTO = """()=>{S.cur='₡';S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,progress:1};S.nameAsked=true;S.pro=Object.assign({},S.pro||{},{on:true});save();tab='savings';render();}"""
LEER = """()=>{const N=%s;const sh=document.getElementById('sheet');const b=document.getElementById('sheetBody');
  const h=b&&b.querySelector('h3');
  return {abierta:!!sh&&sh.classList.contains('open'),titulo:h?h.textContent.replace(/\\s+/g,' ').trim():'',texto:b?N(b.innerText):'',
    img:!!(b&&b.querySelector('img')),pfTxt:!!document.getElementById('pfTxt'),gastos:(typeof proList==='function'?(proList()||[]).length:-1),xss:!!window.__x}}""" % N


async def pagina(b):
    ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script('window.HC_PEGAR=true')  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    await pg.clock.set_fixed_time(T.RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{loadDemo('base')}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(LISTO)
    await pg.wait_for_timeout(400)
    return ctx, pg, errs


async def pegar(pg, texto):
    """Como una persona: toca «Pegar lo del banco», escribe el texto, toca «Anotar». Devuelve (antes, despues, habia_boton)."""
    loc = pg.locator('[data-action="pf-paste"]:visible')
    if await loc.count() == 0:
        return None, None, False
    await loc.first.scroll_into_view_if_needed()
    await loc.first.click()
    await pg.wait_for_timeout(900)
    antes = await pg.evaluate(LEER)
    await pg.fill('#pfTxt', texto)
    await pg.locator('#sheet [data-action="pf-paste-add"]').first.click()
    await pg.wait_for_timeout(900)
    return antes, await pg.evaluate(LEER), True


def monto_de(texto):
    m = re.search(r'₡\s*(\d{1,3}(?:,\d{3})*|\d+)', texto or '')
    return int(m.group(1).replace(',', '')) if m else None


async def correr(b, nombre, texto, monto, comercio=None, no_comercio=None, sin_monto=False, extra=None):
    """monto/comercio: lo que tiene que salir. no_comercio: un título que NO puede salir. sin_monto: tiene que abrirse «Anotar a mano»."""
    ctx, pg, errs = await pagina(b)
    try:
        antes, d, hay = await pegar(pg, texto)
        hand = await pg.evaluate("()=>t('pf_hand')"); noread = await pg.evaluate("()=>t('pf_noread')")
        if not hay:
            return {'caso': nombre, 'ok': False, 'texto': texto, 'medido': {'error': 'no hay botón «Pegar lo del banco»'}, 'errores': errs}
        med = {'monto': monto_de(d['texto']), 'titulo': d['titulo'], 'gastos_antes': antes['gastos'], 'gastos_despues': d['gastos'],
               'hoja_abierta': d['abierta'], 'hoja_texto': d['texto'][:160]}
        if sin_monto:
            med['es_anotar_a_mano'] = d['titulo'] == hand
            med['dice_no_encontramos'] = noread in d['texto']
            ok = d['abierta'] and d['titulo'] == hand and noread in d['texto'] and d['gastos'] == antes['gastos']
        else:
            ok = d['abierta'] and d['gastos'] == antes['gastos'] + 1 and d['titulo'] != hand and noread not in d['texto']
            ok = ok and med['monto'] == monto
            if comercio is not None:
                ok = ok and d['titulo'] == comercio
            if no_comercio is not None:
                ok = ok and d['titulo'] != no_comercio
            med['espera_monto'] = monto
            med['espera_comercio'] = comercio
            med['no_debe_ser'] = no_comercio
        if extra:
            ok2, info = extra(d)
            med.update(info); ok = ok and ok2
        return {'caso': nombre, 'ok': bool(ok) and not errs, 'texto': texto[:120], 'medido': med, 'errores': errs}
    finally:
        await ctx.close()


BASE = 'BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026 a las 13:05'
LARGO = 'A' * 70


def sin_html(d):
    return (not d['img'] and not d['xss'], {'img_en_hoja': d['img'], 'corrio': d['xss']})


CASOS = [
    ('a1', BASE, dict(monto=8500, comercio=SODA)),
    ('a2', BASE.replace('Debito', 'Débito'), dict(monto=8500, comercio=SODA)),
    ('a3', BASE.lower(), dict(monto=8500, comercio=SODA)),
    ('a4', BASE.replace('8,500.00', '8.500,00'), dict(monto=8500, comercio=SODA)),
    ('a5', 'BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col.', dict(monto=8500, comercio=SODA)),
    ('a5b', 'BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col. el 02/10/2026 a las 13:05', dict(monto=8500, comercio=SODA)),
    ('a6', '   bN   INFORMA   SODA    LA   ESQUINA   Debito   a su cuenta XX111-1 por   8,500.00   col   el 02/10/2026 a las 13:05   ', dict(monto=8500, comercio=SODA)),
    ('a6b', 'BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00col el 02/10/2026 a las 13:05', dict(monto=8500, comercio=SODA)),
    ('a7', 'BN informa ' + LARGO + ' Debito a su cuenta XX111-1 por 1,000.00 col el 02/10/2026', dict(monto=1000, comercio='A' * 60)),
    ('a8', 'BN informa SODA <IMG SRC=X ONERROR="WINDOW.__X=1"> Debito a su cuenta XX111-1 por 1,000.00 col',
     dict(monto=1000, comercio='SODA <IMG SRC=X ONERROR="WINDOW.__X=1">', extra=sin_html)),
    ('b1', 'col 500', dict(monto=None, sin_monto=True)),
    ('b2', 'colmado 500', dict(monto=None, sin_monto=True)),
    ('b3', 'Colima 500', dict(monto=None, sin_monto=True)),
    ('b4', 'escolar 500', dict(monto=None, sin_monto=True)),
    ('b5', '500 colmado', dict(monto=None, sin_monto=True)),
    ('b6', '500 Colima', dict(monto=None, sin_monto=True)),
    ('b7', '500 escolar', dict(monto=None, sin_monto=True)),
    ('c1', 'BN informa POLLOS EN LA BRASA Debito a su cuenta XX111-1 por 4,000.00 col el 02/10/2026', dict(monto=4000, comercio='POLLOS EN LA BRASA')),
    ('d1', 'BN informa Compra por ₡3,200 en SODA CENTRAL', dict(monto=3200, comercio='SODA CENTRAL')),
    ('d2', 'BN informa SODA LA ESQUINA Credito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026', dict(monto=8500, no_comercio=SODA)),
    ('d3', 'Aviso: BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col', dict(monto=8500, no_comercio=SODA)),
    ('e1', 'Compra por ₡3 200 en SODA', dict(monto=3200, comercio='SODA')),
    ('e2', 'Compra en AUTOMERCADO PASEO COLON 2 por CRC 6,450.00', dict(monto=6450, comercio='AUTOMERCADO PASEO COLON 2 POR CRC 6,450.00')),
    ('e3', 'Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA X', dict(monto=6450, comercio='SODA X')),
    ('e4', '₡3 200 en BUS', dict(monto=3200, comercio='BUS')),
]


async def main():
    global URL
    srv, URL = T.servir()
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME)
        for nombre, texto, kw in CASOS:
            if SOLO and nombre not in SOLO and nombre[:2] not in SOLO:
                continue
            try:
                r = await correr(b, nombre, texto, **kw)
            except Exception as e:
                r = {'caso': nombre, 'ok': False, 'texto': texto[:120], 'medido': {'excepcion': str(e)[:300]}, 'errores': []}
            res.append(r)
            print(json.dumps(r, ensure_ascii=False))
        await b.close()
    malos = [r['caso'] for r in res if not r['ok']]
    print(json.dumps({'resumen': 'bn', 'app': T.APP_DIR, 'casos': len(res), 'fallan': malos, 'pasan': [r['caso'] for r in res if r['ok']]}, ensure_ascii=False))
    assert not malos, 'fallan: ' + ', '.join(malos)


if __name__ == '__main__':
    asyncio.run(main())
