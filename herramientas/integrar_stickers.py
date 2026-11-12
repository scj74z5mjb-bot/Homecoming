# Integra los stickers de Astra (arte/stickers/stk-01.png … stk-26.png) en app/index.html.
# Spec: sección 6i. Revisa cada PNG; si alguno falla, no integra ninguno.
# Escribe dos versiones: 288 px dentro del mapa WEBP y 960 px en app/stk/stk-NN.webp (sticker de cerca, spec 6e5 A6).
# Uso (desde la raíz del repo):
#   python herramientas/integrar_stickers.py            revisa e integra
#   python herramientas/integrar_stickers.py --revisar  solo revisa, no escribe nada
import argparse, base64, io, json, os, re, sys
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Mismo orden que el prompt de Astra y que la lista ACH de app/index.html (lo verifica pruebas/stktest.py).
ORDEN = ['plan', 'ess', 'pay1',
         'ontime1', 'ontime2', 'ontime3', 'ontime6', 'ontime12',
         'fund0', 'fund1', 'fund2', 'fund3',
         'extra1', 'extra5',
         'h8', 'h40', 'h173', 'h346', 'h519', 'h1038', 'h2076',
         'debt1', 'debtall',
         's_early', 's_double', 's_dec']

LADO = 1024          # mínimo; el prompt pide 1024 y Astra entrega 1254
MARGEN = 16          # nada del sticker a menos de esto de un borde
ESQUINA = 16         # tamaño de cada esquina que debe ser transparente
RESTO = 8            # opacidad invisible que deja el recorte del fondo (de 255)
MIN_TRANSPARENTE = .10
MIN_OCUPA = .30
SALIDA = 288         # 3× el recuadro de 84 px donde se ve
CALIDAD = 90
GRANDE = 960         # sticker de cerca: 3× los 320 px de la hoja; va aparte en app/stk/, fuera de index.html
PREFIJO = 'const WEBP='


def revisar(ruta):
    """Devuelve (lista de problemas, imagen RGBA o None)."""
    try:
        im = Image.open(ruta)
        im.load()
    except Exception as e:
        return [f'no se puede abrir ({e})'], None
    if im.format != 'PNG':
        return [f'no es PNG (es {im.format})'], None
    mal = []
    if im.size[0] != im.size[1] or im.size[0] < LADO:
        mal.append(f'mide {im.size[0]}×{im.size[1]}, tiene que ser cuadrado y de al menos {LADO}×{LADO}')
    if 'A' not in im.getbands() and 'transparency' not in im.info:
        return mal + ['no tiene transparencia (fondo sólido)'], None
    im = im.convert('RGBA')
    a = im.getchannel('A')
    w, h = im.size
    for x0, y0 in ((0, 0), (w - ESQUINA, 0), (0, h - ESQUINA), (w - ESQUINA, h - ESQUINA)):
        if a.crop((x0, y0, x0 + ESQUINA, y0 + ESQUINA)).getextrema()[1] > RESTO:
            mal.append('las esquinas no son transparentes (¿fondo de color?)')
            break
    transparente = sum(a.histogram()[:RESTO + 1]) / (w * h)
    if transparente < MIN_TRANSPARENTE:
        mal.append(f'solo {transparente:.0%} es transparente (mínimo {MIN_TRANSPARENTE:.0%})')
    caja = a.point(lambda v: 255 if v > RESTO else 0).getbbox()
    if not caja:
        return mal + ['la imagen está vacía'], None
    x0, y0, x1, y1 = caja
    lejos = min(x0, y0, w - x1, h - y1)
    if lejos < MARGEN:
        mal.append(f'el sticker queda a {lejos} px del borde (mínimo {MARGEN}): parece recortado')
    if (x1 - x0) < MIN_OCUPA * w or (y1 - y0) < MIN_OCUPA * h:
        mal.append(f'el sticker es muy chico ({x1 - x0}×{y1 - y0} px)')
    return mal, im


