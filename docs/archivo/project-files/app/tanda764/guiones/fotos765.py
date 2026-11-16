# Fotos del bloque «Para la v7.65 (Textos)» (preguntas 10 a 13). La 11 lleva la coma del monto puesta a mano (la maqueta no la pone; la app si). Mismo formato que fotos.py: 440 x 956, banda con la pregunta y la letra.
# Todo sale de la maqueta Q (d2b07e0a, servida en Q_URL); los cambios a mano son CSS o HTML inyectado en la pagina abierta.
# La pregunta 13 se mira a 320 px: la app se captura a 320 de ancho y va centrada en el cuadro de 440.
# Uso: python3 fotos765.py [nombre ...]   (sin nombres, todas)
import sys, os, io, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
from comun import *

SIN_AVISO = '#toast,#moreCue{display:none!important}'
FONDO = (233, 227, 214)   # --shot de la pagina de la tanda, alrededor de la vista de 320


def base(pg, extra=''):
    demo(pg, 'base', 'S.earned=ACH.map(a=>a.id);' + extra)
    pg.add_style_tag(content=SIN_AVISO)


# ---------- 10 · C19: la frase de «Ya pagué» (Carro: préstamo con póliza de ₡18,000) ----------
F3_HOY = {'es': 'Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.'}
F3_NUEVA = {'es': 'Lo que pagás por encima de los intereses, comisiones y cargos baja tu deuda y trae horas a casa.'}

def frase(pg, cual):
    base(pg)
    hoy = pg.evaluate("t('px_pf3')")
    assert hoy == F3_HOY['es'], hoy   # la frase de la Q es la F3 que elegiste (W4 c)
    pg.evaluate("shPay('d3',215000)"); pg.wait_for_timeout(800)
    s = F3_NUEVA['es'] if cual == 'A' else hoy
    # debajo de las dos cajitas, como en PM6 (2) del plan; la hoja de la Q hoy no la muestra ahi
    pg.evaluate("s=>{const d=document.querySelector('#sheet .e1-duo');if(!d)throw new Error('sin cajitas');d.insertAdjacentHTML('afterend','<p class=\"hint\" style=\"margin:10px 0 4px\">'+s+'</p>')}", s)

p10A = lambda pg: frase(pg, 'A')
p10B = lambda pg: frase(pg, 'B')


# ---------- 11 · PM10 (C29): el ingles de O6c en «Cuánto pago al mes» ----------
def ingles(pg, cual):
    base(pg, "S.lang='en';")
    lab = pg.evaluate("t('f_budget')")
    assert lab == 'Extra, toward your debts', lab
    pg.evaluate('shBudget()'); pg.wait_for_timeout(800)
    # la maqueta abre el campo sin coma (Q7 del libro); la app la pone desde la v7.60: se pone a mano para que la foto se vea como la app
    v = pg.evaluate("()=>{const i=document.querySelector('#bAmt');const n=Number(String(i.value).replace(/[^0-9.]/g,''));i.value=n.toLocaleString('en-US');return i.value}")
    assert v == '84,500', v
    if cual == 'A':
        n = pg.evaluate("()=>{let n=0;document.querySelectorAll('#sheet label').forEach(l=>{if(l.textContent.trim()==='Extra, toward your debts'){l.textContent='On top, toward your debts';n++;}});return n}")
        assert n == 1, n

p11A = lambda pg: ingles(pg, 'A')
p11B = lambda pg: ingles(pg, 'B')


# ---------- 12 · PM13: la barra de las tarjetas del carrusel de Deudas ----------
def barra(pg, alto):
    base(pg)
    if alto != 4:
        pg.add_style_tag(content='.dcar-bar{height:%dpx!important}' % alto)
    tab(pg, 'debts')
    scroll_a(pg, '#dcarH', 150)
    h = pg.evaluate("document.querySelector('.dcar-bar').getBoundingClientRect().height")
    assert abs(h - alto) < .5, h

p12A = lambda pg: barra(pg, 4)
p12B = lambda pg: barra(pg, 18)
p12C = lambda pg: barra(pg, 12)


# ---------- 13 · PM13: O1a a 320, «faltan ₡600,000 · ago 2027» ----------
def siguiente(pg, cual):
    base(pg)
    if cual == 'B':   # siempre en dos renglones, sin el «·» (lo que la Q ya hace cuando no cabe)
        pg.add_style_tag(content='.px-mw .px-w{display:block!important}.px-mw .px-dot{display:none!important}')
    tab(pg, 'savings')
    scroll_a(pg, '#goalMini', 250)
    pg.wait_for_timeout(300)
    r = pg.evaluate("()=>{const m=document.querySelector('#goalMini .px-m'),w=document.querySelector('#goalMini .px-w');return w.getBoundingClientRect().top-m.getBoundingClientRect().top}")
    dos = r > 4
    assert dos == (cual == 'B' or W_APP > 320), (cual, r)

