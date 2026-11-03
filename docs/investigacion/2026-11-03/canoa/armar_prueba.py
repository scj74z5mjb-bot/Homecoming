# Arma una copia de prueba de la app con la casa nueva (solo para capturas; no toca app/index.html).
# Uso: python armar_prueba.py ruta/a/index.html CARPETA
# Escribe CARPETA/app_antes.html (copia) y CARPETA/app_canoa.html (WEBP.houseBase y WEBP.house cambiados).
# De día y de noche la app usa el mismo dibujo (los datos de noche eran casi iguales a los de día).
import json, base64, os, shutil, sys
src, out = sys.argv[1], sys.argv[2]
aqui = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
i = s.find('const WEBP='); j = s.find('\n', i)
linea = s[i + len('const WEBP='):j].rstrip()
pc = linea.endswith(';'); W = json.loads(linea.rstrip(';'))
def uri(f): return 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(aqui, 'final', f), 'rb').read()).decode()
W['houseBase'] = {'day': uri('houseBase.webp'), 'night': uri('houseBase.webp')}
W['house'] = {'day': uri('house.webp'), 'night': uri('house.webp')}
open(os.path.join(out, 'app_canoa.html'), 'w', encoding='utf-8').write(s[:i] + 'const WEBP=' + json.dumps(W, separators=(',', ':')) + (';' if pc else '') + s[j:])
shutil.copy(src, os.path.join(out, 'app_antes.html'))
print('listo')
