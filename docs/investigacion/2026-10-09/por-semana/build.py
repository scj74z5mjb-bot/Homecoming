#!/usr/bin/env python3
# Arma la página «Por semana: opciones» (un solo HTML para el visor).
#   SP=... python build.py [SALIDA.html]      (por defecto $SP/por-semana/index.html)
# Lee las capturas de $SP/por-semana/img/*.webp y los números de $SP/por-semana/medidas.json (los saca capturar.py de la maqueta O).
# Cada monto va en <span class="m" data-m="clave">: matematica.py lo recalcula desde la fórmula y compara. La salida queda en ASCII puro.
import os, sys, re, json, base64, html
sys.dont_write_bytecode = True
SP = os.environ['SP']; IMG = f'{SP}/por-semana/img'; AQUI = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(f'{SP}/por-semana/medidas.json', encoding='utf-8')); c = M['calc']; F = M['fmt']
def m(k, texto): return f'<span class="m" data-m="{k}">{html.escape(texto)}</span>'
FREE = m('free', F['free']); D = c['dias']; CI = c['ciclo']; PD = c['diaPago']
# montos que capturar.py no formateó (los de borde, el mínimo de S1b): se formatean aquí igual que money() en colones
def col(n): return '₡{:,}'.format(int(n))
F['O2c.caja'] = F['O2c.sem']
F.update({'borde.sinTope': col(c['borde']['sem']), 'borde.queda': col(c['borde']['queda']), 'borde.tope': col(c['borde']['tope']), 'S1b.minimo': col(3000)})
def bm(k, pre=''): return m(k, pre + F[k])
def caja(k):  # monto de la cajita, con «unos»
    sub = {'S1a': 'S1a.sem', 'S1b': 'S1b.cen', 'S1c': 'S1c.mil', 'S1d': 'S1d.sem', 'S2a': 'S2a.sem'}[k]
    return m(k + '.caja', 'unos ' + F[sub])
def cabe(k):
    out = []
    for w in ('320', '360', '390'):
        d = M['medidas'][k][w]
        out.append(f'<li data-cabe data-w="{w}" data-min="{d["minfs"]:g}" data-clip="{len(d["clip"])}"><b>{w} px:</b> letra más chica {d["minfs"]:g} px, {"sin cortes" if not d["clip"] else "CON CORTES"}, número a {d["numPx"]:g} px, línea chica en {d["subLineas"]} renglón{"" if d["subLineas"] == 1 else "es"}.</li>')
    return '<ul class="p-cabe">' + ''.join(out) + '</ul>'
def calc(rows): return '<div class="p-box"><ul class="p-calc">' + ''.join(f'<li><span>{a}</span><span>{v}</span></li>' for a, v in rows) + '</ul></div>'
def tx(es, en): return f'<div class="p-box"><div class="p-es">{es}</div><div class="p-en">{en}</div></div>'

