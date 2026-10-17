# Arma index.html desde plantilla.html con img/variantes.json adentro. Uso: python3 -I armar.py (desde esta carpeta o con ruta)
import json, os
d = os.path.dirname(os.path.abspath(__file__))
s = open(f'{d}/plantilla.html').read()
v = json.load(open(f'{d}/img/variantes.json'))
open(f'{d}/index.html', 'w').write(s.replace('__VARIANTES__', json.dumps(v, separators=(',', ':'))))
print('index.html', os.path.getsize(f'{d}/index.html'), 'bytes')
