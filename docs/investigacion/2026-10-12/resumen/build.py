#!/usr/bin/env python3
# Arma «Resumen del lunes» (12 oct): una página con las capturas como archivos aparte (imagenes/), sin base64.
#   SP=... python build.py            escribe $SP/resumen/pagina/index.html y copia a $SP/resumen/pagina/imagenes/ solo las capturas que usa
# El enlace de la página de la hoja del ingreso es una variable (ENLACE_INGRESO, también por entorno): por defecto, el publicado el 12 oct.
# Lee (todo textual sale de estos archivos; cada «Copiar» copia el texto tal cual del archivo):
#   docs/investigacion/2026-10-12/{prompts-casa,instrucciones-wilmer,mensaje-chat-app,plan-maquetas-a-app,propuesta-spec-X1-tipo-de-cambio}.md
#   docs/investigacion/2026-10-05/finerd/{maquetas/O/NOTAS.md, maquetas/prompt-ventana-luna.md, frases-consejos-v757.md, imagenes/o4-*.jpg}
#   arte/prompts/plan-v753.md
# La salida queda en ASCII puro (entidades en el HTML, \uXXXX en el JS).
import os, sys, re, html, shutil, subprocess
from PIL import Image
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '../../../..'))
SP = os.environ['SP']
ENLACE_INGRESO = os.environ.get('ENLACE_INGRESO', 'https://claude.ai/artifact/NGpVkqW1bHEVoT2J7hNrXm')
ENLACE_O = 'https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k'
ENLACE_PRUEBA_O = 'https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P'
IMG_SRC = f'{RAIZ}/docs/investigacion/2026-10-05/finerd/imagenes'
SALIDA = f'{SP}/resumen/pagina'

def leer(ruta): return open(f'{RAIZ}/{ruta}', encoding='utf-8').read()
def kb(ruta): return f'{os.path.getsize(f"{RAIZ}/{ruta}") / 1000:.1f}'.replace('.', ',')
def lineas(ruta): return leer(ruta).count('\n')
def mb_carpeta(ruta):   # suma del tamaño de los archivos de git de una carpeta (no el espacio en disco)
    fs = subprocess.run(['git', '-C', RAIZ, 'ls-files', '-z', ruta], capture_output=True, text=True, check=True).stdout.split('\0')
    return sum(os.path.getsize(f'{RAIZ}/{f}') for f in fs if f), len([f for f in fs if f])
def esc(s, q=False): return html.escape(s, quote=q)
def md(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)

# ---------------------------------------------------------------- fuentes
PROMPTS = leer('docs/investigacion/2026-10-12/prompts-casa.md')
INSTR = leer('docs/investigacion/2026-10-12/instrucciones-wilmer.md')
MENSAJE = leer('docs/investigacion/2026-10-12/mensaje-chat-app.md')
PLAN = leer('docs/investigacion/2026-10-12/plan-maquetas-a-app.md')
LUNA = leer('docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md')
BALANZA = leer('arte/prompts/plan-v753.md')
FRASES = leer('docs/investigacion/2026-10-05/finerd/frases-consejos-v757.md')
NOTAS_O = leer('docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md')
_d = NOTAS_O.split('### Dudas para Wilmer')[1].split('### Corridas completas (12 oct')[0]
DUDAS_N = {int(m.group(1)): (m.group(2).strip().rstrip('.:'), m.group(3).replace('**', '').strip(), m.group(2).strip()) for m in re.finditer(r'^(\d+)\. \*\*(.+?)\*\*(.*)$', _d, re.M)}
assert len(DUDAS_N) >= 12 and sorted(DUDAS_N) == list(range(1, len(DUDAS_N) + 1)), sorted(DUDAS_N)   # NOTAS puede sumar dudas (hoy hay una 13, sin commit de otro agente): las que no están acá salen sin recomendación
W10_OPC = re.search(r'No dijo cuáles de los tres \([^)]*\)\.', NOTAS_O).group(0)

# citas de Wilmer (cada una tiene que estar en su archivo; si no, el armado para)
CITAS = {
 'respuestas': ('docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md', None),
 'lenguaje': ('docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md', None),
 'decisiones': ('docs/DECISIONES.md', None),
 'ingreso': ('docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md', None),
 'memoria': ('docs/ARRANQUE-CHAT-NUEVO.md', None),
 'luna': ('docs/investigacion/2026-10-05/finerd/maquetas/prompt-ventana-luna.md', None),
 'claude': ('CLAUDE.md', None),
}
def cita(fuente, frase):
    t = re.sub(r'\s+', ' ', leer(CITAS[fuente][0]))
    assert frase in t, f'la cita no está en {CITAS[fuente][0]}: {frase}'
    return frase
def q(fuente, frase): return '«' + esc(cita(fuente, frase)) + '»'

# ---------------------------------------------------------------- imágenes
USADAS = []
def img(nombre, alt):
    ruta = f'{IMG_SRC}/{nombre}.jpg'
    w, h = Image.open(ruta).size
    USADAS.append(f'{nombre}.jpg')
    return f'<img class="p-shot" src="imagenes/{nombre}.jpg" alt="{esc(alt, True)}" width="{w}" height="{h}" loading="lazy" decoding="async">'

def par(stem, sufijo, desc, tema, cap_a, cap_d, lab=None):
    a, d = f'o4-{stem}-antes-{sufijo}', f'o4-{stem}-despues-{sufijo}'
    la, ld = lab or ('Antes', 'Después')
    alt_a = desc + ', ' + (lab[0].lower() if lab else 'antes') + ', ' + tema
    alt_d = desc + ', ' + (lab[1].lower() if lab else 'despu\u00e9s') + ', ' + tema
    ar = 'Ver ' + la.lower() + ' o ' + ld.lower() if lab else 'Ver antes o despu\u00e9s'
    return (f'<div class="p-ba" data-ver="despues"><div class="p-seg" role="group" aria-label="{esc(ar, True)}">'
            f'<button type="button" class="p-sg" data-v="antes" aria-pressed="false">{esc(la)}</button>'
            f'<button type="button" class="p-sg" data-v="despues" aria-pressed="true">{esc(ld)}</button></div>'
            '<div class="p-pair">'
            f'<figure class="p-fig p-fa">{img(a, alt_a)}<figcaption>{esc(cap_a)}</figcaption></figure>'
            f'<figure class="p-fig p-fd">{img(d, alt_d)}<figcaption>{esc(cap_d)}</figcaption></figure>'
            '</div></div>')

def vista(stem, desc, cap_a='Antes', cap_d='Después', lab=None):
    return (f'<p class="p-vd">{esc(desc)}</p>' + par(stem, 'dia', desc, 'de día', cap_a, cap_d, lab)
            + '<details class="p-mas"><summary>De noche (antes y después)</summary><div class="p-in">'
            + par(stem, 'noche', desc, 'de noche', cap_a, cap_d, lab) + '</div></details>')

