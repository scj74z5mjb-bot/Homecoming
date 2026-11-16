# Fotos de la tanda v7.64. Una por opcion, 440 x 956, con la pregunta y la letra en la banda de arriba.
# Fuentes: APP = la v7.63 (proto/v763 @ 44065e6); Q = la maqueta Q de Diseno (d2b07e0a), que trae H2, N (aj-2) y O.
# Todo cambio "a mano" es CSS o HTML inyectado en la pagina abierta: no se toca ningun archivo de la app ni de la maqueta.
# Uso: python3 fotos.py [nombre ...]   (sin nombres, todas)
import sys, json
sys.path.insert(0, __import__('os').path.dirname(__file__))
from comun import *

IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
SIN_AVISO = '#toast,#moreCue{display:none!important}'   # el aviso de logro y la pastilla «Más abajo» taparían lo que se compara (las dos son de la app, no se quitan del todo)


def base(pg, k='base', extra=''):
    demo(pg, k, 'S.earned=ACH.map(a=>a.id);' + extra)
    pg.add_style_tag(content=SIN_AVISO)


def css(pg, s):
    pg.add_style_tag(content=s)


# ---------- 1 · PM2: la fila de plata extra ----------
def p1A(pg):  # la v7.63 tal cual
    base(pg)

def p1B(pg):  # la Q tal cual
    base(pg)

# ---------- 2 · PM3: el rotulo de la cajita ----------
def p2A(pg):
    base(pg); scroll_a(pg, '#extraCard', 140)

def p2B(pg):
    base(pg); scroll_a(pg, '#extraCard', 140)

# ---------- 3 · PM4: los avisos (Q con cambio a mano) ----------
# La tasa que supuso la bienvenida (20 %, aprAssumed): esa no tiene paso «Revisá una tasa» en Hoy; la de «No la sé» (aprUnknown) ya lo tiene.
W10 = "S.debts.forEach((d,i)=>{if(d.type!=='cuotas'&&!S.debts.some(x=>x.aprAssumed)){d.aprAssumed=true;d.apr=20;}});"

def avisos(pg, cual):
    base(pg, 'cuotas', W10)
    datos = pg.evaluate("""()=>{const hot=S.debts.some(d=>d.balance>.005&&d.apr>0),td=hot?S.debts.reduce((s,d)=>s+(d.type==='cuotas'?0:d.balance),0):totalDebt(),cuoT=totalDebt()-td,
      a=S.debts.find(d=>d.balance>.005&&aprAssumed(d));
      return {hora:t('hours_sub',{hourly:money(hourly())}),total:money(td),cuo:cuoT>.005?t('hours_cuo',{amount:money(cuoT)}):'',apr:a?t('apr_note',{rate:esc(a.apr)}):''}}""")
    assert datos['cuo'] and datos['apr'], datos
    linea = lambda s: f'<p class="body" style="margin:0 0 10px;color:var(--muted)">{s}</p>'
    if cual == 'A':   # la hora dentro de la cajita; tasa y cuotas debajo de las cajitas, solo cuando aplican
        pg.evaluate("h=>{const s=document.querySelector('#hoursCard .sub');s.textContent=h;}", datos['hora'])
        html = f'<div id="w10" style="margin:-4px 0 18px">{linea(datos["apr"])}{linea(datos["cuo"])}</div>'
    elif cual == 'B':  # solo la tasa supuesta
        html = f'<div id="w10" style="margin:-4px 0 18px">{linea(datos["apr"])}</div>'
    else:              # los tres en una tarjeta propia
        html = (f'<section class="card" id="w10"><p class="body" style="margin:0 0 10px">{datos["total"]} · {datos["hora"]}</p>'
                f'{linea(datos["cuo"])}{linea(datos["apr"]).replace("margin:0 0 10px", "margin:0")}</section>')
    pg.evaluate("h=>{document.querySelector('#view .e1-duo').insertAdjacentHTML('afterend',h)}", html)
    scroll_a(pg, '#view .e1-duo', 70)

p3A = lambda pg: avisos(pg, 'A')
p3B = lambda pg: avisos(pg, 'B')
p3C = lambda pg: avisos(pg, 'C')

# ---------- 4 · PM5: ahorro en 0 ----------
FONDO0 = "S.fund=Object.assign({},S.fund,{balance:0,log:[]});"

def p4A(pg):  # la Q tal cual: cajita con solo el numero; al tocarla, la hoja dice la frase
    base(pg, 'base', FONDO0)
    scroll_a(pg, '#view .e1-duo', 30)
    pg.click('#fundMini')
    pg.wait_for_timeout(700)

