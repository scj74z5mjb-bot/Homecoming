"""v7802test.py · prueba independiente de la v7.80.2: spec 6u.8 (a, b, c, d) y 70-Q9 / 70-Q10 / pantalla 7.
«Pegar lo del banco» abre siempre la hoja con el cuadro #pfTxt (sin llamar navigator.clipboard.readText); el cuadro vacío o con espacios
tiembla y no anota; un texto con monto anota y abre la hoja del gasto; un texto sin monto abre «Anotar a mano» con pf_noread; con otra
moneda, «Anotar a mano» directo. Escrita desde el texto de 6u.8 d, sin leer el código de la app (regla 12).

Contra la v7.80.1 (la de antes del cambio) FALLAN p01, p02, p03 (lo mismo con espacios) y p04 (c2), y PASAN p05 y p06:
  p01 falla: la v7.80.1 llama readText al tocar el botón (el contador da 1, no 0) y, con lo copiado, anota o abre otra hoja: el cuadro #pfTxt no queda a la vista.
  p02 y p03 fallan: con el cuadro vacío o con «   » la v7.80.1 no hace temblar el cuadro (no hay clase `shake`), no le da el foco (queda en #pfAmt)
         y manda a «Anotar a mano» (cambia de hoja), así que no se cumple «la hoja queda abierta con el mismo título».
  p02 y p03 tienen además un control de movimiento (6u.8 b, hallazgo del revisor): con reduced_motion='no-preference', después de «Anotar» con el cuadro vacío,
         getComputedStyle(#pfTxt).animationName tiene que ser 'hcShake'. Con la app de 9f622ff7 (la clase estaba pero la regla CSS era solo para input) da 'none' y falla.
  p04 falla: lo de crear el gasto y abrir su hoja ya lo hacía, pero (6u.8 c2 / 80-Q13) al cerrar la hoja del gasto la v7.80.1 vuelve a la hoja de pegar y queda
         una hoja abierta; la v7.80.2 no deja ninguna.
  p05, p06 pasan con la v7.80.1: ya hacían eso (en p04 y p05 el portapapeles de la prueba rechaza la lectura, como un teléfono que no deja, y entonces
         la v7.80.1 también abre la hoja con el cuadro; cerrar «Anotar a mano» ya volvía al cuadro).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7802test.py        (sin APP_DIR: ../app)
  SOLO=p02,p05 python v7802test.py                uno o varios
Las otras pruebas de pruebas/ no se tocan. Chromium sin service worker, 440×956, reloj fijo; se toca de verdad (page.click).
"""
import asyncio, functools, http.server, json, os, sys, threading

from playwright.async_api import async_playwright

APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
CON_MONTO = ['Compra en SUPER por ₡5,000.00 con tarjeta', 'BAC: Compra aprobada por CRC 5,000.00 en SUPER']
SIN_MONTO = 'hola'


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


N = "s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()"

LISTO = """()=>{S.cur=CUR;S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,progress:1};S.nameAsked=true;S.pro=Object.assign({},S.pro||{},{on:true});save();tab='savings';render();}"""

# lo que se ve de la hoja y del estado
LEER = """()=>{const N=%s;const sh=document.getElementById('sheet');
  const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const abierta=!!sh&&sh.classList.contains('open');const h=sh&&sh.querySelector('h3');const tx=document.getElementById('pfTxt');
  let r=null;if(tx){const b=tx.getBoundingClientRect();r=[Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]}
  return {abierta,titulo:h?N(h.textContent):'',texto:sh?N(sh.innerText):'',pfTxt:!!tx,pfTxtVisible:vis(tx)&&abierta,pfTxtRect:r,
    pfTxtClases:tx?tx.className:null,foco:document.activeElement?document.activeElement.id||document.activeElement.tagName:'',
    gastos:(proList()||[]).length,lecturas:window.__rt||0,tembloAlgunaVez:!!window.__shake}}""" % N