# ---------------------------------------------------------------- piezas
M_CAMBIO = [('Bien', 'bien', 'ok'), ('Cambiar', 'cambiar', 'no')]
M_REC = [('Va la recomendada', 'va la recomendada', 'ok'), ('Otra cosa', 'otra cosa', 'no')]
CAJAS = []   # (key, label, bloque)

def marcas(ms):
    if not ms: return ''
    return ('<div class="p-marks" role="group" aria-label="Marca r&aacute;pida">'
            + ''.join(f'<button type="button" class="p-mk" data-out="{esc(o, True)}" data-kind="{k}" aria-pressed="false">{esc(t)}</button>' for t, o, k in ms) + '</div>')
def caja(key, rotulo='Tu comentario (opcional)'):
    return (f'<div class="p-resp"><label class="p-lab" for="n-{key}">{esc(rotulo)}</label>'
            f'<textarea class="p-nt" id="n-{key}" data-n="{key}" rows="2" autocomplete="off" placeholder="Escribí lo que quieras."></textarea></div>')
def item(bloque, key, label, code, titulo, cuerpo, ms=None, rotulo='Tu comentario (opcional)'):
    CAJAS.append((key, label, bloque))
    cab = (f'<div class="p-qh"><span class="p-qn">{esc(code)}</span><h3 class="p-qt">{md(titulo)}</h3></div>' if code
           else f'<div class="p-qh"><h3 class="p-qt">{md(titulo)}</h3></div>' if titulo else '')
    solo = ' p-solo' if not (titulo or code or cuerpo or ms) else ''
    return (f'<article class="p-q p-item{solo}" id="i-{key}" data-key="{key}" data-label="{esc(label, True)}">{cab}{cuerpo}{marcas(ms)}{caja(key, rotulo)}</article>')
def bloque(n, titulo, cuerpo):
    return (f'<section class="p-blk" id="b{n}" data-block="b{n}" aria-labelledby="h{n}"><div class="p-bh"><span class="p-qn">{n}</span><h2 id="h{n}">{md(titulo)}</h2></div>{cuerpo}</section>')
def lista(xs, cls='p-hizo'): return f'<ul class="{cls}">' + ''.join(f'<li>{md(x)}</li>' for x in xs) + '</ul>'
def rec(texto, sin=False, rot='Recomendación', tag=None):
    tg = f' <span class="p-tag nuevo">{esc(tag)}</span>' if tag else ''
    lab = '' if (sin and texto.startswith('Sin recomendación')) else f'<b>{esc(rot)}:</b>{tg} '
    return f'<p class="p-rec{" p-sin" if sin else ""}">{lab}{md(texto)}</p>'
def codigo(cid, titulo, texto):
    return (f'<div class="p-code" id="{cid}"><div class="p-codebar"><span class="p-codet">{md(titulo)}</span>'
            f'<button type="button" class="p-cp" data-for="{cid}-t" aria-live="polite">Copiar</button></div>'
            f'<pre class="p-pre{" p-alto" if len(texto) < 2600 else ""}" id="{cid}-t" tabindex="0">{esc(texto)}</pre></div>')

# ---------------------------------------------------------------- extracción de textos de los archivos
def fences(t): return re.findall(r'^```[^\n]*\n(.*?)\n```$', t, re.M | re.S)
def seccion(t, ini, fin):
    a = t.index(ini); b = t.index(fin, a + len(ini)); return t[a:b]

