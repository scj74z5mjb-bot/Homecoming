#!/usr/bin/env python3
# Arma la página «Preguntas de la maqueta O» (un solo HTML para el visor).
#   SP=... python build.py [SALIDA.html]      (por defecto $SP/preguntas-O/index.html)
# Lee las capturas de $SP/preguntas-O/img/*.webp (las saca capturar.py de la maqueta O, solo lectura).
# La salida queda en ASCII puro (entidades en el HTML, \uXXXX en el JS).
import os, sys, re, json, base64, html
sys.dont_write_bytecode = True
SP = os.environ['SP']
IMG = f'{SP}/preguntas-O/img'
AQUI = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(f'{SP}/preguntas-O/medidas.json'))
o2 = M['o2']
def mon(n): return '₡{:,}'.format(int(n))

# --------------------------------------------------------------- las preguntas
Q = [
 dict(n=1, t='«faltan ₡600,000 · ago 2027» en la cajita «Siguiente paso»',
  ctx='Tu plata, Ahorro de emergencia. Elegiste «una línea», pero con dos cajitas y letra de 14 px no cabe.',
  ops=[
   dict(c='a', nom='Dos renglones, sin punto', rec=True, img='o1a', d='Como está ahora. La fecha se sigue viendo y no cambia el diseño.'),
   dict(c='b', nom='Solo «faltan ₡600,000»', img='o1b', d='La fecha va dentro de la hoja «Siguiente paso», como decía el informe.'),
   dict(c='c', nom='Las cajitas una debajo de la otra', img='o1c', d='A lo ancho, así cabe en una línea con el «·».'),
  ]),
 dict(n=2, t='«Por semana»: qué dice y qué cuenta hace',
  ctx='Hoy la hoja dice «Lo que te queda, repartido en las semanas hasta que te paguen» y al lado está la cajita «19 días».',
  box=('<b>La cuenta de verdad (leída en el código, <code>weekAmount</code>):</b> '
       'lo que te queda en el mes, entre los días que hay de un pago al siguiente, redondeado hacia abajo; eso por 7; y el resultado, redondeado hacia abajo al millar (al dólar entero si usás dólares).'
       f'<br><b>Con el ejemplo base:</b> {mon(o2["free"])} ÷ {o2["cycleDays"]} días = {mon(o2["perDay"])} por día. × 7 = {mon(o2["raw"])}. Hacia abajo al millar: unos {mon(o2["week"])}.'
       f'<br><b>Los {o2["daysToPay"]} días de la cajita no entran en la cuenta.</b> Los {o2["cycleDays"]} son los días entre el último día de pago ({o2["payday"]} de setiembre) y el siguiente ({o2["payday"]} de octubre); en otros meses son 28 a 31.'),
  ops=[
   dict(c='a', nom='Dejarlo como está', img='o2a', d='La hoja sigue diciendo «hasta que te paguen», aunque la cuenta no usa esos días.'),
   dict(c='b', nom='Que el texto diga lo que hace la cuenta', rec=True, img='o2b', d='La hoja muestra la cuenta con los números. No cambia la matemática.',
        txt=('Texto nuevo, español: «Lo que te queda en el mes, repartido entre los días de un pago al siguiente y multiplicado por 7.» Filas: «Lo que te queda», «Entre {días} días, de un pago al siguiente» ({por día} por día), «Por 7 días», «Redondeado hacia abajo» (unos {semana}).',
             'English: “What you have left this month, split over the days from one payday to the next, times 7.” Rows: “What you have left”, “Over {days} days, payday to payday” ({per day} a day), “For 7 days”, “Rounded down” (about {week}).')),
   dict(c='c', nom='Que la cuenta sea de verdad «hasta que te paguen»', img='o2c', tag='Cambia la matemática: primero va al spec',
        d=f'Se divide entre los {M["o2c"]["days"]} días de la cajita y da unos {mon(M["o2c"]["week"])} por semana (hoy: {mon(o2["week"])}).',
        nota='Ojo: «lo que te queda» es el del mes entero, no lo que hay hoy; por eso sube tanto.'),
  ], extra_img=('o2-cajitas', 'Así se ven hoy las dos cajitas en Tu plata (la hoja es la de abajo, en cada opción).')),
 dict(n=3, t='Stickers en Progreso',
  ctx='Pediste «que se puedan mover los stickers en carrusel». No existía; se construyó con los 26 y quedan de %d px a 390.' % round(M['o_slot']),
  box='Ojo con lo que vas a ver: la diferencia de tamaño es de %d px contra %d px, así que a simple vista a, b y c se parecen mucho. Lo que cambia de verdad es si hay carrusel (a y c) o no (b).' % (round(M['o_slot']), round(M['n_slot'])),
  ops=[
   dict(c='a', nom='Carrusel con los 26, como está', img='o3a', d='Stickers de %d px; se ve más del cuarto.' % round(M['o_slot'])),
   dict(c='b', nom='Los tres de siempre, grandes, sin carrusel', img='o3b', tag='Quita el carrusel que pediste', d='Como en la maqueta N: %d px, sin moverlos.' % round(M['n_slot'])),
   dict(c='c', nom='Carrusel con el tamaño de antes', rec=True, img='o3c', d='Respeta el carrusel que pediste sin achicarlos: %d px, como en N, con un pedacito del cuarto asomado (unos 13 px). El recuadro de la captura lo marca.' % round(M['o3c_slot'])),
  ]),
 dict(n=4, t='«Por pagar» en «Ahorro de emergencia», en Tu mes',
  ctx='Se ve con el ejemplo «Ejemplo que no alcanza». Se lee raro: el ahorro no se paga, se aparta.',
  ops=[
   dict(c='a', nom='«Por pagar», como está', img='o4a', d='La fila dice «Por pagar» cuando no apartaste.'),
   dict(c='b', nom='Sin estado: la bajada de antes', img='o4b', tag='Deshace lo que elegiste en 2c', d='Dice «En otra cuenta o en un bolsillo de tu banco».'),
   dict(c='c', nom='«Por apartar»', rec=True, img='o4c', d='Dice lo que falta con la palabra correcta.', nota='Texto nuevo. Inglés: «To set aside». Ojo: vuelve a usar «apartar»; pediste cambiar el título «Apartá tu ahorro de emergencia» por solo «Ahorro de emergencia», y esto es el estado de la fila, no el título.'),
  ], after='«Lo básico» y «Gastos del año» siguen sin estado porque la app no anota nada que lo dé.'),
 dict(n=5, t='Tu frase: «mucho espacio arribita del monto principal»',
  ctx='En 4b dijiste: «ese siguiente paso y los 2,4M se ven muy abajo, mucho espacio arribita del monto principal». Se arregló el espacio dentro de las cajitas. ¿Hablabas de eso o del espacio arriba de ₡1,800,000? Esta no tiene recomendada: solo vos lo sabés.',
  ops=[
   dict(c='a', nom='Dentro de las cajitas', img='o5a', d='Ya está arreglado. El recuadro marca el espacio de arriba en la cajita «Siguiente paso».'),
   dict(c='b', nom='Arriba de ₡1,800,000', img='o5b', d='El recuadro marca todo lo que hay entre el borde de arriba de la tarjeta y el monto.'),
  ]),
 dict(n=6, t='«Lo de más, al mes»: otra frase',
  ctx='Está en la hoja «Cuánto pago al mes» (Deudas, «Cambiar mi pago»). Dijiste: «cambiar la frase de lo de más, al mes a algo como lo de más, al interés o al plan». No la cambié en la maqueta: elegí vos. El texto de cada opción está puesto solo en su captura.',
  box=('<b>Lo que hace ese dinero (leído en el código):</b> es lo que pagás por encima de los mínimos. El motor lo manda a una sola deuda, la primera del orden que elegiste, y le baja el saldo; '
       'los intereses de esa deuda ya los cubre el mínimo. Así que no va «al interés»: baja la deuda y, por eso, después se paga menos interés.'),
  ops=[
   dict(c='a', nom='«Lo de más, al interés»', img='o6a', d='Como lo dijiste. Suena bien, pero no es exacto: ese dinero baja el saldo de una deuda; no paga intereses.',
        txt=('Texto nuevo, español: «Lo de más, al interés».', 'English: “Extra, toward interest”.')),
   dict(c='b', nom='«Lo de más, al plan»', img='o6b', d='Es cierto (va a donde manda tu plan) y es corto, pero no dice a qué: a tus deudas.',
        txt=('Texto nuevo, español: «Lo de más, al plan».', 'English: “Extra, to the plan”.')),
   dict(c='c', nom='«Lo de más, a tus deudas»', rec=True, img='o6c', d='Recomendada: dice lo que hace ese dinero, que baja el saldo de tus deudas empezando por la primera de tu orden. Corta y se entiende sin saber qué es un plan.',
        txt=('Texto nuevo, español: «Lo de más, a tus deudas».', 'English: “Extra, toward your debts”.')),
  ], extra_img=('o6', 'Así aparece hoy, en la hoja «Cuánto pago al mes» (inglés: «On top, a month»). Es el único lugar donde sale.')),
]

