"""v7.82 · spec 6w.8 («los avisos de logro nuevo siguen igual») y 6w.11: un logro que se gana estando en Progreso
avisa con «Logro nuevo» como en las otras pestañas. Antes lo avisaba la tira de stickers, que la v7.82 quitó; sin el
arreglo, el logro se ganaba en silencio. Caso que encontró la segunda revisión (rev2/t6.py): con lo básico en 0,
«Agregá lo básico» de la tarjeta del ahorro en Progreso; al guardar se ganan logros y tiene que salir el aviso.
Falla con 0b16d3dc. Uso: python v782/aviso_logro.py (desde pruebas/; APP=carpeta para otra copia de la app)."""
import asyncio, functools, http.server, json, os, threading
from playwright.async_api import async_playwright

APP = os.environ.get('APP') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app')
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'


async def caso(b, port, lang):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-10-15T10:00:00')
    await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_timeout(400)
    await pg.evaluate("(l)=>{S=sample();S.lang=l;S.onboarded=true;S.tourDone=true;S.toured=true;S.tips={progress:true,progress2:true};S.essentials=0;"
                      "S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()}", lang)
    await pg.wait_for_timeout(400)
    R = {'lang': lang, 'ok_control_sin_ess': not await pg.evaluate("S.earned.includes('ess')"),
         'ok_control_boton_en_progreso': await pg.evaluate("!!document.querySelector('#fundProg [data-action=ess]')")}
    await pg.evaluate("window.__t=[];const o=toast;toast=function(m){__t.push(String(m));return o.apply(this,arguments)}")
    await pg.click('#fundProg [data-action=ess]'); await pg.wait_for_timeout(600)
    await pg.fill('#sheetBody input', '300000')
    await pg.click('#sheetBody [data-action=ess-save]'); await pg.wait_for_timeout(600)
    if await pg.evaluate("sheetOpen()"):
        await pg.evaluate("closeSheet(true)")
    await pg.wait_for_timeout(3600)   # v7.83.1 · spec 6z.9: si hay otro aviso a la vista (el de guardar), el del logro espera a que se vaya (~2,6 s)
    st = await pg.evaluate("({tab,ess:S.earned.includes('ess'),t:__t,esp:t('ach_new',{name:t('ach_ess')})})")
    R['info'] = st
    R['ok_control_sigue_en_progreso'] = st['tab'] == 'progress'
    R['ok_control_gano_ess'] = st['ess']
    R['ok_avisa_el_logro'] = st['esp'] in st['t']
    R['errores'] = errs
    await ctx.close()
    return R


async def main():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP)
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        out = [await caso(b, srv.server_port, l) for l in ('es', 'en')]
        await b.close()
    srv.shutdown()
    print(json.dumps(out, ensure_ascii=False, indent=1))
    malos = [(r['lang'], k) for r in out for k, v in r.items() if k.startswith('ok_') and v is not True] + [(r['lang'], 'errores') for r in out if r['errores']]
    assert not malos, 'aviso_logro falla: ' + ', '.join('%s %s' % m for m in malos)


asyncio.run(main())