p13A = lambda pg: siguiente(pg, 'A')
p13B = lambda pg: siguiente(pg, 'B')

W_APP = 440


def foto_ancho(f, nombre, url, preg, op, fuente, prep, ancho):
    """Como Fotos.foto, pero la app se captura a `ancho` px y va centrada en el cuadro de 440."""
    global W_APP
    W_APP = ancho
    bctx = f.br.new_context(device_scale_factor=DSF); bp = bctx.new_page()
    png, bh = band_png(bp, preg, op, fuente); bctx.close()
    ctx = f.br.new_context(viewport={'width': ancho, 'height': H - bh}, device_scale_factor=DSF, service_workers='block',
                           color_scheme='light', locale='es-CR', reduced_motion='reduce')
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: f.errores.append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and f.errores.append('console: ' + m.text))
    pg.clock.set_fixed_time(NOW); pg.goto(url); pg.wait_for_timeout(400)
    prep(pg); pg.wait_for_timeout(500)
    shot = pg.screenshot(type='png'); ctx.close()
    a = Image.open(io.BytesIO(png)).convert('RGB'); b = Image.open(io.BytesIO(shot)).convert('RGB')
    im = Image.new('RGB', (W * DSF, H * DSF), FONDO)
    im.paste(a, (0, 0)); im.paste(b, ((W * DSF - b.width) // 2, a.height))
    ruta = os.path.join(OUT, nombre)
    im.save(ruta, 'JPEG', quality=82, optimize=True, progressive=True)
    W_APP = 440
    return ruta


P10 = '10 · ¿Qué frase va en «Ya pagué»?'
P11 = '11 · En inglés, ¿cómo se llama lo de más?'
P12 = '12 · ¿Qué alto tiene la barra del carrusel de Deudas?'
P13 = '13 · A 320 px: ¿«faltan · fecha» en una línea o en dos?'
FOTOS = [
    # nombre, url, pregunta, opcion, fuente, preparar, ancho de la app
    ('p10-A.jpg', Q, P10, 'A · «…intereses, comisiones y cargos…»', 'Maqueta Q con el cambio a mano · Carro, préstamo con póliza', p10A, 440),
    ('p10-B.jpg', Q, P10, 'B · «…por encima de los intereses…»', 'Maqueta Q con el cambio a mano · Carro, préstamo con póliza', p10B, 440),
    ('p11-A.jpg', Q, P11, 'A · «On top, toward your debts»', 'Maqueta Q en inglés con el cambio a mano (y la coma)', p11A, 440),
    ('p11-B.jpg', Q, P11, 'B · «Extra, toward your debts»', 'Maqueta Q en inglés (la coma, a mano)', p11B, 440),
    ('p12-A.jpg', Q, P12, 'A · 4 px, como la maqueta', 'Maqueta Q, tal cual', p12A, 440),
    ('p12-B.jpg', Q, P12, 'B · 18 px, como camino, ahorro y álbum', 'Maqueta Q con el cambio a mano', p12B, 440),
    ('p12-C.jpg', Q, P12, 'C · 12 px, como las barras del mes (10b)', 'Maqueta Q con el cambio a mano', p12C, 440),
    ('p13-A.jpg', Q, P13, 'A · En una línea, con «·»', 'Maqueta Q, tal cual, a 320 px de ancho', p13A, 320),
    ('p13-B.jpg', Q, P13, 'B · Siempre en dos renglones, sin «·»', 'Maqueta Q con el cambio a mano, a 320 px de ancho', p13B, 320),
    ('p13-440.jpg', Q, P13, 'A y B se ven igual a 440: dos renglones', 'Maqueta Q, tal cual, a 440 px (tu teléfono)', p13A, 440),
]

if __name__ == '__main__':
    pedir = set(sys.argv[1:])
    f = Fotos()
    for nombre, url, preg, op, fuente, prep, ancho in FOTOS:
        if pedir and nombre not in pedir and nombre.split('.')[0] not in pedir:
            continue
        print(foto_ancho(f, nombre, url, preg, op, fuente, prep, ancho))
    print(json.dumps({'errores': f.errores}, ensure_ascii=False))
    f.cerrar()
