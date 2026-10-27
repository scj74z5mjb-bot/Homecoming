# El arte chico nuevo sin sombra (spec 6r.17, v7.66.8): integra en el mapa WEBP de la app los seis dibujos que Wilmer eligió el 27 oct (hilo de
# Diseño; docs/DECISIONES.md de la rama de Diseño, fila ARTE-CHICO). No dibuja ni convierte nada: la noche la hizo Diseño (noche_chica.py).
# Cada PNG aprobado (1200 × 900, RGBA) se lleva a 1200 × 900 con LANCZOS y se guarda como WEBP calidad 80, method 6, igual que webp() de
# noche_nueva.py. Solo cambian estas 6 claves (día y noche); las demás del mapa quedan iguales (se comprueba).
# Uso (desde la raíz del repo): python herramientas/arte_chico_v7668.py. Se puede correr otra vez. No imprime el mapa.
import base64, io, json, os
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CARPETA = os.path.join(RAIZ, 'arte', 'aprobadas', 'arte-chico-v7668')
APP = os.path.join(RAIZ, 'app', 'index.html')
PREFIJO = 'const WEBP='
TAM = (1200, 900)
PIEZAS = {'mug': 'mug-A_peltre', 'tendedero': 'tendedero-A_libreta', 'envelope': 'envelope-A_estado', 'receipt': 'receipt-B_clip',
          'cards': 'cards-D_lista', 'lamp': 'lamp-B_tenis'}


def webp(ruta):
    im = Image.open(ruta).convert('RGBA')
    im = im.convert('RGBa').resize(TAM, Image.LANCZOS).convert('RGBA')
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=80, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode('ascii'), len(buf.getvalue())


def main():
    lineas = open(APP, encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(lineas) if l.startswith(PREFIJO)]
    assert len(idx) == 1 and lineas[idx[0]].endswith(';'), 'tiene que haber una sola línea del mapa WEBP, terminada en «;»'
    cuerpo = lineas[idx[0]][len(PREFIJO):-1]
    mapa = json.loads(cuerpo)
    assert json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) == cuerpo, 'el mapa no se reescribe idéntico'
    antes = json.loads(cuerpo)
    for clave, base in PIEZAS.items():
        assert clave in mapa, f'falta la clave {clave}'
        for hora, suf in (('day', 'dia'), ('night', 'noche')):
            uri, peso = webp(os.path.join(CARPETA, f'{base}-{suf}.png'))
            mapa[clave][hora] = uri
            print(f'✓ {clave}.{hora} ← {base}-{suf}.png: {peso / 1024:.1f} KB')
    for k, v in antes.items():
        if k not in PIEZAS:
            assert mapa[k] == v, f'cambió {k}, que no es de esta tanda'
    assert set(mapa) == set(antes), 'no se agregan ni se quitan claves'
    lineas[idx[0]] = PREFIJO + json.dumps(mapa, separators=(',', ':'), ensure_ascii=False) + ';'
    open(APP, 'w', encoding='utf-8').write('\n'.join(lineas))
    print(f'✓ app: {len(PIEZAS)} claves; las otras {len(antes) - len(PIEZAS)} sin cambios')


if __name__ == '__main__':
    main()