# ================================================================ BLOQUE 1
CAMBIOS = [
 dict(k='o3c', code='O3c', t='Carrusel de logros', ped=f'O3c · {q("lenguaje", "3 carrusel grande")}',
      hizo=['Los stickers vuelven al tamaño de antes (el de la v7.57): de 86,7 a 93,3 px a 390.',
            'El cuarto asoma 10 px en el margen de la tarjeta. Se desliza y se acomoda a un sticker.'],
      vistas=[('o3c', 'Progreso › Logros', 'Antes: stickers más chicos', 'Después: tamaño de antes, cuarto asomado')]),
 dict(k='o4c', code='O4c', t='«Por apartar» en la fila del ahorro', ped=f'O4c · {q("lenguaje", "4 Por apartar")}',
      hizo=['La fila «Ahorro de emergencia» dice «Por apartar» / «To set aside». Antes decía «Por pagar».',
            '«Tus deudas» sigue con «Pagadas 1 de 3».'],
      vistas=[('o4c', 'Tu plata › Tu mes (ejemplo que no alcanza)', 'Antes: «Por pagar»', 'Después: «Por apartar»')]),
 dict(k='o6c', code='O6c', t='«Lo de más, a tus deudas»', ped=f'O6c · {q("lenguaje", "6 a tus deudas para el lunes")}',
      hizo=['La hoja «Cuánto pago al mes» dice «Lo de más, a tus deudas». Antes: «Lo de más, al mes».',
            'Inglés en la maqueta: «Extra, toward your debts». El plan propone «On top, toward your debts» (PM10, bloque 5).'],
      vistas=[('o6c', 'Hoja «Cuánto pago al mes»', 'Antes: «Lo de más, al mes»', 'Después: «Lo de más, a tus deudas»')]),
 dict(k='s1b', code='S1b', t='«Por día», con «Redondeado»',
      ped=f'S1b · {q("lenguaje", "1 por día")}. Y: {q("lenguaje", "Lo de hacia abajo a la centena, apesta, pensemos cambiar el wording y buscar algo como: redondeado")}',
      hizo=['«Por semana» pasa a «Por día»: «unos ₡1,300 · del mes, parejo».',
            'La hoja muestra lo que te queda, «Entre 30 días, de un pago al siguiente · ₡1,376 por día» y «Redondeado · unos ₡1,300»; abajo va un cierre (mirá la captura).',
            'Función nueva y aparte: lo que te queda ÷ los días de un pago al siguiente, hacia abajo a la centena. `simulate` no se tocó. Sin cajita si da menos de ₡100 por día.',
            'Va al spec primero (regla 1): dudas 1 a 4' + (' y 13' if 13 in DUDAS_N else '') + ', abajo.'],
      vistas=[('s1b-cajita', 'Tu plata: la cajita', 'Antes: «Por semana · unos ₡9,000»', 'Después: «Por día · unos ₡1,300»'),
              ('s1b-hoja', 'La hoja de la cajita', 'Antes: «Por semana»', 'Después: «Por día» con «Redondeado»')]),
 dict(k='w23', code='W23', t='Etiqueta «Esto pagás al mes», sin raya',
      ped=f'{q("lenguaje", "w23 se arregla ya, es algo pequeño")}. Después: {q("decisiones", "maqueta, la raya se va con la etiqueta")}',
      hizo=['En el recorrido de Deudas vuelve la etiqueta «Esto pagás al mes» sobre el monto, y ninguna raya.',
            'Medido: 48 pasos, 24 de 24 pasos 1 con etiqueta y 0 con raya (también con otras formas guardadas).'],
      vistas=[('w23', 'Recorrido de Deudas, paso 1 de 2', 'Antes: sin etiqueta', 'Después: con la etiqueta')]),
 dict(k='w2', code='W2', t='«Esta deuda ya está en cero.» en una línea', ped='W2 · tu letra: b (que quepa en uno)',
      hizo=['Los montos se igualan solo entre las deudas con saldo: el ₡0 ya no ocupa 110 px.',
            'De 360 a 414 px queda en una línea. A 320 sigue en dos (duda 6).'],
      vistas=[('w2', 'Deudas, en lista (ejemplo de la hipoteca)', 'Antes: dos líneas', 'Después: una línea')]),
 dict(k='w4', code='W4', t='La frase de «Ya pagué»', ped=f'W4 · tu letra: c (F3, «por encima de los intereses»). Antes dijiste: {q("lenguaje", "solo el resto no es muy claro ni para mí")}',
      hizo=['La hoja dice: «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»',
            'Antes (F4): «Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.»',
            'No es cierta en un préstamo con pólizas (duda 7).'],
      vistas=[('w4', 'Hoja «Ya pagué» (₡140,000 con ₡17,000 de intereses)', 'Antes: F4', 'Después: F3')]),
 dict(k='w6', code='W6', t='«Como hoy» en el panel de la maqueta', ped='W6 · tu letra: a (sí, dejarla en el panel)',
      hizo=['El panel de la maqueta suma «Hoja “Ya pagué”»: «La nueva» / «Como hoy». «Como hoy» es la hoja de la v7.57, para comparar.',
            'Es solo de la maqueta: no entra a la app. Duda 8.'],
      vistas=[('w6', 'La hoja «Ya pagué»', 'La nueva (la única que había)', '«Como hoy»', ('La nueva', 'Como hoy')),
              ('w6-panel', 'El panel de la maqueta (Ejemplos)', 'Antes: sin el grupo', 'Después: con «La nueva» / «Como hoy»')]),
 dict(k='w7', code='W7', t='Monedas de Ajustes a 44 px', ped='W7 · tu letra: a (ensanchar a 44)',
      hizo=['₡ $ € £ pasan de 36,4–38,4 px a 44 px de ancho. MX$ queda en 63,7.', '40 de 40 casos medidos.'],
      vistas=[('w7', 'Ajustes › Moneda', 'Antes: 36–38 px', 'Después: 44 px')]),
 dict(k='w8', code='W8', t='«Cuánto va a cada deuda este mes», sin caja', ped='W8 · tu letra: a (quitar borde y relleno)',
      hizo=['Sin borde, relleno ni fondo. Las flechitas terminan en la misma x que las demás: 347 px a 390 (antes 332).'],
      vistas=[('w8', 'Deudas › Cuánto va a cada deuda este mes', 'Antes: con caja', 'Después: sin caja')]),
 dict(k='w11', code='W11', t='Ahorro en ₡0: la frase', ped='W11 · tu letra: b (con la frase)',
      hizo=['Con ₡0 y sin entradas, la hoja dice «Todavía no tenés ahorro de emergencia. Empezá con lo que puedas: cualquier monto cuenta.»',
            'Antes: «Nada anotado todavía.» En la cajita no cabe: va al abrir.'],
      vistas=[('w11', 'Hoja «Entradas y salidas» con ₡0', 'Antes: «Nada anotado todavía.»', 'Después: la frase')]),
 dict(k='w19', code='W19', t='Al activar el respaldo, quedás en «Tu respaldo»', ped='W19 · tu letra: a (en «Tu respaldo»)',
      hizo=['Antes salía a Hoy. Ahora queda en «Tu respaldo» con «Respaldado hace un momento.» (con Ajustes en una página).',
            'Con la otra forma de Ajustes queda en Ajustes con el mismo estado. Duda 9.'],
      vistas=[('w19', 'Después de activar el respaldo', 'Antes: salía a Hoy', 'Después: «Tu respaldo»')]),
 dict(k='n585', code='N58-5', t='«36%» sin espacio', ped=f'N58-5 · tu letra: b, y escribiste: {q("respuestas", "36% es lo que habíamos decidido, no sé por que el porcentaje tiene ese espacio")}',
      hizo=['Las 6 frases del paso 4, en español, dicen «(36% al año)». Antes: «(36 % al año)».',
            'Tu plan ya iba sin espacio; el inglés queda igual. Duda 10: quedan 14 textos con espacio.'],
      vistas=[('n585', 'Armá tu plan, paso 4 (ejemplo de tarjetas, avalancha)', 'Antes: «36 %»', 'Después: «36%»')]),
]

def b1():
    s = ('<div class="p-box"><b>Es el mismo enlace de O de siempre.</b>'
         '<p>Muestra la versión del 9 oct hasta que des el «dale».</p>'
         f'<p id="enlace-prueba">La O cerrada se puede ver ya en un enlace de prueba: <a href="{ENLACE_PRUEBA_O}" target="_blank" rel="noopener">{ENLACE_PRUEBA_O}</a>. El de siempre se actualiza solo con tu «dale».</p>'
         f'<a class="p-link" href="{ENLACE_O}" target="_blank" rel="noopener">Abrir la maqueta O</a>'
         '<p>Capturas de Chromium a 390 px, con el reloj fijo. Medidas: 13 secciones, 0 fallas en la maqueta nueva (143 en la del 9 oct). No se probó en iPhone.</p></div>')
    s += '<h3 class="p-sub">13 cambios: marcá «Bien» o «Cambiar»</h3>'
    for c in CAMBIOS:
        cuerpo = f'<p class="p-ped"><b>Pediste:</b> {c["ped"]}</p>'
        cuerpo += ''.join(vista(*v) for v in c['vistas'])
        cuerpo += '<p class="p-vd">Se hizo</p>' + lista(c['hizo'])
        s += item(1, c['k'], f'{c["code"]} {c["t"]}', c['code'], c['t'], cuerpo, M_CAMBIO)
    s += '<h3 class="p-sub">Ya estaba en O</h3><div class="p-box">' + lista([
        'W1 a: el mes va en minúscula («Se paga en diciembre: faltan 2 meses.»).',
        'W3 a: «Cualquier monto cuenta.»',
        'W5 a: «—» en las dos cajitas hasta tocar intereses.',
        'W9 a: «¿Cómo funciona esta pantalla?» es lo último de Deudas.',
        'W13 a: «falta 1 mes», «faltan 3 meses».',
        'W18 b: la fila «Tu respaldo ›» sin estado.',
        'W22 a: la barra del ahorro ya no vuelve a 0 en la maqueta (en la app falta).'], 'p-lista-pts') + '</div>'
    s += '<h3 class="p-sub">No es de la maqueta, es de la app</h3><div class="p-box">' + lista([
        'W12 b: seguir el tamaño de letra del iPhone.',
        'N57-5 b y N57-6 b: pedís que te los muestren.',
        'N58-2 a: la v7.58 une «A, B and C» con otra función que la maqueta (viene de la v7.57).',
        'N58-3 a: la v7.58 ya dice «El día de pago, en este orden»; la maqueta dice «Cuando te pagan, en este orden».',
        'N58-4 a, N58-6 a, N59-F a, N60-6 a y N60-9 a: «dejarlo como está». No se tocó nada.',
        'W14, W15, W16, W17, W20 y W21: bienvenida, arte y spec.'], 'p-lista-pts') + '</div>'
    s += f'<h3 class="p-sub">{len(DUDAS)} dudas, con la recomendación primero</h3>'
    for d in DUDAS:
        ti, resto, crudo = DUDAS_N[d['n']]
        if resto[:1].islower() or resto[:1] == '(': resto = crudo + ' ' + resto   # el texto de las NOTAS empieza en el título: se lee entero
        cuerpo = rec(d['rec'], d.get('sin', False), tag=d.get('tag')) + f'<p class="p-orig">{md(resto)}</p>' + (f'<p class="p-orig">{md(W10_OPC)}</p>' if d['n'] == 12 else '')
        s += item(1, d['k'], f'Duda {d["n"]} ({d["corto"]})', f'D{d["n"]}', ti, cuerpo, M_REC if not d.get('sin') else None)
    return bloque(1, 'Maqueta O cerrada', s)

