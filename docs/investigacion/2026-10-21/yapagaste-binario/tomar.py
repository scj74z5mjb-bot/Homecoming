# Fotos de la pregunta «¿Ya pagaste? · el segundo botón» (21 oct). Maquetas sobre una COPIA del PRO (worktree wYP2, origin/proto/v770 @ d4dcacb); nada se guarda en el repo.
# La tarjeta, el aviso nuevo y la hojita no existen: se arman con las clases de la app (card nudge, cajita(), btn, toast(), openSheet()).
# Montos: P1 de la versión 6 (ejemplos767.py) el 30 oct y monthPayments() el 1 y el 2 nov. Caso E2: Préstamo vence el 5, Visa el 15, te pagan el 30, octubre pagado.
# Uso: CHROME=... python3 tomar.py
import os, io, json
from playwright.sync_api import sync_playwright
from PIL import Image
SP = '/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad'
APP = 'file://' + SP + '/wYP2/app/index.html'
OUT = SP + '/yapagaste-binario/fotos'
EJ = '/home/user/Homecoming/docs/investigacion/2026-10-20/v767/ejemplos767.py'
src = open(EJ, encoding='utf-8').read(); i = src.index('P1PAR_V6="""') + len('P1PAR_V6="""'); P1V6 = src[i:src.index('"""', i)]
CR = '-06:00'
SETUP = """([debts,budget,payday])=>{S.lang='es';S.cur='₡';S.name='Ana';S.onboarded=true;S.toured=true;S.planDone=true;S.demo=undefined;S.theme='light';S.debts=debts.map(d=>({...d}));
  S.budget=budget;S.method='snowball';S.payday=payday;S.salary=650000;S.essentials=300000;S.fund={balance:0,monthly:0};S.yearly=[];S.payments=[];S.aguinaldo=0;
  S.nudge={inst:'2099-01-01',bk:'2099-01-01'};S.bkAt='2099-01-01';save(true);applyTheme();window._nh0=window._nh0||nudgeHTML;render(true);return true;}"""
PAY = """([name])=>{const d=S.debts.find(x=>x.name===name),x=monthPayments().find(r=>r.d.id===d.id&&!r.paid);shPay(d.id,x.amount);payConfirm(d.id);return d.balance;}"""
CARD = """([title,rows,yes,no])=>{const H=`<section class="card nudge" id="ypCard"><p class="nudge-q">${title}</p><div class="cajitas" style="margin:12px 0 0">${rows.map(r=>cajita('','','',esc(r[0]),money(r[1]),r[2])).join('')}</div><div class="btnrow"><button class="btn small">${yes}</button><button class="btn soft small">${no}</button></div></section>`;
  nudgeHTML=function(){return H;};render(true);return true;}"""
SIN = "()=>{nudgeHTML=window._nh0;render(true);return true;}"
HOJITA = """()=>{openSheet(`<h3>¿Cuándo te pregunto de nuevo?</h3><div style="display:grid;gap:10px;margin-top:16px"><button class="btn soft wide">Mañana</button><button class="btn soft wide">En 2 días</button><button class="btn soft wide">En 3 días</button></div>`);return 1;}"""
HOJA_NOV = """(a)=>{const mp0=monthPayments;const rows=S.debts.map(d=>({d,amount:a[d.name],paid:undefined,paidTotal:0,part:0,target:false,clears:false,plan:a[d.name]})).sort((x,y)=>x.d.due-y.d.due);rows.done=new Set();rows.covered=new Set();
  monthPayments=function(){return rows;};shMonth();const h3=document.querySelector('#sheet h3');if(h3)h3.textContent='Pagos de noviembre';monthPayments=mp0;return 1;}"""
E2 = [{'id': 'v1', 'name': 'Visa', 'type': 'card', 'balance': 120000, 'apr': 40, 'min': 10000, 'due': 15, 'ins': 0},
      {'id': 'p1', 'name': 'Préstamo', 'type': 'loan', 'balance': 800000, 'apr': 24, 'min': 35000, 'due': 5, 'ins': 0}]
TIT = '¿Ya pagaste lo que vence hasta el 29 de noviembre?'
hechas = []


def banda(pg, txt):
    pg.set_content(f"<html><body style='margin:0;background:#304DB5;color:#fff;font:600 15px/1.35 Inter,Liberation Sans,sans-serif'><div id=b style='padding:10px 16px;width:408px'>{txt}</div></body></html>")
    return pg.locator('#b').screenshot()