S1B_MIN = bm('S1b.minimo')
OPS = {
 ('1', 'a'): dict(nom='Por semana, parejo en el mes', rec=1, imgs=('S1a-cajita', 'S1a-hoja'),
   d=f'La cuenta de hoy, con una línea chica que dice lo que hace: «del mes, parejo». La hoja muestra la cuenta con los números y avisa que si una semana gastás más, a las otras les toca menos. Cajita: {caja("S1a")}.',
   calc=[('Lo que te queda', FREE), (f'÷ {CI} días, de un pago al siguiente', bm('S1a.dia', '') + ' por día'), ('× 7', bm('S1a.raw')), ('Hacia abajo, al millar', caja('S1a'))],
   mat=('ok', 'No cambia la matemática: <code>weekAmount</code> queda igual; solo textos.'),
   nota=f'Sigue siendo un promedio del mes, no lo que tenés hoy. Es lo único que la app gratis sabe de verdad. Los {D} días de la cajita de al lado no entran en la cuenta: usa los {CI}.',
   txt=('«del mes, parejo» (línea chica). Hoja: «Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente y multiplicado por 7.» Filas: «Lo que te queda», «Entre {días} días, de un pago al siguiente», «Por 7 días», «Hacia abajo, al millar». Cierre: «Es un reparto parejo, no lo que tenés hoy. Si una semana gastás más, a las otras les toca menos. La app no ve lo que gastás.»',
        '“of the month, evenly”. Sheet: “What you have left this month, split evenly over the days from one payday to the next, times 7.” Rows: “What you have left”, “Over {days} days, payday to payday”, “For 7 days”, “Rounded down, to the thousand”. Close: “This is an even split, not what you have today. If you spend more one week, the others get less. The app can’t see what you spend.”')),
 ('1', 'b'): dict(nom='Por día, en vez de por semana', imgs=('S1b-cajita', 'S1b-hoja'),
   d=f'Misma cuenta, otra unidad, sin el «× 7»: «Por día · {caja("S1b")}», hacia abajo a la centena.',
   calc=[('Lo que te queda', FREE), (f'÷ {CI} días, de un pago al siguiente', bm('S1b.dia') + ' por día'), ('Hacia abajo, a la centena', caja('S1b'))],
   mat=('sp', 'No cambia <code>weekAmount</code> ni <code>simulate</code>, pero agrega una cuenta (el «por día» que ya existe adentro, a la centena; a la unidad en dólares): va al spec primero.'),
   nota=f'Dos costos. El spec del recibo dice «unos {bm("S1a.dia")} por día» sin redondear (6e8; no lo encontré en la maqueta O): la cajita diría {m("S1b.caja", F["S1b.cen"])} y el recibo {bm("S1a.dia")}, dos números para lo mismo. Y quita «Por semana», que ya está decidido en 6e9 B. Con menos de {S1B_MIN} de lo que te queda, la centena da cero.',
   txt=('«Por día» (rótulo), «del mes, parejo» (línea chica). Hoja: «Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.» Fila: «Hacia abajo, a la centena». Cierre: «Si un día gastás más, a los otros les toca menos.»',
        '“Per day”, “of the month, evenly”. Sheet: “What you have left this month, split evenly over the days from one payday to the next.” Row: “Rounded down, to the hundred”. Close: “If you spend more one day, the others get less.”')),
 ('1', 'c'): dict(nom='Para llegar al día de pago, si gastaste parejo', imgs=('S1c-cajita', 'S1c-hoja'),
   d=f'«Hasta el {PD} · {caja("S1c")} · si gastaste parejo». Usa los {D} días que faltan sin mentir sobre ellos: es la parte del mes que le toca a esos días.',
   calc=[('Lo que te queda', FREE), (f'÷ {CI} días = por día', bm('S1c.dia')), (f'× {D} días que faltan', bm('S1c.raw')), ('Hacia abajo, al millar', caja('S1c'))],
   mat=('sp', 'Sí cambia: cuenta nueva (<code>weekAmount</code> no se toca) y la cajita deja de ser «por semana». Al spec primero.'),
   nota=f'Riesgo: es condicional. Solo es cierto si desde el último pago gastaste parejo, y suena a plata que tenés hoy. Con los mismos {bm("S2a.G")} ya gastados del ejemplo del PRO, dice {caja("S1c")} y lo que queda de verdad es {bm("S2a.queda")}.',
   txt=(f'Rótulo «Hasta el {{día de pago}}», línea chica «si gastaste parejo». Hoja: «Lo que te tocaría tener hoy para llegar al {{día}}, si desde el último pago hubieras gastado parejo.» Cierre: «Ya pasaron {{n}} de los {{m}} días. Si gastaste más de lo parejo, tenés menos que esto; si gastaste menos, tenés más. La app no ve lo que gastás.»',
        '“Until the {payday}”, “if you spent evenly”. Sheet: “What you would have today to get to the {payday}, if you had spent evenly since your last payday.” Close: “{n} of {m} days have passed. If you spent more than evenly, you have less than this; if less, more. The app can’t see what you spend.”')),
 ('1', 'd'): dict(nom='Con lo que tenés hoy (lo anota la persona)', tags=[('sp', 'Choca con lo gratis: solo PRO')], imgs=('S1d-cajita', 'S1d-hoja'),
   d=f'La persona anota una vez cuánto le queda hoy ({bm("S1d.N")} de ejemplo) y la cajita lo reparte entre los {D} días que faltan y lo multiplica por 7. Muestra «con lo anotado hoy» y la hoja tiene «Cambiar».',
   calc=[('Lo que anotó hoy', bm('S1d.N')), (f'÷ {D} días que faltan', bm('S1d.porDia') + ' por día'), ('× 7', bm('S1d.raw')), ('Hacia abajo, al millar', caja('S1d'))],
   mat=('sp', 'Sí cambia: cuenta nueva y un dato nuevo guardado (monto y fecha) que tiene que entrar al respaldo, a «Borrar todo» y a lo que se valida cuando llega de otro teléfono. Al spec primero, con pruebas.'),
   nota='¿Choca con la regla de lo gratis (6e9 C, U1)? No rompe su letra: «Por semana» no hace falta para salir de la deuda. Pero choca con dos cosas escritas: 6e9 B («es un cálculo: la app no ve lo que gastás») y 8c (anotar lo gastado es PRO). Un número que la persona anota a mano es, en pequeño, anotar lo gastado. Por eso la marco solo PRO; es una lectura mía y la decidís vos. Otros riesgos: la persona tiene que restar bien (¿ya pagó el recibo de mañana?) y el número se vuelve viejo; propuesta mía: pasados 7 días la cajita pide el número de hoy en vez de mostrar uno viejo. Con menos de 7 días rige el tope de S2a.',
   txt=('Línea chica «con lo anotado hoy». Hoja: «Anotaste hoy», «Lo que te queda hoy, el número que anotaste vos, repartido entre los días que faltan y multiplicado por 7.», «Lo que te queda hoy (anotado el {fecha})», botón «Cambiar lo que me queda hoy», pregunta «¿Cuánto te queda hoy?».',
        '“with what you noted today”. Sheet: “You noted today”, “What you have left today, the number you noted, split over the days left and times 7.”, “What you have left today (noted on {date})”, button “Change what I have left today”, question “How much do you have left today?”')),
 ('2', 'a'): dict(nom='Hasta que te paguen, con lo gastado', rec=1, imgs=('S2a-cajita', 'S2a-hoja'),
   d=f'Lo que querías con O2c, bien calculado: (lo que te queda − lo gastado) ÷ días que faltan × 7. Con {bm("S2a.G")} gastados de ejemplo: {caja("S2a")}.',
   calc=[('Lo que te queda en el mes', FREE), ('− lo gastado que anotaste (ejemplo)', bm('S2a.G')), ('= te queda hoy', bm('S2a.queda')), (f'÷ {D} días = por día', bm('S2a.porDia')), ('× 7', bm('S2a.raw')), ('Hacia abajo, al millar', caja('S2a'))],
   mat=('sp', 'Sí cambia: cuenta nueva, y depende de 8c (el PRO que anota lo gastado), que hoy no existe en la app; en la maqueta no hay dónde anotar, el ejemplo está escrito solo en la captura. Al spec primero.'),
   nota=f'Cuatro reglas para que cuadre. 1) «Lo gastado» es solo lo que se gastó fuera de lo básico, las deudas, el ahorro y los gastos del año: eso ya está restado en «lo que te queda», y si no se cuenta dos veces. 2) Con menos de 7 días no hay «por semana»: con 3 días y {bm("borde.queda")} saldría {bm("borde.sinTope", "unos ")}, más de lo que queda; la cajita dice «Hasta el {PD}» y {bm("borde.tope", "unos ")}. 3) Si lo gastado pasa de lo que queda, sin «por semana» y con la frase sin rojo de siempre. 4) Solo es correcta si la persona anota todo lo que gasta; lo que no anota, la cajita lo da de más, por eso dice «con lo anotado».',
   txt=('Línea chica «con lo anotado». Hoja: «Te queda hoy», «Lo que te queda en el mes, menos lo que ya gastaste, repartido entre los días que faltan y multiplicado por 7.», «Lo gastado que anotaste», «Solo cuenta lo que gastaste fuera de lo básico, las deudas, el ahorro y los gastos del año, que ya están restados arriba.» Con menos de 7 días: rótulo «Hasta el {día}».',
        '“with what you logged”. Sheet: “You have left today”, “What you have left this month, minus what you already spent, split over the days left and times 7.”, “Spending you logged”, “Only counts what you spent outside basics, debts, savings and yearly costs, which are already taken out above.” Under 7 days: label “Until the {day}”.')),
 ('2', 'b'): dict(nom='Igual que la gratis (lo que elijas en S1)', imgs=None,
   d=f'La cajita del PRO usa lo que elijas en S1. No hace falta cuenta nueva. Pero el PRO anota lo gastado y no lo usaría para esto: seguiría siendo un promedio del mes. Con {bm("S2a.G")} gastados, S1a seguiría diciendo {caja("S1a")}.',
   calc=None, mat=('ok', 'No cambia la matemática ni pide texto nuevo.'), nota='Se ve como la opción que elijas en S1, sin captura propia.', txt=None),
}
Q = [
 dict(n='1', t='Versión gratis: «Por semana» sin saber lo gastado',
  ctx=f'Tu plata, cajita «Por semana»; al lado está «Hasta que te paguen · {D} días». La app gratis sabe lo que te queda en el mes y los días del período; no sabe lo gastado (6e9 B: «la app no ve lo que gastás»). Todas redondean hacia abajo.',
  box=(f'<b>La cuenta de hoy (<code>weekAmount</code>):</b> lo que te queda ÷ los días del período, de un pago al siguiente ({CI}), hacia abajo; por 7; hacia abajo al millar. {FREE} ÷ {CI} = {bm("S1a.dia")} por día; × 7 = {bm("S1a.raw")}; {caja("S1a")}. El spec ya lo dice: «nunca ÷ los días que faltan» (6e8).'),
  hoy=('hoy-cajita', 'hoy-hoja'), cod=['a', 'b', 'c', 'd']),
 dict(n='2', t='PRO: «Por semana» sabiendo lo gastado',
  ctx='El PRO que anota lo gastado (8c, decidido el 9 de octubre). Para ver la cuenta se usa un gasto de ejemplo; en la maqueta O no hay dónde anotarlo.', box=None, hoy=None, cod=['a', 'b']),
]
def b64(n): return 'data:image/webp;base64,' + base64.b64encode(open(f'{IMG}/{n}.webp', 'rb').read()).decode('ascii')
def img(n, alt): return f'<img class="p-shot" src="{b64(n)}" alt="{html.escape(alt)}" decoding="async">'
def op_html(q, cc):
    o = OPS[(q['n'], cc)]; cod = f'S{q["n"]}{cc}'
    tags = (' <span class="p-tag rec">Recomendada</span>' if o.get('rec') else '') + ''.join(f' <span class="p-tag {k}">{html.escape(v)}</span>' for k, v in o.get('tags', []))
    s = f'<div class="p-opt" data-q="{q["n"]}" data-c="{cc}" data-on="0"><div class="p-cap"><span class="p-code">{cod}</span><span class="p-nombre">{html.escape(o["nom"])}</span>{tags}</div>'
    if o['imgs']: s += '<div class="p-shots">' + img(o['imgs'][0], cod + ': la cajita') + img(o['imgs'][1], cod + ': la hoja') + '</div>'
    s += f'<p class="p-desc">{o["d"]}</p>'
    if o['calc']: s += '<p class="p-h">La cuenta</p>' + calc(o['calc'])
    k, tt = o['mat']; s += f'<p class="p-h">Matemática del motor</p><p class="p-desc"><span class="p-tag {k}">{"No cambia" if k == "ok" else "Va al spec primero"}</span> {tt}</p>'
    s += f'<p class="p-nota">{o["nota"]}</p>'
    if o['txt']: s += '<p class="p-h">Texto nuevo</p>' + tx(*[html.escape(x).replace('{', '{') for x in o['txt']])
    if o['imgs']: s += '<p class="p-h">¿Cabe en la cajita?</p>' + cabe(cod[:2] + cod[2])
    return s + f'<button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {cod}</button></div>'
