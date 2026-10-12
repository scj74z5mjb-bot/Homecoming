# Lo que dice cada opción, comprobado en la copia (maq-PF), opción por opción. Cada comprobación trae su sabotaje (--romper): rompe justo lo que mide y tiene que fallar.
# Reloj fijo lunes 5 oct 2026, 15:00; «Ejemplo del PRO» (lo que te queda ₡41,292; 19 días al pago; gastos: ₡35,000 Comida el 1, ₡8,000 Gustitos el 3, ₡12,000 sin grupo hoy; quincena ₡700,000 del 1 al 15).
# Uso: python3 pf-func.py [--romper] [--solo=nombre]
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
SOLO = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
CK = []
def ck(nom, var, modo='pro', sab=None, css=None):
    def deco(f): CK.append((nom, var, modo, sab, css, f)); return f
    return deco
async def txt(pg, sel): return await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}", sel)
async def ev(pg, js, arg=None): return await pg.evaluate(js, arg) if arg is not None else await pg.evaluate(js)
async def esp(pg, ms=500): await pg.wait_for_timeout(ms)
async def hoja(pg): return await ev(pg, "(()=>{const s=document.getElementById('sheet');return s.classList.contains('open')?s.innerText.replace(/\\s+/g,' ').trim():null})()")
async def ajustes(pg): await ev(pg, "closeSheet(true);shSettings()"); await esp(pg, 900)
# ---------------------------------------------------------------- PF1
@ck('pf1-ajustes', 'pf1-a', 'sin', sab="PFV.e='c';render(true)")
async def _(pg):
    await ajustes(pg); t = await txt(pg, '#view [data-action=pf-pro]')
    if t != 'Presupuesto PRO ›': return f'Ajustes no tiene «Presupuesto PRO ›»: {t!r}'
@ck('pf1-plata', 'pf1-a', 'sin', css='#view .pf-entry .door{padding-right:0!important}')
async def _(pg):
    t = await txt(pg, '#view .pf-entry'); r = await ev(pg, "Math.round(document.querySelector('#view .pf-entry .chev').getBoundingClientRect().right)")
    if t != 'Anotá lo que gastás PRO ›': return f'Tu plata: {t!r}'
    if abs(r - 347) > 1: return f'la flechita de la fila termina en {r} (tiene que ser 347, LENGUAJE 11)'
@ck('pf1-solo-b', 'pf1-b', 'sin', sab="PFV.e='a';render(true)")
async def _(pg):
    p = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')"); await ajustes(pg); a = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')")
    if p or not a: return f'B: en Tu plata {p}, en Ajustes {a} (tiene que ser solo Ajustes)'
@ck('pf1-solo-c', 'pf1-c', 'sin', sab="PFV.e='a';render(true)")
async def _(pg):
    p = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')"); await ajustes(pg); a = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')")
    if not p or a: return f'C: en Tu plata {p}, en Ajustes {a} (tiene que ser solo Tu plata)'
@ck('pf1-hoja', 'pf1-a', 'sin', css='#sheet .pp-pair .btn:first-child{font-weight:800!important}')
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 700)
    r = await ev(pg, """()=>{const S=document.getElementById('sheet'),b=[...S.querySelectorAll('.pp-pair .btn')],cs=e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),c.fontWeight,c.fontSize,c.color,c.backgroundColor,c.borderTopColor,e.className,e.getAttribute('aria-pressed')]};
      const pr=S.querySelector('.pp-price');return {h:S.querySelector('h3').textContent,l:S.querySelectorAll('.pp-3l .body').length,p:pr&&pr.textContent,dash:pr&&getComputedStyle(pr).borderTopStyle,b:b.map(x=>x.textContent),cs:b.map(cs),foc:b.includes(document.activeElement)}}""")
    if r['h'] != 'Presupuesto PRO' or r['l'] != 3 or r['p'] != 'Precio en colones: por definir' or r['dash'] != 'dashed': return f'la hoja: {r}'
    if r['b'] != ['Activar el PRO', 'Ahora no']: return f'botones: {r["b"]}'
    if r['cs'][0] != r['cs'][1] or r['foc']: return f'los dos botones no son iguales o uno viene marcado: {r["cs"]} foco {r["foc"]}'