SIN = 'Sin recomendación escrita todavía.'
C19 = '«Lo que pagás por encima de los intereses, comisiones y cargos baja tu deuda y trae horas a casa.» / “What you pay above interest, fees and charges lowers your debt and brings hours home.” (texto nuevo: lo aprobás vos)'
C18 = 'las cajitas muestran los números calculados con el interés de U2, con la línea «Calculado con tu tasa…» debajo, y ya no el «—» de W5'
DUDAS = [
 dict(n=1, k='d1', corto='S1b, dos números', rec='un solo número en toda la app, el redondeado (plan, 5c). Para la hoja, el plan propone que muestre solo el redondeado.'),
 dict(n=2, k='d2', corto='S1b, cuando da 0', rec=SIN, sin=True),
 dict(n=3, k='d3', corto='S1b, 30 contra 19', tag='propuesta del plan',
      rec='«por día» es para todas las personas, y quien gana al día tiene su propio modo (6l U5), donde «por día» usa los días del mes (plan, l. 441). Responde a la pregunta de quien gana al día.'),
 dict(n=4, k='d4', corto='S1b al spec', rec='pegar 5c en el spec antes del código; está listo en el plan (plan, 5c).'),
 dict(n=5, k='d5', corto='O3c asoma poco', rec='(a) la tira sale del borde de la tarjeta hasta el borde de la pantalla, con los stickers del tamaño de hoy (plan, PM15). No está dibujado todavía. Es la misma pregunta que PM15 en el bloque 5.'),
 dict(n=6, k='d6', corto='W2 a 320', rec=SIN, sin=True),
 dict(n=7, k='d7', corto='W4 con pólizas', rec='las dos propuestas del plan, juntas (C19 y C18): la frase ' + C19 + '; y ' + C18 + '. Es la misma pregunta que PM6 en el bloque 5.'),
 dict(n=8, k='d8', corto='W6, «Como hoy»', rec=SIN, sin=True),
 dict(n=9, k='d9', corto='W19, cambiar la clave', rec=SIN, sin=True),
 dict(n=10, k='d10', corto='N58-5, otros textos', rec='sin espacio en todos (plan, C5: 19 claves en español en la v7.60; en inglés ya no hay ninguna con espacio).'),
 dict(n=11, k='d11', corto='W23, marco cortado', rec=SIN, sin=True),
 dict(n=12, k='d12', corto='W10, qué avisos', rec=SIN, sin=True),
]
DUDAS += [dict(n=n, k=f'd{n}', corto=DUDAS_N[n][0], rec=SIN, sin=True) for n in sorted(DUDAS_N) if n > 12]

# ================================================================ BLOQUE 2
def b2():
    s = (f'<p class="p-ped">{q("ingreso", "mucho texto y no hay cajitas")} · Tres formas de la hoja «Lo que te llega al mes», con menos texto. Ya están publicadas en su propia página; ahí elegís y comentás.</p>'
         '<ul class="p-hizo">'
         '<li><b>A · Cajitas y «Cambiar»</b> <span class="p-tag rec">Recomendada</span><br>Cuatro cajitas (lo que te llega cada mes, día de pago, aguinaldo, salario escolar) y un solo «Cambiar» que abre los cuatro campos.</li>'
         '<li><b>B · Monto grande y cajitas</b><br>El monto en grande, editable ahí mismo; día de pago, aguinaldo y salario escolar son cajitas con «›» que abren su hoja chica.</li>'
         '<li><b>C · Filas con «›»</b><br>Cuatro filas como en Ajustes; cada una abre su hoja chica.</li></ul>'
         '<p class="p-rec"><b>Recomendación: A.</b> Es el arreglo que ya aprobaste en «Sus datos» del gasto del año, deja el 2 × 2 y es la única donde la sugerencia del aguinaldo se ve sin tocar nada. Cuesta un toque más para cambiar el monto, y es la que más texto deja de las tres.</p>'
         f'<a class="p-link" href="{ENLACE_INGRESO}" target="_blank" rel="noopener">Abrir la hoja del ingreso</a>'
         '<p class="p-nota">Las cajas de comentario están en esa página, no aquí.</p>')
    return bloque(2, 'Hoja del ingreso', s)

# ================================================================ BLOQUE 3
TEXTO_PRO = ('La maqueta del PRO (8c anotar lo gastado, 9b quincena sin rojo, 10b «El mes» con una barra por grupo, 11b puerta en contexto, S2a con cajitas) '
             'está en construcción sobre la O cerrada, sin revisar todavía. El enlace te llega en el chat cuando esté revisada.')
def b3():
    return bloque(3, 'Maqueta del PRO', f'<p class="p-ctx" id="b3-texto">{md(TEXTO_PRO)}</p>')

