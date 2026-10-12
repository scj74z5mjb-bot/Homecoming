#!/usr/bin/env python3
# Arma la página «Hoja del ingreso» (un solo HTML para el visor, con las capturas adentro en base64).
#   SP=... python build.py [SALIDA.html]      (por defecto $SP/ingreso/pagina/index.html)
#   SP=... python build.py --imagenes-aparte  (escribe $SP/ingreso/pagina-aparte/index.html con las capturas como archivos: imagenes/ing-*.jpg, copiadas al lado)
# Lee: imagenes/ing-*.jpg (las saca guiones/capturas.py), conteo.json (lo escribe guiones/medir.py --solo=menos)
# y los textos nuevos del diccionario de $SP/ingreso/maq-Oing/index.sinwebp.html (la copia sin la línea WEBP).
# La salida queda en ASCII puro (entidades en el HTML, \uXXXX en el JS), como las páginas de preguntas de antes.
import os, sys, re, json, base64, html, shutil
from PIL import Image
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
SP = os.environ['SP']; ING = f'{SP}/ingreso'
IMG = f'{AQUI}/imagenes'
H = html.escape
C = json.load(open(f'{AQUI}/conteo.json', encoding='utf-8'))

# ---------------------------------------------------------------- textos nuevos, leídos de la copia
SRC = open(f'{ING}/maq-Oing/index.sinwebp.html', encoding='utf-8').read()
assert 'const WEBP=' not in SRC
pares = re.findall(r'\b(ing_\w+):"([^"]*)"', SRC)
ES = dict(pares[:len(pares) // 2]); EN = dict(pares[len(pares) // 2:])
assert list(ES) == list(EN) and len(ES) == 10, (list(ES), list(EN))
USA = {'a': list(ES), 'b': [k for k in ES if k != 'ing_month'], 'c': list(ES)}

APARTE = '--imagenes-aparte' in sys.argv; USADAS = []   # con --imagenes-aparte, la captura va como archivo relativo (sin barra inicial)
def b64(n):
    if APARTE: USADAS.append(f'{n}.jpg'); return f'imagenes/{n}.jpg'
    return 'data:image/jpeg;base64,' + base64.b64encode(open(f'{IMG}/{n}.jpg', 'rb').read()).decode('ascii')
def fig(n, cap, alt=None): return f'<figure class="p-fig"><img class="p-shot" src="{b64(n)}" alt="{H(alt or cap)}" decoding="async"><figcaption>{H(cap)}</figcaption></figure>'
def mas(titulo, cuerpo, cls=''): return f'<details class="p-mas{cls}"><summary>{titulo}</summary><div class="p-in">{cuerpo}</div></details>'
def alto(n): return Image.open(f'{IMG}/{n}.jpg').height // 2   # alto de la hoja a 390, en px (las capturas son a 2×)
def cuenta(k):
    x = C[f'es/{k}']; h = C['es/hoy']
    return f'<b>{x["chars"]}</b> caracteres y <b>{x["words"]}</b> palabras (hoy: {h["chars"]} y {h["words"]})'

# ---------------------------------------------------------------- las opciones
OPS = [
 dict(c='a', nom='Cajitas y «Cambiar»', corto='cajitas y Cambiar', rec=True, toque=('ing-a-toque', 'Al tocar «Cambiar»: los cuatro campos juntos'),
      d=['Arriba, cuatro cajitas: lo que te llega cada mes, el día de pago, el aguinaldo y el salario escolar.',
         'Un solo «Cambiar» abre los cuatro campos. Al guardar, vuelve a las cajitas.',
         'La sugerencia del aguinaldo, en tres filas, se ve sin tocar nada.'],
      extra=None),
 dict(c='b', nom='Monto grande y cajitas', corto='monto grande y cajitas', toque=('ing-b-toque', 'Al tocar «Aguinaldo ›»: su hoja chica, encima'),
      d=['El monto se cambia ahí mismo, en grande, como en «Ya pagué».',
         'Día de pago, aguinaldo y salario escolar son cajitas con «›»: cada una abre su hoja chica y vuelve.',
         'La sugerencia del aguinaldo pasa a la hoja del aguinaldo.'],
      extra='b-agui'),
 dict(c='c', nom='Filas con «›»', corto='filas', toque=('ing-c-toque', 'Al tocar «Aguinaldo ›»: la misma hoja chica que en B'),
      d=['Cuatro filas, como en Ajustes: el dato a la izquierda y el monto a la derecha.',
         'Cada fila abre su hoja chica; en la lista no se escribe nada.',
         'Es corta, pero son filas, no cajitas.'],
      extra='c-agui'),
]
def textos(c):
    li = ''.join(f'<li><span>{H(ES[k])}</span><span class="en">{H(EN[k])}</span><code>{k}</code></li>' for k in USA[c])
    return mas(f'<span class="p-sumt"><span class="p-tag nuevo">{len(USA[c])} frases nuevas</span> las aprobás vos</span>', f'<ul class="p-tx">{li}</ul>')
def op_html(o):
    n = o['c'].upper()
    tag = ' <span class="p-tag rec">Recomendada</span>' if o.get('rec') else ''
    ct = cuenta(o['c'])
    if o['extra']: ct += f'. La hoja del aguinaldo, aparte: {C["es/" + o["extra"]]["chars"]} y {C["es/" + o["extra"]]["words"]}'
    return (f'<div class="p-opt" data-q="IN" data-c="{o["c"]}" data-n="{n}" data-on="0">'
            f'<div class="p-cap"><span class="p-code">{n}</span><span class="p-nombre">{H(o["nom"])}</span>{tag}</div>'
            + fig(f'ing-{o["c"]}-dia', 'De día, a 390 px', f'{n}: {o["nom"]}, de día')
            + mas('De noche', fig(f'ing-{o["c"]}-noche', 'De noche, a 390 px', f'{n}: {o["nom"]}, de noche'))
            + mas(H(o['toque'][1].split(':')[0]), fig(o['toque'][0], o['toque'][1]))
            + '<ul class="p-desc">' + ''.join(f'<li>{H(x)}</li>' for x in o['d']) + '</ul>'
            + f'<p class="p-cuenta">{ct}.</p><p class="p-cuenta p-alto">Alto de la hoja a 390: <b>{alto("ing-" + o["c"] + "-dia")}</b> px (hoy {alto("ing-hoy-dia")}).</p>' + textos(o['c'])
            + f'<button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {n}</button>'
            + f'<div class="p-resp"><label class="p-lab" for="n-{n}">Tu comentario sobre {n} (opcional)</label><textarea class="p-nt" id="n-{n}" data-n="{n}" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div></div>')

# Textos que salen de la hoja (las tres variantes los quitan): son del spec, los aprueba él
SAL = [
 dict(c='a', nom='Que salgan los dos', corto='salen los dos', btn='que salgan', rec=True, d='Mes flojo y negocio siguen en la bienvenida; «Para vos» queda en la sugerencia.'),
 dict(c='b', nom='Que se queden los dos', corto='se quedan los dos', btn='que se queden', d='Vuelven a la hoja que elegiste: mes flojo y negocio debajo del monto; la de diciembre debajo de la sugerencia.'),
 dict(c='c', nom='Que se quede solo el de diciembre', corto='solo se queda el de diciembre', btn='solo el de diciembre', d='Mes flojo y negocio salen (siguen en la bienvenida); la de diciembre vuelve debajo de la sugerencia.'),
]
def sal_op(o):
    tag = ' <span class="p-tag rec">Recomendada</span>' if o.get('rec') else ''
    return (f'<div class="p-opt" data-q="SAL" data-c="{o["c"]}" data-n="{H(o["btn"])}" data-on="0"><div class="p-cap"><span class="p-nombre">{H(o["nom"])}</span>{tag}</div>'
            f'<p class="p-desc">{H(o["d"])}</p><button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {H(o["btn"])}</button></div>')

def construir():
    h = C['es/hoy']
    b = ('<section class="p-q" aria-labelledby="q0"><div class="p-qh"><span class="p-qn">0</span><h2 id="q0">Así está hoy</h2></div>'
         '<div class="p-hoy"><div class="p-fig">' + fig('ing-hoy-dia', f'Como está: {h["chars"]} caracteres y {h["words"]} palabras', 'La hoja de hoy, de día')
         + mas('De noche', fig('ing-hoy-noche', 'Como está, de noche', 'La hoja de hoy, de noche')) + '</div>'
         '<div class="p-box"><b>Lo que cambia en las tres</b><ul>'
         '<li>Entra el día de pago (hoy se cambia aparte, en Ajustes).</li>'
         '<li>De la ayuda del monto queda una sola línea: «Si te pagan por quincena, sumá las dos.» Lo que sale lo decidís en la pregunta 2.</li>'
         '<li>La sugerencia del aguinaldo pasa de una frase a tres filas («A tu ahorro», «A Tarjeta BAC», «Para vos») con los mismos montos.</li>'
         '<li>«Llega a más tardar el 20 de diciembre. Poné el monto que ya sabés.» sale de A (la cajita dice «llega en diciembre») y queda en la hoja del aguinaldo de B y C.</li>'
         '<li>La cuenta no cambia: los mismos campos, guardados igual. Las capturas son del ejemplo base con un aguinaldo de ₡650,000 anotado.</li>'
         '</ul></div></div></section>')
    b += ('<section class="p-q" aria-labelledby="q1"><div class="p-qh"><span class="p-qn">1</span><h2 id="q1">¿Cuál hoja querés?</h2></div>'
          '<p class="p-rec"><b>Recomiendo A:</b> es el arreglo que ya aprobaste en «Sus datos» del gasto del año (cajitas celestes con «Cambiar»), deja el 2 × 2 y es la única donde la sugerencia del aguinaldo se ve sin tocar nada. Lo que cuesta: un toque más para cambiar el monto, y es la que más texto deja de las tres.</p>'
          '<div class="p-opts" role="radiogroup" aria-labelledby="q1">' + ''.join(op_html(o) for o in OPS) + '</div></section>')
    b += ('<section class="p-q" aria-labelledby="q2"><div class="p-qh"><span class="p-qn">2</span><h2 id="q2">Textos que salen de la hoja: los aprobás vos</h2></div>'
          '<p class="p-ctx">Las tres opciones los quitan. Son del spec: si salen, el spec cambia antes que el código.</p>'
          '<div class="p-box"><b>«Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»</b>'
          '<p>Spec, línea 513, la guía de la beta para quien cobra irregular: «en la pregunta del salario, «Si te pagan por quincena, sumá las dos. Si lo que te entra cambia, poné lo de un mes flojo. Si tenés negocio, poné lo que sacás para la casa.»».</p>'
          '<p>Siguen en la bienvenida, más cortos: «Quincena: sumá las dos. Si cambia, poné un mes flojo.» (<code>ob_h3note</code>) y «Salario, pensión, alquileres o tu negocio.» (<code>ob_h3hint</code>).</p></div>'
          '<div class="p-box"><b>«Diciembre también es para vivir.»</b>'
          '<p>Spec, línea 554, «La app sugiere, no ordena»: «el aguinaldo dice «Con {amount}, te sugiero: {fund} a tu ahorro, {debt} a {name} y {you} para vos. Diciembre también es para vivir.»».</p>'
          '<p>No está en otra parte de la app.</p></div>'
          '<p class="p-rec"><b>Recomiendo que salgan:</b> mes flojo y negocio ya están en la bienvenida, y «Para vos» dice lo de diciembre con el monto.</p>'
          '<div class="p-opts" role="radiogroup" aria-labelledby="q2">' + ''.join(sal_op(o) for o in SAL) + '</div>'
          '<div class="p-resp"><label class="p-lab" for="n-SAL">Tu comentario sobre estos textos (opcional)</label><textarea class="p-nt" id="n-SAL" data-n="SAL" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div></section>')
    b += ('<p class="p-nota">No comprobado en: iPhone, Safari de iOS ni el visor de claude.ai. Las capturas son de Chromium a 390 px, con el reloj fijo en el 5 de octubre de 2026.</p>')
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    data = {'IN': [o['c'] for o in OPS], 'SAL': [o['c'] for o in SAL]}
    nombres = {**{'IN' + o['c']: o['corto'] for o in OPS}, **{'SAL' + o['c']: o['corto'] for o in SAL}}
    notas = [['IN', 'IN', 'Hoja del ingreso'], ['A', '', 'A'], ['B', '', 'B'], ['C', '', 'C'], ['SAL', 'SAL', 'Textos que salen']]
    for marca, v in (('<!--@CUERPO@-->', b), ('/*@DATA@*/', json.dumps(data)), ('/*@NOMBRES@*/', json.dumps(nombres, ensure_ascii=False)), ('/*@NOTAS@*/', json.dumps(notas, ensure_ascii=False))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert 'const WEBP' not in t and all(ord(c) < 128 for c in t) and '(?<' not in t
    return t

def ascii_seguro(h):
    def u(c):
        o = ord(c)
        if o < 0x10000: return '\\u%04x' % o
        o -= 0x10000
        return '\\u%04x\\u%04x' % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF))
    out = []
    for parte in re.split(r'(<script>.*?</script>)', h, flags=re.S):
        out.append(''.join(c if ord(c) < 128 else u(c) for c in parte) if parte.startswith('<script>') else ''.join(c if ord(c) < 128 else '&#%d;' % ord(c) for c in parte))
    return ''.join(out)

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    salida = args[0] if args else f'{ING}/pagina-aparte/index.html' if APARTE else f'{ING}/pagina/index.html'
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    open(salida, 'w', encoding='utf-8').write(construir())
    print(salida, os.path.getsize(salida), 'bytes')
    if APARTE:
        dst = os.path.join(os.path.dirname(salida), 'imagenes')
        if os.path.isdir(dst): shutil.rmtree(dst)   # solo las que la página usa
        os.makedirs(dst)
        for n in sorted(set(USADAS)):
            shutil.copy(f'{IMG}/{n}', f'{dst}/{n}'); print(' imagenes/' + n, os.path.getsize(f'{dst}/{n}'), 'bytes')