async def pagina(b, cur='₡', lectura='rechaza', movimiento='reduce'):
    """Una página nueva con la app lista (Tu plata, PRO prendido). `lectura`: cómo contesta navigator.clipboard.readText (que cuenta sus llamadas):
    'rechaza' (el teléfono no deja) o un texto (devuelve eso)."""
    ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion=movimiento)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script('window.HC_PEGAR=true')  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{loadDemo('base')}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(LISTO.replace('CUR', json.dumps(cur)))
    await pg.wait_for_timeout(400)
    # espía de readText + vigilante de la clase shake en #pfTxt (aunque dure pocos milisegundos)
    await pg.evaluate("""(modo)=>{window.__rt=0;window.__shake=false;window.__anim=null;
      const f=()=>{window.__rt++;return modo==='rechaza'?Promise.reject(new DOMException('no deja','NotAllowedError')):Promise.resolve(modo)};
      const cb={readText:f,read:()=>Promise.reject(new DOMException('no deja','NotAllowedError')),writeText:()=>Promise.resolve()};
      try{Object.defineProperty(navigator,'clipboard',{value:cb,configurable:true})}catch(_){try{navigator.clipboard.readText=f}catch(__){}}
      const ver=()=>{const t=document.getElementById('pfTxt');if(t&&t.classList.contains('shake')){window.__shake=true;window.__anim=getComputedStyle(t).animationName}};
      new MutationObserver(ver).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['class']});
      window.__ver=ver}""", lectura)
    return ctx, pg, errs


async def leer(pg):
    return await pg.evaluate(LEER)


async def tocar_boton(pg):
    """Toca de verdad «Pegar lo del banco» (el primero visible). Devuelve True si había botón."""
    loc = pg.locator('[data-action="pf-paste"]:visible')
    if await loc.count() == 0:
        return False
    await loc.first.scroll_into_view_if_needed()
    await loc.first.click()
    return True


async def tocar_anotar(pg):
    await pg.locator('#sheet [data-action="pf-paste-add"]').first.click()


async def t(pg, k):
    return await pg.evaluate("(k)=>(" + N + ")(t(k))", k)


async def abrir_hoja(pg):
    """Toca el botón y espera lo que tarde una lectura asíncrona (la v7.80.1 la hace)."""
    hay = await tocar_boton(pg)
    await pg.wait_for_timeout(900)
    return hay


