#!/usr/bin/env python3
"""Arma la capa v8 dentro de app/index.html (spec 6v8).

Las fuentes viven en v8/css/*.css y v8/js/*.js (una familia por archivo, en orden por nombre), así cada familia
se puede trabajar aparte sin tocar index.html a mano. Este script las junta y las pone entre marcas:
  /*v8:css:inicio*/ … /*v8:css:fin*/   al final del <style>
  /*v8:js:inicio*/  … /*v8:js:fin*/    al final del último <script>
y pone en <html> los data-* de lo aprobado (PASE-V8.md, sección 4).

Uso:
  python3 herramientas/armar_v8.py            arma (o vuelve a armar) la capa
  python3 herramientas/armar_v8.py --comprobar  sale con 1 si index.html no tiene lo que dicen v8/css y v8/js
Reglas: cada texto que se reemplaza tiene que aparecer una sola vez (regla 4 de CLAUDE.md). No imprime el contenido de
index.html (la línea `const WEBP=` es enorme y no se imprime nunca).
"""
import os, sys, glob

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(RAIZ, 'app', 'index.html')
V8 = os.path.join(RAIZ, 'v8')
HTML_VIEJO = '<html lang="es-CR">'
HTML_V8 = '<html lang="es-CR" data-v8="vidrio" data-fondo="brillo-de-noche-tambien-de-dia" data-encabezado="titulo-grande-bajo-la-barra" data-encabezado-en="todas" data-anillo="colores-de-noche">'
M = {'css': ('/*v8:css:inicio*/', '/*v8:css:fin*/', '</style>\n</head>'),
     'js': ('/*v8:js:inicio*/', '/*v8:js:fin*/', '</script>\n</body>')}


def fuente(tipo):
    archivos = sorted(glob.glob(os.path.join(V8, tipo, '*.' + tipo)))
    if not archivos:
        sys.exit('no hay archivos en v8/' + tipo)
    partes = []
    for a in archivos:
        txt = open(a, encoding='utf-8').read()
        if '(?<' in txt:
            sys.exit(f'{a}: lookbehind «(?<» rompe Safari viejo (regla 5)')
        if tipo == 'js' and '</script' in txt.lower():
            sys.exit(f'{a}: trae «</script»')
        if tipo == 'css' and '</style' in txt.lower():
            sys.exit(f'{a}: trae «</style»')
        partes.append(f'/* v8 · {os.path.relpath(a, RAIZ)} */\n{txt.strip()}\n')
    return '\n'.join(partes)


def una_vez(s, txt, donde):
    n = s.count(txt)
    if n != 1:
        sys.exit(f'«{txt[:60]}» aparece {n} veces en {donde}; tiene que ser 1 (regla 4)')


def armar(s):
    for tipo, (ini, fin, ancla) in M.items():
        bloque = ini + '\n' + fuente(tipo) + fin
        if ini in s:
            una_vez(s, ini, 'index.html'); una_vez(s, fin, 'index.html')
            a = s.index(ini); b = s.index(fin) + len(fin)
            s = s[:a] + bloque + s[b:]
        else:
            if tipo == 'css':
                una_vez(s, ancla, 'index.html')
                s = s.replace(ancla, bloque + '\n' + ancla)
            else:  # el último </script> antes de </body>
                una_vez(s, ancla, 'index.html')
                s = s.replace(ancla, bloque + '\n' + ancla)
    if HTML_V8 not in s:
        una_vez(s, HTML_VIEJO, 'index.html')
        s = s.replace(HTML_VIEJO, HTML_V8)
    return s


def main():
    s = open(APP, encoding='utf-8').read()
    nuevo = armar(s)
    if '--comprobar' in sys.argv:
        if nuevo != s:
            print('index.html NO tiene la capa v8 al día: correr python3 herramientas/armar_v8.py')
            sys.exit(1)
        print('index.html tiene la capa v8 al día')
        return
    if nuevo == s:
        print('sin cambios')
        return
    open(APP, 'w', encoding='utf-8').write(nuevo)
    print(f'capa v8 armada: index.html {len(s):,} → {len(nuevo):,} caracteres')


if __name__ == '__main__':
    main()