def a_webp(im):
    # Reducir con alfa premultiplicado evita bordes oscuros alrededor del troquel.
    chico = im.convert('RGBa').resize((SALIDA, SALIDA), Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO()
    chico.save(buf, 'WEBP', quality=CALIDAD, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def grande(im):
    buf = io.BytesIO()
    im.convert('RGBa').resize((GRANDE, GRANDE), Image.LANCZOS).convert('RGBA').save(buf, 'WEBP', quality=85, method=6)
    return buf.getvalue()


def leer_mapa(texto):
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    if len(idx) != 1:
        sys.exit(f'✗ Tiene que haber una sola línea que empiece con «{PREFIJO}» y hay {len(idx)}.')
    i = idx[0]
    cuerpo = lineas[i][len(PREFIJO):]
    if not cuerpo.endswith(';'):
        sys.exit('✗ La línea del mapa WEBP no termina en «;». Paro sin tocar nada.')
    cuerpo = cuerpo[:-1]
    mapa = json.loads(cuerpo)
    if volcar(mapa) != cuerpo:
        sys.exit('✗ El mapa WEBP no se puede reescribir idéntico. Paro sin tocar nada.')
    return lineas, i, mapa


def volcar(mapa):
    return json.dumps(mapa, separators=(',', ':'), ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser(description='Revisa e integra los stickers de Astra.')
    ap.add_argument('--revisar', action='store_true', help='solo revisa, no escribe nada')
    ap.add_argument('--carpeta', default=os.path.join(RAIZ, 'arte', 'stickers'))
    ap.add_argument('--app', default=os.path.join(RAIZ, 'app', 'index.html'))
    arg = ap.parse_args()

    nombres = sorted(os.listdir(arg.carpeta)) if os.path.isdir(arg.carpeta) else []
    pngs, raros = {}, []
    for n in nombres:
        m = re.fullmatch(r'stk-(\d\d)\.png', n, re.I)
        if m and 1 <= int(m.group(1)) <= len(ORDEN):
            pngs[int(m.group(1))] = n
        elif n.lower().endswith('.png'):
            raros.append(n)
    if raros:
        print('✗ Estos PNG no tienen un nombre válido (stk-01.png … stk-26.png):', ', '.join(raros))
        sys.exit(1)
    if not pngs:
        print(f'No hay stickers en {os.path.relpath(arg.carpeta, RAIZ)}. Nada que hacer.')
        return

    listos, grandes, fallas = {}, {}, 0
    for num in sorted(pngs):
        sid = ORDEN[num - 1]
        mal, im = revisar(os.path.join(arg.carpeta, pngs[num]))
        if mal:
            fallas += 1
            print(f'✗ {pngs[num]} → {sid}: ' + '; '.join(mal))
        else:
            listos[sid] = a_webp(im)
            grandes[num] = grande(im)
            kb = len(listos[sid]) * 3 / 4 / 1024
            print(f'✓ {pngs[num]} → stk_{sid} ({kb:.0f} KB)')
    faltan = [f'{n:02d}' for n in range(1, len(ORDEN) + 1) if n not in pngs]
    if faltan:
        print(f'Faltan {len(faltan)}: ' + ' '.join(faltan))
    if fallas:
        print(f'✗ {fallas} con problemas. No se integró ninguno.')
        sys.exit(1)
    if arg.revisar:
        print('Revisión completa. No se escribió nada (--revisar).')
        return

    texto = open(arg.app, encoding='utf-8').read()
    lineas, i, mapa = leer_mapa(texto)
    antes = {k: v for k, v in mapa.items() if not k.startswith('stk_')}
    for sid, uri in listos.items():
        mapa['stk_' + sid] = {'day': uri}
    assert all(mapa[k] == v for k, v in antes.items())
    lineas[i] = PREFIJO + volcar(mapa) + ';'
    nuevo = '\n'.join(lineas)
    open(arg.app, 'w', encoding='utf-8').write(nuevo)
    total = sum(1 for k in mapa if k.startswith('stk_'))
    print(f'Integrados {len(listos)}. En la app hay {total} de {len(ORDEN)} stickers.')
    carpeta = os.path.join(os.path.dirname(arg.app), 'stk')
    os.makedirs(carpeta, exist_ok=True)
    for num, datos in grandes.items():
        open(os.path.join(carpeta, f'stk-{num:02d}.webp'), 'wb').write(datos)
    print(f'Grandes (de cerca) en {os.path.relpath(carpeta, RAIZ)}: {len(grandes)} de {GRANDE}×{GRANDE}, {sum(map(len, grandes.values())) / 1024:,.0f} KB')
    print(f'index.html: {len(texto.encode()) / 1024:,.0f} KB → {len(nuevo.encode()) / 1024:,.0f} KB')
    print('Siguiente: subir el caché en app/sw.js, correr las pruebas y anotar la versión en el spec.')


if __name__ == '__main__':
    main()