# ================================================================ BLOQUE 4
def bloques_prompts():
    # cada bloque de código de los prompts (P0 a P12, sin el plan B), con su título y lo que el archivo dice justo antes
    sec = PROMPTS[PROMPTS.index('## P0.'):PROMPTS.index('**Plan B')]
    out = []; head = None; notas = []; ls = sec.split('\n'); i = 0
    while i < len(ls):
        l = ls[i]; m = re.match(r'^## (P\d+)\. (.*)$', l)
        if m: head = (m.group(1), m.group(2)); notas = []; i += 1; continue
        if l.startswith('```'):
            j = i + 1
            while not ls[j].startswith('```'): j += 1
            out.append(dict(p=head[0], t=head[1], notas=notas, texto='\n'.join(ls[i + 1:j]))); notas = []; i = j + 1; continue
        if l.strip(): notas.append(l.strip())
        i += 1
    return out

def b4():
    ids = re.findall(r'^## (P\d+)\.', PROMPTS, re.M)
    assert ids == [f'P{i}' for i in range(13)], ids
    cuerpo_prompts = PROMPTS[PROMPTS.index('## P0.'):PROMPTS.index('**Plan B')]
    nfen = len(fences(cuerpo_prompts))
    adj = re.findall(r'^\| (A|B) \| (.+?) \| (.+?) \|$', seccion(PROMPTS, '## Qué adjuntar', '## P0.'), re.M)
    assert len(adj) == 5, adj
    s = (f'<div class="p-box"><b>{len(ids)} prompts, P0 a P12, en inglés</b>'
         f'<p>Son {nfen} bloques para copiar, más un plan B sin probar. Reemplazan a los dos del 10 oct (de lado y de frente). Conservan la puerta despejada, el cielo sin nubes ni sol y los tres tramos de cable para pájaros; cambian la calle (celeste) y el lienzo (1536×1024, la casa al 60 %).</p>'
         f'<p>{q("respuestas", "dame los prompts siempre para copiar, soy vago y no voy al md")} (T2 y T3, 10 oct). Los {nfen} bloques van abajo, en orden, cada uno con «Copiar». Antes, las 6 preguntas: algunas cambian un renglón.</p></div>')
    s += '<h3 class="p-sub">Qué adjuntar, en este orden</h3><ul class="p-adj p-box">'
    for chat, pr, ad in adj:
        s += f'<li><b>Chat {esc(chat)} · {md(pr)}</b><span>{md(ad)}</span></li>'
    s += '</ul>'
    s += '<h3 class="p-sub">6 preguntas, con la recomendación primero</h3>'
    Q4 = [
     ('q1', 'carro en el hueco', '¿El carro que cae en el hueco es el mismo carrito que pasa de largo (2b)?',
      'el mismo: es una pieza, con menos poses que tienen que calzar.',
      f'Dijiste {q("lenguaje", "otro carro")}, y no sé si es otro carro u otra pasada. Si es otro, en el primer P11 se cambian dos renglones (una camioneta vieja, color albaricoque).'),
     ('q2', 'vecinos', '¿Vecinos en el mismo estilo, o más apagados?',
      'el mismo estilo, más sencillos y con paredes celestes. «Apagados» pide grises, que están fuera de la paleta.',
      'El celeste se queda atrás de día y se oscurece de noche. Si los querés igual de detallados, se cambia un renglón del P1 (ojo: el crema queda claro de noche).'),
     ('q3', 'de frente o de lado', '¿La de frente reemplaza a la de lado, o elegís al verlas?',
      'elegir al verlas, y hacer las capas (P4 a P6) solo para la elegida.',
      'Para animar me inclino por la de frente: la calle queda recta, la puerta al centro y las ruedas redondas.'),
     ('q4', 'noche', 'Noche: en W20 dijiste «a» (generarla). ¿Convertimos o generamos con el P3?',
      'convertirla con el método de `noche_nueva.py`. Te propongo lo contrario a tu «a».',
      'La mecedora, las plantas, la bici, el hueco, la cortina y la luz tienen que calzar al píxel de día y de noche. Una noche generada es otro dibujo: habría que generar de noche también el P4 y el P5, y no calzarían.'),
     ('q5', 'luz de ventana', 'Luz de ventana y 3b: ¿la luz pasa igual de día y de noche?',
      'que la luz pase igual de día y de noche.',
      '3b dice «de noche sin luces», y en el 7 elegiste la luz de ventana para el loop. No sé si 3b descartaba solo los faros y la ventana que se enciende cuando llega el carro, o toda luz de noche.'),
     ('q6', 'extras', '¿Querés transformador, rollo de cable de reserva, tragante con rejilla y agua en el hueco con salpicadura?',
      'sí al transformador, al rollo y al agua con salpicadura; no a la rejilla (a 340 px no se ve).',
      'No los pediste: los prompts van sin ellos. Si decís que sí, se agregan un renglón al P1 y al P2 y otro al segundo P11.'),
    ]
    for k, corto, t, r, h in Q4:
        s += item(4, k, f'Casa, pregunta {k[1]} ({corto})', f'{k[1]}', t, rec(r) + f'<p class="p-otras">{md(h)}</p>', M_REC)
    s += f'<h3 class="p-sub">Los {nfen} bloques, en orden</h3>'
    bl = bloques_prompts(); assert len(bl) == nfen == 19, (len(bl), nfen)
    cuenta = {}
    for b_ in bl: cuenta[b_['p']] = cuenta.get(b_['p'], 0) + 1
    vistos = {}
    for k_, b_ in enumerate(bl, 1):
        vistos[b_['p']] = vistos.get(b_['p'], 0) + 1
        suf = f' · {vistos[b_["p"]]} de {cuenta[b_["p"]]}' if cuenta[b_['p']] > 1 else ''
        if b_['notas']: s += '<p class="p-nota">' + ' '.join(md(n_) for n_ in b_['notas']) + '</p>'
        s += codigo(f'c-pr{k_:02d}', f'{b_["p"]} · {b_["t"]}{suf}', b_['texto'])
    return bloque(4, 'Prompts de la casa', s)