@ck('pf1-activar', 'pf1-a', 'sin', sab="ppMode=function(){}")
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 600); await pg.click('#sheet [data-action=pp-see]'); await esp(pg, 900)
    on = await ev(pg, "document.body.classList.contains('pp-on')&&tab==='savings'"); t = await txt(pg, '#view .pf-entry')
    if not on or t != 'Presupuesto PRO Activo ›': return f'después de «Activar el PRO»: pp-on {on}, fila {t!r}'
    await ajustes(pg); a = await txt(pg, '#view [data-action=pf-pro]')
    if a != 'Presupuesto PRO Activo ›': return f'Ajustes con el PRO: {a!r}'
    await pg.click('#view [data-action=pf-pro]'); await esp(pg, 600); h = await hoja(pg)
    if 'Apagar el PRO' not in (h or '') or 'Activar el PRO' in (h or ''): return f'la hoja con el PRO: {h!r}'
    await pg.click('#sheet [data-action=pf-off]'); await esp(pg, 600)
    d = await ev(pg, "document.body.classList.contains('pp-door')&&!document.body.classList.contains('pp-on')")
    if not d: return 'después de «Apagar el PRO» sigue encendido'
@ck('pf1-ahora-no', 'pf1-c', 'sin', sab="closeSheet=function(){}")
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 600); await pg.click('#sheet [data-action=pp-no]'); await esp(pg, 600)
    r = await ev(pg, "({o:document.getElementById('sheet').classList.contains('open'),on:document.body.classList.contains('pp-on')})")
    if r['o'] or r['on']: return f'«Ahora no»: {r}'
@ck('pf1-puerta-11b', 'pf1-b', 'sin', sab="PFV.e='p'")
async def _(pg):
    await ev(pg, "shEss()"); await esp(pg, 600); await pg.click('#sheet [data-action=pp-offer]'); await esp(pg, 600); h = await hoja(pg)
    if not h or 'Activar el PRO' not in h: return f'la puerta de «Lo básico» no abre la misma hoja: {h!r}'
@ck('pf1-o-sin-nada', 'pf1-a', 'o', sab="pfShown=()=>true;render(true)")
async def _(pg):
    p = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')"); await ajustes(pg); a = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')")
    if p or a: return f'en la O (sin clase) sale la entrada: Tu plata {p}, Ajustes {a}'
# ---------------------------------------------------------------- PF2
@ck('pf2-sin-gasto-de-hoy', 'pf2b-1', sab="PFV.w='p';PFV.t='p';render(true)")
async def _(pg):
    malos = []
    for w, t in (('1', 'p'), ('2', 'p'), ('3', 'p'), ('1', 'a'), ('1', 'b'), ('1', 'c')):
        await ev(pg, f"if(PFV.w!=='p')PFV.w='{w}';if(PFV.w!=='p')PFV.t='{t}';render(true)"); await esp(pg, 300)
        r = await ev(pg, "({amt:!!document.getElementById('ppAmt'),txt:/Gasto de hoy/.test(document.getElementById('view').innerText),paste:!!document.querySelector('#view [data-action=pf-paste]')})")
        if r['amt'] or r['txt'] or not r['paste']: malos.append((w, t, r))
    if malos: return f'sigue «Gasto de hoy» o falta «Pegar lo del banco»: {malos[:2]}'
@ck('pf2a-cuenta-de-una', 'pf2a-a', sab="pfLast=()=>''")
async def _(pg):
    g0 = await ev(pg, "ppSums()"); await pg.click('#pfSpent [data-action=pf-paste]'); await esp(pg, 700)
    r = await ev(pg, """()=>{const S=document.getElementById('sheet');return {h:S.querySelector('h3').textContent,a:S.querySelector('.pf-amt').textContent,ch:[...S.querySelectorAll('.pf-chips .chip')].map(c=>c.textContent+(c.classList.contains('on')?'*':'')),
       hint:[...S.querySelectorAll('.hint')].map(x=>x.textContent).pop(),b:[...S.querySelectorAll('.pf-btns .btn')].map(x=>x.textContent),it:ppS().g.slice(-1)[0],p:(ppS().p||[]).length}}""")
    g1 = await ev(pg, "ppSums()")
    if r['h'] != 'SUPER EL EJEMPLO' or r['a'] != '₡6,450': return f'la hoja: {r["h"]} {r["a"]}'
    if r['ch'] != ['Comida*', 'Pasajes o gasolina', 'Recibos', 'Gustitos']: return f'grupos (el último de ese comercio, marcado): {r["ch"]}'
    if r['hint'] != 'Ya cuenta. Si no elegís un grupo, queda sin grupo.' or r['b'] != ['Quitar', 'Listo']: return f'texto o botones: {r["hint"]} {r["b"]}'
    if r['it'].get('k') != 'com' or r['it'].get('a') != 6450 or r['p']: return f'lo guardado: {r["it"]}'
    if g1['b'] != g0['b'] + 6450 or g1['n'] != g0['n'] + 1: return f'no cuenta de una: antes {g0}, después {g1}'
