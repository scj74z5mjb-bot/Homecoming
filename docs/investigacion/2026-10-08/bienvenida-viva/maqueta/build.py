#!/usr/bin/env python3
# Arma la página de preguntas «Bienvenida viva» (un solo HTML para el visor de artefactos).
#
#   python build.py SALIDA.html [--app ruta/a/copia.sinwebp.html]
#
# De dónde sale cada cosa (solo se lee; no se toca app/, arte/ ni herramientas/):
# - Tokens de color, CSS de la bienvenida (con el prefijo .dev), textos y logo: de app/index.html SIN la línea
#   «const WEBP=» (se descarta en memoria; esa línea nunca se imprime ni se guarda). Con --app se usa la copia
#   ya filtrada con grep -v.
# - La casa: arte/aprobadas/casa-v740/house-fondo-day.png y las piezas que se mueven hoy (mecedora, arbusto,
#   agave) recortadas de la casa aprobada con herramientas/casa_v740.py (capas.py). Achicadas a 900 px, WebP.
# - Todo lo que todavía no existe (carrito, calle, yigüirro, nube, bici, zaguate, cortina, luz, puerta abierta,
#   etc.) NO se dibuja: son cajas punteadas con su nombre (regla 8).
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
import capas  # noqa: E402

RAIZ = capas.RAIZ
APP = os.path.join(RAIZ, 'app', 'index.html')


def leer_app(ruta=None):
    if ruta:
        lineas = open(ruta, encoding='utf-8').read().split('\n')
    else:
        lineas = open(APP, encoding='utf-8').read().split('\n')
    # nunca se conserva la línea del arte en base64
    lineas = [l for l in lineas if not l.startswith('const WEBP=')]
    return lineas


def una_linea(lineas, inicio):
    h = [l for l in lineas if l.startswith(inicio)]
    assert len(h) == 1, f'«{inicio}» tiene que aparecer una sola vez al inicio de línea (aparece {len(h)})'
    return h[0]


def variables(bloque):
    return dict(re.findall(r'(--[a-z0-9-]+)\s*:\s*([^;]+);', bloque))


def tokens(lineas):
    txt = '\n'.join(lineas)
    oscuro = re.search(r'\n:root\{(.*?)\n\}', txt, re.S).group(1)
    claro = re.search(r'\n:root\[data-theme="light"\], :root\.light\{(.*?)\n\}', txt, re.S).group(1)
    d = variables(oscuro)
    c = dict(d)
    c.update(variables(claro))
    return d, c


def bloque(d):
    return ';'.join(f'{k}:{v.strip()}' for k, v in d.items())


def ambito(css, pref='.dev'):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            break
        k = css.find('}', j)
        sel, decl = css[i:j].strip(), css[j + 1:k]
        i = k + 1
        out.append(','.join(pref + ' ' + s.strip() for s in sel.split(',')) + '{' + decl + '}')
    return '\n'.join(out)


REGLAS = ['.brand-bar{', '.brand{', '.brand i{', '.brand i:before', '.brand i:after', '.icons{', '.icon{', 'main{',
          'h1{', '.lead{', '.eyebrow{', '.body{', '.btn{', '.btn.soft{', '.btn.wide{', '.linkbtn{', '.hint{',
          '.seg{', '.seg button{', '.seg button.on{', '.onb{', '.onb-art{', '.onb-art img,.onb-art svg{',
          '.house-r{', '.house-r .hp-chair{', '.house-r .hp-chair img{', '.house-r .hp-bush img{',
          '.house-r .hp-agave img{', '.onb .btn.wide{', '.onb .onb-2nd{', '.onb-promise{', '.onb-lang{',
          '.onb-priv,.onb-note{']
KEYFRAMES = ['@keyframes hcRock', '@keyframes hcSway{', '@keyframes hcSway2']


