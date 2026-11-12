# Versión de noche del chanchito (spec 6e3, v7.23).
# La conversión automática a noche aclaraba todas las líneas de tinta a crema, y sobre el cuerpo durazno
# se perdían los ojos, el hocico y los detalles. Este script no dibuja nada: toma el arte de día aprobado
# y, solo dentro del cuerpo del chanchito, devuelve los píxeles de día (líneas en tinta) sobre la noche.
# El contorno exterior queda en crema, como en la noche anterior, para leerse sobre el fondo oscuro.
# Uso (desde la raíz del repo): python herramientas/noche_chanchito.py
import base64, io, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIA = os.path.join(RAIZ, 'arte', 'aprobadas', '1-nuevas-11-dia', 'piggy-day.png')
NOCHE = os.path.join(RAIZ, 'arte', 'aprobadas', '2-nuevas-11-noche', 'piggy-night.png')
APP = os.path.join(RAIZ, 'app', 'index.html')
DURAZNO = np.array([253, 216, 186])  # relleno del cuerpo en el arte de día
BORDE = 7                            # px del contorno exterior que quedan en crema
SUAVE = 3                            # px de transición entre crema y tinta
PREFIJO = 'const WEBP='


def silueta(dia):
    rgb, a = dia[..., :3].astype(int), dia[..., 3]
    cuerpo = (np.abs(rgb - DURAZNO).sum(-1) < 45) & (a > 200)
    lab, n = nd.label(cuerpo)
    tam = nd.sum(cuerpo, lab, range(1, n + 1))
    mayor = lab == (int(np.argmax(tam)) + 1)
    # hocico, oreja y colita son piezas del mismo tono cálido pegadas al cuerpo
    calido = (rgb[..., 0] > 200) & (rgb[..., 1] > 170) & (rgb[..., 2] > 140) & (rgb[..., 0] - rgb[..., 2] > 25) & (a > 200)
    lc, _ = nd.label(calido)
    cerca = nd.binary_dilation(mayor, iterations=14)
    ids = np.unique(lc[cerca & calido]); ids = ids[ids > 0]
    chancho = np.isin(lc, ids)
    return nd.binary_fill_holes(nd.binary_closing(chancho, iterations=6))


def main():
    # v7.32 (spec 6e8 G): el chanchito vigente es el de arte/aprobadas/4-nuevas-v732 y su noche la hace
    # noche_nueva.py (que usa silueta() de aquí). Correr esto pondría otra vez la noche del chanchito viejo.
    if '--viejo' not in sys.argv:
        print('Nada que hacer: desde v7.32 la noche del chanchito la hace herramientas/noche_nueva.py.')
        return
    dia = np.array(Image.open(DIA).convert('RGBA'))
    noche = np.array(Image.open(NOCHE).convert('RGBA'))
    assert dia.shape == noche.shape, (dia.shape, noche.shape)
    sil = silueta(dia)
    dist = nd.distance_transform_edt(sil)
    w = np.clip((dist - BORDE) / SUAVE, 0, 1)[..., None]
    nueva = (noche.astype(float) * (1 - w) + dia.astype(float) * w).round().astype('uint8')
    Image.fromarray(nueva).save(NOCHE)
    print(f'✓ {os.path.relpath(NOCHE, RAIZ)} ({int((w[..., 0] > 0).sum())} px del cuerpo vuelven a tinta)')

    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    viejo = Image.open(io.BytesIO(base64.b64decode(mapa['piggy']['night'].split(',', 1)[1])))
    chico = Image.fromarray(nueva).convert('RGBa').resize(viejo.size, Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO(); chico.save(buf, 'WEBP', quality=80, method=6)
    antes = len(mapa['piggy']['night'])
    mapa['piggy']['night'] = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: piggy.night {viejo.size[0]}×{viejo.size[1]}, {antes * 3 / 4 / 1024:.0f} KB → {len(mapa["piggy"]["night"]) * 3 / 4 / 1024:.0f} KB')


if __name__ == '__main__':
    main()