@ck('pf2a-comercio-nuevo', 'pf2a-a', sab="pfGB=()=>'b'")
async def _(pg):
    g0 = await ev(pg, "ppSums().G"); await ev(pg, "maqPegar(0);closeSheet(true)"); await ev(pg, "pfTake('Compra aprobada por ₡2,000.00 en COMERCIO NUEVO el 05/10/2026.')"); await esp(pg, 600)
    ch = await ev(pg, "[...document.querySelectorAll('#sheet .pf-chips .chip.on')].length"); it = await ev(pg, "ppS().g.slice(-1)[0]")
    await ev(pg, "closeSheet(true)"); await esp(pg, 300); g1 = await ev(pg, "ppSums().G"); t = await txt(pg, '#pfSpent .pf-row')
    if ch or it.get('k') != '': return f'un comercio nuevo no tiene que venir con grupo: {ch} {it}'
    if g1 != g0 + 2000: return f'«Sin grupo» tiene que contar en lo que te queda: G {g0} → {g1}'
    if t != 'Esta semana anotaste ₡20,450 2 sin grupo ›': return f'la línea: {t!r}'
@ck('pf2a-tocar-grupo', 'pf2a-a', sab="pfSetK=function(){}")
async def _(pg):
    await ev(pg, "maqPegar(0)"); await esp(pg, 500); await pg.click("#sheet .pf-chips [data-v=gus]"); await esp(pg, 400)
    a = await ev(pg, "(()=>{const x=ppS().g.slice(-1)[0];return [x.k,x.g,[...document.querySelectorAll('#sheet .chip.on')].map(c=>c.textContent)]})()")
    await pg.click("#sheet .pf-chips [data-v=gus]"); await esp(pg, 400)
    b = await ev(pg, "(()=>{const x=ppS().g.slice(-1)[0];return [x.k,x.g,[...document.querySelectorAll('#sheet .chip.on')].map(c=>c.textContent)]})()")
    if a != ['gus', 'q', ['Gustitos']] or b != ['', 'q', []]: return f'tocar el grupo: {a} y otra vez {b}'
@ck('pf2a-por-confirmar', 'pf2a-b', sab="PFV.c='a'")
async def _(pg):
    g0 = await ev(pg, "ppSums()"); await pg.click('#pfSpent [data-action=pf-paste]'); await esp(pg, 700)
    r = await ev(pg, "({b:[...document.querySelectorAll('#sheet .pf-btns .btn')].map(x=>x.textContent),hint:[...document.querySelectorAll('#sheet .hint')].map(x=>x.textContent).pop(),p:(ppS().p||[]).length,G:ppSums()})")
    if r['b'] != ['Después', 'Confirmar'] or r['hint'] != 'No cuenta hasta que lo confirmés.' or r['p'] != 1: return f'la hoja por confirmar: {r}'
    if r['G'] != g0: return f'cuenta antes del toque: {g0} → {r["G"]}'
    await pg.click('#sheet [data-action=pf-later]'); await esp(pg, 500); t = await txt(pg, '#pfSpent .pf-row')
    if t != 'Esta semana anotaste ₡12,000 1 sin grupo · 1 por confirmar ›': return f'«Después»: la línea dice {t!r}'
    await pg.click('#pfSpent .pf-row'); await esp(pg, 600); await pg.click('#sheet .pf-sec [data-action=pf-item]'); await esp(pg, 600); await pg.click('#sheet [data-action=pf-ok]'); await esp(pg, 600)
    g2 = await ev(pg, "ppSums()"); t = await txt(pg, '#pfSpent .pf-row')
    if g2['b'] != g0['b'] + 6450 or (await ev(pg, "(ppS().p||[]).length")): return f'«Confirmar» no lo pasó a lo gastado: {g2}'
    if t != 'Esta semana anotaste ₡18,450 1 sin grupo ›': return f'después de confirmar: {t!r}'