# ================================================================ BLOQUE 5
def b5():
    fases = re.findall(r'^### (Fase [^\n]+)\n(.*?)(?=^### |^---|\Z)', PLAN, re.M | re.S)
    assert len(fases) == 6, [f[0] for f in fases]
    cuenta = [(n.split(' · ')[0], re.sub(r'\s*\(.*\)\s*$', '', n), len(re.findall(r'^- \[ \] \*\*P\d+', b, re.M))) for n, b in fases]
    total = sum(c for _, _, c in cuenta)
    assert total == 43, cuenta
    DET = {
     'Fase 0': 'P1 a P4. Pegar el spec, tus decisiones y una sola línea de la app.',
     'Fase 1': 'P5 y P6 (W23 y W22) van en la v7.61; P7 a P17 en la v7.62.',
     'Fase 1b': 'P18 a P24 en la v7.63: Hoy, Deudas, Progreso, Tu plata, hojas, Pagos del mes y Ajustes.',
     'Fase 2': 'P25 a P33 en la v7.64: menos texto, estados, «Siguiente paso», «36%» y «Ya pagué».',
     'Fase 3': 'P34 («Por día») en la v7.65 y P35 (salario escolar) en la v7.66.',
     'Fase 4': 'P36 a P43: esperan diseño, arte o tu decisión. P43 es el tipo de cambio (X1).',
    }
    s = (f'<div class="p-box"><b>{total} puntos en 6 fases</b><p>Una lista para tachar. No es el spec: cada punto pasa al spec antes del código (regla 1) y lo aprobás vos.</p>'
         '<p>Versiones de la v7.61 a la v7.69 si elegís PM1 «a». <b>Horas: sin estimación.</b> El plan dice «sin plan contra el código todavía», en todos los puntos.</p></div>')
    s += '<div class="p-box">' + ''.join(
        f'<div class="p-fase"><span class="p-fn">{c}<small>puntos</small></span><div><div class="p-ft">{esc(n)}</div><div class="p-fv">{md(DET[k])}</div></div></div>' for k, n, c in cuenta) + '</div>'
    s += '<h3 class="p-sub">Los choques más graves</h3><ul class="p-ch p-box">' + ''.join(f'<li><b>{c}</b><span>{md(t)}</span></li>' for c, t in [
        ('C1', 'W21 «a»: el lenguaje nuevo reemplaza al de la v6.15, y el spec dice en las líneas 73 a 77 que se conserva «tal cual». Propuesta: reemplazarlas (5a).'),
        ('C3', 'S1b «redondeado» choca con el recibo «unos ₡1,376 por día», pero ese recibo ya no existe en la app. Propuesta: un solo número, el redondeado.'),
        ('C5', '«36%» sin espacio: hay 19 claves en español con espacio, 4 de ellas aprobadas por vos el 6 oct. Propuesta: sin espacio en las 19.'),
        ('C13 C14', 'H2 pone «¿Te cayó plata extra?» y «Hasta que te paguen», pero la app ya tiene «Anotar un pago extra» y «Hasta tu día de pago» (tus D10 y D3). Propuesta: los de la app.'),
        ('C18 C19', '«Ya pagué» con los intereses calculados (U2): el «—» de W5 taparía un dato que ya no es 0, y la frase F3 es falsa con pólizas o comisión. Propuesta: números calculados y «intereses, comisiones y cargos».'),
        ('C20', 'Una deuda pagada a medias no tiene estado en la maqueta (salió de la v7.57). Propuesta: un tercero, «Faltan {amount}» (texto nuevo).'),
        ('C21', 'El carrusel de 26 stickers nunca entró al código: la app tiene una grilla fija de 3. Propuesta: que P20 construya las dos cosas.')]) + '</ul>'
    s += '<h3 class="p-sub">17 decisiones del plan, con la recomendación primero</h3>'
    D = [
     ('w21', 'W21', '¿Pego 5a en el spec?', 'ya contestaste «a» el 10 oct; falta pegar el texto (reemplaza la regla de la línea 73).', None, True),
     ('pm1', 'PM1', '¿El rediseño entra antes de abrir la beta?', '(a) sí, después de la v7.61 y antes de U4. La primera impresión de cada persona se mide una sola vez.', '(b) No: después de la primera tanda.', True),
     ('pm2', 'PM2', 'La fila de plata extra en Hoy', '(a) «Anotar un pago extra» (tu D10).', '(b) «¿Te cayó plata extra?», como en la maqueta.', True),
     ('pm3', 'PM3', 'El rótulo de la cajita de Hoy', '(a) «Hasta tu día de pago» (tu D3; sin día fijo, «Lo que te queda este mes»).', '(b) «Hasta que te paguen».', True),
     ('pm4', 'PM4', 'W10: ¿cuáles avisos vuelven a Hoy?', SIN, 'Pregunta del plan: ¿cuáles vuelven —la tasa supuesta, las compras a cuotas, lo que vale tu hora— y dónde van en H2? Te armo opciones con maqueta.', False),
     ('pm5', 'PM5', 'W11: ¿dónde va la frase del ahorro en ₡0?', 'en la cajita solo el número; la frase, al abrirla.', 'Entera no cabe en la cajita.', True),
     ('pm6', 'PM6', '«Ya pagué» con los intereses de U2', 'las dos propuestas del plan, juntas: (1) ' + C18 + '; (2) la frase de W4 va debajo de las cajitas, con «intereses, comisiones y cargos» (texto nuevo).', None, True),
     ('pm7', 'PM7', 'Pagos del mes: una deuda pagada a medias', '«Faltan {amount}» (texto nuevo).', 'O «Por pagar», como las demás.', True),
     ('s1', 'S1', 'Los textos de «Por día» (5c)', 'un solo número, el redondeado; en inglés «Per day» y «Rounded».', 'A aprobar: «Por día», «Redondeado», la hoja de tres filas y su cierre.', True),
     ('pm9', 'PM9', 'El salario escolar', '(a) solo guardarlo y que viaje, y en enero un paso como el del aguinaldo (si lo querés útil).', '(b) Que entre al PRO (próximos 6 meses). (c) Quitar la fila.', True),
     ('pm10', 'PM10', 'O6c en inglés', '«On top, toward your debts».', 'O el de la página: «Extra, toward your debts».', True),
     ('n585d', 'N58-5', '«36%» en las 19 claves', 'sin espacio en las 19, incluidas las 4 de U2 que aprobaste con espacio.', None, True),
     ('pm11', 'PM11', 'Deslizar una fila de Deudas para «Ya pagué»', SIN, 'Pregunta del plan: ¿se queda? Hay que probarlo con el gesto de atrás del iPhone.', False),
     ('pm12', 'PM12', 'Textos sin aprobar', SIN, '`f2_list` / `f2_one`, `e3_pct`; «Por pagar», «Pagadas {n} de {m}»; los de 13b que no son de meses; `px_pick_row` y `px_open_debt` (lector de pantalla); `px_move_*` (6b), «Siguiente paso ›», los de 12b y los de la hoja de «Por día» (5c); el inglés de las 131 de menos texto (se lo puedo pasar a un revisor de inglés).', False),
     ('pm13', 'PM13', 'Detalles chicos', SIN, 'Las barras del carrusel de Deudas (4 px o 18), y O1a a 320 (una línea con «·» o dos).', False),
     ('pm14', 'PM14', 'Tu plan «opción 1»', 'construirla junto con las dos tarjetas de LENGUAJE 25 (plan, C25 y P19).', None, True),
     ('pm15', 'PM15', 'O3c: el cuarto sticker', '(a) la tira sale del borde de la tarjeta hasta el borde de la pantalla, con los stickers del tamaño de hoy. No está dibujado.', '(b) Se achican a unos 87 px, como en la maqueta O. Es la duda 5 del bloque 1.', True),
     ('x1a', 'X1-a', 'Tipo de cambio: ¿por dónde llega?', '(a) una función propia en Netlify, a pedido: le pide al BCCR y, si falla, a Hacienda.', '(b) Lo mismo más una función con reloj en producción. (c) El teléfono le pide directo a Hacienda (tu caso A del 2 oct): no hay servidor, pero Hacienda ve quién usa la app. (d) Un valor fijo por versión. (e) Lo escribe la persona.', True),
     ('x1b', 'X1-b', 'Tipo de cambio: ¿dónde se ve antes de lo de dólares?', '(a) una línea en Ajustes, debajo de las monedas.', '(b) En ningún lado: solo la función.', True),
     ('x1c', 'X1-c', 'Tipo de cambio: ¿cuándo?', '(a) en una versión propia y chica, después de la v7.61 y antes de abrir la beta (la v7.68 del plan).', '(b) Junto con colones y dólares, cuando lo decidás.', True),
    ]
    for k, code, t, r, o, con in D:
        sin = r.startswith(SIN)
        if k == 'w21':
            s += item(5, k, f'{code} {t}', code, t, rec(r, True, 'Estado'), [('Sí, pegalo', 'sí, pegalo', 'n'), ('Todavía no', 'todavía no', 'n')]); continue
        cuerpo = rec(r, sin) + (f'<p class="p-otras">{md(o)}</p>' if o else '')
        s += item(5, k, f'{code} {t}', code, t, cuerpo, M_REC if con else None)
    s += ('<div class="p-box"><b>Tarea tuya, no decisión (con X1-a «a» o «b»)</b>' + lista([
        'Leé los términos del servicio web del BCCR. Si no dejan mostrar el dato en una app, la función usa solo Hacienda.',
        'Si dejan, registrá el token con tu correo.',
        'Ponelo como variable de entorno del sitio en Netlify. No lo pegués en el chat.'], 'p-lista-pts') + '</div>')
    return bloque(5, 'Plan de las maquetas a la app', s), cuenta

