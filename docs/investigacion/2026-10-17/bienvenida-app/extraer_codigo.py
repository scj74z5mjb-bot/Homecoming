# Saca de la Q con cielo (cielo_q.py ya aplicado) el código de la bienvenida con la calle y lo escribe en codigo-q-con-cielo.txt, para que App lo lea y lo porte.
# Uso: python3 -I extraer_codigo.py ruta/a/index.html-con-cielo
# Nunca copia la línea const WEBP= (ni nada de base64). Los números de línea se cuentan sin esa línea. Corta por marcas, no por números.
import sys, os, hashlib
p = sys.argv[1]
raw = open(p, 'rb').read()
md5 = hashlib.md5(raw).hexdigest()[:8]
L = [l for l in raw.decode('utf-8').split('\n') if not l.startswith('const WEBP=')]
md5s = hashlib.md5('\n'.join(L).encode('utf-8')).hexdigest()[:8]
def busca(marca, desde=0):
    for i in range(desde, len(L)):
        if marca in L[i]: return i
    sys.exit(f'no está: {marca}')
def bloque(t, a, b):
    return [f'', f'## {t}, líneas {a + 1}-{b + 1}'] + L[a:b + 1]
c0 = busca('/* Q · BARRIO (inicio)'); c1 = busca('/* Q · BARRIO (fin) */', c0)
r0 = busca('function renderOnb('); j0 = busca('/* Q · BARRIO (13b)', r0); r1 = j0 - 1
j1 = busca('function onbNext(', j0) - 1
def cerca(l):
    k = max(l.find("remove('onb-first','onb-barrio')"), l.find('bzOlvida()'))
    return l[max(0, k - 60):k + 60].strip()
otros = [(i + 1, cerca(l)) for i, l in enumerate(L) if ("remove('onb-first','onb-barrio')" in l or 'bzOlvida()' in l) and not (c0 <= i <= c1 or r0 <= i <= j1)]
out = ['# El código de la bienvenida con la calle, sacado de la Q con cielo (la Q publicable 593c911a con cielo_q.py: ' + md5 + ' con la línea WEBP, ' + md5s + ' sin ella).',
       '# Lo arma extraer_codigo.py. Números de línea contados SIN la línea const WEBP=. Es para leer y portar a la app; no se ejecuta suelto.',
       '# Lo nuevo de la v7.72 está marcado «v7.72» (cielo_q.py); el resto es la Q de Diseño (14 y 15 oct).',
       '# No se portan: .bz-brillo, .bz-ventanas, bzCalor ni la parte de .bz-brillo de reducir movimiento (eran las luces y estrellas que pintaba el código; ya no hay imágenes con esas clases).']
out += bloque('CSS', c0, c1) + bloque('renderOnb (la rama onbStep===0 es la bienvenida)', r0, r1) + bloque('bzPon, bzVisto, bzOlvida, bzMide, bzArranca', j0, j1)
out += ['', '## Otros sitios que la tocan (líneas de la Q; solo el pedazo que importa)'] + [f'- línea {n}: …{t}…' for n, t in otros]
out += ['- archivos: stk/barrio-escena-{dia,noche}.webp y stk/barrio-perro-{dia,noche}.png de la Q (iguales a docs/investigacion/2026-10-14/casa-weave/barrio/), más los de stk/ de esta carpeta']
txt = '\n'.join(out) + '\n'
assert 'data:image' not in txt and not any(l.startswith('const WEBP=') for l in out)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'codigo-q-con-cielo.txt'), 'w', encoding='utf-8').write(txt)
print('listo', md5, md5s, 'CSS', c0 + 1, c1 + 1, 'renderOnb', r0 + 1, r1 + 1, 'bz', j0 + 1, j1 + 1, 'otros', [n for n, t in otros])