@ck('pf2a-quitar-pregunta', 'pf2a-a', sab="pfRm=function(id){const P=ppS();S.pro=Object.assign({},P,{g:P.g.filter(z=>z.id!==id)});save();render(true);closeSheet();}")
async def _(pg):
    await ev(pg, "maqPegar(0)"); await esp(pg, 500); n0 = await ev(pg, "ppS().g.length"); await pg.click('#sheet [data-action=pf-rm]'); await esp(pg, 400)
    q = await ev(pg, "(()=>{const c=document.getElementById('confirm');return !!c&&getComputedStyle(c).display!=='none'&&c.classList.contains('open')})()")
    if not q: return 'Quitar no pregunta antes'
    await pg.click('#confirmYes'); await esp(pg, 500); n1 = await ev(pg, "ppS().g.length")
    if n1 != n0 - 1: return f'no se quitó: {n0} → {n1}'
@ck('pf2a-escapa-el-comercio', 'pf2a-a', sab="window.esc=s=>String(s)")
async def _(pg):
    await ev(pg, "window.__x=0;pfTake('Compra por ₡1,000.00 en <img src=x onerror=window.__x=1> el 05/10/2026')"); await esp(pg, 600)
    await ev(pg, "closeSheet(true);shPfList()"); await esp(pg, 600)
    r = await ev(pg, "({img:document.querySelectorAll('#sheet img:not(.card-art img), #view img[src=x]').length,x:window.__x,h:document.querySelector('#sheet').innerText.includes('<IMG SRC=X')})")
    if r['x'] or not r['h']: return f'el comercio pegado no pasa por esc(): {r}'
@ck('pf2b-1-una-linea', 'pf2b-1', sab="pfMon=()=>'2026-01-01'")
async def _(pg):
    t = await txt(pg, '#pfSpent .pf-row')
    if t != 'Esta semana anotaste ₡12,000 1 sin grupo ›': return f'la línea: {t!r}'
    await pg.click('#pfSpent .pf-row'); await esp(pg, 700)
    r = await ev(pg, "[...document.querySelectorAll('#sheet .pf-it')].map(i=>[i.innerText.replace(/\\s+/g,' ').trim(),[...i.querySelectorAll('.btn')].map(b=>[b.textContent,Math.round(b.getBoundingClientRect().height)])])")
    if r != [['TIENDA INVENTADA Sin grupo · 5 de octubre ₡12,000 Cambiar Quitar', [['Cambiar', 44], ['Quitar', 44]]]]: return f'la lista: {r}'
@ck('pf2b-2-barra', 'pf2b-2', sab="pfWkBar=()=>({W:12000,A0:ppS2a().amt})")
async def _(pg):
    r = await ev(pg, "(()=>{const b=document.querySelector('#pfSpent .pf-line .pp-bar i'),s=document.querySelector('#pfSpent .pf-bs');return [b&&b.style.width,s&&s.textContent,s&&getComputedStyle(s).color]})()")
    # a mano: lo que te queda 41,292; antes del lunes, ₡8,000 de lo que te queda (lo básico no pasa de ₡800,000); 19 días → ⌊33,292 ÷ 19⌋ = 1,752 × 7 = 12,264 → ₡12,000; esta semana ₡12,000
    if [float(r[0][:-1]), r[1]] != [100.0, 'Te quedan unos ₡0 de ₡12,000']: return f'la barra: {r}'
    await ev(pg, "maqPegar(1);closeSheet(true)"); await esp(pg, 500)
    r = await ev(pg, "(()=>{const b=document.querySelector('#pfSpent .pf-line .pp-bar i'),s=document.querySelector('#pfSpent .pf-bs');return [b&&b.style.width,s&&s.textContent,s&&getComputedStyle(s).color,getComputedStyle(document.body).getPropertyValue('--red').trim()]})()")
    if [float(r[0][:-1]), r[1]] != [100.0, 'Te pasaste por ₡3,200 de ₡12,000']: return f'pasándose: {r}'
