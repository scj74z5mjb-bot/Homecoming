# Papel blanco de noche (spec 6e7, v7.27) y puerta blanca de noche (spec 6e8, v7.29).
# La conversión automática a noche pintó de azul oscuro el papel del calendario («Pagos de este mes») y el
# papelito de la mesa («Hasta que te paguen»). Wilmer pidió que el papel quede blanco también de noche.
# Este script no dibuja nada: toma el arte de día aprobado y, solo dentro del papel de esas piezas,
# devuelve los píxeles de día (papel crema con sus líneas) sobre la noche. El contorno exterior queda en
# crema, como en el resto del arte de noche, para leerse sobre el fondo oscuro.
# Uso (desde la raíz del repo):
#   python herramientas/noche_papel.py                   escribe los PNG de noche y el mapa WEBP de la app
#   python herramientas/noche_papel.py --prueba CARPETA  solo escribe una comparación en CARPETA
import argparse, base64, io, json, os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIA = os.path.join(RAIZ, 'arte', 'aprobadas', '1-nuevas-11-dia', '{}-day.png')
NOCHE = os.path.join(RAIZ, 'arte', 'aprobadas', '2-nuevas-11-noche', '{}-night.png')
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='
# Dónde está el papel en cada pieza (fracciones del ancho y del alto): así no se toca el marco de la ventana
# ni lo demás que es crema de día.
PIEZAS = {
    'calendar': (0.62, 0.05, 1.00, 0.80),
    # 'wallet' salió en la v7.66.2 (spec 6r.7): la billetera ya no está en la app (wallet es la repisa); correr esto otra vez le devolvía la billetera vieja de noche
    # v7.29 (spec 6e8): la puerta de «¿Y si…?» es blanca de día; de noche también
    'umbrella': (0.55, 0.00, 0.93, 0.97),
    # v7.35 (spec 6e9 E): el papelito de «Gastos que vienen una vez al año» y el avioncito de papel del aguinaldo
    'receipt': (0.00, 0.00, 1.00, 1.00),
    'wings': (0.45, 0.00, 1.00, 0.62),
}
# las favoritas de v6 viven en otra carpeta
V6 = {'receipt'}
# piezas donde el papel es el objeto entero (el avioncito: sus líneas azules parten el papel en pedazos chicos);
# se toma la figura más grande dentro de la caja, sin la estela de puntos
ENTERA = {'wings'}
DIA_V6 = os.path.join(RAIZ, 'arte', 'aprobadas', '3-v6-favoritas-9', '{}-day.png')
NOCHE_V6 = os.path.join(RAIZ, 'arte', 'aprobadas', '3-v6-favoritas-9', '{}-night.png')
CLARO = 175       # papel de día (y su sombra celeste): los tres canales por encima de esto
CALIDO = 25       # rojo − azul: el papel crema da ~10, el celeste es negativo, el durazno pasa de 40
MIN_AREA = 1500   # px; descarta brillos sueltos (el pliegue del papelito mide ~2,500)
BORDE = 7         # px del contorno exterior que quedan en crema
SUAVE = 3         # px de transición


def papel(dia, caja, entera=False):
    h, w = dia.shape[:2]
    x0, y0, x1, y1 = int(caja[0] * w), int(caja[1] * h), int(caja[2] * w), int(caja[3] * h)
    dentro = np.zeros((h, w), bool)
    dentro[y0:y1, x0:x1] = True
    if entera:
        fig = (dia[..., 3] > 200) & dentro
        lab, n = nd.label(fig)
        if not n:
            return fig
        tam = nd.sum(fig, lab, range(1, n + 1))
        return nd.binary_fill_holes(lab == int(np.argmax(tam)) + 1)
    rgb = dia[..., :3].astype(int)
    # papel crema o celeste, no cálido: así no entran la mesa ni las monedas (durazno y albaricoque)
    claro = (rgb.min(-1) > CLARO) & (rgb[..., 0] - rgb[..., 2] < CALIDO) & (dia[..., 3] > 200) & dentro
    lab, n = nd.label(claro)
    if not n:
        return claro
    tam = nd.sum(claro, lab, range(1, n + 1))
    grandes = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t >= MIN_AREA])
    # las líneas de adentro (cuadrícula, renglones, el círculo del día) son huecos del papel: se incluyen
    return nd.binary_fill_holes(nd.binary_closing(grandes, iterations=4)) & (dia[..., 3] > 0)


