# Las matas de Deudas (spec 6r.10, v7.66.4): integra en el mapa WEBP de la app el arte que Wilmer eligió el 27 oct (tarjeta de Diseño, 01:15:21Z,
# «3 Matas»; el frasco del piso se queda, 01:43Z). No dibuja nada: lleva cada PNG aprobado (2400 × 1792) a 1200 px de ancho (LANCZOS) y lo guarda
# como WEBP calidad 92, igual que tarjetas_v7662.py.
#   deudas (día y noche) ← las matas. Clave NUEVA, solo para la tarjeta grande de Deudas (#totalCard). Regla de Wilmer (27 oct, 00:35:59Z): el arte
#   nuevo va solo en la tarjeta grande; por eso no se pisa `hourglass`, que usan la bienvenida (paso 4 de 4) y STK_ART con el reloj de arena.
# Uso (desde la raíz del repo): python herramientas/tarjetas_v7664.py. Se puede correr otra vez: reemplaza las mismas dos imágenes y no toca nada
# más del mapa. No imprime el mapa.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tarjetas_v7662 import webp, APP, PREFIJO  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'tarjetas-v7664')
PIEZAS = {('deudas', 'day'): 'deudas-matas-dia.png', ('deudas', 'night'): 'deudas-matas-noche.png'}


def main():
    lineas = open(APP, encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1 and lineas[idx[0]].endswith(';'), 'tiene que haber una sola línea del mapa WEBP, terminada en «;»'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    antes = json.loads(cuerpo)
    for (clave, hora), nombre in PIEZAS.items():
        uri, tam, peso = webp(os.path.join(CARPETA, nombre))
        mapa.setdefault(clave, {})[hora] = uri
        print(f'✓ {clave}.{hora} ← {nombre}: {tam[0]}×{tam[1]}, {peso / 1024:.1f} KB')
    for k, v in antes.items():
        for h, d in v.items():
            if (k, h) not in PIEZAS:
                assert mapa[k][h] == d, f'cambió {k}.{h}, que no es de esta tanda'
    assert set(mapa) - set(antes) <= {'deudas'}, 'solo se agrega la clave deudas'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: {len(PIEZAS)} imágenes; las demás del mapa sin cambios')


if __name__ == '__main__':
    main()
