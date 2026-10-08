#!/usr/bin/env python3
# Arma la página de decisiones del presupuesto y de Progreso (un solo HTML para el visor de artefactos).
#
#   python build.py SALIDA.html --app RUTA/presu-v760.html [--datos datos-app.json] [--informe RUTA.md]
#
# De dónde sale cada cosa (solo se lee; no se toca app/, arte/, pruebas/, servidor/ ni el spec):
# - Las decisiones y las opciones: decisiones.json. Si el informe cambia, se toca ese archivo y se vuelve a correr.
# - El CSS y los tokens de las maquetas: la app v7.60 (--app, la copia que trae la línea «const WEBP=»: esa línea
#   se lee en memoria para sacar el arte y nunca se imprime). Todo el CSS de la app queda dentro de «.dev» (el teléfono)
#   y las medidas «vw» y las reglas de ancho se calculan como si la pantalla midiera 390 px.
# - Encima, lenguaje.css: las reglas del lenguaje de diseño que Wilmer ya aprobó (franja, cajitas, barras de 18 px).
# - El marcado y los montos de los datos de ejemplo («base»): datos-app.json, que saca capturar.py de la app de verdad.
# - El arte: solo el que ya existe en la app (mesa con la billetera, chanchito, tarrito, reloj de arena, ...), achicado.
#   Lo que no existe va en cajas punteadas con su nombre (regla 8). Nada se dibuja con código.
# - Las capturas «Así está hoy»: las f1-*.jpg de la v7.60 (docs/investigacion/2026-10-08/presupuesto-rediseno/imagenes).
import argparse, base64, io, json, os, re, sys
sys.dont_write_bytecode = True
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, *['..'] * 4))
IMG = os.path.join(AQUI, '..', 'imagenes')
ANCHO_LOGICO = 390          # las maquetas son la pantalla de 390 px de la app
ALTO_LOGICO = 844


# ---------------------------------------------------------------- lectura de la app
def leer_app(ruta):
    lineas = open(ruta, encoding='utf-8').read().split('\n')
    webp = None
    resto = []
    for l in lineas:
        if l.startswith('const WEBP='):
            webp = json.loads(l[len('const WEBP='):].rstrip().rstrip(';'))   # en memoria; nunca se imprime
        else:
            resto.append(l)
    txt = '\n'.join(resto)
    i, j = txt.index('<style>') + 7, txt.index('</style>')
    return txt[i:j], webp


# ---------------------------------------------------------------- CSS: tokens y ámbito
def partir(css):
    """Reglas de primer nivel: [(preludio, cuerpo)] respetando llaves, comillas y comentarios."""
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        pre = css[i:j].strip()
        k, d, q = j + 1, 1, None
        while k < n and d:
            c = css[k]
            if q:
                if c == q and css[k - 1] != '\\':
                    q = None
            elif c in '"\'':
                q = c
            elif c == '{':
                d += 1
            elif c == '}':
                d -= 1
            k += 1
        out.append((pre, css[j + 1:k - 1]))
        i = k
    return out


def vars_de(cuerpo):
    return dict(re.findall(r'(--[a-zA-Z0-9-]+)\s*:\s*([^;]+);', cuerpo + ';'))


def separar(sel):
    """Parte «a,b,c» por comas de primer nivel (no las de :not(a,b) ni [x="a,b"])."""
    out, d, q, cur = [], 0, None, ''
    for c in sel:
        if q:
            cur += c
            if c == q:
                q = None
        elif c in '"\'':
            q = c
            cur += c
        elif c in '([':
            d += 1
            cur += c
        elif c in ')]':
            d -= 1
            cur += c
        elif c == ',' and d == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += c
    if cur.strip():
        out.append(cur.strip())
    return out


def selector(s):
    """Un selector de la app, dentro de «.dev». None si no sirve (solo html, body o :root)."""
    s = s.strip()
    s = s.replace(':root:not(.light)', '.dev[data-mode="night"]').replace(':root[data-theme="light"]', '.dev[data-mode="day"]').replace(':root.light', '.dev[data-mode="day"]')
    # ids -> clases «i-nombre»; #view es el propio teléfono
    s = re.sub(r'#([A-Za-z][\w-]*)', lambda m: '.dev' if m.group(1) == 'view' else '.i-' + m.group(1), s)
    if s in ('html', 'body', ':root', '.dev'):
        return None if s in ('html', ':root') else '.dev'
    s = re.sub(r'^(html|body|:root)(?=[.\[:\s]|$)', '.dev', s)
    if s.startswith('.dev'):
        return s
    return '.dev ' + s


