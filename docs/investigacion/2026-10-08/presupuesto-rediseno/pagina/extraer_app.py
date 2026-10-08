#!/usr/bin/env python3
# Saca de la app v7.60 completa (git show origin/proto/v760:app/index.html) lo único que build.py necesita de ella:
#   datos/app-v760.css    el CSS de la app, tal cual;
#   datos/arte-v760.json  el arte que ya existe y que usan las maquetas, achicado (mismos dibujos, menos píxeles).
# La línea «const WEBP=» (el arte en base64) se lee en memoria para sacar esas imágenes. Nunca se imprime, y lo que se
# guarda aquí son solo las imágenes chicas de las claves que piden las maquetas, no la línea.
#
#   python extraer_app.py --app RUTA/index.html [--datos datos/datos-app.json]
import argparse, json, os, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import build  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--app', required=True)
ap.add_argument('--datos', default=os.path.join(AQUI, 'datos', 'datos-app.json'))
a = ap.parse_args()
css, webp = build.leer_app(a.app)
claves = sorted(set(json.load(open(a.datos, encoding='utf-8'))['usadas']))
anchos = {'wallet': 720, 'piggy': 720, 'jarL1': 460, 'jarLid': 460, 'jarE': 460, 'jarF': 460}
imgs, pesos = build.arte(webp, claves, anchos)
os.makedirs(os.path.join(AQUI, 'datos'), exist_ok=True)
open(os.path.join(AQUI, 'datos', 'app-v760.css'), 'w', encoding='utf-8').write(css)
json.dump(imgs, open(os.path.join(AQUI, 'datos', 'arte-v760.json'), 'w', encoding='utf-8'), separators=(',', ':'))
print('app-v760.css: %d bytes; arte-v760.json: %s (KB por clave)' % (len(css), {k: v // 1024 for k, v in pesos.items()}))