def b64(n):
    return 'data:image/webp;base64,' + base64.b64encode(open(f'{IMG}/{n}.webp', 'rb').read()).decode('ascii')

def img(n, alt):
    return f'<img class="p-shot" src="{b64(n)}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'

def op_html(q, o):
    cod = f'O{q["n"]}{o["c"]}'
    tags = ''
    if o.get('rec'): tags += ' <span class="p-tag rec">Recomendada</span>'
    if o.get('tag'): tags += f' <span class="p-tag red">{html.escape(o["tag"])}</span>'
    txt = ''
    if o.get('txt'):
        txt = '<div class="p-box"><div class="p-es">%s</div><div class="p-en">%s</div></div>' % (html.escape(o['txt'][0]), html.escape(o['txt'][1]))
    nota = f'<p class="p-nota">{html.escape(o["nota"])}</p>' if o.get('nota') else ''
    return (f'<div class="p-opt" data-q="{q["n"]}" data-c="{o["c"]}" data-on="0">'
            f'<div class="p-cap"><span class="p-code">{cod}</span><span class="p-nombre">{html.escape(o["nom"])}</span>{tags}</div>'
            f'{img(o["img"], cod + ": " + o["nom"])}<p class="p-desc">{html.escape(o["d"])}</p>{nota}{txt}'
            f'<button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {cod}</button></div>')