def unidades(decl):
    decl = re.sub(r'env\(safe-area-inset-[a-z]+\s*,\s*[^)]*\)', '0px', decl)
    decl = re.sub(r'(-?[\d.]+)vw', lambda m: ('%.3f' % (float(m.group(1)) * ANCHO_LOGICO / 100)).rstrip('0').rstrip('.') + 'px', decl)
    decl = re.sub(r'(-?[\d.]+)(?:d|s|l)?vh', lambda m: ('%.3f' % (float(m.group(1)) * ALTO_LOGICO / 100)).rstrip('0').rstrip('.') + 'px', decl)
    return decl


def media_pasa(cond):
    """True si la condición se cumple con una pantalla de 390 px; None si no se puede evaluar (se descarta)."""
    c = cond.lower()
    if re.search(r'prefers-|hover|pointer|orientation|height|print|forced', c):
        return None
    res = True
    for tipo, v in re.findall(r'\(\s*(max|min)-width\s*:\s*([\d.]+)px\s*\)', c):
        v = float(v)
        res = res and (ANCHO_LOGICO <= v if tipo == 'max' else ANCHO_LOGICO >= v)
    return res


def ambito(css, extra_vars=None):
    """Devuelve (css_en_ambito, vars_oscuras, vars_claras)."""
    oscuras, claras = {}, {}
    out = []

    def proceso(reglas):
        for pre, cuerpo in reglas:
            if pre.startswith('@keyframes') or pre.startswith('@font-face') or pre.startswith('@supports') or pre.startswith('@import') or pre.startswith('@page'):
                continue
            if pre.startswith('@media'):
                p = media_pasa(pre[6:].strip())
                if p:
                    proceso(partir(cuerpo))
                continue
            if pre.startswith('@'):
                continue
            sels = separar(pre)
            if sorted(x.strip() for x in sels) == ['body', 'html']:
                continue
            # reglas con variables: solo :root y :root claro
            if all(re.fullmatch(r':root(\[data-theme="light"\]|\.light)?', s.strip()) for s in sels):
                v = vars_de(cuerpo)
                if any(re.search(r'light', s) for s in sels):
                    claras.update(v)
                else:
                    oscuras.update(v)
                continue
            nuevos = [x for x in (selector(s) for s in sels) if x]
            if not nuevos:
                continue
            # html,body{height:100%} no pasa al teléfono
            cuerpo = unidades(cuerpo)
            out.append(','.join(nuevos) + '{' + cuerpo.strip() + '}')
    proceso(partir(css))
    return '\n'.join(out), oscuras, claras


# ---------------------------------------------------------------- imágenes
def webp_uri(img, ancho, calidad=80):
    im = img
    if im.width > ancho:
        im = im.convert('RGBa').resize((ancho, max(1, round(im.height * ancho / im.width))), Image.LANCZOS).convert('RGBA')
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=calidad, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode('ascii'), len(b.getvalue())


def uri_a_imagen(uri):
    return Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGBA')


def arte(webp, claves, ancho_por_clave):
    out, pesos = {}, {}
    for k in claves:
        if k not in webp:
            raise SystemExit('el arte «%s» no existe en la app' % k)
        out[k], pesos[k] = {}, 0
        for modo, uri in webp[k].items():
            im = uri_a_imagen(uri)
            a = ancho_por_clave.get(k, 480)
            u, n = webp_uri(im, a)
            out[k][modo] = u
            pesos[k] += n
        if 'night' not in out[k]:
            out[k]['night'] = out[k]['day']
    return out, pesos


def captura(ruta, ancho=360, calidad=72, recorte=None):
    im = Image.open(ruta).convert('RGB')
    if recorte:
        im = im.crop(recorte)
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=calidad, method=6)
    return {'src': 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode('ascii'), 'w': im.width, 'h': im.height, 'peso': len(b.getvalue())}


