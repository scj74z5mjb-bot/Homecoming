# Pregunta 9 (Ajustes): las capturas de Diseno (/mnt/project-files/diseno/aj2-17oct/, 440 x 956 a escala 2, hechas con aj2.py y capturas.py
# de docs/investigacion/2026-10-17/aj2/, commit 415188c) con la banda de la pregunta y la letra arriba, como las demas fotos.
# Para que la banda quepa sin achicar nada, se quita la barra de arriba de la app (logo y tema, 68 px CSS) y se corta abajo hasta 956.
# aj2pag mide 1024 de alto (la pagina baja 68 px): con la barra quitada, su ultima fila («Contanos») entra entera.
import os, io, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from playwright.sync_api import sync_playwright
from comun import band_png, CHROME, OUT, W, H, DSF

SRC = os.environ.get('AJ2', '/mnt/project-files/diseno/aj2-17oct')
BARRA = 68   # alto CSS de la barra de arriba de la app (homecoming + tema)
Q = '9 · ¿Qué forma toma Ajustes?'
FOTOS = [
    # salida, captura de Diseno, opcion, fuente
    ('p9-A.jpg', 'aj2-ajustes-dia.png', 'A · La moneda como fila', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-A-noche.jpg', 'aj2-ajustes-noche.png', 'A · La moneda como fila (de noche)', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-A-archivos.jpg', 'aj2-archivos-dia.png', 'A · Hoja «Archivos»: «Borrar todo» al final', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-A-moneda.jpg', 'aj2-moneda-dia.png', 'A · La hoja «Moneda»', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-B.jpg', 'aj2pag-ajustes-dia.png', 'B · Moneda en la página (como N)', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-B-noche.jpg', 'aj2pag-ajustes-noche.png', 'B · Moneda en la página (de noche)', 'Maqueta de Diseño sobre la v7.63 (17 oct)'),
    ('p9-C.jpg', 'hoy-ajustes-dia.png', 'C · Como hoy, con la fila «Más»', 'La app de hoy (v7.63), captura de Diseño'),
    ('p9-C-mas.jpg', 'hoy-mas-dia.png', 'C · Como hoy: la hoja «Más»', 'La app de hoy (v7.63), captura de Diseño'),
]

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME)
    ctx = br.new_context(device_scale_factor=DSF)
    pg = ctx.new_page()
    for salida, src, op, fuente in FOTOS:
        png, bh = band_png(pg, Q, op, fuente)
        a = Image.open(io.BytesIO(png)).convert('RGB')
        b = Image.open(os.path.join(SRC, src)).convert('RGB')
        assert b.width == W * DSF, (src, b.size)
        corte = 0 if src.startswith('hoy-mas') else BARRA * DSF   # la hoja «Más» tapa la barra con su fondo oscurecido: se deja entera
        b = b.crop((0, corte, b.width, min(b.height, corte + H * DSF - a.height)))
        im = Image.new('RGB', (W * DSF, H * DSF), b.getpixel((10, b.height - 10)))
        im.paste(a, (0, 0)); im.paste(b, (0, a.height))
        im.save(os.path.join(OUT, salida), 'JPEG', quality=82, optimize=True, progressive=True)
        print(salida, 'banda', bh, 'px; se ve de la captura', corte // DSF, 'a', (corte + b.height) // DSF, 'de', Image.open(os.path.join(SRC, src)).height // DSF)
    br.close()
