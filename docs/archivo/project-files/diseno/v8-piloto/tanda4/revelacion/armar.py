# armar.py — arma opciones.html desde plantilla.html: embebe la puerta de Weave (WebP tal cual), Hoy de día y de noche
# (las capturas aprobadas de cifras-pjs, pasadas a WebP solo para pesar menos; es la imagen fija del destino) y la letra
# Plus Jakarta Sans variable (latin y latin-ext). Uso: python3 -I armar.py  (desde esta carpeta)
import base64, io, json, os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
PUERTA = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/claros/puertas/puerta-abierta-albaricoque.webp'
HOY = '/mnt/project-files/diseno/v8-piloto/tanda4/cifras-pjs/capturas/despues-hoy-440-{}.png'
FUENTES = '/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad/fuentes/PlusJakartaSans-{}.woff2'
b64 = lambda b: base64.b64encode(b).decode()

def webp(png):
    im = Image.open(png).convert('RGB')
    assert im.size == (880, 1912), im.size
    out = io.BytesIO(); im.save(out, 'WEBP', quality=84, method=6)
    return out.getvalue()

pz = Image.open(PUERTA); assert pz.size == (593, 880), pz.size
W = {'puerta': b64(open(PUERTA, 'rb').read()), 'hoyDia': b64(webp(HOY.format('dia'))), 'hoyNoche': b64(webp(HOY.format('noche')))}
# piezas del juego de la v8 para «Lo que hay en casa» (WebP tal cual) y su tamaño natural
J = '/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/juego-v8/'
PIEZAS = ['ventana', 'cuadro', 'chorreador', 'planta', 'perrita', 'mecedora']
W['v8'] = {p: b64(open(J + p + '.webp', 'rb').read()) for p in PIEZAS}
NAT = {p: list(Image.open(J + p + '.webp').size) for p in PIEZAS}
RANGOS = {'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
          'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF'}
css = ''.join('@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:200 800;font-display:block;'
              f'src:url(data:font/woff2;base64,{b64(open(FUENTES.format(k), "rb").read())}) format("woff2");unicode-range:{r}}}\n'
              for k, r in RANGOS.items())
t = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()
assert t.count('/*__WEBP__*/null') == 1 and t.count('/*__FUENTES__*/') == 1 and t.count('/*__NAT8__*/null') == 1
t = t.replace('/*__NAT8__*/null', json.dumps(NAT))
t = t.replace('/*__WEBP__*/null', json.dumps(W)).replace('/*__FUENTES__*/', css)
open(os.path.join(AQUI, 'opciones.html'), 'w', encoding='utf-8').write(t)
print('opciones.html:', os.path.getsize(os.path.join(AQUI, 'opciones.html')), 'bytes;', {k: len(v) * 3 // 4 for k, v in W.items()})
