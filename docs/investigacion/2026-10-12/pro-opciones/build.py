#!/usr/bin/env python3
# Arma la página «El PRO, en opciones»: index.html (menos de 200 KB, ASCII puro) e img/ con las capturas como archivos aparte.
#   python3 build.py [CARPETA]      (por defecto <scratchpad>/pro-op/pagina)
# Lee: imagenes/*.jpg (las saca guiones/capturas.py), salidas/pf-alto.json (guiones/pf-alto.py), salidas/pf6-mate.json (guiones/pf6-mate.py)
# y los textos nuevos del diccionario de maq-PF/index.sinwebp.html (la copia sin la línea WEBP).
import os, sys, re, json, html, shutil
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
SP = os.environ.get('PROOP') or ('/tmp/claude-0/-home-user-Homecoming/21817c03-12c2-5ba5-803a-2edb769f21bb/scratchpad/pro-op' if not os.path.isdir(os.path.join(AQUI, 'maq-PF')) else AQUI)
IMG = os.environ.get('IMG') or (os.path.join(AQUI, 'imagenes') if os.path.isdir(os.path.join(AQUI, 'imagenes')) else f'{SP}/imagenes')
H = html.escape
SRC = open(f'{SP}/maq-PF/index.sinwebp.html', encoding='utf-8').read()
assert 'const WEBP=' not in SRC
pares = re.findall(r'\b((?:pf|pay_int)_\w+):"((?:[^"\\]|\\.)*)"', SRC)
ES = dict(pares[:len(pares) // 2]); EN = dict(pares[len(pares) // 2:])
assert list(ES) == list(EN) and len(ES) == 39, (len(ES), len(EN))
ALTO = json.load(open(f'{SP}/salidas/pf-alto.json', encoding='utf-8'))
M6 = json.load(open(f'{SP}/salidas/pf6-mate.json', encoding='utf-8'))
N6 = len(M6['PF'])
USADAS = []
def src(n): USADAS.append(f'{n}.jpg'); return f'img/{n}.jpg'
def fig(n, cap, alt=None): return f'<figure class="p-fig"><img class="p-shot" src="{src(n)}" alt="{H(alt or cap)}" decoding="async"><figcaption>{H(cap)}</figcaption></figure>'
def mas(titulo, cuerpo): return f'<details class="p-mas"><summary><span class="p-sumt">{titulo}</span></summary><div class="p-in">{cuerpo}</div></details>'
def noche(*pares): return mas('De noche', ''.join(fig(n + '-noche', c + ', de noche') for n, c in pares))
def textos(claves, nota=''):
    if not claves: return f'<p class="p-cuenta">{H(nota or "Sin textos nuevos.")}</p>'
    li = ''.join(f'<li><span>{H(ES[k])}</span><span class="en">{H(EN[k])}</span><code>{k}</code></li>' for k in claves)
    return mas(f'<span class="p-tag nuevo">{len(claves)} {"frase nueva" if len(claves) == 1 else "frases nuevas"}</span> las aprobás vos', (f'<p class="p-nota">{H(nota)}</p>' if nota else '') + f'<ul class="p-tx">{li}</ul>')
def opcion(q, c, nombre, figs, puntos, claves, rec=False, extra='', tags=(), nota_tx=''):
    C = c.upper()
    t = ' <span class="p-tag rec">Recomendada</span>' if rec else ''
    t += ''.join(f' <span class="p-tag ojo">{H(x)}</span>' for x in tags)
    return (f'<div class="p-opt" data-q="{q}" data-c="{c}" data-on="0"><div class="p-cap"><span class="p-code">{C}</span><span class="p-nombre">{H(nombre)}</span>{t}</div>'
            + figs + '<ul class="p-desc">' + ''.join(f'<li>{x}</li>' for x in puntos) + '</ul>' + extra + textos(claves, nota_tx)
            + f'<button type="button" class="p-pick" role="radio" aria-checked="false">Elijo {C}</button>'
            + f'<div class="p-resp"><label class="p-lab" for="n-{q}-{c}">Tu comentario sobre {C} (opcional)</label><textarea class="p-nt" id="n-{q}-{c}" data-n="{q}-{c}" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div></div>')
def seccion(q, num, titulo, dijo, cuerpo):
    return f'<section class="p-q" id="{q}" aria-labelledby="h-{q}"><div class="p-qh"><span class="p-qn">{num}</span><h2 id="h-{q}">{H(titulo)}</h2></div>' + ''.join(f'<p class="p-dijo">«{H(d)}»</p>' for d in dijo) + cuerpo + '</section>'
def grupo(q, rec, ops): return f'<p class="p-rec">{rec}</p><div class="p-opts" role="radiogroup" aria-label="{q}">' + ''.join(ops) + '</div>'
M = lambda n: f'{n:,}'
alto = {k: v['con_areas']['H'] for k, v in ALTO.items()}
pant = {k: v['pantallas'] for k, v in ALTO.items()}

def construir():
    b = ''
    # ---------------------------------------------------------------- PF1
    comun1 = ('<div class="p-comun"><div class="p-box"><b>En las tres, la misma hoja</b><ul>'
              '<li>«Presupuesto PRO», tres líneas de lo que trae y el precio en caja punteada («por definir»).</li>'
              '<li>«Activar el PRO» y «Ahora no» del mismo tamaño, peso y color. Nada marcado de antemano.</li>'
              '<li>Con el PRO encendido, la entrada dice «Activo» y la hoja trae «Apagar el PRO».</li>'
              '<li>La puerta de «Lo básico» (11b, la que elegiste el 9 oct) sigue y abre esta misma hoja.</li>'
              '<li>En la maqueta, «Activar el PRO» lo prende. Cobrar espera al abogado.</li></ul></div>'
              + '<div class="p-shots">' + fig('pf1-hoja-dia', 'La hoja, sin el PRO') + noche(('pf1-hoja', 'La hoja, sin el PRO'))
              + mas('Con el PRO encendido', fig('pf1-on-dia', 'La hoja, con el PRO') + fig('pf1-on-ajustes-dia', 'Ajustes, con el PRO') + fig('pf1-on-plata-dia', 'Final de Tu plata, con el PRO')) + '</div></div>')
    o1 = [
     opcion('PF1', 'a', 'Ajustes y Tu plata', '<div class="p-shots">' + fig('pf1-ajustes-dia', 'Ajustes, de «Cómo se ve» para abajo, de día, a 390 px') + fig('pf1-plata-dia', 'Final de Tu plata, de día') + '</div>' + noche(('pf1-ajustes', 'Ajustes, abajo'), ('pf1-plata', 'Final de Tu plata')),
            ['En Ajustes, la fila «Presupuesto PRO ›» (como 11a).', 'Al final de Tu plata, «Anotá lo que gastás · PRO ›», antes de «¿Cómo funciona esta pantalla?».', 'Con el PRO encendido, las dos dicen «Activo».'],
            ['pf_row', 'pf_tag', 'pf_active', 'pf_on', 'pf_off'], rec=True),
     opcion('PF1', 'b', 'Solo Ajustes', '<div class="p-shots">' + fig('pf1-ajustes-dia', 'Ajustes, de «Cómo se ve» para abajo, de día, a 390 px') + '</div>' + noche(('pf1-ajustes', 'Ajustes, abajo')),
            ['Solo la fila «Presupuesto PRO ›» en Ajustes.', 'Tu plata queda sin fila del PRO.', 'Con el PRO encendido, la fila dice «Activo».'],
            ['pf_active', 'pf_on', 'pf_off']),
     opcion('PF1', 'c', 'Solo Tu plata', '<div class="p-shots">' + fig('pf1-plata-dia', 'Final de Tu plata, de día, a 390 px') + '</div>' + noche(('pf1-plata', 'Final de Tu plata')),
            ['Solo la fila al final de Tu plata: «Anotá lo que gastás · PRO ›».', 'Ajustes queda sin fila del PRO.', 'Con el PRO encendido, la fila dice «Presupuesto PRO · Activo».'],
            ['pf_row', 'pf_tag', 'pf_active', 'pf_on', 'pf_off']),
    ]
    b += seccion('PF1', 'PF1', 'Entrada al PRO', ['no veo ni siquiera una opción que diga que esto activa el pro y que me salga el pop up o la ventana de pro'],
                 comun1 + grupo('PF1', '<b>Recomiendo A:</b> está donde se usa (Tu plata) y donde se busca un ajuste. B es la más limpia y la que menos gente encuentra. C no deja nada en Ajustes para apagarlo.', o1))
    # ---------------------------------------------------------------- PF2
    comun2 = ('<div class="p-box"><b>Hoy, en la app web:</b> pegás lo del banco (el aviso o el mensaje que te llega). <b>Meta flexible:</b> que llegue solo (atajo del iPhone, app nativa). El campo «Gasto de hoy» sale en todas.'
              '<ul><li>Grupos para tocar: Comida, Pasajes o gasolina, Recibos y Gustitos (nombres de 8b). Sin tocar, queda «Sin grupo». Para la cuenta, los tres primeros salen de lo básico; Gustitos y «Sin grupo», de lo que te queda. Los nombres son de 8b; elegirlos para esta maqueta fue cosa mía.</li>'
              '<li>En la maqueta, «Pegar lo del banco» pega un aviso inventado («SUPER EL EJEMPLO», ₡6,450). Los comercios del ejemplo son inventados.</li></ul></div>')
    def ruta(c, nombre, pasos, costo, beta, rec=False, tags=()):
        cuerpo = ('<ol class="p-pasos">' + ''.join(f'<li>{x}</li>' for x in pasos) + '</ol>'
                  + f'<p class="p-desc"><b>Costo:</b> {costo}</p><p class="p-desc"><b>¿Entra en la beta?</b> {beta}</p>')
        return opcion('PF2c', c, nombre, cuerpo, [], [], rec=rec, tags=tags, nota_tx='Sin textos nuevos: los de pegar están en 2a y 2b.' if c == '1' else 'Sin maqueta: todavía no existe.')
    o2c = [
     ruta('1', 'Pegar', ['Te llega el aviso del banco (el mensaje o la notificación).', 'Lo copiás.', 'En Tu plata tocás «Pegar lo del banco» y, si querés, elegís el grupo.'],
          'un toque más por compra. El efectivo y lo que el banco no avisa, a mano. Sin servidor: la promesa del respaldo no cambia.', 'Sí, hoy.', rec=True),
     ruta('2', 'Con servidor (buzón)', ['Pagás con Apple Pay.', 'Un atajo del iPhone manda el pago a un buzón en el servidor.', 'Homecoming lo baja a la lista y cuenta de una.'],
          'el servidor ve comercio y monto, y eso cambia la promesa del respaldo («no la podemos abrir», spec 6j), salvo que el atajo lo cifre (sin verificar). En Android no sirve sin app nativa. Depende del servidor (W50) y de tus pruebas en el iPhone (T6). Es lo más parecido a finerd.',
          'Meta flexible: si sale, entra; la beta no depende de eso.', tags=('Meta flexible',)),
     ruta('3', 'App nativa', ['Pagás con Apple Pay o Google Pay.', 'La app lo recibe sola (atajos de Apple; el aviso de Google Wallet en Android).', 'Lo ves en la lista sin tocar nada.'],
          'la app nativa: US$99 al año y una Mac para el iPhone; en Android, US$25 y 12 personas probándola 14 días (research del 5 oct). Ni así es seguro: «Apple\'s automations do not always run» (PayShare).',
          'No: después de la beta (la app nativa está fuera de la beta).'),
    ]
    o2a = [
     opcion('PF2a', 'a', 'Cuenta de una', '<div class="p-shots">' + fig('pf2a-a-dia', 'La hoja después de pegar, de día') + '</div>' + noche(('pf2a-a', 'La hoja después de pegar')),
            ['Al pegar, el gasto ya cuenta en lo gastado y en «Por semana».', 'Lo abierto es el grupo: viene marcado el último de ese comercio; si no tocás, «Sin grupo».', 'Así lo hacen YNAB (con lo que llega del banco ya liquidado) y PayShare (Apple Pay).'],
            ['pf_paste', 'pf_grp', 'pf_g_com', 'pf_g_pas', 'pf_g_rec', 'pf_g_gus', 'pf_nog', 'pf_a_hint'], rec=True),
     opcion('PF2a', 'b', 'Por confirmar', '<div class="p-shots">' + fig('pf2a-b-dia', 'La hoja después de pegar, de día') + '</div>' + noche(('pf2a-b', 'La hoja después de pegar')),
            ['Al pegar, queda en «Por confirmar» y no cuenta.', 'Cuenta cuando tocás «Confirmar»; «Después» lo deja esperando.', 'En Tu plata, la línea dice cuántos esperan («1 por confirmar»). Es lo del 6 oct.'],
            ['pf_paste', 'pf_grp', 'pf_g_com', 'pf_g_pas', 'pf_g_rec', 'pf_g_gus', 'pf_b_hint', 'pf_later', 'pf_pend_h', 'pf_pend_1', 'pf_pend_n']),
    ]
    o2b = [
     opcion('PF2b', '1', 'Una línea', '<div class="p-shots">' + fig('pf2b-1-dia', 'Debajo de las cajitas, de día') + '</div>' + noche(('pf2b-1', 'Debajo de las cajitas')) + mas('Al tocar la línea', fig('pf2b-1-lista-dia', 'La lista de la semana, con «Cambiar» y «Quitar»')),
            ['Debajo de las cajitas: «Esta semana anotaste ₡12,000» y «1 sin grupo».', 'Tocarla abre la lista de la semana con «Cambiar» y «Quitar».', 'Casi no ocupa lugar y no dice si vas bien o mal.'],
            ['pf_week', 'pf_nog_1', 'pf_nog_n', 'pf_wk_h', 'pf_none_wk'], rec=True),
     opcion('PF2b', '2', 'Barra de la semana', '<div class="p-shots">' + fig('pf2b-2-dia', 'Debajo de las cajitas, de día') + '</div>' + noche(('pf2b-2', 'Debajo de las cajitas')),
            ['La misma línea con una barra de 12 px contra lo de la semana.', '<b>Solo cuenta lo anotado:</b> lo que pagaste en efectivo o por SINPE sin pegarlo no está, y la barra se ve mejor de lo que vas.',
             '<b>No cuadra tal como estaba pensada:</b> la cajita «Por semana» ya resta lo anotado (₡7,000), así que la barra se mide contra lo que tocaba al empezar la semana (₡12,000 este lunes). Quedan dos «por semana» en la misma pantalla.'],
            ['pf_week', 'pf_nog_1', 'pf_nog_n', 'pf_wk_left', 'pf_wk_over', 'pf_wk_h', 'pf_none_wk'], tags=('Cambio mío: contra el lunes',)),
     opcion('PF2b', '3', 'Cuadre de la semana', '<div class="p-shots">' + fig('pf2b-3-dia', 'Debajo de las cajitas, después de contestar, de día') + '</div>' + noche(('pf2b-3', 'Debajo de las cajitas')),
            ['Una vez por semana: «¿Cuánto tenés hoy en la cuenta?».', 'La app dice cuánto gastaste desde la vez pasada y cuánto de eso tiene detalle.', 'Cubre efectivo y SINPE sin pegar nada, pero sirve con una sola cuenta y pide un número por semana.'],
            ['pf_k_eb', 'pf_k_q', 'pf_k_res', 'pf_k_det'], tags=('Idea nuestra, sin una app que lo haga así', 'Solo maqueta: toca el motor')),
    ]
    b += seccion('PF2', 'PF2', 'Lo gastado, sin «Gasto de hoy»', ['eso de gasto de hoy se complica, por que nadie va a tener el hábito de estarlo metiendo a diario… como lo manejan otras apps', 'si es casi que imposible en este momento, lo podemos dejar en metas flexibles'],
                 comun2 + '<h3 class="p-sub" id="h-PF2c">2c · ¿Cómo llega el gasto?</h3><p class="p-dijo">«Por que la idea de nosotros que nos va a diferenciar en CR es poder capturar todo lo de ApplePay y googlepay con lo que hace finerd»</p>'
                 + grupo('PF2c', '<b>Recomiendo 1 para la beta:</b> funciona hoy, sin servidor, y no cambia la promesa del respaldo. La 2 queda como meta flexible y la 3, para después de la beta.', o2c)
                 + '<h3 class="p-sub" id="h-PF2a">2a · ¿Cuenta de una o espera tu toque?</h3>'
                 + grupo('PF2a', '<b>Recomiendo A:</b> con B, lo que no confirmás no cuenta y «Por semana» promete plata que ya gastaste. Ojo: un aviso pegado se parece más a un gasto pendiente que a uno liquidado; PayShare lo cuenta igual.', o2a)
                 + '<h3 class="p-sub" id="h-PF2b">2b · ¿Cómo se ve lo gastado en Tu plata?</h3><p class="p-ctx">Las tres con «Cuenta de una» (2a A) y el «Ejemplo del PRO» (lunes 5 oct).</p>'
                 + grupo('PF2b', '<b>Recomiendo 1:</b> una línea, sin juicio. La 2 necesita dos cifras de «por semana» y la 3 toca el motor.', o2b))
    # ---------------------------------------------------------------- PF3
    comun3 = ('<div class="p-comun"><p class="p-ctx">Las mismas cuentas de la maqueta P: solo cambia cómo se ven. En el ejemplo, del 1 al 15 entran ₡700,000 y del 16 al fin de mes ₡750,000.</p>'
              + '<div class="p-shots">' + mas('Al tocar: el detalle (igual en las tres)', fig('pf3-hoja-dia', 'El detalle: entra, sale, queda') + fig('pf3-hoja-noche', 'El detalle, de noche')) + '</div></div>')
    o3 = [
     opcion('PF3', 'a', 'Dos cajitas', '<div class="p-shots">' + fig('pf3-a-dia', 'Debajo de «Tu mes», de día') + '</div>' + noche(('pf3-a', 'Debajo de «Tu mes»')),
            ['Dos cajitas: «Del 1 al 15» y «Del 16 al fin de mes», con lo que queda en grande.', 'Tocar una abre el detalle: entra, sale, queda.', '«Pasá ₡19,354 de la otra quincena.» en una línea, solo si hace falta. Sin rojo.'],
            ['pf_q_left'], rec=True),
     opcion('PF3', 'b', 'Una fila en «Tu mes»', '<div class="p-shots">' + fig('pf3-b-dia', 'El final de «Tu mes», de día') + '</div>' + noche(('pf3-b', 'El final de «Tu mes»')),
            ['Una fila dentro de «Tu mes»: «Por quincena · −₡19,354 y ₡60,646 ›».', 'Abre la misma hoja del detalle.', 'Lo que hay que pasar se ve solo en la hoja.'],
            ['pf_q_two']),
     opcion('PF3', 'c', 'Barra partida en dos', '<div class="p-shots">' + fig('pf3-c-dia', 'Debajo de «Tu mes», de día') + '</div>' + noche(('pf3-c', 'Debajo de «Tu mes»')),
            ['Una barra partida en dos: cada mitad es una quincena; lo pintado es lo que sale.', 'Debajo, lo que queda en texto: el color nunca va solo.', '«Pasá…» si hace falta. Toda la tarjeta abre el detalle (eso lo agregué yo, para que se toque como las otras).'],
            ['pf_q_left_amt']),
    ]
    b += seccion('PF3', 'PF3', '«Por quincena»', ['la tabla de por quincena está larga y confusa. rediseño aquí también'],
                 comun3 + grupo('PF3', '<b>Recomiendo A:</b> son las cajitas 2 × 2 que ya aprobaste y dicen lo que queda sin abrir nada.', o3))
    # ---------------------------------------------------------------- PF4
    P0 = alto['P de hoy']
    tabla = ('<div class="p-scroll"><table class="p-tabla"><thead><tr><th>Tu plata</th><th class="n">Alto</th><th class="n">Pantallas</th><th class="n">Contra hoy</th></tr></thead><tbody>'
             + ''.join(f'<tr><td>{H(k)}</td><td class="n">{M(alto[k])} px</td><td class="n">{pant[k]:.1f}</td><td class="n">{"—" if k == "P de hoy" else f"{alto[k] - P0:+,} px".replace("-", "\u2212")}</td></tr>' for k in ('P de hoy', 'A', 'B', 'C'))
             + '</tbody></table></div>')
    tira = '<div class="p-strip">' + ''.join(f'<figure><img class="p-shot" src="{src("pf4-" + n + "-dia")}" alt="Tu plata entera: {H(k)}" decoding="async"><figcaption><b>{H(k)}</b>{M(alto[k])} px</figcaption></figure>' for k, n in (('P de hoy', 'p'), ('A', 'a'), ('B', 'b'), ('C', 'c'))) + '</div>'
    comun4 = ('<div class="p-box"><b>En las tres sale «¿Sabías que…?» de Tu plata.</b> Usan lo recomendado de PF2 (1, una línea) y de PF3 (A, dos cajitas). En B y C, esas dos pasan a filas dentro de «Tu mes» (la de la quincena abre el mismo detalle de PF3).</div>'
              f'<p class="p-ctx">Tu plata con el PRO, medida a 390 × 844 (una pantalla = 844 px) con las áreas seguras del iPhone con la app instalada (47 px arriba y 34 abajo), el «Ejemplo del PRO», en Chromium. La tira va a la misma escala: el largo se compara a la vista.</p>' + tabla + tira)
    def op4(c, nombre, puntos, rec=False):
        k = c.upper()
        return opcion('PF4', c, nombre, mas('Verla grande, de día', fig(f'pf4-{c}-dia', f'{k}: Tu plata entera, de día')) + mas('De noche', fig(f'pf4-{c}-noche', f'{k}: Tu plata entera, de noche')),
                      puntos + [f'Alto: <b>{M(alto[k])} px</b> ({pant[k]:.1f} pantallas; la P de hoy, {M(P0)}).'], [], rec=rec, nota_tx='Sin textos nuevos.')
    o4 = [op4('a', 'Solo sale el consejo', ['Sale solo «¿Sabías que…?».', 'Lo gastado (una línea) y la quincena (dos cajitas) quedan como en PF2 1 y PF3 A.']),
          op4('b', 'Lo del PRO, dentro de «Tu mes»', ['Sale el consejo; lo gastado y la quincena pasan a filas con «›» dentro de «Tu mes», junto a las barras.', '«Pegar lo del banco» queda debajo de las cajitas.'], rec=True),
          op4('c', 'B y filas cortas', ['B, y además el ahorro de emergencia y los gastos del año pasan a dos filas cortas que abren su hoja.', 'Las filas de «Tu mes» del ahorro y de los gastos del año abren esas mismas hojas.'])]
    dAB = alto['A'] - alto['B']; dBC = alto['B'] - alto['C']
    b += seccion('PF4', 'PF4', 'Tu plata más corta', ['no sé si hay que rediseñar tu plata la verdad. vamos bien pero esto de hoy me perdió un poco. hay tanta cosa en tu plata que creo que el sabías que, sobra'],
                 comun4 + grupo('PF4', f'<b>Recomiendo B</b>, con lo medido a la vista: B le quita a A solo {M(dAB)} px, pero junta lo del PRO en un solo lugar. C es la que de verdad acorta ({M(dBC)} px menos que B), y lo paga escondiendo el ahorro de emergencia detrás de una fila: dijiste que Tu plata «vamos bien».', o4))
    # ---------------------------------------------------------------- PF6
    b += seccion('PF6', 'PF6', '«Ya pagué»: las cajitas se llenan solas', ['Se llenan solas (Recommended)'],
                 '<p class="p-ctx">Ya decidido: así quedaría.</p><div class="p-comun"><div class="p-shots">' + fig('pf6-dia', '«Ya pagué» desde Hoy, con ₡100,000 escrito, de día') + noche(('pf6', '«Ya pagué»')) + '</div>'
                 '<div class="p-box"><ul><li>Al escribir el monto, «Bajó la deuda» y «Horas a casa» se llenan solos.</li>'
                 '<li>Los intereses son la estimación de la v7.59 (saldo × tasa ÷ 1200). «Cambiar intereses o fecha» los muestra y los deja cambiar.</li>'
                 f'<li>Comprobado: da lo mismo que la v7.60 en {N6} casos (tarjeta y préstamo, ₡ y $, «No la sé», póliza, monto menor que el interés).</li></ul>'
                 + textos([], 'Sin textos nuevos: las frases del interés son las de la v7.60.') + '</div></div>'
                 '<div class="p-resp"><label class="p-lab" for="n-PF6">Tu comentario (opcional)</label><textarea class="p-nt" id="n-PF6" data-n="PF6" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div>')
    b += '<p class="p-nota">No comprobado en: iPhone, Safari de iOS ni el visor de claude.ai. Las capturas son de Chromium a 390 px, con el reloj fijo en el lunes 5 de octubre de 2026 y el «Ejemplo del PRO».</p>'
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    data = {'PF1': ['a', 'b', 'c'], 'PF2c': ['1', '2', '3'], 'PF2a': ['a', 'b'], 'PF2b': ['1', '2', '3'], 'PF3': ['a', 'b', 'c'], 'PF4': ['a', 'b', 'c'], 'PF6': []}
    for marca, v in (('<!--@CUERPO@-->', b), ('/*@DATA@*/', json.dumps(data)), ('/*@ORDEN@*/', json.dumps(list(data)))):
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
    salida = sys.argv[1] if len(sys.argv) > 1 else f'{SP}/pagina'
    os.makedirs(salida, exist_ok=True)
    pag = construir()
    open(f'{salida}/index.html', 'w', encoding='utf-8').write(pag)
    dst = f'{salida}/img'
    if os.path.isdir(dst): shutil.rmtree(dst)   # solo las que la página usa
    os.makedirs(dst)
    for n in sorted(set(USADAS)): shutil.copy(f'{IMG}/{n}', f'{dst}/{n}')
    tot = sum(os.path.getsize(f'{dst}/{n}') for n in set(USADAS))
    print(f'{salida}/index.html', len(pag.encode()), 'bytes ·', len(set(USADAS)), 'capturas en img/,', tot, 'bytes')