async def cerrar_todo(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
    await pg.wait_for_timeout(400)


async def cerrar(pg, como):
    """Cierra la hoja de arriba como lo haría la persona: closeSheet() (el «Listo» / «Quitar» / atrás) o tocando afuera (#shade)."""
    if como == 'closeSheet':
        await pg.evaluate("()=>closeSheet()")
    else:
        await pg.click('#shade', position={'x': 100, 'y': 8})
    await pg.wait_for_timeout(900)


def caso_resultado(nombre, ok, medido, errs):
    return {'caso': nombre, 'ok': bool(ok) and not errs, 'pageerrors': errs, 'medido': medido}


# ---------------------------------------------------------------------------------------------- casos
async def p01(b):
    """Tocar el botón no llama readText y #pfTxt queda a la vista."""
    # readText devolvería un texto con monto: si la app lo llama, anota y no deja el cuadro
    ctx, pg, errs = await pagina(b, lectura='Compra en SUPER ₡5,000')
    hay = await abrir_hoja(pg)
    m = await leer(pg)
    titulo = await t(pg, 'pf_paste')
    ok = hay and m['lecturas'] == 0 and m['pfTxtVisible'] and m['titulo'] == titulo
    await ctx.close()
    return caso_resultado('p01', ok, {'habia_boton': hay, 'llamadas_a_readText': m['lecturas'], 'pfTxt_a_la_vista': m['pfTxtVisible'], 'pfTxt_rect': m['pfTxtRect'],
                                      'titulo': m['titulo'], 'titulo_esperado': titulo, 'gastos': m['gastos']}, errs)


async def _se_mueve(b, texto):
    """Control de 6u.8 b: con «reducir movimiento» apagado, el cuadro vacío tiembla de verdad: la animación calculada de #pfTxt es hcShake
    (con la clase `shake` pero sin la regla CSS para textarea, animationName sería 'none')."""
    ctx, pg, errs = await pagina(b, movimiento='no-preference')
    mov = await pg.evaluate("()=>matchMedia('(prefers-reduced-motion: reduce)').matches")
    await abrir_hoja(pg)
    if texto:
        await pg.fill('#pfTxt', texto)
    await pg.evaluate("()=>{window.__anim=null;window.__shake=false;const t=document.getElementById('pfTxt');if(t)t.classList.remove('shake')}")
    await tocar_anotar(pg)
    await pg.evaluate("()=>window.__ver&&window.__ver()")
    inmediato = await pg.evaluate("()=>{const t=document.getElementById('pfTxt');return t?{clases:t.className,anim:getComputedStyle(t).animationName,dur:getComputedStyle(t).animationDuration,tag:t.tagName}:null}")
    visto = await pg.evaluate("()=>window.__anim")
    await ctx.close()
    anim = (inmediato or {}).get('anim')
    return {'reducir_movimiento_activo': mov, 'animationName_justo_despues': anim, 'animationName_visto_al_poner_shake': visto, 'detalle': inmediato,
            'ok': (not mov) and anim == 'hcShake', 'errs': errs}


async def _vacio(b, nombre, texto):
    ctx, pg, errs = await pagina(b)
    hay = await abrir_hoja(pg)
    antes = await leer(pg)
    if texto:
        await pg.fill('#pfTxt', texto)
    # el cuadro se llena con los espacios tal cual (fill pone el valor exacto)
    await pg.evaluate("()=>{window.__shake=false;const t=document.getElementById('pfTxt');if(t)t.classList.remove('shake')}")
    await tocar_anotar(pg)
    await pg.evaluate("()=>window.__ver&&window.__ver()")
    inmediato = await leer(pg)
    await pg.wait_for_timeout(900)
    despues = await leer(pg)
    tembló = inmediato['tembloAlgunaVez'] or despues['tembloAlgunaVez'] or 'shake' in (inmediato['pfTxtClases'] or '') or 'shake' in (despues['pfTxtClases'] or '')
    ok = (hay and antes['pfTxtVisible'] and despues['abierta'] and despues['titulo'] == antes['titulo'] and despues['pfTxt'] and despues['gastos'] == antes['gastos']
          and tembló and despues['foco'] == 'pfTxt')
    await ctx.close()
    mv = await _se_mueve(b, texto)
    ok = ok and mv['ok']
    errs = errs + mv.pop('errs')
    return caso_resultado(nombre, ok, {'se_mueve_sin_reducir_movimiento': mv, 'habia_boton': hay, 'hoja_abierta_despues': despues['abierta'], 'titulo_antes': antes['titulo'], 'titulo_despues': despues['titulo'],
                                       'gastos_antes': antes['gastos'], 'gastos_despues': despues['gastos'], 'tembló_shake': tembló,
                                       'clases_pfTxt': [inmediato['pfTxtClases'], despues['pfTxtClases']], 'foco_despues': despues['foco'],
                                       'foco_en_pfTxt': despues['foco'] == 'pfTxt'}, errs)


async def p02(b):
    """Con el cuadro vacío, «Anotar» deja la hoja abierta, no crea un gasto y #pfTxt tiembla."""
    return await _vacio(b, 'p02', '')


async def p03(b):
    """Lo mismo con «   »."""
    return await _vacio(b, 'p03', '   ')


async def p04(b):
    """Un texto con monto crea un gasto y abre otra hoja (la del gasto). 6u.8 c2: al cerrar esa hoja (closeSheet() o afuera) no queda ninguna hoja abierta."""
    intentos = []
    for txt in CON_MONTO:
        ctx, pg, errs = await pagina(b)
        hay = await abrir_hoja(pg)
        antes = await leer(pg)
        await pg.fill('#pfTxt', txt)
        await tocar_anotar(pg)
        await pg.wait_for_timeout(900)
        despues = await leer(pg)
        hand = await t(pg, 'pf_hand')
        ok = (hay and antes['pfTxtVisible'] and despues['gastos'] == antes['gastos'] + 1 and despues['abierta'] and not despues['pfTxt']
              and despues['titulo'] != antes['titulo'] and despues['titulo'] != hand and 'pf_noread' not in despues['texto'])
        intento = {'texto_pegado': txt, 'gastos_antes': antes['gastos'], 'gastos_despues': despues['gastos'], 'hoja_abierta': despues['abierta'],
                   'titulo_antes': antes['titulo'], 'titulo_despues': despues['titulo'], 'hay_pfTxt_despues': despues['pfTxt']}
        if not ok:
            intentos.append(intento); await ctx.close()
            continue
        # c2: cerrar la hoja del gasto no vuelve a la de pegar
        cierres = {}
        await cerrar(pg, 'closeSheet')
        c = await leer(pg)
        cierres['closeSheet'] = {'sheet_sigue_open': c['abierta'], 'h3': c['titulo'], 'hay_pfTxt': c['pfTxt']}
        ok_c = not c['abierta']
        await ctx.close()
        # otra vez, cerrando tocando afuera
        ctx, pg, errs2 = await pagina(b)
        errs += errs2
        await abrir_hoja(pg)
        await pg.fill('#pfTxt', txt)
        await tocar_anotar(pg)
        await pg.wait_for_timeout(900)
        await cerrar(pg, 'afuera')
        c = await leer(pg)
        cierres['afuera'] = {'sheet_sigue_open': c['abierta'], 'h3': c['titulo'], 'hay_pfTxt': c['pfTxt']}
        ok_c = ok_c and not c['abierta']
        await ctx.close()
        intento['al_cerrar'] = cierres
        intentos.append(intento)
        return caso_resultado('p04', ok_c, {'usado': txt, 'ninguna_hoja_abierta_al_cerrar': ok_c, 'intentos': intentos}, errs)
    return caso_resultado('p04', False, {'intentos': intentos, 'nota': 'ningún texto de los dos dio un gasto; ¿la app reconoce otro formato?'}, [])


async def p05(b):
    """Un texto sin monto abre «Anotar a mano» y muestra el texto de pf_noread. 6u.8 c2: al cerrar «Anotar a mano» se vuelve a la hoja de pegar (título y cuadro)."""
    ctx, pg, errs = await pagina(b)
    hay = await abrir_hoja(pg)
    antes = await leer(pg)
    await pg.fill('#pfTxt', SIN_MONTO)
    await tocar_anotar(pg)
    await pg.wait_for_timeout(900)
    despues = await leer(pg)
    hand, noread = await t(pg, 'pf_hand'), await t(pg, 'pf_noread')
    ok = hay and antes['pfTxtVisible'] and despues['abierta'] and despues['titulo'] == hand and noread in despues['texto'] and despues['gastos'] == antes['gastos']
    cierres = {}
    ok_c = True
    for como in ('closeSheet', 'afuera'):
        if como == 'afuera':
            # de nuevo desde cero: pegar, «hola», «Anotar», y cerrar tocando afuera
            await cerrar_todo(pg)
            await abrir_hoja(pg)
            await pg.fill('#pfTxt', SIN_MONTO)
            await tocar_anotar(pg)
            await pg.wait_for_timeout(900)
        await cerrar(pg, como)
        c = await leer(pg)
        vuelve = c['abierta'] and c['titulo'] == antes['titulo'] and c['pfTxtVisible']
        cierres[como] = {'sheet_sigue_open': c['abierta'], 'h3': c['titulo'], 'hay_pfTxt_a_la_vista': c['pfTxtVisible'], 'vuelve_a_pegar': vuelve}
        ok_c = ok_c and vuelve
    await ctx.close()
    return caso_resultado('p05', ok and ok_c, {'habia_boton': hay, 'titulo': despues['titulo'], 'titulo_esperado': hand, 'pf_noread': noread, 'pf_noread_en_la_hoja': noread in despues['texto'],
                                               'gastos_antes': antes['gastos'], 'gastos_despues': despues['gastos'], 'al_cerrar_anotar_a_mano': cierres}, errs)


async def p06(b):
    """Con S.cur='$', tocar el botón abre «Anotar a mano» (no el cuadro)."""
    ctx, pg, errs = await pagina(b, cur='$')
    cur = await pg.evaluate("()=>S.cur")
    hay = await abrir_hoja(pg)
    m = await leer(pg)
    hand = await t(pg, 'pf_hand')
    ok = hay and cur == '$' and m['abierta'] and m['titulo'] == hand and not m['pfTxt']
    await ctx.close()
    return caso_resultado('p06', ok, {'moneda': cur, 'habia_boton': hay, 'titulo': m['titulo'], 'titulo_esperado': hand, 'hay_pfTxt': m['pfTxt'], 'llamadas_a_readText': m['lecturas']}, errs)


CASOS = [('p01', p01), ('p02', p02), ('p03', p03), ('p04', p04), ('p05', p05), ('p06', p06)]


async def main():
    global URL
    srv, URL = servir()
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                r = await fn(b)
            except Exception as ex:
                r = {'caso': nombre, 'ok': False, 'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400]}
            r['app'] = APP_DIR
            print(json.dumps(r, ensure_ascii=False, default=str)); sys.stdout.flush()
            res.append(r)
        await b.close()
    srv.shutdown()
    malos = [r['caso'] for r in res if not r['ok']]
    print(json.dumps({'resumen': 'v7802test', 'app': APP_DIR, 'fallan': malos, 'pasan': [r['caso'] for r in res if r['ok']]}, ensure_ascii=False))
    assert not malos, 'v7802test falla: ' + ', '.join(malos)


if __name__ == '__main__':
    asyncio.run(main())
