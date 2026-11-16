# Comun para las fotos de la tanda v7.64. Cada foto mide 440 x 956 (vista CSS) a escala 2 (880 x 1912 px), JPG calidad 82.
# Arriba lleva una banda con la pregunta y la letra; la app se captura en el alto que queda (como si fuera la barra del navegador).
# Las apps se sirven por http local: APP (v7.63, worktree de proto/v763 @ 44065e6) y Q (maqueta Q de Diseno, d2b07e0a, armada con preparar_base.sh).
# Para rehacerlas (17 oct):
#   git -C REPO worktree add --detach SP/t764app 44065e6
#   git -C REPO worktree add --detach SP/t764fin origin/claude/investigacion-finerd
#   (cd SP/t764fin && SP=SP/t764q REPO=SP/t764fin bash docs/investigacion/2026-10-13/Q/guiones/preparar_base.sh)   -> SP/t764q/maq-Q/app (md5 d2b07e0a)
#   python3 -m http.server 8763 --directory SP/t764app/app ;  python3 -m http.server 8764 --directory SP/t764q/maq-Q/app
#   python3 fotos.py   (y medidas.py; probar_pagina.py con la pagina servida en 8765)
import os, io, html
from PIL import Image
from playwright.sync_api import sync_playwright

CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
APP = os.environ.get('APP_URL', 'http://127.0.0.1:8763/index.html')
Q = os.environ.get('Q_URL', 'http://127.0.0.1:8764/index.html')
OUT = os.environ.get('OUT', '/mnt/project-files/app/tanda764/img')
W, H, DSF = 440, 956, 2
NOW = '2026-10-17T10:00:00'   # reloj fijo: sabado 17 oct 2026, 10 a. m.

BAND = '''<!doctype html><meta charset="utf-8"><style>
body{margin:0;width:440px;font-family:Inter,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.b{background:#304DB5;color:#F6F1E7;padding:14px 18px 14px}
.q{font-size:15px;line-height:1.3;opacity:.95}
.o{font-size:19px;line-height:1.25;font-weight:700;margin-top:6px}
.f{font-size:12px;line-height:1.3;margin-top:6px;opacity:.85}
</style><div class="b" id="b"><div class="q">%s</div><div class="o">%s</div>%s</div>'''


def band_png(page, pregunta, opcion, fuente=''):
    page.set_viewport_size({'width': W, 'height': 400})
    page.set_content(BAND % (html.escape(pregunta), html.escape(opcion), f'<div class="f">{html.escape(fuente)}</div>' if fuente else ''))
    el = page.locator('#b')
    bb = el.bounding_box()
    return el.screenshot(type='png'), int(round(bb['height']))


class Fotos:
    def __init__(self, dark=False):
        self.pw = sync_playwright().start()
        self.br = self.pw.chromium.launch(executable_path=CHROME)
        self.dark = dark
        self.errores = []

    def nueva(self, url, alto, ua=None, dark=None):
        ctx = self.br.new_context(viewport={'width': W, 'height': alto}, device_scale_factor=DSF, service_workers='block',
                                  color_scheme='dark' if (self.dark if dark is None else dark) else 'light', locale='es-CR',
                                  user_agent=ua or None, reduced_motion='reduce')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: self.errores.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and self.errores.append('console: ' + m.text))
        pg.clock.set_fixed_time(NOW)
        pg.goto(url)
        pg.wait_for_timeout(400)
        return ctx, pg

    def foto(self, nombre, url, pregunta, opcion, fuente, preparar, ua=None, dark=None):
        """preparar(pg) deja la pantalla lista (datos, pestana, scroll, cambios a mano)."""
        bctx = self.br.new_context(device_scale_factor=DSF)
        bp = bctx.new_page()
        png, bh = band_png(bp, pregunta, opcion, fuente)
        bctx.close()
        ctx, pg = self.nueva(url, H - bh, ua, dark)
        preparar(pg)
        pg.wait_for_timeout(500)
        shot = pg.screenshot(type='png')
        ctx.close()
        a = Image.open(io.BytesIO(png)).convert('RGB')
        b = Image.open(io.BytesIO(shot)).convert('RGB')
        im = Image.new('RGB', (W * DSF, H * DSF), (246, 241, 231))
        im.paste(a, (0, 0))
        im.paste(b, (0, a.height))
        im = im.crop((0, 0, W * DSF, H * DSF))
        ruta = os.path.join(OUT, nombre)
        im.save(ruta, 'JPEG', quality=82, optimize=True, progressive=True)
        return ruta

    def cerrar(self):
        self.br.close(); self.pw.stop()


def demo(pg, k='base', extra=''):
    """Datos de ejemplo, sin bienvenida ni recorrido. extra: JS que corre antes de save() y render()."""
    pg.evaluate("""([k,extra])=>{loadDemo(k);S.onboarded=true;S.toured=true;S.tips={debts:1,money:1,progress:1};S.name='';S.nameAsked=true;
      try{eval(extra)}catch(e){console.error('extra: '+e)};save();render();}""", [k, extra])
    pg.wait_for_timeout(300)


def tab(pg, nombre):
    pg.evaluate("n=>{tab=n;render();window.scrollTo(0,0)}", nombre)
    pg.wait_for_timeout(300)


def scroll_a(pg, selector, margen=12):
    pg.evaluate("([s,m])=>{const e=document.querySelector(s);if(!e)throw new Error('no esta '+s);window.scrollTo(0,e.getBoundingClientRect().top+window.scrollY-m)}", [selector, margen])
    pg.wait_for_timeout(200)