def p4B(pg):  # la frase dentro de la cajita (a mano)
    base(pg, 'base', FONDO0)
    pg.evaluate("()=>{const s=document.querySelector('#fundMini .sub');s.textContent=t('sav_hero_zero');}")
    scroll_a(pg, '#view .e1-duo', 30)

# ---------- 5 · C16: tarjetas de U3 ----------
def tarjeta_u3(pg):
    # Los textos salen de la v7.63 (inst_card, inst_how, name_later); el CSS de .card.nudge es el de la v7.63, linea 475.
    return T63['u3']

def u3(pg, donde):
    base(pg)
    css(pg, '.card.nudge .nudge-q{margin:0;font-size:var(--t-lectura);line-height:1.5;color:var(--text);font-weight:650}.card.nudge .btnrow{margin-top:12px;display:flex;gap:10px}.card.nudge .btnrow .btn{min-width:0;flex:1}')
    sel = {'A': ('#view .focus-card', 'afterend'), 'B': ('#view .e1-duo', 'afterend'), 'C': ('#moneyTip', 'afterend')}[donde]
    pg.evaluate("([s,w,h])=>{const e=document.querySelector(s);if(!e)throw new Error('no esta '+s);e.insertAdjacentHTML(w,h)}", [sel[0], sel[1], T63['u3']])
    if donde == 'A':
        scroll_a(pg, '#view .focus-card', 20)
    else:
        scroll_a(pg, '#extraCard', 10)

p5A = lambda pg: u3(pg, 'A')
p5B = lambda pg: u3(pg, 'B')
p5C = lambda pg: u3(pg, 'C')

# ---------- 6 · PM7: pago a medias en «Pagos de este mes» (Q con cambio a mano) ----------
def medias(pg, estado):
    base(pg)
    pg.evaluate('shMonth()')
    pg.wait_for_timeout(600)
    # segunda fila (Prestamo Popular, ₡165,000): pagaste ₡100,000; falta ₡65,000 (como la v7.63: el monto de la fila es lo que falta)
    pg.evaluate("""est=>{const rows=[...document.querySelectorAll('#sheet #payList > *')];const r=rows[1];if(!r)throw new Error('sin fila 2');
      const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.nodeValue.includes('165,000'))n.nodeValue=n.nodeValue.replace('165,000','65,000');if(n.nodeValue.trim()==='Por pagar')n.nodeValue=est;}}""", estado)

p6A = lambda pg: medias(pg, 'Faltan ₡65,000')
p6B = lambda pg: medias(pg, 'Por pagar')

