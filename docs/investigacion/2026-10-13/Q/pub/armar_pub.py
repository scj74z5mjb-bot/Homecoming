# [Q, 13 oct] Arma maq-Q-pub/ a partir de maq-Q/app (copia de P/pub/armar_pub.py: la carpeta de arriba de pub/ es la de trabajo, SP)
# Arma maq-P-pub/ a partir de maq-P/app con las mismas transformaciones de herramientas/prototipo/armar.sh.
# No imprime nunca el contenido del index.html (lleva la línea const WEBP=).
import os, re, shutil
SP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = f'{SP}/maq-Q/app'; OUT = f'{SP}/maq-Q-pub'; BAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'barra-Q.html')
os.makedirs(OUT, exist_ok=True)
s = open(f'{SRC}/index.html', encoding='utf-8').read()
n0 = len(s)
a = '<link rel="manifest" href="manifest.webmanifest">'
assert s.count(a) == 1; s = s.replace(a, '')
key = "if('serviceWorker' in navigator&&location.protocol.startsWith('http')){navigator.serviceWorker.register('./sw.js')"
assert s.count(key) == 1
i = s.index(key); s = s[:i] + 'if(false&&' + s[i + 3:]
bod = '<body class="menos-texto">'
assert s.count(bod) == 1
s = s.replace(bod, open(BAR, encoding='utf-8').read(), 1)   # la barra lleva el script que le pone menos-texto al body del visor
for t in ('<!doctype html>', '<head>', '</head>', '</body>', '</html>'):
    assert s.count(t) == 1, t; s = s.replace(t, '', 1)
h = '<html lang="es-CR">'
assert s.count(h) == 1; s = s.replace(h, '<script>document.documentElement.lang="es-CR"</script>', 1)
assert len(re.findall(r'<title>[^<]*</title>', s)) == 1
s = re.sub(r'<title>[^<]*</title>', '<title>Homecoming maqueta Q</title>', s, count=1)
assert '<body class' not in s and '</body' not in s and '<html' not in s and '<head>' not in s and 'rel="manifest"' not in s   # '<body>' sí queda dentro de dos comentarios (CSS y JS): no es una etiqueta
assert s.count('(?' + '<') == 0
assert s.count('homecoming.v7.proto') == 1; s = s.replace('homecoming.v7.proto', 'homecoming.v7.maqM')  # llave propia: que la maqueta no toque los datos del prototipo (revisión REVISION-pub.md, hallazgo 1)
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(s)
for d in ('stk', 'icons'):
    shutil.rmtree(f'{OUT}/{d}', ignore_errors=True); shutil.copytree(f'{SRC}/{d}', f'{OUT}/{d}')
tot = os.path.getsize(f'{OUT}/index.html') + sum(os.path.getsize(os.path.join(r, f)) for d in ('stk', 'icons') for r, _, fs in os.walk(f'{OUT}/{d}') for f in fs)
print('index.html', n0, '->', len(s), 'caracteres; total bytes', tot, f'({tot/1048576:.2f} MiB)')
