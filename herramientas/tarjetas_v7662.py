# Arte nuevo de las tarjetas grandes (spec 6r.7, v7.66.2): integra en el mapa WEBP de la app las piezas aprobadas por Wilmer el 26 oct.
# No dibuja nada: solo lleva cada PNG aprobado a 1200 px de ancho (LANCZOS; la ventana con transparencia, en RGBA premultiplicado para que
# el borde no deje halo) y lo guarda como WEBP calidad 92.
#   hourglass: YA NO. Spec 6r.9 (Wilmer, 27 oct, 00:34:54Z: «Esa carreta nunca la aprobé por aquello»): la carreta no está aprobada (sus PNG están en
#              arte/descartadas/tarjetas-v7662/) y hourglass es el reloj de arena de la v7.66.1 (6156226). Este script no lo toca y se niega a correr
#              si alguien vuelve a poner hourglass en PIEZAS.
#   wallet    (día y noche) ← la repisa con el chanchito (Tu plata, «Lo que te queda»)
#   sunrise   (solo noche)  ← la ventana A (Hoy, la tarjeta del pago); el día no cambia
# Uso (desde la raíz del repo): python herramientas/tarjetas_v7662.py
# Se puede correr otra vez: reemplaza las mismas tres imágenes y no toca nada más del mapa (ni sunrise de día). No imprime el mapa.
import base64, io, json, os
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarjetas-v7662')
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='
ANCHO, CALIDAD = 1200, 92
PIEZAS = {('wallet', 'day'): 'tuplata-repisa-dia.png', ('wallet', 'night'): 'tuplata-repisa-noche.png',
          ('sunrise', 'night'): 'hoy-ventana-noche.png'}


def webp(ruta):
    im = Image.open(ruta)
    alto = round(im.height * ANCHO / im.width)
    if im.mode == 'RGBA':
        chico = im.convert('RGBa').resize((ANCHO, alto), Image.LANCZOS).convert('RGBA')
    else:
        chico = im.convert('RGB').resize((ANCHO, alto), Image.LANCZOS)
    buf = io.BytesIO()
    chico.save(buf, 'WEBP', quality=CALIDAD, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), chico.size, len(buf.getvalue())


def main():
    assert not any(k == 'hourglass' for k, _ in PIEZAS), 'spec 6r.9: la carreta no está aprobada; hourglass no se toca'
    texto = open(APP, encoding='utf-8').read()
    lineas = texto.split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1, 'tiene que haber una sola línea del mapa WEBP'
    assert lineas[idx[0]].endswith(';'), 'la línea del mapa WEBP no termina en «;»'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    antes = json.loads(cuerpo)
    for (clave, hora), nombre in PIEZAS.items():
        assert clave in mapa and hora in mapa[clave], f'falta {clave}.{hora} en el mapa'
        uri, tam, peso = webp(os.path.join(CARPETA, nombre))
        mapa[clave][hora] = uri
        print(f'✓ {clave}.{hora} ← {nombre}: {tam[0]}×{tam[1]}, {peso / 1024:.1f} KB')
    for k, v in antes.items():
        for h, d in v.items():
            if (k, h) not in PIEZAS:
                assert mapa[k][h] == d, f'cambió {k}.{h}, que no es de esta tanda'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: {len(PIEZAS)} imágenes; las demás del mapa sin cambios')


if __name__ == '__main__':
    main()
