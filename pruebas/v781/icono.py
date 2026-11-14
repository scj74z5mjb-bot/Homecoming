"""v7.81 · spec 6v.7 (P050): el ícono nuevo. La prueba la definió Diseño en PARA-APP-icono.md, paso 5:
el HTML, el manifest y CORE de sw.js no nombran ningún icon-*.png sin -v2, y cada archivo nombrado existe en app/icons/.
Falla con la v7.80.2 (todos los nombres son sin -v2). Uso: python v781/icono.py [carpeta app]"""
# Desde la v8 (spec 6v8.1 fila 30, ICONO-B, el logo con el pellizco) los nombres son -v3: se cambió -v2 por -v3 abajo.
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', '..', 'app'))
html = ''.join(l for l in open(os.path.join(APP, 'index.html'), encoding='utf-8') if not l.startswith('const WEBP='))
head = html[:html.find('</head>')]
man = json.load(open(os.path.join(APP, 'manifest.webmanifest'), encoding='utf-8'))
sw = open(os.path.join(APP, 'sw.js'), encoding='utf-8').read()
core = json.loads(re.search(r'const CORE=(\[[^\]]*\])', sw).group(1))
R = {}
R['html'] = re.findall(r'<link rel="(?:apple-touch-icon|icon)" href="([^"]+)"', head)
R['manifest'] = [i['src'] for i in man.get('icons', [])]
R['core'] = [c.replace('./', '') for c in core if 'icons/' in c]
todos = R['html'] + R['manifest'] + R['core']
R['ok_todos_v3'] = bool(todos) and all(re.search(r'icons/icon-[a-z0-9-]+-v3\.png$', x) for x in todos)
R['ok_existen'] = all(os.path.isfile(os.path.join(APP, x)) for x in todos)
R['ok_apple_180'] = 'icons/icon-180-v3.png' in R['html'] and 'icons/icon-180-v3.png' in R['core']
R['ok_maskable'] = any(i['src'] == 'icons/icon-maskable-512-v3.png' and 'maskable' in i.get('purpose', '') for i in man['icons'])
from PIL import Image
R['sin_transparencia'] = {}
for x in sorted(set(todos)):
    p = os.path.join(APP, x)
    if os.path.isfile(p):
        im = Image.open(p); R['sin_transparencia'][x] = im.mode == 'RGB' or (im.mode == 'RGBA' and im.getextrema()[3][0] == 255)
R['ok_sin_transparencia'] = bool(R['sin_transparencia']) and all(R['sin_transparencia'].values())
print(json.dumps(R, ensure_ascii=False, indent=1))
F = [k for k, v in R.items() if k.startswith('ok_') and not v]
assert not F, 'falla: ' + ', '.join(F)
print('TODO_OK')
