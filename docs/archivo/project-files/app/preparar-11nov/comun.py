"""comun.py · lo que comparten p005.py y k023b.py (11 nov). No cambia la app: copia app/ de proto/v7114-int a /tmp y, si hace falta, le aplica
un cambio exacto (el texto a reemplazar tiene que aparecer UNA vez). Capturas a 440×956 (iPhone 17 Pro Max), deviceScaleFactor 2, reloj fijo.
La etiqueta de cada imagen va en una franja arriba de la captura (los píxeles de la app no se tocan)."""
import asyncio, functools, json, os, random, shutil, socket, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from PIL import Image, ImageDraw, ImageFont
from playwright.async_api import async_playwright

FUENTE = os.environ.get('APP', '/tmp/claude-0/w7114int/app')   # proto/v7114-int, ba19d6f7 (11 nov)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
TMP = os.environ.get('TMP_PREP', '/tmp/claude-0/prep11')
KEY = 'homecoming.v7.proto'
W, H = 440, 956


def copia(nombre, cambios=()):
    """Copia app/ a TMP/nombre y aplica [(viejo, nuevo), ...] en index.html; cada «viejo» tiene que salir una sola vez."""
    d = os.path.join(TMP, nombre)
    shutil.rmtree(d, True); shutil.copytree(FUENTE, d)
    if cambios:
        p = os.path.join(d, 'index.html'); s = open(p, encoding='utf-8').read()
        for viejo, nuevo in cambios:
            n = s.count(viejo)
            assert n == 1, f'{nombre}: el texto a reemplazar sale {n} veces: {viejo[:60]!r}'
            s = s.replace(viejo, nuevo)
        open(p, 'w', encoding='utf-8').write(s)
    return d


def servir(carpeta):
    class Hd(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(50):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(Hd, directory=carpeta)); break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}'


async def abrir(b, base, est, tema='light', reloj='2026-11-11T10:00:00-06:00', lang='es', demo=None):
    """Página nueva con el estado `est` en localStorage (o los datos de ejemplo de la app: demo='base')."""
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce',
                              color_scheme=tema)
    pg = await ctx.new_page(); errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.set_fixed_time(reloj)
    await pg.goto(base + '/manifest.webmanifest')
    if demo:   # un estado mínimo ya con bienvenida hecha; después la propia app carga su ejemplo
        est = {'lang': lang, 'theme': tema, 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173,
               'essentials': 400000, 'payday': 30, 'budget': 0, 'method': 'snowball', 'planDone': True, 'debts': [], 'fund': {'balance': 0, 'monthly': 0},
               'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
    est = dict(est, theme=tema, lang=lang)
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps(est)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    if demo:
        await pg.evaluate("""(k)=>{S=demoData(k);S.onboarded=true;S.toured=true;S.nameAsked=true;S.tips={today:true,debts:true,money:true,progress:true};S.swHint=true;
          const o=JSON.parse(localStorage.getItem(KEY));S.lang=o.lang;S.theme=o.theme;localStorage.setItem(KEY,JSON.stringify(S));}""", demo)
        await pg.goto(base + '/index.html')
        await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(700)
    return ctx, pg, errs


async def ir(pg, tab):
    await pg.evaluate("(t)=>{const b=document.querySelector('.tabs [data-tab=\"'+t+'\"]');b.click()}", tab)
    await pg.wait_for_timeout(5600)   # los carretes ruedan hasta 1,8 s y el aviso de logro dura 4 s


def _letra(tam):
    for f in ('/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f):
            return ImageFont.truetype(f, tam)
    return ImageFont.load_default()


def rotular(png, etiqueta, nota='', salida=None, noche=False):
    """Pone la etiqueta GRANDE en una franja arriba de la captura (dentro de la imagen); la captura queda igual, píxel por píxel, debajo."""
    im = Image.open(png).convert('RGB'); w, h = im.size
    fr = 190
    out = Image.new('RGB', (w, h + fr), (37, 43, 58))
    d = ImageDraw.Draw(out)
    d.text((36, fr // 2), etiqueta, font=_letra(130), fill=(246, 241, 231), anchor='lm')
    if nota:
        tw = d.textlength(etiqueta, font=_letra(130))
        d.text((36 + tw + 36, fr // 2), nota, font=_letra(38 if len(nota) < 34 else 30), fill=(246, 241, 231), anchor='lm')
    out.paste(im, (0, fr))
    out.save(salida or png)
    return salida or png


def lado_a_lado(pngs, salida, sep=24):
    ims = [Image.open(p).convert('RGB') for p in pngs]
    hh = max(i.size[1] for i in ims); ww = sum(i.size[0] for i in ims) + sep * (len(ims) - 1)
    out = Image.new('RGB', (ww, hh), (255, 255, 255)); x = 0
    for i in ims:
        out.paste(i, (x, 0)); x += i.size[0] + sep
    out.save(salida, quality=90)
    return salida


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2])


def contraste(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)


async def navegador():
    p = await async_playwright().start()
    b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
    return p, b