# ---------------------------------------------------------------- texto seguro (ASCII)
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
            # el CSS puede traer «₡» o «›» en content:""; se escapan a la manera de CSS
            out.append(''.join(c if ord(c) < 128 else '\\%x ' % ord(c) for c in parte))
        else:
            out.append(''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in parte))
    return ''.join(out)


def bloque(d):
    return ';'.join('%s:%s' % (k, v.strip()) for k, v in d.items())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('salida')
    ap.add_argument('--app', required=True)
    ap.add_argument('--datos', default=os.path.join(AQUI, 'datos-app.json'))
    ap.add_argument('--decisiones', default=os.path.join(AQUI, 'decisiones.json'))
    ap.add_argument('--imagenes-extra', default=None, help='carpeta con capturas que no están en imagenes/ (las de noche que faltan)')
    a = ap.parse_args()

    css_app, webp = leer_app(a.app)
    css_dev, oscuras, claras = ambito(css_app)
    css_len, o2, c2 = ambito(open(os.path.join(AQUI, 'lenguaje.css'), encoding='utf-8').read())
    oscuras.update(o2)
    claras_total = dict(oscuras)
    claras_total.update(claras)
    claras_total.update(c2)
    datos = json.load(open(a.datos, encoding='utf-8'))
    dec = json.load(open(a.decisiones, encoding='utf-8'))
    mocks = open(os.path.join(AQUI, 'mockups.js'), encoding='utf-8').read()
    plantilla = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()

    # arte: el que usan los pedazos capturados y el que piden las maquetas (decisiones.json: «arte»)
    claves = sorted(set(datos['usadas']) | set(dec.get('arte', [])))
    anchos = {'wallet': 720, 'piggy': 720, 'jarL1': 460, 'jarLid': 460, 'jarE': 460, 'jarF': 460}
    imgs, pesos = arte(webp, claves, anchos)
    # las capturas de la v7.60 («Así está hoy»); si una no tiene versión de noche se usa la de día
    antes = {}
    for sec in dec['secciones']:
        for it in sec.get('antes', []):
            for modo, clave in (('dia', 'day'), ('noche', 'night')):
                c = it.get(modo)
                if not c:
                    continue
                ruta = c['archivo'] if os.path.isabs(c['archivo']) else None
                for base in ([IMG] + ([a.imagenes_extra] if a.imagenes_extra else [])):
                    if os.path.exists(os.path.join(base, c['archivo'])):
                        ruta = os.path.join(base, c['archivo'])
                        break
                if ruta is None or not os.path.exists(ruta):
                    if modo == 'noche':
                        continue
                    raise SystemExit('falta la captura ' + c['archivo'])
                antes[it['id'] + '.' + clave] = captura(ruta, c.get('ancho', 300), c.get('calidad', 72), c.get('recorte'))
    D = {'dec': dec, 'datos': datos, 'art': imgs, 'antes': antes}

    tokens = (':root{' + bloque(claras_total) + '}\n'
              '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){' + bloque(oscuras) + ';color-scheme:dark}}\n'
              ':root[data-theme="dark"]{' + bloque(oscuras) + ';color-scheme:dark}\n'
              '.dev[data-mode="day"]{' + bloque(claras_total) + ';color-scheme:light}\n'
              '.dev[data-mode="night"]{' + bloque(oscuras) + ';color-scheme:dark}')
    t = plantilla
    for marca, valor in (('/*@TOKENS@*/', tokens), ('/*@APPCSS@*/', css_dev + '\n' + css_len),
                         ('/*@MOCKS@*/', mocks), ('/*@DATA@*/', json.dumps(D, ensure_ascii=False, separators=(',', ':')))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, valor.replace('</script', '<\\/script') if marca in ('/*@MOCKS@*/', '/*@DATA@*/') else valor)
    t = ascii_seguro(t)
    assert all(ord(c) < 128 for c in t)
    assert 'const WEBP' not in t
    os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
    open(a.salida, 'w', encoding='utf-8').write(t)
    n = os.path.getsize(a.salida)
    print('%s: %d bytes (%.2f MiB). Arte: %s. Capturas: %s' % (a.salida, n, n / 1048576, {k: v // 1024 for k, v in pesos.items()}, {k: v['peso'] // 1024 for k, v in antes.items()}))


if __name__ == '__main__':
    main()