def q_html(q):
    s = f'<section class="p-q" aria-labelledby="q{q["n"]}"><div class="p-qh"><span class="p-qn">{q["n"]}</span><h2 id="q{q["n"]}">{q["t"]}</h2></div><p class="p-ctx">{q["ctx"]}</p>'
    if q['box']: s += f'<div class="p-box"><p>{q["box"]}</p></div>'
    if q['hoy']: s += '<div class="p-box"><div class="p-pair">' + img(q['hoy'][0], 'Así se ve hoy: la cajita') + img(q['hoy'][1], 'Así se ve hoy: la hoja') + '</div><p class="p-nota">Así se ve hoy la cajita y su hoja (390 px, de día).</p></div>'
    return s + f'<div class="p-opts" role="radiogroup" aria-labelledby="q{q["n"]}">' + ''.join(op_html(q, cc) for cc in q['cod']) + '</div></section>'
WHY = (f'<p class="p-why"><b>Por qué O2c no cuadra.</b> «Lo que te queda» ({FREE}) es lo del mes entero, no lo de hoy, y la app gratis no sabe cuánto ya se gastó: dividirlo entre los {D} días que faltan es suponer que no se gastó nada. Con {bm("S2a.G")} ya gastados diría {bm("O2c.caja", "unos ")} por semana; eso son {bm("O2c.promete")} para los {D} días y lo que de verdad queda son {bm("S2a.queda")}, que alcanza para {caja("S2a")} por semana.</p>'
       '<p class="p-why"><b>Qué decidís acá.</b> S1: cómo mostrar «Por semana» en la versión gratis, que no ve lo gastado. S2: cómo mostrarlo en el PRO, que anota lo gastado (8c).</p>')