def convertir(nombre):
    dia = np.array(Image.open((DIA_V6 if nombre in V6 else DIA).format(nombre)).convert('RGBA'))
    noche = np.array(Image.open((NOCHE_V6 if nombre in V6 else NOCHE).format(nombre)).convert('RGBA'))
    assert dia.shape == noche.shape, (nombre, dia.shape, noche.shape)
    m = papel(dia, PIEZAS[nombre], nombre in ENTERA)
    d = nd.distance_transform_edt(m)
    # ¿ya está aplicado? Si dentro del papel la noche ya es igual al día, no se vuelve a mezclar
    # (así correrlo dos veces no aclara otra vez el borde).
    centro = d > BORDE + SUAVE + 2
    if centro.any() and (np.abs(noche[centro].astype(int) - dia[centro].astype(int)).max(-1) <= 2).mean() > .98:
        return dia, noche, noche, 0
    w = np.clip((d - BORDE) / SUAVE, 0, 1)[..., None]
    nueva = (noche.astype(float) * (1 - w) + dia.astype(float) * w).round().astype('uint8')
    return dia, noche, nueva, int((w[..., 0] > 0).sum())


def main():
    ap = argparse.ArgumentParser(description='Papel blanco de noche en el calendario y el papelito de la billetera.')
    ap.add_argument('--prueba', help='carpeta donde dejar una comparación; no toca el repo')
    arg = ap.parse_args()
    nuevas = {}
    for nombre in PIEZAS:
        dia, noche, nueva, px = convertir(nombre)
        nuevas[nombre] = nueva
        print(f'✓ {nombre}: {px} px de papel vuelven a como de día' if px else f'· {nombre}: el papel ya estaba blanco; no se toca')
        if arg.prueba:
            os.makedirs(arg.prueba, exist_ok=True)
            fondo = Image.new('RGBA', (dia.shape[1], dia.shape[0]), (42, 50, 71, 255))
            a = fondo.copy(); a.alpha_composite(Image.fromarray(noche))
            b = fondo.copy(); b.alpha_composite(Image.fromarray(nueva))
            lado = Image.new('RGB', (a.width * 2, a.height)); lado.paste(a.convert('RGB'), (0, 0)); lado.paste(b.convert('RGB'), (a.width, 0))
            lado.resize((lado.width // 2, lado.height // 2)).save(os.path.join(arg.prueba, f'papel-{nombre}.png'))
    if arg.prueba:
        return
    # primero se revisa el mapa de la app; si algo no cuadra, no se escribe ningún archivo
    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    assert all(k in mapa and 'night' in mapa[k] for k in PIEZAS), 'faltan piezas en el mapa'
    for nombre, nueva in nuevas.items():
        Image.fromarray(nueva).save((NOCHE_V6 if nombre in V6 else NOCHE).format(nombre))
    otros = {k: v for k, v in mapa.items() if k not in PIEZAS}
    for nombre, nueva in nuevas.items():
        viejo = Image.open(io.BytesIO(base64.b64decode(mapa[nombre]['night'].split(',', 1)[1])))
        chico = Image.fromarray(nueva).convert('RGBa').resize(viejo.size, Image.LANCZOS).convert('RGBA')
        buf = io.BytesIO(); chico.save(buf, 'WEBP', quality=80, method=6)
        antes = len(mapa[nombre]['night'])
        mapa[nombre]['night'] = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')
        print(f'✓ app: {nombre}.night {viejo.size[0]}×{viejo.size[1]}, {antes * 3 / 4 / 1024:.0f} KB → {len(mapa[nombre]["night"]) * 3 / 4 / 1024:.0f} KB')
    assert all(mapa[k] == v for k, v in otros.items())
    nueva_linea = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    if nueva_linea == lineas[idx[0]]:
        print('· app: el mapa ya estaba así; no se toca')
        return
    lineas[idx[0]] = nueva_linea
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))


if __name__ == '__main__':
    main()
