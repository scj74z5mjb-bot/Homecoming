# Junta las fotos de 116-Q54 en una imagen, lado a lado (Pillow). Uso: python3 -I armar_foto.py <carpeta fotos> <salida.png>
import sys, os
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
FB, FR = '/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
CORTE = 1545
fotos = [('deudas-antes.png', 'Antes: debe ₡440,000'), ('hoy-antes.png', 'Hoy le pide pagar el 5'), ('deudas-despues.png', 'Después de «Ya pagué»: ₡407,200')]
ims = [Image.open(os.path.join(D, f)).convert('RGB').crop((0, 0, 880, CORTE)) for f, _ in fotos]
M, G, W = 48, 40, 880
ft, fc, fp = ImageFont.truetype(FB, 40), ImageFont.truetype(FR, 32), ImageFont.truetype(FR, 28)
pie = ['v8 de hoy, 440 px, de día. Caso armado: el 20 de noviembre se anota una tarjeta con el saldo de hoy, ₡440,000. Ya se pagó el 5.',
       'Hoy dice «Tocaba pagar el 5 de noviembre.». Con «Ya pagué» y los ₡46,000 que propone la app, la deuda baja a ₡407,200:',
       '₡32,800 menos de lo que se debe. La app pide ese pago siempre que el plan se arma después del día de pago: 25 de 56 combinaciones.']
H = M + 60 + 52 + CORTE + 40 + len(pie) * 40 + M
img = Image.new('RGB', (2 * M + 3 * W + 2 * G, H), '#FFFFFF'); d = ImageDraw.Draw(img); y = M
d.text((M, y), '«El saldo baja dos veces» (116-Q54)', font=ft, fill='#252B3A'); y += 60
for k, (_, t) in enumerate(fotos): d.text((M + k * (W + G), y), t, font=fc, fill='#5A6172')
y += 52
for k, im in enumerate(ims): img.paste(im, (M + k * (W + G), y))
y += CORTE + 40
for linea in pie: d.text((M, y), linea, font=fp, fill='#5A6172'); y += 40
img.save(OUT); print(img.size)