# ================================================================ BLOQUE 6
def b6():
    texto = fences(INSTR)[0]
    s = ('<p class="p-ctx">23 reglas para tus instrucciones personales, sacadas de las guías oficiales de Anthropic (verificadas el 12 oct). Las marcadas (CC) valen solo en Claude Code.</p>'
         + codigo('c-instr', 'Texto para pegar en tus instrucciones', texto))
    s += item(6, 'enl', 'Instrucciones: enlaces', None, '¿Con enlaces o sin?',
              rec(SIN + ' El texto viene sin enlaces.', True) + '<p class="p-otras">Sin enlaces ahorra unos 1,300 caracteres. Si los querés, se agrega al final una línea con los 8 enlaces. No está documentado cuánto texto admiten las instrucciones personales de claude.ai.</p>',
              [('Sin enlaces', 'sin enlaces', 'n'), ('Con los 8 enlaces', 'con los 8 enlaces', 'n')])
    s += '<h3 class="p-sub">Donde el documento te lleva la contraria</h3>'
    s += item(6, 'c1', 'Instrucciones C.1 (esfuerzo xhigh)', 'C.1', 'Esfuerzo: xhigh en todo',
              f'<p class="p-ped"><b>Decidiste (12 oct):</b> {q("memoria", "dale con xhigh todo bien, vos sabes mas que yo")}</p>'
              '<p class="p-rec"><b>Propuesta del documento:</b> xhigh solo en matemática, diseño y revisión; high para lo mecánico del rápido. Las guías piden empezar en el nivel por defecto y subir solo donde se midió mejora.</p>'
              '<p class="p-otras">Aplicarlo pide tocar `settings.json`: hoy todo corre en xhigh. Confianza media: no hay medición propia.</p>'.replace('`settings.json`', '<code>settings.json</code>'),
              [('Va la propuesta', 'va la propuesta', 'n'), ('Sigo con xhigh', 'sigo con xhigh', 'n')])
    s += item(6, 'c2', 'Instrucciones C.2 (memoria que se lee siempre)', 'C.2', 'Memoria que se lee siempre',
              f'<p class="p-ped">El arranque lee enteros ESTADO.md ({lineas("docs/ESTADO.md")} líneas, {kb("docs/ESTADO.md")} KB) y DECISIONES.md ({kb("docs/DECISIONES.md")} KB; tamaños medidos hoy) en cada sesión y después de cada compactado: unos 30 mil tokens, estimados, no medidos.</p>'
              '<p class="p-rec"><b>Propuesta del documento:</b> adelgazar ESTADO a lo vigente y mover la historia a la bitácora.</p>'
              '<p class="p-otras">Confianza alta en el costo; no está medido cuánto se pierde con menos. Es inferencia por analogía: las 200 líneas de las guías son para CLAUDE.md, no para archivos que un hook manda leer.</p>',
              [('Va la propuesta', 'va la propuesta', 'n'), ('Dejarlo así', 'dejarlo así', 'n')])
    return bloque(6, 'Instrucciones personales', s)

# ================================================================ BLOQUE 7
def b7():
    texto = MENSAJE.split('\n---\n', 1)[1].strip()
    s = ('<p class="p-ctx">Para pegar en el chat de la app cuando quieras. Trae tres cosas: <b>W23</b> (la raya del recorrido, con parche y prueba), <b>«36 %» → «36%»</b> y el <b>hook de memoria</b> (la memoria no se cargaba).</p>'
         + codigo('c-msg', 'Mensaje para el chat de la app', texto))
    s += item(7, 'msg', 'Mensaje para el chat de la app', None, None, '', None, 'Tu comentario sobre el mensaje (opcional)')
    return bloque(7, 'Mensaje para el chat de la app', s)

# ================================================================ BLOQUE 8
def b8():
    global A_N, A_MB
    n_bytes, A_N = mb_carpeta('docs/respaldo-auto/a1578a43'); A_MB = f'{n_bytes / 1e6:.1f}'.replace('.', ',')
    s = ('<div class="p-box"><b>Ya hecho</b><p>Se sacó <code>docs/respaldo-auto/8abb48eb/</code> de la rama (commit 4747df8). Tenía 93 mensajes tuyos tal cual y documentación de terceros copiada. Queda en la historia (0835b56).</p></div>'
         '<p class="p-ped">Lo que dijiste (10 oct): ' + q('respuestas', 'esta decisión la ibas a tomar en conjunto con el director') + '.</p>')
    s += item(8, 'w52', 'W52 (a1578a43)', 'W52', '¿Sacar también `a1578a43/`?',
              rec(SIN, True) + f'<p class="p-otras">Es otra carpeta del mismo respaldo automático: {A_N} archivos .md, {A_MB} MB (suma del tamaño de los archivos, no del disco). Trae <code>mensaje-wilmer-k-d1.md</code> (un mensaje tuyo). No la revisé archivo por archivo. Sacarla solo la quita de la rama; queda en la historia.</p>',
              [('Sí, sacarla', 'sí, sacarla', 'n'), ('Dejarla', 'dejarla', 'n')])
    return bloque(8, 'W52: el respaldo automático', s)

