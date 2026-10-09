#!/usr/bin/env python3
# Prepara las capturas de la pagina «Lo que espera tu decision»: recorta y junta capturas que YA existen
# (docs/investigacion/2026-10-05/finerd/imagenes) y saca una sola captura de la pagina de preguntas de la bienvenida.
# No dibuja nada. Salida: $SP/pendientes-wilmer/img/*.webp
#   SP=... CHROME=... python imagenes.py
import os, sys
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
AQUI = os.path.dirname(os.path.abspath(__file__))
IM = os.path.normpath(os.path.join(AQUI, '../../2026-10-05/finerd/imagenes'))
OUT = f'{SP}/pendientes-wilmer/img'; os.makedirs(OUT, exist_ok=True)
def abrir(n): return Image.open(f'{IM}/{n}.jpg').convert('RGB')
def guardar(im, n, ancho=720, q=62):
    if im.width > ancho: im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    im.save(f'{OUT}/{n}.webp', 'WEBP', quality=q, method=6); print(n, im.size, os.path.getsize(f'{OUT}/{n}.webp') // 1024, 'KB')
def par(a, b, ta, tb, ancho=360):
    # dos capturas una al lado de la otra, con su rotulo (texto, no dibujo)
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    except Exception: f = ImageFont.load_default()
    a = a.resize((ancho, round(a.height * ancho / a.width)), Image.LANCZOS); b = b.resize((ancho, round(b.height * ancho / b.width)), Image.LANCZOS)
    h = max(a.height, b.height) + 40; im = Image.new('RGB', (ancho * 2 + 12, h), (246, 241, 231)); d = ImageDraw.Draw(im)
    d.text((6, 6), ta, fill=(37, 43, 58), font=f); d.text((ancho + 18, 6), tb, fill=(37, 43, 58), font=f)
    im.paste(a, (0, 36)); im.paste(b, (ancho + 12, 36)); return im
guardar(abrir('o3-gasto-hoja'), 'g-gasto', 480)
guardar(par(abrir('o3-lista-390-antes'), abrir('o3-lista-390'), 'Antes', 'Despues'), 'g-lista', 740)
guardar(abrir('o3-ahorro-add'), 'g-ahorro', 480)
guardar(par(abrir('o3-recorrido-tu-plan-antes'), abrir('o3-recorrido-tu-plan'), 'Antes', 'Despues', 300), 'g-recorrido', 620)
y = abrir('m-yapague-opciones'); guardar(y.crop((23, 1828, 805, 3602)), 'g-yp3', 420)
guardar(y.crop((23, 27, 805, 1800)), 'g-yphoy', 420)
guardar(abrir('m-yapague-frases'), 'g-frases', 1000)
n = abrir('n-deudas'); guardar(n.crop((827, 3790, 1632, 4880)), 'g-caja', 440)
a = abrir('n-ajustes'); guardar(a.crop((1267, 1250, 1880, 2020)), 'g-aj', 440)
# captura de la pagina de preguntas de la bienvenida (ya publicada), solo el principio
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(viewport={'width': 390, 'height': 900}, device_scale_factor=1)
    pg.goto(f'file://{SP}/bv-preguntas/index.html'); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{OUT}/bv.png'); b.close()
guardar(Image.open(f'{OUT}/bv.png').convert('RGB'), 'g-bv', 390); os.remove(f'{OUT}/bv.png')