def css_app(lineas):
    partes = []
    for r in REGLAS:
        l = una_linea(lineas, r)
        l = l.replace('.seg button', '.seg div')   # en la maqueta el selector de idioma es un div, no un botón
        partes.append(ambito(l))
    kf = [una_linea(lineas, k) for k in KEYFRAMES]
    return '\n'.join(partes) + '\n' + '\n'.join(kf)


def textos(lineas):
    # el primer «ob_xxx:"..."» de cada clave es el español (el bloque es va antes que el en)
    txt = '\n'.join(lineas)
    es_fin = txt.index('const I18N') if 'const I18N' in txt else 0
    out = {}
    for k in ('ob_eyebrow', 'ob_h1', 'ob_lead', 'ob_promise', 'ob_start', 'ob_demo', 'ob_join', 'ob_privacy'):
        m = re.search(r'\b' + k + r':"((?:[^"\\]|\\.)*)"', txt[es_fin:])
        assert m, k
        out[k] = json.loads('"' + m.group(1) + '"')
    return out


def iconos(lineas):
    txt = '\n'.join(lineas)
    m = re.search(r"const ICON_SUN='([^']*)',ICON_MOON='([^']*)'", txt)
    assert m
    return m.group(1), m.group(2)


def casa_l(lineas):
    l = una_linea(lineas, 'const HOUSE_L=')
    return json.loads(l[len('const HOUSE_L='):].rstrip(';'))


def ascii_seguro(h):
    """La salida queda en ASCII puro (entidades en el HTML, \\uXXXX en el JS): no depende de que el visor declare el charset."""
    def u(c):
        o = ord(c)
        if o < 0x10000:
            return '\\u%04x' % o
        o -= 0x10000
        return '\\u%04x\\u%04x' % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF))
    out = []
    for parte in re.split(r'(<script>.*?</script>|<style>.*?</style>)', h, flags=re.S):
        if parte.startswith('<script>'):
            out.append(''.join(c if ord(c) < 128 else u(c) for c in parte))
        elif parte.startswith('<style>'):
            out.append(''.join(c if ord(c) < 128 else '?' for c in parte))   # solo hay acentos en comentarios de CSS
        else:
            out.append(''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in parte))
    return ''.join(out)


def main():
    args = sys.argv[1:]
    app = None
    if '--app' in args:
        i = args.index('--app')
        app = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        sys.exit(2)
    salida = args[0]
    lineas = leer_app(app)
    oscuro, claro = tokens(lineas)
    imgs, lugar, info = capas.capas()
    # las piezas calzan con las de la app (misma lógica, mismas medidas)
    ap = casa_l(lineas)
    for k in ('chair', 'bush', 'agave'):
        for c, v in ap[k].items():
            assert abs(lugar[k][c] - v) < 0.01, f'la pieza {k}.{c} no coincide con la de la app: {lugar[k][c]} contra {v}'
    sol, luna = iconos(lineas)
    datos = {'img': imgs, 'lugar': lugar, 't': textos(lineas), 'sun': sol, 'moon': luna}
    t = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()
    tok = (':root{' + bloque(claro) + ';color-scheme:light}\n'
           '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){' + bloque(oscuro) + ';color-scheme:dark}}\n'
           ':root[data-theme="dark"]{' + bloque(oscuro) + ';color-scheme:dark}\n'
           '.dev[data-mode="day"]{' + bloque(claro) + ';color-scheme:light}\n'
           '.dev[data-mode="night"]{' + bloque(oscuro) + ';color-scheme:dark}')
    for marca, valor in (('/*@TOKENS@*/', tok), ('/*@APPCSS@*/', css_app(lineas)),
                         ('/*@DATA@*/', json.dumps(datos, ensure_ascii=False, separators=(',', ':')))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, valor)
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    t = ascii_seguro(t)
    assert all(ord(c) < 128 for c in t)
    open(salida, 'w', encoding='utf-8').write(t)
    n = os.path.getsize(salida)
    print(f'{salida}: {n} bytes ({n / 1048576:.2f} MiB). Imágenes: {info["pesos_bytes"]}. Día = noche: {info["dia_igual_noche"]}')


if __name__ == '__main__':
    main()