@ck('pf2b-3-cuadre', 'pf2b-3', sab="pfKcalc=b=>({x:0,z:0})")
async def _(pg):
    t = await txt(pg, '#pfSpent .eyebrow'); q = await txt(pg, '#pfSpent label[for=pfKa]')
    if t != 'CUADRE DE LA SEMANA' and t != 'Cuadre de la semana': return f'el rótulo: {t!r}'
    if q != '¿Cuánto tenés hoy en la cuenta?': return f'la pregunta: {q!r}'
    await pg.fill('#pfKa', '78000'); await pg.click('#pfSpent [data-action=pf-k-go]'); await esp(pg, 600)
    r = [await txt(pg, '#pfSpent .pf-kr'), await txt(pg, '#pfSpent .pf-kr + .hint')]
    # a mano: tenías ₡150,000 el 28 set; no entró salario ni hubo pagos ni ahorro del 29 set al 5 oct; hoy ₡78,000 → ₡72,000; anotado en esos días: 35,000 + 8,000 + 12,000
    if r != ['Gastaste unos ₡72,000 esta semana.', 'De eso, ₡55,000 con detalle.']: return f'el cuadre: {r}'
    await ev(pg, "S.pro=Object.assign({},ppS(),{k:{d:'2026-10-02',a:90000},kr:null});render(true)"); await esp(pg, 400)
    if await ev(pg, "!!document.getElementById('pfKa')"): return 'con el último cuadre hace 3 días, la tarjeta no tiene que salir'
# ---------------------------------------------------------------- PF3
@ck('pf3-a-cajitas', 'pf3-a', sab="ppQuin=(f=>()=>{const r=f();return Object.assign({},r,{qA:r.qB,qB:r.qA})})(ppQuin);render(true)")
async def _(pg):
    r = [await txt(pg, '#pfQ1'), await txt(pg, '#pfQ2'), await txt(pg, '#pfQuin .pf-mv')]
    if r != ['Del 1 al 15 −₡19,354 queda ›', 'Del 16 al fin de mes ₡60,646 queda ›', 'Pasá ₡19,354 de la otra quincena.']: return f'las cajitas: {r}'
    await pg.click('#pfQ1'); await esp(pg, 600); h = await hoja(pg)
    if h != 'Por quincena Del 1 al 15 Entra ₡700,000 Sale −₡719,354 Queda −₡19,354 Pasá ₡19,354 de la otra quincena. Del 16 al fin de mes Entra ₡750,000 Sale −₡689,354 Queda ₡60,646': return f'la hoja: {h!r}'
@ck('pf3-b-fila', 'pf3-b', sab="PFV.q='a';render(true)")
async def _(pg):
    t = await txt(pg, '#payOrder .pf-mes'); n = await ev(pg, "document.querySelectorAll('#pfQuin,#ppQuin').length")
    if t != 'Por quincena −₡19,354 y ₡60,646 ›' or n: return f'la fila en «Tu mes»: {t!r}, tarjetas aparte {n}'
    await pg.click('#payOrder .pf-mes [data-action=pf-q]'); await esp(pg, 600); h = await hoja(pg)
    if not h or not h.startswith('Por quincena Del 1 al 15 Entra ₡700,000'): return f'no abre el detalle: {h!r}'
@ck('pf3-c-barra', 'pf3-c', sab="ppQuin=(f=>()=>{const r=f();return Object.assign({},r,{sA:r.qB,sB:r.qA})})(ppQuin);render(true)")
async def _(pg):
    r = await ev(pg, "[...document.querySelectorAll('#pfQuin .pf-qbars .pp-bar i')].map(i=>i.style.width)"); t = await txt(pg, '#pfQuin .pf-qt')
    # a mano: sale 719,354 de 700,000 (tope 100 %) y 689,354 de 750,000 = 91.9 %
    if [float(x[:-1]) for x in r] != [100.0, 91.9]: return f'las dos mitades: {r}'
    if t != 'Del 1 al 15 queda −₡19,354 Del 16 al fin de mes queda ₡60,646': return f'los montos en texto: {t!r}'
