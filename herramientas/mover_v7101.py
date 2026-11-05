# El dibujo de «Qué podés mover» (spec 6ba.8, v7.101): integra en el mapa WEBP de la app el dibujo «Monedas» que Wilmer eligió en una tarjeta
# el 5 nov a las 07:29:40Z (hilo de Diseño). No dibuja ni convierte nada: el dibujo es de Weave y la noche la hizo Diseño con convertir() de
# herramientas/noche_nueva.py (rama claude/investigacion-finerd, 6dd8af9b, docs/investigacion/2026-11-05/cajitas-sin/dibujo-mover/).
# Cada PNG (1200 × 900, RGBA) se guarda como WEBP calidad 80, method 6, igual que arte_chico_v7668.py (el arte chico de las hojas).
#   coins_move (día y noche) ← las monedas. Clave NUEVA, solo para shMove; wallet_mini se queda (Por día, Lo básico y el sticker de lo básico).
# Uso (desde la raíz del repo): python herramientas/mover_v7101.py. Se puede correr otra vez. No imprime el mapa.
import base64, io, json, os
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'mover-v7101')
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='
TAM = (1200, 900)
PIEZAS = {('coins_move', 'day'): 'mover-monedas-day.png', ('coins_move', 'night'): 'mover-monedas-night.png'}


def webp(ruta):
    im = Image.open(ruta).convert('RGBA')
    im = im.convert('RGBa').resize(TAM, Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=80, method=6)
    b = buf.getvalue()
    return 'data:image/webp;base64,' + base64.b64encode(b).decode('ascii'), im.size, len(b)


def main():
    lineas = open(APP, encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1 and lineas[idx[0]].endswith(';'), 'tiene que haber una sola línea del mapa WEBP, terminada en «;»'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    antes = json.loads(cuerpo)
    total = 0
    for (clave, hora), nombre in PIEZAS.items():
        uri, tam, peso = webp(os.path.join(CARPETA, nombre))
        mapa.setdefault(clave, {})[hora] = uri
        total += len(uri)
        print(f'✓ {clave}.{hora} ← {nombre}: {tam[0]}×{tam[1]}, {peso / 1024:.1f} KB (en base64: {len(uri)} caracteres)')
    for k, v in antes.items():
        for h, d in v.items():
            if (k, h) not in PIEZAS:
                assert mapa[k][h] == d, f'cambió {k}.{h}, que no es de esta tanda'
    assert set(mapa) - set(antes) <= {'coins_move'}, 'solo se agrega la clave coins_move'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: {len(PIEZAS)} imágenes ({total} caracteres de data: URL); las demás del mapa sin cambios')


if __name__ == '__main__':
    main()