with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME'))
    ctx = b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, locale='es-CR', timezone_id='America/Costa_Rica', color_scheme='light')
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.clock.set_fixed_time('2026-10-01T10:00:00' + CR); pg.goto(APP); pg.wait_for_timeout(400)
    pg.evaluate(SETUP, [E2, 80000, 30])

    def dia(f):
        pg.clock.set_fixed_time(f + 'T10:00:00' + CR); pg.evaluate('()=>{closeSheet(true);render(true);window.scrollTo(0,0)}'); pg.wait_for_timeout(120)

    def pagar(f, name):
        dia(f); pg.evaluate(PAY, [name]); pg.wait_for_timeout(500); pg.evaluate('()=>{closeSheet(true);render(true);}'); pg.wait_for_timeout(120)

    def foto(n, txt, si=(), no=(), hide_toast=True):
        pg.evaluate("(h)=>{let st=document.getElementById('ypcss');if(!st){st=document.createElement('style');st.id='ypcss';document.head.appendChild(st);}st.textContent='#moreCue{display:none!important}'+(h?'#toast{display:none!important}':'');}", hide_toast)
        pg.wait_for_timeout(700)
        t = pg.evaluate("()=>document.body.innerText")
        for x in si: assert x in t, (n, 'falta', x)
        for x in no: assert x not in t, (n, 'sobra', x)
        img = pg.screenshot()
        bp = ctx.new_page(); top = banda(bp, txt); bp.close()
        a = Image.open(io.BytesIO(top)); c = Image.open(io.BytesIO(img))
        z = Image.new('RGB', (c.width, a.height + c.height), 'white'); z.paste(a, (0, 0)); z.paste(c, (0, a.height))
        z.save(f'{OUT}/{n}.webp', 'WEBP', quality=82); hechas.append([n, errs[:]]); print(n, errs)

    pagar('2026-10-05', 'Préstamo'); pagar('2026-10-15', 'Visa'); dia('2026-10-30')
    a = dict(pg.evaluate('()=>(' + P1V6 + ')([])')); print('P1 30 oct', a)
    rows = lambda a: [['Préstamo', a['Préstamo'], '5 de noviembre'], ['Visa', a['Visa'], '15 de noviembre']]

    # A y B · 1: la tarjeta con «Recordame»
    pg.evaluate(CARD, [TIT, rows(a), 'Sí', 'Recordame']); foto('ab-1-tarjeta', '30 oct · te pagan: sale la tarjeta. Maqueta.', si=[TIT, 'Recordame', '₡35,000', '₡45,000'])
    # «Sí» (las tres): la hoja con lo de noviembre
    pg.evaluate(HOJA_NOV, a); pg.wait_for_timeout(600); foto('si-hoja', '«Sí»: la tarjeta se va y se abre la hoja (tu 2 B·a). Maqueta.', si=['Pagos de noviembre', 'Ya pagué'])
    pg.evaluate('()=>{closeSheet(true);render(true);}')
    # A · 2: la tarjeta se va y el aviso
    pg.evaluate(SIN); pg.evaluate("()=>toast('Te pregunto de nuevo en 2 días.')"); foto('a-2-aviso', '«Recordame»: la tarjeta se va y sale un aviso. Maqueta.', si=['Te pregunto de nuevo en 2 días.'], no=[TIT], hide_toast=False)
    # A · 3: 31 oct, recargás: no sale (es el PRO tal cual)
    dia('2026-10-31'); pg.reload(); pg.wait_for_timeout(500); pg.evaluate('()=>{window._nh0=nudgeHTML;render(true);}')
    foto('a-3-espera', '31 oct · recargás: no sale. Pantalla del PRO tal cual.', no=[TIT])
    # A · 4: 1 nov, vuelve (filas reales de noviembre)
    dia('2026-11-01'); n1 = {x['n']: x['a'] for x in pg.evaluate("()=>monthPayments().filter(x=>!x.paid).map(x=>({n:x.d.name,a:x.amount}))")}; print('1 nov', n1)
    assert n1 == a, (n1, a)
    pg.evaluate(CARD, [TIT, rows(n1), 'Sí', 'Recordame']); foto('a-4-vuelve', '1 nov · a los 2 días, vuelve. Maqueta.', si=[TIT, 'Recordame'])
    # B · 2: la hojita
    dia('2026-10-30'); pg.evaluate(CARD, [TIT, rows(a), 'Sí', 'Recordame']); pg.evaluate(HOJITA); pg.wait_for_timeout(600)
    foto('b-2-hojita', '«Recordame» abre una hojita. Maqueta.', si=['¿Cuándo te pregunto de nuevo?', 'Mañana', 'En 2 días', 'En 3 días'])
    # B · 3: elegís «En 3 días»: la tarjeta se va, sin aviso
    pg.evaluate('()=>{closeSheet(true);}'); pg.evaluate(SIN); foto('b-3-sin', '«En 3 días»: la hojita y la tarjeta se van. Maqueta.', no=[TIT])
    # B · 4: 2 nov, vuelve
    dia('2026-11-02'); n2 = {x['n']: x['a'] for x in pg.evaluate("()=>monthPayments().filter(x=>!x.paid).map(x=>({n:x.d.name,a:x.amount}))")}; assert n2 == a, n2
    pg.evaluate(CARD, [TIT, rows(n2), 'Sí', 'Recordame']); foto('b-4-vuelve', '2 nov · a los 3 días, vuelve. Maqueta.', si=[TIT])
    # C · 1: «Todavía no»
    dia('2026-10-30'); pg.evaluate(CARD, [TIT, rows(a), 'Sí', 'Todavía no']); foto('c-1-tarjeta', '30 oct · la tarjeta, como está hoy en el borrador. Maqueta.', si=['Todavía no'])
    # C · 2: 30 oct, se va hasta tu próximo día de pago
    pg.evaluate(SIN); foto('c-2-sin', '«Todavía no»: se va hasta el 30 nov. Pantalla del PRO tal cual.', no=[TIT])
    # C · 3: 1 nov, Hoy pide el préstamo, sin tarjeta
    dia('2026-11-01'); foto('c-3-1nov', '1 nov · Hoy pide el pago, sin la tarjeta. Pantalla del PRO tal cual.', si=['₡35,000', 'Préstamo'], no=[TIT])
    ctx.close(); b.close()
json.dump(hechas, open(OUT + '/../fotos.json', 'w'), ensure_ascii=False, indent=1)
assert all(not e for _, e in hechas), hechas
print('ok', len(hechas))