def q_html(q):
    s = f'<section class="p-q" aria-labelledby="q{q["n"]}"><div class="p-qh"><span class="p-qn">{q["n"]}</span><h2 id="q{q["n"]}">{html.escape(q["t"])}</h2></div>'
    s += f'<p class="p-ctx">{html.escape(q["ctx"])}</p>'
    if q.get('box'):
        s += '<div class="p-box">%s</div>' % (q['box'] if '<b>' in q['box'] else html.escape(q['box']))
    if q.get('extra_img'):
        s += '<div class="p-box">%s<p class="p-nota">%s</p></div>' % (img(q['extra_img'][0], q['extra_img'][1]), html.escape(q['extra_img'][1]))
    s += f'<div class="p-opts" role="radiogroup" aria-labelledby="q{q["n"]}">' + ''.join(op_html(q, o) for o in q['ops']) + '</div>'
    if q.get('after'): s += f'<p class="p-after">{html.escape(q["after"])}</p>'
    return s + '</section>'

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

def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else f'{SP}/preguntas-O/index.html'
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    data = {str(q['n']): [o['c'] for o in q['ops']] for q in Q}
    nombres = {f'O{q["n"]}{o["c"]}': o['nom'].replace('«', '').replace('»', '') for q in Q for o in q['ops']}
    NOMBRES = {'O1a': 'dos renglones', 'O1b': 'solo lo que falta', 'O1c': 'cajitas una debajo de la otra',
               'O2a': 'como está', 'O2b': 'texto y cuenta con números', 'O2c': 'cuenta con los días que faltan',
               'O3a': 'carrusel de 26 chico', 'O3b': 'los tres grandes', 'O3c': 'carrusel grande',
               'O4a': 'Por pagar', 'O4b': 'la bajada de antes', 'O4c': 'Por apartar',
               'O5a': 'dentro de las cajitas', 'O5b': 'arriba de ₡1,800,000',
               'O6a': 'al interés', 'O6b': 'al plan', 'O6c': 'a tus deudas'}
    assert set(NOMBRES) == set(nombres)
    for marca, v in (('<!--@QUESTIONS@-->', '\n'.join(q_html(q) for q in Q)), ('/*@DATA@*/', json.dumps(data)), ('/*@NAMES@*/', json.dumps(NOMBRES, ensure_ascii=False))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert 'const WEBP' not in t and all(ord(c) < 128 for c in t)
    open(salida, 'w', encoding='utf-8').write(t)
    print(salida, os.path.getsize(salida), 'bytes')
main()