# ================================================================ BLOQUE 9
def parse_frases():
    secs = [('Consejos', '## Consejos'), ('¿Sabías que…?', '## ¿Sabías que…?'), ('Para vos', '## Para vos')]
    out = []
    for i, (nom, h) in enumerate(secs):
        a = FRASES.index(h); b = FRASES.index(secs[i + 1][1]) if i + 1 < len(secs) else len(FRASES)
        out.append((nom, re.findall(r'^(\d+)\. (.+)\n   - \*EN:\* (.+)$', FRASES[a:b], re.M)))
    return out
def b9():
    luna = '\n'.join(re.sub(r'^> ?', '', l) for l in re.findall(r'^>.*$', LUNA, re.M)).strip()
    assert luna.startswith('Te adjunto') and luna.endswith('transparente, como en las imágenes que te adjunto.')
    bl = fences(BALANZA); assert len(bl) == 3
    s = (f'<p class="p-ped">T2 y T3: {q("respuestas", "dame los prompts siempre para copiar, soy vago y no voy al md si uso el gui")}. '
         f'T8: {q("respuestas", "no me los diste, dame los que tengan para descargarlo y no ir a buscar el md")}.</p>')
    s += '<h3 class="p-sub">T2 · La ventana de noche con luna</h3>'
    s += (f'<p class="p-ctx">Pedido del 7 oct: {q("luna", "g2 el arte reducido se ve top y podríamos generar una imagen de noche igual pero con la luna en vez del sol")}. '
          '<b>Adjuntar dos imágenes:</b> <code>arte/aprobadas/1-nuevas-11-dia/sunrise-day.png</code> (el dibujo) y <code>arte/aprobadas/2-nuevas-11-noche/sunrise-night.png</code> (los colores de noche). La luna tiene que quedar donde está el sol: el arte reducido muestra solo la franja de arriba.</p>')
    s += codigo('c-luna', 'Prompt de la ventana con luna (en español)', luna)
    s += '<h3 class="p-sub">T3 · La pieza de «Tu plan» (hoy la balanza)</h3>'
    s += ('<p class="p-ctx">Tres bloques, en inglés. <b>Mandá primero el común</b>; el chorreador y el rediseño lo piden antes. '
          '<b>Adjuntar:</b> <code>hourglass-day.png</code>, <code>tendedero-day.png</code> y <code>calc-day.png</code>; para el rediseño, también <code>scale-day.png</code>. El chorreador es el recomendado.</p>')
    s += codigo('c-bal0', 'Bloque común', bl[0]) + codigo('c-bal1', '1 · Chorreador de café (recomendado)', bl[1]) + codigo('c-bal2', '2 · Rediseño de la balanza', bl[2])
    s += item(9, 'prompts', 'Prompts de la luna y la balanza', None, None, '', None, 'Tu comentario sobre estos prompts (opcional)')
    s += '<h3 class="p-sub">T8 · Las 56 frases que rotan en Tu plata</h3>'
    s += ('<p class="p-ctx">T8 pedía «' + cita('claude', 'Revisar los 6 consejos con ojo tico') + '». Hoy esos consejos son las 56 frases que rotan en Tu plata: una por día, con la fecha de Costa Rica. '
          'Español arriba, inglés debajo en gris. Tarea tuya: <b>revisar con ojo tico</b>.</p>')
    claves = [('f1', 'Consejos'), ('f2', 'Sabías que'), ('f3', 'Para vos')]
    tot = 0
    for (nom, fr), (k, corto) in zip(parse_frases(), claves):
        tot += len(fr)
        li = ''.join(f'<li><span class="n">{n}</span><span class="es">{esc(es)}</span><span class="en">{esc(en)}</span></li>' for n, es, en in fr)
        s += (f'<details class="p-mas" open id="{k}-l"><summary><span>{esc(nom)} <span class="p-tag ya">{len(fr)}</span></span></summary><div class="p-in"><ol class="p-fr">{li}</ol></div></details>')
        s += item(9, k, f'Frases: {corto}', None, None, '', None, f'Tu comentario sobre «{nom}» (opcional)')
    assert tot == 56
    return bloque(9, 'Lo que pediste copiar', s)

# ================================================================ armado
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

NAV = [('b1', '1', 'Maqueta O'), ('b2', '2', 'Ingreso'), ('b3', '3', 'PRO'), ('b4', '4', 'Casa'), ('b5', '5', 'Plan'), ('b6', '6', 'Instrucciones'), ('b7', '7', 'Chat de la app'), ('b8', '8', 'W52'), ('b9', '9', 'Prompts y frases')]
def construir():
    global USADAS, CAJAS
    USADAS = []; CAJAS = []
    cuerpo1 = b1(); cuerpo2 = b2(); cuerpo3 = b3(); cuerpo4 = b4(); cuerpo5, fases = b5(); cuerpo6 = b6(); cuerpo7 = b7(); cuerpo8 = b8(); cuerpo9 = b9()
    cuerpo = ''.join([cuerpo1, cuerpo2, cuerpo3, cuerpo4, cuerpo5, cuerpo6, cuerpo7, cuerpo8, cuerpo9])
    nav = ''.join(f'<a href="#{b}"><span>{n} {esc(t)}</span><span class="p-chc" data-bn="{b}"></span></a>' for b, n, t in NAV)
    t = open(f'{AQUI}/plantilla.html', encoding='utf-8').read()
    for marca, v in (('<!--@NAV@-->', nav), ('<!--@CUERPO@-->', cuerpo)):
        assert t.count(marca) == 1, marca
        t = t.replace(marca, v)
    t = ascii_seguro(t)
    assert all(ord(c) < 128 for c in t) and '(?<' not in t and 'data:image' not in t
    assert '__PRO__' not in t and '__ENLACE_INGRESO__' not in t and t.count(f'href="{ENLACE_INGRESO}"') == 1
    assert len(set(k for k, _, _ in CAJAS)) == len(CAJAS)
    return t

if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    texto = construir()
    open(f'{SALIDA}/index.html', 'w', encoding='utf-8').write(texto)
    dst = f'{SALIDA}/imagenes'
    if os.path.isdir(dst): shutil.rmtree(dst)   # solo las que la página usa
    os.makedirs(dst)
    for n in sorted(set(USADAS)): shutil.copy(f'{IMG_SRC}/{n}', f'{dst}/{n}')
    print(f'{SALIDA}/index.html', os.path.getsize(f'{SALIDA}/index.html'), 'bytes')
    print(len(CAJAS), 'cajas;', len(set(USADAS)), 'imágenes,', sum(os.path.getsize(f'{dst}/{n}') for n in set(USADAS)), 'bytes')
