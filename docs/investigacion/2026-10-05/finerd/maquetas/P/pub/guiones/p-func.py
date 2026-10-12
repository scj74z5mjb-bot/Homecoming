# Comprobaciones de la maqueta P, decisión por decisión (8c, 9b, 10b, 11b, S2a), el diccionario y el código nuevo. Con la O cerrada (APP=O) tiene que fallar casi todo:
# las piezas del PRO no existen. Uso: APP=P|O python3 p-func.py
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p_comun import *
APP = os.environ.get('APP', 'P')
RES = []
def chk(nombre, cond, det=''):
    RES.append((nombre, bool(cond), det)); print(('OK   ' if cond else 'FALLA'), nombre, ('| ' + str(det)[:260]) if det and (not cond or len(str(det)) < 120) else '')
CARGA = "closeSheet(true);setScr=null;document.body.classList.remove('pp-on','pp-door');%s;loadDemo('%s');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';%ssave();applyTheme();tab='savings';render()"
G3 = "S.pro={g:[{id:'a1',d:'2026-10-01',a:35000,g:'b'},{id:'a2',d:'2026-10-03',a:8000,g:'q'},{id:'a3',d:'2026-10-05',a:12000,g:'q'}],q:{on:true,a:700000}};"
async def cargar(pg, cls='pp-on', demo='base', lang='es', tema='light', ex=''):
    await pg.evaluate(CARGA % (("document.body.classList.add('%s')" % cls) if cls else '0', demo, lang, tema, ex)); await pg.wait_for_timeout(700)
async def hoja(pg):
    return await pg.evaluate("({open:$('sheet').classList.contains('open'),h3:(($('sheet').querySelector('h3')||{}).textContent||''),txt:$('sheet').innerText.replace(/\\s+/g,' ')})")
async def txt(pg, sel):
    return await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}", sel)