@ck('pf3-sin-rojo', 'pf3-a', css='#pfQuin .num{color:var(--red)!important}')
async def _(pg):
    malos = []
    for q in ('a', 'b', 'c'):
        await ev(pg, f"PFV.q='{q}';closeSheet(true);render(true)"); await esp(pg, 300)
        red = await ev(pg, "getComputedStyle(document.body).getPropertyValue('--red').trim()")
        cs = await ev(pg, "[...document.querySelectorAll('#pfQuin *, #payOrder .pf-mes *')].map(e=>getComputedStyle(e).color)")
        rgb = await ev(pg, "(c)=>{const d=document.createElement('i');d.style.color=c;document.body.appendChild(d);const r=getComputedStyle(d).color;d.remove();return r}", red)
        if rgb in cs: malos.append(q)
    if malos: return f'hay rojo en la quincena: {malos}'
# ---------------------------------------------------------------- PF4
@ck('pf4-sin-consejo', 'pf4-a', sab="pfNoTip=()=>false;render(true)")
async def _(pg):
    r = {}
    for t in ('p', 'a', 'b', 'c'):
        await ev(pg, f"PFV.t='{t}';render(true)"); await esp(pg, 300); r[t] = await ev(pg, "!!document.getElementById('moneyTip')")
    if r != {'p': True, 'a': False, 'b': False, 'c': False}: return f'«¿Sabías que…?» en Tu plata: {r}'
@ck('pf4-b-en-tu-mes', 'pf4-b', sab="PFV.t='a';render(true)")
async def _(pg):
    r = await ev(pg, "({rows:[...document.querySelectorAll('#payOrder .pf-mes .row-btn')].map(x=>x.dataset.action),card:!!document.getElementById('pfSpent'),q:!!document.getElementById('pfQuin'),paste:!!document.querySelector('#view .pf-solo [data-action=pf-paste]'),fund:!!document.getElementById('fundCard'),yr:!!document.getElementById('yearlyCard')})")
    if r != {'rows': ['pf-list', 'pf-q'], 'card': False, 'q': False, 'paste': True, 'fund': True, 'yr': True}: return f'B: {r}'
@ck('pf4-c-filas-cortas', 'pf4-c', sab="PFV.t='b';render(true)")
async def _(pg):
    r = await ev(pg, "({fund:!!document.getElementById('fundCard'),yr:!!document.getElementById('yearlyCard'),short:[...document.querySelectorAll('#pfShort .door')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()),mes:[...document.querySelectorAll('#payOrder > .row-btn')].map(x=>x.dataset.action)})")
    if r['fund'] or r['yr'] or r['short'] != ['Ahorro de emergencia ₡1,800,000 ›', 'Gastos del año ₡28,708 al mes ›']: return f'C: {r}'
    if 'pf-fund' not in r['mes'] or 'pf-year' not in r['mes']: return f'las filas de «Tu mes» siguen llevando a tarjetas que ya no están: {r["mes"]}'
    await pg.click('#pfShort [data-action=pf-fund]'); await esp(pg, 600); h = await hoja(pg)
    if not h or not h.startswith('Ahorro de emergencia ₡1,800,000 2.2 meses de lo básico'): return f'la hoja del ahorro: {h!r}'
    await ev(pg, "closeSheet(true)"); await pg.click('#pfShort [data-action=pf-year]'); await esp(pg, 600); h = await hoja(pg)
    if not h or 'Riteve' not in h or 'Marchamo' not in h: return f'la hoja de los gastos del año: {h!r}'
# ---------------------------------------------------------------- PF6
@ck('pf6-se-llena-solo', 'pf6', sab="PFV.y='p'")
async def _(pg):
    await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esp(pg, 700)
    a = [await txt(pg, '#ypB'), await txt(pg, '#ypH')]
    await pg.fill('#pTotal', '100000'); await esp(pg, 300); b = [await txt(pg, '#ypB'), await txt(pg, '#ypH'), await ev(pg, "numS(document.getElementById('pInt').value)")]
    # a mano: Tarjeta BAC ₡620,000 al 36 %: interés ₡18,600; con ₡140,000 baja ₡121,400; con ₡100,000 baja ₡81,400. Las horas, con hoursAdd de la app (las compara con la v7.60 pf6-mate.py)
    h = await ev(pg, "[hrs(hoursAdd(121400))+' h',hrs(hoursAdd(81400))+' h']")
    if a != ['₡121,400', h[0]] or b != ['₡81,400', h[1], 18600]: return f'las cajitas: al abrir {a}, con ₡100,000 {b} (horas esperadas {h})'