NOMBRES = {'S1a': 'parejo en el mes', 'S1b': 'por día', 'S1c': 'hasta el día de pago, si gastaste parejo', 'S1d': 'con lo que anota la persona hoy', 'S2a': 'con lo gastado', 'S2b': 'igual que la gratis'}
def ascii_seguro(h):
    def u(ch):
        o = ord(ch)
        if o < 0x10000: return '\\u%04x' % o
        o -= 0x10000; return '\\u%04x\\u%04x' % (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF))
    out = []
    for parte in re.split(r'(<script>.*?</script>)', h, flags=re.S):
        out.append(''.join(ch if ord(ch) < 128 else u(ch) for ch in parte) if parte.startswith('<script>') else ''.join(ch if ord(ch) < 128 else '&#%d;' % ord(ch) for ch in parte))
    return ''.join(out)
def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else f'{SP}/por-semana/index.html'
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    data = {q['n']: q['cod'] for q in Q}
    for marca, v in (('<!--@QUESTIONS@-->', '\n'.join(q_html(q) for q in Q)), ('<!--@WHY@-->', WHY), ('/*@DATA@*/', json.dumps(data)), ('/*@NAMES@*/', json.dumps(NOMBRES, ensure_ascii=False))):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert 'const WEBP' not in t and all(ord(ch) < 128 for ch in t)
    open(salida, 'w', encoding='utf-8').write(t); print(salida, os.path.getsize(salida), 'bytes')
main()