async def main(b):
    ctx, pg = await abrir(b, APP, 390, 844, 'light', pildora=False)
    pg.set_default_timeout(4000)
    src = open(f'{SP}/maq-{APP}/index.sinwebp.html', encoding='utf-8').read()
    # ======================================================== 8c · anotar lo gastado
    async def sec_0():
        nonlocal src
        await cargar(pg)
        r = await pg.evaluate("""()=>{const c=document.querySelector('#ppSpent');if(!c)return null;return {eb:c.querySelector('.eyebrow').textContent,lab:(c.querySelector('label[for=ppAmt]')||{}).textContent,
          seg:[...c.querySelectorAll('.seg button')].map(x=>[x.textContent,x.classList.contains('on')]),btn:(c.querySelector('[data-action=pp-add]')||{}).textContent,none:!!c.querySelector('.hint'),
          after:c.previousElementSibling&&c.previousElementSibling.id,before:c.nextElementSibling&&c.nextElementSibling.id}}""")
        chk('8c tarjeta «Lo gastado este mes» debajo de las cajitas y arriba de «Tu mes», con «Gasto de hoy», «Sale de» (Lo básico · Lo que te queda; arranca en «Lo que te queda») y «Anotar»',
            r and r['eb'] == 'Lo gastado este mes' and r['lab'] == 'Gasto de hoy' and r['seg'] == [['Lo básico', False], ['Lo que te queda', True]] and r['btn'] == 'Anotar' and r['after'] == 'mnTop' and r['before'] == 'payOrder' and r['none'], r)
        await pg.fill('#ppAmt', '12000'); await pg.click('[data-action=pp-add]'); await pg.wait_for_timeout(600)
        g = await pg.evaluate("(S.pro&&S.pro.g||[]).map(x=>[x.d,x.a,x.g])")
        chk('8c anotar ₡12,000: queda en S.pro con la fecha de hoy y «Lo que te queda»', g == [['2026-10-05', 12000, 'q']], g)
        await pg.click('#ppSpent [data-action=pp-g][data-v=b]'); await pg.fill('#ppAmt', '35.000'); await pg.press('#ppAmt', 'Enter'); await pg.wait_for_timeout(600)
        g = await pg.evaluate("(S.pro&&S.pro.g||[]).map(x=>[x.a,x.g])")
        chk('8c «35.000» con Intro y «Lo básico»: se lee como 35000 y entra en lo básico', g == [[12000, 'q'], [35000, 'b']], g)
        t1 = await txt(pg, '#ppSpent')
        chk('8c la lista corta: dos filas y «Total ₡47,000 ›»', t1 and 'Lo básico 5 de octubre ₡35,000' in t1 and 'Lo que te queda 5 de octubre ₡12,000' in t1 and 'Total ₡47,000 ›' in t1, t1)
        await pg.fill('#ppAmt', 'abc'); await pg.click('[data-action=pp-add]'); await pg.wait_for_timeout(300)
        r = await pg.evaluate("({n:(S.pro.g||[]).length,sh:$('ppAmt').classList.contains('shake')})")
        chk('8c un monto que no es número no se anota y el campo se sacude', r == {'n': 2, 'sh': True}, r)
        await pg.reload(); await pg.wait_for_timeout(900); await pg.evaluate("document.body.classList.add('pp-on');tab='savings';render()"); await pg.wait_for_timeout(600)
        g = await pg.evaluate("(S.pro&&S.pro.g||[]).length")
        chk('8c recargar: lo anotado sigue ahí', g == 2, g)
        src = open(f'{SP}/maq-{APP}/index.sinwebp.html', encoding='utf-8').read()
        shk = re.search(r"const SH_KEYS=\[([^\]]*)\]", src).group(1)
        chk('8c lo gastado no viaja en el respaldo cifrado: «pro» no está en SH_KEYS', "'pro'" not in shk and 'ppOn' in src, shk[:80])
        await pg.click('#ppSpent .pp-sum'); await pg.wait_for_timeout(600); h = await hoja(pg)
        r = await pg.evaluate("[...document.querySelectorAll('#sheet .pp-list [data-action=pp-rm]')].map(x=>{const q=x.getBoundingClientRect();return [Math.round(q.width),Math.round(q.height)]})")
        chk('8c la hoja «Lo gastado este mes»: cajitas Lo básico ₡35,000 y Lo que te queda ₡12,000, y un «Quitar» de 44 px o más por gasto',
            h['open'] and h['h3'] == 'Lo gastado este mes' and 'Lo básico ₡35,000 Lo que te queda ₡12,000' in h['txt'] and len(r) == 2 and all(w >= 44 and hh >= 44 for w, hh in r), [h['txt'][:120], r])
        await pg.click('#sheet .pp-list [data-action=pp-rm] >> nth=0'); await pg.wait_for_timeout(400)
        q = await pg.evaluate("$('confirmText').textContent")
        await pg.click('#confirmYes'); await pg.wait_for_timeout(600)
        r = await pg.evaluate("({n:(S.pro.g||[]).length,left:(S.pro.g||[]).map(x=>x.a),open:$('sheet').classList.contains('open'),rows:document.querySelectorAll('#sheet .pp-list .row-btn').length})")
        chk('8c «Quitar» pregunta y quita solo ese gasto (el más nuevo primero: ₡35,000); la hoja se queda abierta con uno', q == '¿Quitar este gasto de ₡35,000?' and r == {'n': 1, 'left': [12000], 'open': True, 'rows': 1}, [q, r])
        await cargar(pg, ex="S.pro={g:[{id:'c1',d:'2026-10-01',a:35000,g:'b'},{id:'c2',d:'2026-10-02',a:8000,g:'q'},{id:'c3',d:'2026-10-04',a:1250,g:'q'},{id:'c4',d:'2026-10-05',a:12000,g:'q'},{id:'v',d:'2026-09-20',a:99000,g:'q'}]};")
        t1 = await txt(pg, '#ppSpent')
        chk('8c con cuatro gastos (y uno de antes del día de pago): tres filas, las más nuevas, y el total de los cuatro de este mes', t1 and t1.count('de octubre') == 3 and '1 de octubre' not in t1 and 'Total ₡56,250' in t1 and '99,000' not in t1, t1)
    try: await sec_0()
    except Exception as e: chk('8c: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    # ======================================================== S2a · la cajita y su hoja
    async def sec_1():
        nonlocal src
        await cargar(pg, ex=G3)
        r = await pg.evaluate("[...document.querySelectorAll('#mnDuo .mini')].map(c=>c.id+'|'+c.innerText.replace(/\\s+/g,' '))")
        chk('S2a con el PRO: «Por semana · unos ₡7,000 · con lo anotado» en lugar de «Por día»; «Hasta que te paguen · 19 días» se queda', r == ['ppWk|Por semana unos ₡7,000 con lo anotado ›', 'dayMini|Hasta que te paguen 19 días hasta el 24 ›'], r)
        await pg.click('#ppWk'); await pg.wait_for_timeout(600); h = await hoja(pg)
        r = await pg.evaluate("({c:[...document.querySelectorAll('#sheet .pp-s2a .mini')].map(c=>c.innerText.replace(/\\s+/g,' ')),p:[...document.querySelectorAll('#sheet p')].map(p=>p.textContent)})")
        chk('S2a la hoja: cinco cajitas, una por paso (₡41,292 − ₡20,000 = ₡21,292; ₡1,120 por día entre 19 días; unos ₡7,000 por 7, redondeado)',
            r['c'] == ['Lo que te queda ₡41,292', 'Lo gastado −₡20,000 de lo que te queda', 'Te queda hoy ₡21,292', 'Por día ₡1,120 entre 19 días', 'Por semana unos ₡7,000 por 7, redondeado'], r['c'])
        chk('S2a la hoja: dos frases cortas y nada de «la app no ve lo que gastás»', len(r['p']) == 2 and all(len(p.split()) <= 15 for p in r['p']) and 'no ve' not in h['txt'] and "can't see" not in h['txt'], r['p'])
        await cargar(pg, ex="S.pro={g:[{id:'p1',d:'2026-10-05',a:46292,g:'q'}]};")
        r = await pg.evaluate("""()=>{const c=$('ppWk');if(!c)return null;const cs=getComputedStyle(c.querySelector('.num')),red=getComputedStyle(document.documentElement).getPropertyValue('--red').trim();
          const d=document.createElement('i');d.style.color=red;document.body.appendChild(d);const rr=getComputedStyle(d).color;d.remove();return {t:c.innerText.replace(/\\s+/g,' '),col:cs.color,red:rr}}""")
        chk('S2a cuando lo gastado pasa de lo que te queda: «No alcanza por ₡5,000», sin rojo', r and r['t'] == 'No alcanza por ₡5,000 con lo anotado ›' and r['col'] != r['red'], r)
        await cargar(pg, ex=G3); await pg.evaluate("S.tips={};save();startTour('savings',0)"); await pg.wait_for_timeout(1800)
        r = await pg.evaluate("(()=>{const p=document.querySelector('.tour p');return p?p.textContent:null})()"); await pg.evaluate("endTour()")
        chk('S2a el primer consejo del recorrido de Tu plata, con el PRO, habla de «por semana con lo que anotaste» (la cajita de al lado)', r and 'por semana con lo que anotaste' in r, r)
        await cargar(pg, ex="S.payday=10;" + G3)
        r = await txt(pg, '#ppWk')
        chk('S2a con 5 días para el pago no hay «por semana»: «Hasta el 10 · unos ₡21,000»', r == 'Hasta el 10 unos ₡21,000 con lo anotado ›', r)
    try: await sec_1()
    except Exception as e: chk('S2a: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    # ======================================================== 10b · barras
    async def sec_2():
        nonlocal src
        for tema in ('light', 'dark'):
            await cargar(pg, tema=tema, ex=G3)
            r = await pg.evaluate("""()=>{const B=[...document.querySelectorAll('#payOrder .pp-bar')];const row=b=>{const r=b.closest('.row-btn');return r?r.querySelector('.name').childNodes[0].textContent:'(total)'};
              return B.map(b=>({k:b.style.getPropertyValue('--pc'),h:Math.round(b.getBoundingClientRect().height*10)/10,fill:getComputedStyle(b.querySelector('i')).backgroundColor,row:row(b)}))}""")
            await pg.evaluate("tab='debts';render()"); await pg.wait_for_timeout(700)
            car = await pg.evaluate("Object.fromEntries([...document.querySelectorAll('.dcar-card')].map(c=>[c.style.getPropertyValue('--rc'),getComputedStyle(c.querySelector('.dcar-bar i')).backgroundColor]))")
            rows = [x['row'] for x in r]
            chk(f'10b[{tema}] una barra de 12 px en Lo básico, Tus deudas, Ahorro de emergencia y el total (Gastos del año sin barra: no hay qué la coma)',
                rows == ['Lo básico', 'Tus deudas', 'Ahorro de emergencia', '(total)'] and all(x['h'] == 12 for x in r), r)
            chk(f'10b[{tema}] los colores son los del carrusel de Deudas (--ring-1, 2 y 3 iguales a las tarjetas del carrusel; el total --ring-5)',
                [x['k'] for x in r] == ['var(--ring-1)', 'var(--ring-2)', 'var(--ring-3)', 'var(--ring-5)'] and all(car.get(x['k']) == x['fill'] for x in r[:3]), [r, car])
        await cargar(pg, ex=G3); t1 = await txt(pg, '#payOrder')
        chk('10b cada barra con su rótulo y su monto en texto («Lo básico · Gastaste ₡35,000 · −₡800,000», total «Gastaste ₡20,000»)', t1 and 'Lo básico Gastaste ₡35,000 −₡800,000' in t1 and 'Lo que te queda ₡41,292 Gastaste ₡20,000' in t1, t1)
    try: await sec_2()
    except Exception as e: chk('10b: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    # ======================================================== 9b · quincena
    async def sec_3():
        nonlocal src
        await cargar(pg, ex="S.pro={};")
        await pg.click('#dayMini'); await pg.wait_for_timeout(600)
        r = await pg.evaluate("({seg:[...document.querySelectorAll('#pQon button')].map(x=>[x.textContent,x.classList.contains('on')]),hid:$('pQaW')&&$('pQaW').hidden,lab:(document.querySelector('label[for=pQa]')||{}).textContent})")
        chk('9b en la hoja del ingreso, «¿Cada cuánto te pagan?» (Una vez al mes · Por quincena) y el monto escondido hasta elegir quincena', r['seg'] == [['Una vez al mes', True], ['Por quincena', False]] and r['hid'] is True and r['lab'] == 'Lo que te llega del 1 al 15', r)
        await pg.click('#pQon [data-v="1"]'); await pg.fill('#pQa', '1500000'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(80)
        r = await pg.evaluate("({open:$('sheet').classList.contains('open'),q:S.pro.q||null,sh:$('pQa')&&$('pQa').classList.contains('shake')})")
        chk('9b un monto del 1 al 15 que no deja nada para la segunda no se guarda y el campo se sacude', r['open'] and r['q'] is None and r['sh'], r)
        await pg.fill('#pQa', '700000'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(700)
        r = await pg.evaluate("({open:$('sheet').classList.contains('open'),q:S.pro.q})")
        t1 = await txt(pg, '#ppQuin')
        chk('9b guardar ₡700,000: queda la quincena y «Por quincena» sale debajo de «Tu mes»', r == {'open': False, 'q': {'on': True, 'a': 700000}} and await pg.evaluate("$('ppQuin').previousElementSibling.id") == 'payOrder', r)
        chk('9b del 1 al 15 queda corta: «Queda −₡19,354» y «Pasá ₡19,354 de la otra quincena.»; del 16 al fin «Queda ₡60,646»',
            t1 == 'POR QUINCENA Del 1 al 15 Entra ₡700,000 Sale −₡719,354 Queda −₡19,354 Pasá ₡19,354 de la otra quincena. Del 16 al fin de mes Entra ₡750,000 Sale −₡689,354 Queda ₡60,646', t1)
        r = await pg.evaluate("""()=>{const red=getComputedStyle(document.documentElement).getPropertyValue('--red').trim(),d=document.createElement('i');d.style.color=red;document.body.appendChild(d);const rr=getComputedStyle(d).color;d.remove();
          return {rojos:[...document.querySelectorAll('#ppQuin *')].filter(e=>getComputedStyle(e).color===rr||getComputedStyle(e).backgroundColor===rr).length}}""")
        chk('9b sin rojo en la tarjeta de la quincena', r['rojos'] == 0, r)
        await pg.click('#dayMini'); await pg.wait_for_timeout(500); await pg.click('#pQon [data-v="0"]'); await pg.click('[data-action=set-back]'); await pg.wait_for_timeout(400)
        r = await pg.evaluate("$('confirm').classList.contains('open')?$('confirmText').textContent:null"); await pg.evaluate("answer(false)")
        chk('9b «Atrás» con la quincena cambiada pregunta antes de salir', r == '¿Salir sin guardar?', r)
        await pg.evaluate("closeSheet(true)")
        await cargar(pg, demo='tight', ex="S.pro={q:{on:true,a:300000}};"); t1 = await txt(pg, '#ppQuin')
        chk('9b cuando no alcanza en el mes, no se dice «Pasá…» (no hay de dónde)', t1 and 'Pasá' not in t1 and 'Queda −₡20,000' in t1 and 'Queda −₡23,000' in t1, t1)
    try: await sec_3()
    except Exception as e: chk('9b: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    # ======================================================== 11b · la puerta en contexto
    async def sec_4():
        nonlocal src
        await cargar(pg, cls='pp-door', ex='S.pro={};')
        await pg.evaluate("shEss()"); await pg.wait_for_timeout(500)
        r = await pg.evaluate("(()=>{const d=document.querySelector('#sheet .pp-doors .door');if(!d)return null;const s=document.querySelector('#sheet [data-action=ess-save]');return {t:d.innerText.replace(/\\s+/g,' '),a:d.dataset.action,antes:!!(d.compareDocumentPosition(s)&Node.DOCUMENT_POSITION_FOLLOWING)}})()")
        chk('11b sin el PRO: «Anotar lo que gastás ›» al final de la hoja «Lo básico», antes de «Guardar»', r == {'t': 'Anotar lo que gastás ›', 'a': 'pp-offer', 'antes': True}, r)
        await pg.click('#sheet .pp-doors .door'); await pg.wait_for_timeout(600); h = await hoja(pg)
        r = await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#sheet .pp-pair .btn')].map(x=>{const q=x.getBoundingClientRect(),c=getComputedStyle(x);return [q.width,q.height,c.backgroundColor,c.color,x.textContent]});return {b,p:document.querySelectorAll('#sheet .pp-3l p').length,price:(document.querySelector('#sheet .pp-price')||{}).textContent}})()")
        chk('11b la oferta: «Presupuesto PRO», tres líneas, el precio en grande (por definir) y dos botones del mismo tamaño y color, nada elegido de antemano',
            h['h3'] == 'Presupuesto PRO' and r['p'] == 3 and r['price'] == 'Precio en colones: por definir' and len(r['b']) == 2 and abs(r['b'][0][0] - r['b'][1][0]) < 1 and abs(r['b'][0][1] - r['b'][1][1]) < 1 and r['b'][0][2:4] == r['b'][1][2:4] and [x[4] for x in r['b']] == ['Ver el PRO', 'Ahora no'], r)
        await pg.click('[data-action=pp-no]'); await pg.wait_for_timeout(500); h = await hoja(pg)
        chk('11b «Ahora no» vuelve a la hoja «Lo básico»', h['open'] and h['h3'] == 'Lo básico', h['h3'])
        await pg.click('#sheet .pp-doors .door'); await pg.wait_for_timeout(500); await pg.click('[data-action=pp-see]'); await pg.wait_for_timeout(800)
        r = await pg.evaluate("({pro:document.body.classList.contains('pp-on'),door:document.body.classList.contains('pp-door'),open:$('sheet').classList.contains('open'),tab,spent:!!$('ppSpent')})")
        chk('11b «Ver el PRO» enciende el PRO y te deja en Tu plata, con «Lo gastado este mes»', r == {'pro': True, 'door': False, 'open': False, 'tab': 'savings', 'spent': True}, r)
        async def puerta(cls, demo='base', ex='S.pro={};', js='shEss()'):
            await cargar(pg, cls=cls, demo=demo, ex=ex); await pg.evaluate(js); await pg.wait_for_timeout(500)
            return await pg.evaluate("(()=>{const d=document.querySelector('#sheet .pp-doors .door');return d?d.dataset.action:null})()")
        chk('11b no sale cuando no alcanza (ejemplo que no alcanza)', await puerta('pp-door', 'tight') is None)
        chk('11b no sale si la hoja se abrió desde «Qué podés mover › Revisar lo básico» (6b)', await puerta('pp-door', js="shMove();document.querySelector('#sheet [data-action=ess]').click()") is None)
        chk('11b no sale con una deuda atrasada (la del 5 pasa al 3 y no está pagada)', await puerta('pp-door', ex="S.pro={};S.debts[0].due=3;") is None)
        chk('11b la O tal cual (sin clase): no hay puerta', await puerta('') is None)
        chk('11b con el PRO, la misma fila lleva a anotar (pp-go)', await puerta('pp-on') == 'pp-go')
        await pg.click('#sheet .pp-doors .door'); await pg.wait_for_timeout(900)
        r = await pg.evaluate("({open:$('sheet').classList.contains('open'),tab,foco:document.activeElement&&document.activeElement.id})")
        chk('11b con el PRO, «Anotar lo que gastás ›» cierra la hoja y pone el cursor en «Gasto de hoy»', r == {'open': False, 'tab': 'savings', 'foco': 'ppAmt'}, r)
    try: await sec_4()
    except Exception as e: chk('11b: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    # ======================================================== inglés
    async def sec_5():
        nonlocal src
        await cargar(pg, lang='en', ex=G3); t1 = await txt(pg, '#mnDuo'); t2 = await txt(pg, '#ppSpent'); t3 = await txt(pg, '#ppQuin')
        chk('EN la cajita, la tarjeta de lo gastado y la quincena en inglés', t1 and t1.startswith('Per week about ₡7,000 with what you logged') and t2 and t2.startswith("SPENT THIS MONTH Today's spending Comes out of Essentials What's left Log it") and t3 and 'Move ₡19,354 from your other paycheck.' in t3, [t1, t2[:90] if t2 else t2, t3])
    try: await sec_5()
    except Exception as e: chk('EN: la sección no se pudo correr', False, str(e).split(chr(10))[0][:160])
    errs = list(pg.errs); await ctx.close()
    chk('consola sin errores', not errs, errs[:3])
    # ======================================================== diccionario y código
    ctx, pg = await abrir(b, APP, 390, 844, 'light')
    d = await pg.evaluate("(()=>{const es=I18N.es,en=I18N.en,ke=Object.keys(es),kn=Object.keys(en),m=s=>(String(s).match(/\\{[a-z]+\\}/g)||[]).sort().join();return {nes:ke.length,nen:kn.length,solo:ke.filter(k=>!(k in en)).concat(kn.filter(k=>!(k in es))),marc:ke.filter(k=>k in en&&m(es[k])!==m(en[k])),pp:ke.filter(k=>k.startsWith('pp_')).length}})()")
    await ctx.close()
    chk('diccionario: las mismas claves en español y en inglés, con los mismos {marcadores}; 42 claves pp_ nuevas', d['nes'] == d['nen'] and not d['solo'] and not d['marc'] and d['pp'] == 42, d)
    base = open(f'{SP}/maq-O/index.sinwebp.html', encoding='utf-8').read()
    roots = lambda s: re.findall(r':root[^{}*/]*\{[^}]*\}', s)   # sin * ni / en el selector: un comentario que dice «:root no cambia» no cuenta como bloque
    css = re.search(r'/\* ===== P · PRO \(maqueta, 12 oct\).*?(?=</style>)', src, re.S); css = css.group(0) if css else ''
    jsb = re.search(r'/\* ===== P · PRO \(maqueta; Wilmer.*?(?=/\* 5c · «Pagos de este mes»)', src, re.S); jsb = jsb.group(0) if jsb else ''
    lit = re.findall(r'#[0-9A-Fa-f]{3,8}\b|rgba?\(|hsla?\(', css + jsb)
    chk('código: los bloques :root iguales a la O, ningún color escrito a mano en el CSS y el JS nuevos, 0 «(?<», sin línea WEBP',
        css and jsb and roots(src) == roots(base) and not lit and src.count('(?<') == 0 and not any(l.startswith('const WEBP=') for l in src.split('\n')), [len(css), len(jsb), lit[:5]])
    vars_ = sorted(set(re.findall(r'var\((--[a-z0-9-]+)', css + jsb)))
    chk('código: los tokens que usa el PRO ya existen en la app', vars_ and all(re.search(re.escape(v) + r'\s*:', base) for v in vars_ if v not in ('--pc', '--ring-')) and all(re.search(r'--ring-%d\s*:' % k, base) for k in (1, 2, 3, 4, 5)), vars_)   # --pc es la variable propia de la barra (lleva un --ring-N); «--ring-» sale de var(--ring-${k})
    ok = sum(1 for x in RES if x[1]); print(f'\ncopia: {APP} | {ok} de {len(RES)} pasan')
    return ok == len(RES)
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