# ---------- 7 · PM11: deslizar una fila de Deudas ----------
def p7A(pg):
    base(pg); tab(pg, 'debts')
    pg.evaluate("dList=true;render(true)"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('.lsw').classList.add('open')")
    scroll_a(pg, '#view .lsw', 120)

def p7B(pg):
    base(pg); tab(pg, 'debts')
    pg.evaluate("dList=true;render(true)"); pg.wait_for_timeout(300)
    scroll_a(pg, '#view .lsw', 120)

# ---------- 8 · C31: el aguinaldo ----------
def p8A(pg):  # la v7.63: la tarjeta «Tu aguinaldo» sigue en Tu plata
    base(pg); tab(pg, 'savings')
    scroll_a(pg, '#agui', 330)

def p8B(pg):  # la v7.63 con el aguinaldo pasado a mano a la hoja «Lo que te llega al mes» de hoy
    base(pg); tab(pg, 'savings')
    pg.evaluate("""()=>{const a=document.getElementById('agui').closest('section');window.__agui=a.outerHTML;}""")
    pg.evaluate("shSetField('sal')"); pg.wait_for_timeout(700)
    pg.evaluate("""()=>{const h=document.querySelector('#sheet');const d=document.createElement('div');d.innerHTML=window.__agui;const s=d.firstElementChild;
      s.querySelectorAll('.card-art').forEach(x=>x.remove());s.className='';s.style.cssText='margin-top:18px;padding-top:14px;border-top:1px solid var(--hair)';
      const btn=h.querySelector('.btnrow')||h.lastElementChild;btn.before(s);}""")
    pg.wait_for_timeout(300)

T63 = {}
FOTOS = [
    # nombre, url, pregunta (banda), opcion (banda), fuente (banda), preparar
    ('p1-A.jpg', APP, '1 · ¿Qué dice la fila de plata extra en Hoy?', 'A · «Anotar un pago extra»', 'La app de hoy (v7.63)', p1A),
    ('p1-B.jpg', Q, '1 · ¿Qué dice la fila de plata extra en Hoy?', 'B · «¿Te cayó plata extra?»', 'Maqueta Q (H2)', p1B),
    ('p2-A.jpg', APP, '2 · ¿Qué rótulo lleva la cajita de lo que te queda?', 'A · «Hasta tu día de pago»', 'La app de hoy (v7.63)', p2A),
    ('p2-B.jpg', Q, '2 · ¿Qué rótulo lleva la cajita de lo que te queda?', 'B · «Hasta que te paguen»', 'Maqueta Q (H2)', p2B),
    ('p3-A.jpg', Q, '3 · ¿Qué avisos de las horas vuelven a Hoy?', 'A · La hora en la cajita; tasa supuesta y cuotas debajo', 'Maqueta Q con el cambio a mano', p3A),
    ('p3-B.jpg', Q, '3 · ¿Qué avisos de las horas vuelven a Hoy?', 'B · Solo la tasa supuesta, debajo de las cajitas', 'Maqueta Q con el cambio a mano', p3B),
    ('p3-C.jpg', Q, '3 · ¿Qué avisos de las horas vuelven a Hoy?', 'C · Los tres en una tarjeta debajo de las cajitas', 'Maqueta Q con el cambio a mano', p3C),
    ('p4-A.jpg', Q, '4 · Ahorro en ₡0: ¿dónde va la frase?', 'A · Al abrir la cajita (la cajita dice solo ₡0)', 'Maqueta Q (O4 · W11 b), con la hoja abierta', p4A),
    ('p4-B.jpg', Q, '4 · Ahorro en ₡0: ¿dónde va la frase?', 'B · Dentro de la cajita', 'Maqueta Q con el cambio a mano', p4B),
    ('p5-A.jpg', Q, '5 · ¿Dónde va la tarjeta de instalar o de copia?', 'A · Debajo del pago, antes de la plata extra', 'Maqueta Q + tarjeta de la v7.62, a mano', p5A),
    ('p5-B.jpg', Q, '5 · ¿Dónde va la tarjeta de instalar o de copia?', 'B · Debajo de las cuatro cajitas', 'Maqueta Q + tarjeta de la v7.62, a mano', p5B),
    ('p5-C.jpg', Q, '5 · ¿Dónde va la tarjeta de instalar o de copia?', 'C · Al final, antes de «¿Cómo funciona…?»', 'Maqueta Q + tarjeta de la v7.62, a mano', p5C),
    ('p6-A.jpg', Q, '6 · Pagos de este mes: ¿qué dice una deuda pagada a medias?', 'A · «Faltan ₡65,000»', 'Maqueta Q con el cambio a mano', p6A),
    ('p6-B.jpg', Q, '6 · Pagos de este mes: ¿qué dice una deuda pagada a medias?', 'B · «Por pagar», como las demás', 'Maqueta Q con el cambio a mano', p6B),
    ('p7-A.jpg', Q, '7 · ¿Se queda deslizar una fila de Deudas para «Ya pagué»?', 'A · Se queda (fila deslizada)', 'Maqueta Q', p7A),
    ('p7-B.jpg', Q, '7 · ¿Se queda deslizar una fila de Deudas para «Ya pagué»?', 'B · Se quita (la lista sin gesto)', 'Maqueta Q', p7B),
    ('p8-A.jpg', APP, '8 · ¿Cuándo sale el aguinaldo de Tu plata?', 'A · En la v7.66, con la hoja nueva', 'La app de hoy (v7.63)', p8A),
    ('p8-B.jpg', APP, '8 · ¿Cuándo sale el aguinaldo de Tu plata?', 'B · Ya en la v7.64, a la hoja de hoy', 'La app de hoy con el cambio a mano', p8B),
    # 9 · Ajustes: las fotos salen de las capturas de Diseño con fotos_aj2.py (17 oct).
    # (PM15, el cuarto sticker, salió de la tanda: ya está decidido en O10 A.)
]


def textos_v763(f):
    ctx, pg = f.nueva(APP, 600)
    T63['u3'] = pg.evaluate("""()=>`<section class="card nudge" id="instCard"><p class="nudge-q">${t('inst_card')}</p><div class="btnrow"><button class="btn small">${t('inst_how')}</button><button class="btn soft small">${t('name_later')}</button></div></section>`""")
    ctx.close()


if __name__ == '__main__':
    pedir = set(sys.argv[1:])
    f = Fotos()
    textos_v763(f)
    for nombre, url, preg, op, fuente, prep in FOTOS:
        if pedir and nombre not in pedir and nombre.split('.')[0] not in pedir:
            continue
        print(f.foto(nombre, url, preg, op, fuente, prep))
    print(json.dumps({'errores': f.errores}, ensure_ascii=False))
    f.cerrar()
