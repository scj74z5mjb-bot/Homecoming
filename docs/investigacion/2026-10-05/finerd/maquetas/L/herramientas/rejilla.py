# Imágenes comparativas: filas = antes/después, columnas = pantallas (máx. 3). python3 rejilla.py salida.jpg [--w 390] "col1|col2|col3" "Fila A=a1.png,a2.png,a3.png" "Fila B=b1.png,..."
import sys, os
from PIL import Image, ImageDraw, ImageFont
CAP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/capturas/'
OUT = '/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/'
def fuente(n):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf'):
        try: return ImageFont.truetype(f, n)
        except Exception: pass
    return ImageFont.load_default()
a = sys.argv[1:]; salida = a.pop(0); w = 390
if a[0] == '--w': w = int(a[1]); a = a[2:]
cols = a.pop(0).split('|'); filas = [x.split('=', 1) for x in a]
assert len(cols) <= 3
g = 14; ft = fuente(22); fs = fuente(18)
celdas = []; alto_fila = []
for rot, fs_ in filas:
    ims = []
    for f in fs_.split(','):
        if f == '-': ims.append(Image.new('RGB', (w, 8), (255, 255, 255))); continue
        im = Image.open(CAP + f).convert('RGB'); ims.append(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS))
    celdas.append(ims); alto_fila.append(max(i.height for i in ims))
W = len(cols) * w + (len(cols) + 1) * g
Ht = 50 + sum(36 + h + g for h in alto_fila) + g
c = Image.new('RGB', (W, Ht), (255, 255, 255)); d = ImageDraw.Draw(c)
for k, t in enumerate(cols): d.text((g + k * (w + g), 12), t, fill=(30, 30, 40), font=ft)
y = 50
for (rot, _), ims, h in zip(filas, celdas, alto_fila):
    d.text((g, y + 6), rot, fill=(70, 70, 90), font=fs); y += 36
    for k, im in enumerate(ims):
        x = g + k * (w + g)
        if im.height > 8: d.rectangle([x - 1, y - 1, x + w, y + im.height], outline=(190, 190, 200))
        c.paste(im, (x, y))
    y += h + g
c.save(OUT + salida, quality=82); print(OUT + salida, c.size, os.path.getsize(OUT + salida) // 1024, 'KB')
