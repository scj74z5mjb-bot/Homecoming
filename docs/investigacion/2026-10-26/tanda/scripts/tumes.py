# Preguntas 1 y 2 · «Tu mes» del PRO. Copia de proto/v770 (worktree wT26b). Las maquetas cambian la página abierta (un texto del diccionario, dos barras); el archivo no cambia.
import sys, json; sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/tanda26')
from comun import *
from playwright.sync_api import sync_playwright
APP = 'file://' + SP + '/wT26b/app/index.html'
HOY = '2026-10-28'
# 28 oct (te pagaron el 24): un pago anotado (el que toca), ₡30,000 apartados y, en el PRO, tres gastos anotados.
DATOS = """()=>{const x=monthPayments().find(r=>!r.paid);shPay(x.d.id,x.amount);payConfirm(x.d.id);closeSheet(true);
  S.fund.log.push({id:'f9',date:'2026-10-25',amount:30000});S.fund.balance+=30000;
  S.pro={on:true,g:[{id:'g1',d:'2026-10-25',a:180000,k:'com',g:'b',m:'Súper',src:'mano'},{id:'g2',d:'2026-10-26',a:45000,k:'pas',g:'b',m:'',src:'mano'},{id:'g3',d:'2026-10-27',a:12000,k:'gus',g:'q',m:'',src:'mano'}],q:{on:false,a:0}};
  save(true);tab='savings';render(true);return x.d.name;}"""
VER = "()=>{document.getElementById('payOrder').scrollIntoView({block:'center'});}"
LEE = """()=>{const o=document.getElementById('payOrder');return {txt:o.innerText,barras:[...o.querySelectorAll('.pfbar')].map(b=>{const r=b.closest('.row-btn,.mn-tot');return (r.querySelector('.name')||r).innerText.split('\\n')[0]+' '+b.querySelector('i').style.width;}),frase:!!document.getElementById('pfOkHint'),pfReady:pfReady(),proOn:proOn()};}"""
MAQ_A = """()=>{const PB=proBars(),o=document.getElementById('payOrder');const put=(lab,c,w)=>{const r=[...o.querySelectorAll('.row-btn')].find(b=>b.querySelector('.name').innerText.startsWith(lab));if(r&&w!=null){r.classList.add('pfb');r.insertAdjacentHTML('beforeend',pfBar(c,w));}};
  put(t('mn_o_debts'),'--ring-2',PB.debt);put(t('mn_o_fund'),'--ring-3',PB.fund);return {debt:PB.debt,fund:PB.fund};}"""
res = {}
def paso2(pg):
    pg.evaluate("()=>{window.scrollTo(0,0);startTour('savings');}")
    pg.wait_for_function("()=>{const t=document.getElementById('tour');return t&&!t.hidden&&/[12] de 2/.test(t.innerText);}", timeout=8000); pg.wait_for_timeout(900)
    if '1 de 2' in pg.evaluate("()=>document.getElementById('tour').innerText"): pg.locator('#tour button').filter(has_text='Siguiente').click()
    pg.wait_for_function("()=>{const t=document.getElementById('tour');return t&&!t.hidden&&t.innerText.includes('2 de 2');}", timeout=8000); pg.wait_for_timeout(1400)
with sync_playwright() as p:
    b, ctx, pg, errs = launch(p, 'light')
    pg.clock.set_fixed_time(HOY + 'T10:00:00' + CR); pg.goto(APP); pg.wait_for_timeout(500)
    pg.evaluate(SETUP, ['light']); pg.wait_for_timeout(200)
    res['pagado'] = pg.evaluate(DATOS); pg.wait_for_timeout(600)
    # B · con el PRO (hoy en proto/v770)
    pg.evaluate(VER); res['con_pro'] = pg.evaluate(LEE); res['fotos'] = {'q2-pro': foto(pg, 'q2-pro')}
    assert res['con_pro']['frase'] and len(res['con_pro']['barras']) == 4, res['con_pro']
    # Q1 · el consejo «Tu mes» del recorrido con el PRO, hoy
    paso2(pg)
    res['consejo_hoy'] = pg.evaluate("()=>document.getElementById('tour').innerText")
    assert 'El ✓ aparece solo cuando' in res['consejo_hoy'], res['consejo_hoy']
    res['fotos']['q1-consejo-hoy'] = foto(pg, 'q1-consejo-hoy')
    pg.evaluate("()=>endTour()"); pg.wait_for_timeout(600); pg.reload(); pg.wait_for_timeout(800); pg.evaluate("()=>{tab='savings';render(true);}"); pg.wait_for_timeout(500)
    # Q1 · maqueta «Sí»: con el PRO listo, el consejo sin la frase del ✓
    pg.evaluate("()=>{I18N.es.ct_mn2_b='Lo que te llega, menos lo que sale, es lo que te queda.';}"); paso2(pg)
    res['consejo_si'] = pg.evaluate("()=>document.getElementById('tour').innerText")
    assert 'El ✓' not in res['consejo_si'] and 'Lo que te llega, menos' in res['consejo_si'], res['consejo_si']
    res['fotos']['q1-consejo-si'] = foto(pg, 'q1-consejo-si')
    pg.evaluate("()=>endTour()"); pg.wait_for_timeout(600); pg.reload(); pg.wait_for_timeout(800)
    # B · sin el PRO
    pg.evaluate("()=>{S.pro.on=false;save(true);tab='savings';render(true);}"); pg.wait_for_timeout(600); pg.evaluate(VER)
    res['sin_pro'] = pg.evaluate(LEE); res['fotos']['q2-sinpro'] = foto(pg, 'q2-sinpro')
    assert not res['sin_pro']['frase'] and not res['sin_pro']['barras']
    # A · maqueta: sin el PRO, solo las barras que tienen número sin el PRO
    res['maqueta_a'] = pg.evaluate(MAQ_A); pg.evaluate(VER); res['maqueta_a_lee'] = pg.evaluate(LEE)
    res['fotos']['q2-a-sinpro'] = foto(pg, 'q2-a-sinpro')
    # Q1 · PRO prendido pero sin lo básico: ¿sale la frase en «Tu mes»?
    pg.evaluate("()=>{S.pro.on=true;S.essentials=0;save(true);tab='savings';render(true);}"); pg.wait_for_timeout(500)
    res['pro_sin_basico'] = pg.evaluate("()=>({pfReady:pfReady(),frase:!!document.getElementById('pfOkHint'),barras:document.querySelectorAll('#payOrder .pfbar').length})")
    res['errores'] = errs[:]
    ctx.close(); b.close()
json.dump(res, open(OUT + '/../tumes.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