# ---------------------------------------------------------------- diccionario y código
@ck('diccionario', 'pf1-a', sab="I18N.en.pf_q_two='{a} and {c}'")
async def _(pg):
    r = await ev(pg, """()=>{const E=I18N.es,N=I18N.en,ke=Object.keys(E),kn=Object.keys(N),ph=s=>(String(s).match(/\\{\\w+\\}/g)||[]).sort().join();
      return {ne:ke.length,nn:kn.length,solo:ke.filter(k=>!(k in N)).concat(kn.filter(k=>!(k in E))),mal:ke.filter(k=>k in N&&ph(E[k])!==ph(N[k])),pf:ke.filter(k=>/^pf_|^pay_int_/.test(k)).length,vacias:ke.filter(k=>/^pf_|^pay_int_/.test(k)&&(!String(E[k]).trim()||!String(N[k]||'').trim()))}}""")
    if r['solo'] or r['mal'] or r['pf'] != 39 or r['ne'] != r['nn'] or r['vacias']: return f'diccionario: {r}'
SRC = open(f'{SP}/maq-PF/index.sinwebp.html', encoding='utf-8').read(); SRC_P = open(f'{SP}/maq-P/index.sinwebp.html', encoding='utf-8').read()
def codigo(src):
    if '(?<' in src: return 'trae (?<'
    if any(l.startswith('const WEBP=') for l in src.split('\n')): return 'trae la línea WEBP'
    css = lambda s: s[s.index('<style>'):s.index('</style>')]
    root = lambda s: re.findall(r'(:root[^{}*/]*)\{([^}]*)\}', css(s))
    if root(src) != root(SRC_P): return 'los bloques :root cambiaron'
    pf = css(src)[css(src).find('/* ===== PF'):]
    if re.search(r'#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(', pf): return 'hay colores escritos a mano en el CSS de PF'
    defin = set(re.findall(r'(--[\w-]+)\s*:', css(src))); usa = set(re.findall(r'var\((--[\w-]+)', pf + src[src.find('/* ===== PF · página de opciones del PRO (maqueta, 12 oct). Wilmer'):]))
    if usa - defin: return f'tokens que no existen: {sorted(usa - defin)}'
    claves = set(re.findall(r"'(pf_\w+)'", src))
    sin = [k for k in re.findall(r'\b(pf_\w+):"', src)[:32] if k not in claves and not k.startswith('pf_g_')]
    if sin: return f'claves sin uso: {sin}'
@ck('codigo', 'pf1-a', sab='CODIGO_ROTO')
async def _(pg):
    return codigo(SRC_ROTO if ROMPER else SRC)
SRC_ROTO = SRC.replace('.pf-pb{width:100%}', '.pf-pb{width:100%;color:#c00}', 1)
async def main(b):
    res = {}; errs = []
    for nom, var, modo, sab, css, f in CK:
        if SOLO and not any(nom.startswith(s) for s in SOLO): continue
        ctx, pg = await abrir(b, 'PF', 390, 844, 'light', v=VARS[var], modo=modo)
        if ROMPER:
            if css: await pg.add_style_tag(content=css)
            if sab and sab != 'CODIGO_ROTO': await ev(pg, sab)
            await esp(pg, 300)
        try: r = await f(pg)
        except Exception as e: r = 'reventó: ' + str(e).split('\n')[0][:160]
        res[nom] = r; errs += pg.errs; await ctx.close()
        print(('OK    ' if r is None else ('VISTA FALLAR ' if ROMPER else 'FALLA ')) + nom + ('' if r is None else ': ' + str(r)[:220]))
    malas = [k for k, v in res.items() if v is not None]
    print('romper:', ROMPER, '| comprobaciones:', len(res), '| con falla:', len(malas), '| errores de consola:', sorted(set(errs))[:3] or 'ninguno')
    ok = (not malas and not errs) if not ROMPER else len(malas) == len(res)
    if ROMPER and len(malas) != len(res): print('NO FALLARON con su sabotaje:', [k for k, v in res.items() if v is None])
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
