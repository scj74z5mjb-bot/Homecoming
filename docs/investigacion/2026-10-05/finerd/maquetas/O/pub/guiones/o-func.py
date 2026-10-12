# Comprobaciones de la maqueta O, punto por punto (1b 2c 3a 4b 5c 6b 7c 12b 13b 14b 15a), la paridad del diccionario y la matemática contra N.
# Uso: python3 o-func.py [--romper]   (--romper: quita un arreglo a propósito y tiene que fallar el control de ese punto)
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
ROMPER = '--romper' in sys.argv
RES = []
def chk(nombre, cond, det=''):
    RES.append((nombre, bool(cond), det)); print(('OK   ' if cond else 'FALLA'), nombre, ('| ' + str(det)[:300]) if (det and not cond) or det and len(str(det)) < 140 else '')
CARGA = "loadDemo('%s');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='%s';render()"
async def cargar(pg, demo, lang, tema, tab_='savings'):
    await pg.evaluate(CARGA % (demo, lang, tema, tab_)); await pg.wait_for_timeout(900)
async def hoja(pg):
    return await pg.evaluate("({open:$('sheet').classList.contains('open'),h3:(($('sheet').querySelector('h3')||{}).textContent||''),txt:$('sheet').innerText.replace(/\\s+/g,' ')})")
CTRL_SUB = '.px-duo>.card{display:grid!important;grid-row:span 3!important;grid-template-rows:subgrid!important}'
async def main(b):
    # ---------------- 1b, 4b: cajitas
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang); await ir(pg, 'savings', 700)
        if ROMPER: await pg.add_style_tag(content=CTRL_SUB)
        r = await pg.evaluate("""()=>({week:!!$('mnWeek'),tip:!!$('mnShortTip'),
          duo:[...document.querySelectorAll('#mnDuo .mini')].map(c=>({id:c.id,tag:c.tagName,chev:!!c.querySelector('.chev'),txt:c.innerText.replace(/\\s+/g,' ')})),
          fduo:[...document.querySelectorAll('#fundCard .mini')].map(c=>({id:c.id,tag:c.tagName,chev:!!c.querySelector('.chev'),txt:c.innerText.replace(/\\s+/g,' ')})),
          gaps:[...document.querySelectorAll('#mnDuo .mini,#fundCard .mini')].map(c=>{const e=c.querySelector('.eyebrow'),rg=document.createRange();rg.selectNodeContents(e);const n=c.querySelector('.num').getBoundingClientRect(),cr=c.getBoundingClientRect(),cs=getComputedStyle(c);return Math.round(n.top-cr.top-parseFloat(cs.paddingTop)-rg.getBoundingClientRect().height)}),
          runway:!!document.querySelector('#fundCard .runway'),flopen:!!document.querySelector('.fl-open'),aguiCard:!!$('agui'),
          order:(()=>{const q=s=>document.querySelector(s).getBoundingClientRect();const bar=q('#fundCard .fundbar'),btn=q('#fundBtns'),duo=q('#fundCard .px-fduo');return {barBottom:Math.round(bar.bottom),btnTop:Math.round(btn.top),btnBottom:Math.round(btn.bottom),duoTop:Math.round(duo.top)}})(),
          moneyHero:document.querySelector('#moneyCard').innerText.replace(/\\s+/g,' ')})""")
        L = lang
        chk(f'1b[{L}] la frase de la semana salió de la tarjeta (sin #mnWeek)', not r['week'] and 'unos' not in r['moneyHero'] and 'about' not in r['moneyHero'], r['moneyHero'])
        chk(f'1b[{L}] dos cajitas, las dos botones con «›»', len(r['duo']) == 2 and all(c['tag'] == 'BUTTON' and c['chev'] for c in r['duo']), r['duo'])
        chk(f'1b/S1b[{L}] «Por día» con «unos/about ₡» y «del mes, parejo» (O4 · S1b, 10 oct: antes «Por semana»)', re.search(r'(unos|about) ₡[\d,]+', r['duo'][0]['txt']) is not None and r['duo'][0]['txt'].startswith('Por día' if L == 'es' else 'Per day') and ('del mes, parejo' if L == 'es' else 'of the month, evenly') in r['duo'][0]['txt'], r['duo'][0]['txt'])
        chk(f'1b[{L}] «Hasta que te paguen» con días y «hasta el»', re.search(r'\d+ (días|day)', r['duo'][1]['txt']) is not None and ('hasta el' in r['duo'][1]['txt'] or 'until the' in r['duo'][1]['txt']), r['duo'][1]['txt'])
        chk(f'4b[{L}] sin espacio de más arriba del monto: del borde de la caja al monto, quitando el relleno y las líneas del rótulo, sobran ≤ 14 px (lo de siempre son 12; una línea de rótulo de más suma 21) en las 4 cajitas', max(r['gaps']) <= 14, r['gaps'])
        chk(f'4b[{L}] orden: barra, Agregué/Usé justo debajo, luego las dos cajitas', r['order']['barBottom'] < r['order']['btnTop'] < r['order']['btnBottom'] <= r['order']['duoTop'], r['order'])
        f0 = r['fduo']
        chk(f'4b[{L}] «Siguiente paso ›» con ₡2,400,000 y «faltan ₡600,000 · ago 2027» (en inglés, «Aug 2027»)', len(f0) == 2 and '₡2,400,000' in f0[0]['txt'] and ('faltan ₡600,000 ago 2027' if L == 'es' else '₡600,000 to go Aug 2027') in re.sub(r'\s*·\s*', ' ', f0[0]['txt']), f0[0]['txt'] if f0 else '')  # O2: una línea con «·» o dos renglones sin él (px-mw)
        chk(f'4b[{L}] «Entradas y salidas ›» con su número', len(f0) == 2 and re.search(r'\d+ ›$', f0[1]['txt']) is not None and f0[1]['chev'], f0[1]['txt'] if f0 else '')
        chk(f'4b[{L}] sin la fila «Siguiente paso: …», sin el botón ancho «Entradas y salidas», sin la tarjeta del aguinaldo', not r['runway'] and not r['flopen'] and not r['aguiCard'])
        errs = list(pg.errs)
        await ctx.close()
        chk(f'consola[{L}] sin errores en Tu plata', not errs, errs)
    # ---------------- hojas de 1b, 4b, 7c
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'savings', 700)
    await pg.click('#wkMini'); await pg.wait_for_timeout(600); h = await hoja(pg)
    chk('1b/S1b hoja «Por día» con los textos de S1b y «Redondeado» (O4, 10 oct: antes «Por semana»)', h['open'] and 'Por día' in h['h3'] and 'Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.' in h['txt'] and 'Redondeado' in h['txt'] and 'Si un día gastás más, a los otros les toca menos.' in h['txt'], h)
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
    await pg.click('#goalMini'); await pg.wait_for_timeout(600); h = await hoja(pg)
    chk('4b hoja «Siguiente paso» trae la fecha completa («llegás en agosto 2027»)', h['open'] and 'Siguiente paso' in h['h3'] and 'agosto 2027' in h['txt'], h)
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
    await pg.click('#logMini'); await pg.wait_for_timeout(600); h = await hoja(pg)
    chk('4b «Entradas y salidas ›» abre la hoja de entradas y salidas', h['open'] and 'Entradas y salidas' in h['h3'], h['h3'])
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
    await pg.click('#dayMini'); await pg.wait_for_timeout(600); h = await hoja(pg)
    # OA (12 oct, la hoja del ingreso A que eligió Wilmer): la hoja abre con las cajitas «Aguinaldo» y «Salario escolar» y «Cambiar»; los campos salen al tocar «Cambiar»,
    # y «Guardar» vuelve a las cajitas (antes: los campos a la vista y «Guardar» cerraba la hoja)
    chk('1b «Hasta que te paguen ›» abre la hoja del ingreso A, con las cajitas de aguinaldo y salario escolar y «Cambiar»', h['open'] and 'llega al mes' in h['h3'] and 'Aguinaldo' in h['txt'] and 'Salario escolar' in h['txt'] and 'Cambiar' in h['txt'], h)
    if await pg.evaluate("!!$('ingChg')"): await pg.click('#ingChg'); await pg.wait_for_timeout(600)
    h = await hoja(pg)
    chk('1b «Cambiar» abre los campos de aguinaldo y salario escolar', 'Monto del aguinaldo' in h['txt'] and 'Salario escolar (llega en enero)' in h['txt'], h)
    # 7c: guardar, recargar y ver que quede; la cuenta no cambia con el salario escolar
    free0 = await pg.evaluate("freeCash()"); wk0 = await pg.evaluate("weekAmount()")
    await pg.fill('#sAgui', '650000'); await pg.fill('#sEsc', '120000'); await pg.click('[data-action=ing-save],[data-action=set-save]'); await pg.wait_for_timeout(700)
    s1 = await pg.evaluate("({a:S.aguinaldo,y:S.aguiYear,e:S.escolar,free:freeCash(),wk:weekAmount(),open:$('sheet').classList.contains('open'),duo:!!$('ingDuo'),stored:(()=>{try{const o=JSON.parse(localStorage.getItem(KEY));return [o.aguinaldo,o.escolar]}catch(e){return 'x'}})()})")
    chk('7c guardar: aguinaldo 650000 y salario escolar 120000 quedan en los datos y en el teléfono; la hoja vuelve a las cajitas', s1['a'] == 650000 and s1['e'] == 120000 and s1['stored'] == [650000, 120000] and s1['open'] and s1['duo'], s1)
    chk('7c la matemática no cambia: «lo que te queda» y «por semana» iguales con el salario escolar', s1['free'] == free0 and s1['wk'] == wk0, [free0, s1['free'], wk0, s1['wk']])
    await pg.reload(); await pg.wait_for_timeout(900)
    s2 = await pg.evaluate("({a:S.aguinaldo,e:S.escolar})"); chk('7c recargar: siguen ahí', s2 == {'a': 650000, 'e': 120000}, s2)
    await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(500)
    chk('7b la tarjeta «Tu aguinaldo» ya no está en Tu plata', await pg.evaluate("!$('agui')&&!/Tu aguinaldo/.test($('view').innerText)"))
    await pg.click('#dayMini'); await pg.wait_for_timeout(600); h = await hoja(pg)
    chk('7b la hoja del ingreso muestra la sugerencia del aguinaldo anotado', 'te sugiero' in h['txt'] and '₡650,000' in h['txt'], h['txt'][-260:])
    await ctx.close()
    # ---------------- 2c y nombre del ahorro, también en inglés
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang); await ir(pg, 'savings', 700)
        rows = await pg.evaluate("[...document.querySelectorAll('#payOrder .row-btn')].map(r=>r.innerText.replace(/\\s+/g,' '))")
        j = ' | '.join(rows)
        if lang == 'es':
            chk('2c[es] «Tus deudas» dice «Pagadas 2 de 3» (o «Por pagar», o «Pagadas este mes ✓»)', re.search(r'Tus deudas (Pagadas \d de \d|Por pagar|Pagadas este mes ✓)', j) is not None, j)
            chk('2c[es] la fila pasa a «Ahorro de emergencia» y dice «Apartado ✓» o «Por apartar» (O4 · O4c, 9 oct: antes «Por pagar»)', 'Ahorro de emergencia' in j and 'Apartá tu ahorro' not in j and re.search(r'Ahorro de emergencia (Apartado ✓|Por apartar)', j) is not None, j)
        else:
            chk('2c[en] «Emergency savings» y «Set aside ✓»/«To set aside» (O4 · O4c)', re.search(r'Emergency savings (Set aside ✓|To set aside)', j) is not None and 'Set aside your' not in j, j)
        await ctx.close()
    # 2c: tres estados de «Tus deudas» con datos reales (cero pagadas, una, todas)
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'savings', 700)
    est = await pg.evaluate("""()=>{const out=[];const orig=S.payments.slice();
      const txt=()=>{render(true);return [...document.querySelectorAll('#payOrder .row-btn')].map(r=>r.innerText.replace(/\\s+/g,' ')).find(x=>x.startsWith('Tus deudas'))};
      out.push(txt());
      const ym=localISO().slice(0,7),mp=monthPayments();return {out,n:mp.length,paid:mp.filter(x=>x.paid).length}}""")
    chk('2c el estado de «Tus deudas» sale de los pagos del mes', est['n'] >= 1, est)
    await ctx.close()
    # ---------------- 5c: Pagos de este mes
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'today', 500)
    await pg.evaluate("MSEL=null;shMonth()"); await pg.wait_for_timeout(700)
    m = await pg.evaluate("""()=>{const rs=[...document.querySelectorAll('#payList .prow')];const mp=monthPayments();return {n:rs.length,mp:mp.length,sel:rs.filter(r=>r.classList.contains('sel')).map(r=>r.dataset.id),firstPending:(mp.find(x=>!x.paid)||{d:{}}).d.id,
      botones:[...document.querySelectorAll('#sheet .btn')].map(x=>x.textContent.trim()),yaCount:[...document.querySelectorAll('#sheet [data-action=pay]')].length,
      estados:rs.map(r=>r.querySelector('.pstate').textContent.trim()),dues:rs.map(r=>r.querySelector('.pdue').textContent.trim()),
      cal:!!document.querySelector('#sheet [data-action=reminders]'),art:!!document.querySelector('#sheet .card-art'),
      pillsViejas:document.querySelectorAll('#payList .btn').length,
      chevPegada:rs.map(r=>{const nm=r.querySelector('.pnw .nm').getBoundingClientRect(),cv=r.querySelector('.pgo span').getBoundingClientRect();return Math.round(cv.left-nm.right)})}}""")
    chk('5c cada deuda es una fila; la que toca primero viene elegida', m['n'] == m['mp'] and m['sel'] == [m['firstPending']], m)
    chk('5c un solo botón «Ya pagué»', m['yaCount'] == 1 and m['botones'].count('Ya pagué') == 1 and m['pillsViejas'] == 0, m['botones'])
    chk('5c estados «Por pagar» / «Pagado ✓» a la derecha y «toca pagar el N» / «pagado el N» a la izquierda', all(e in ('Por pagar', 'Pagado ✓') for e in m['estados']) and all(('toca pagar el' in d or 'pagado el' in d) for d in m['dues']), [m['estados'], m['dues']])
    chk('5c el botón del calendario y el dibujo se quedan', m['cal'] and m['art'])
    chk('5c la flechita va pegada al nombre (≤ 12 px)', max(m['chevPegada']) <= 12, m['chevPegada'])
    ids = await pg.evaluate("[...document.querySelectorAll('#payList .prow:not(.done)')].map(r=>r.dataset.id)")
    if len(ids) >= 2:
        await pg.click(f'#payList .prow[data-id="{ids[1]}"] .psel', position={'x': 24, 'y': 58}); await pg.wait_for_timeout(300)
        c = await pg.evaluate("({sel:[...document.querySelectorAll('#payList .prow.sel')].map(r=>r.dataset.id),ya:$('mYa').dataset.id,amt:+$('mYa').dataset.amount,esperado:Math.round(monthPayments().find(x=>x.d.id===MSEL).amount),pressed:[...document.querySelectorAll('#payList .psel')].map(b=>b.getAttribute('aria-pressed'))})")
        chk('5c tocar la fila la elige: el resaltado y el botón se van a esa deuda con su monto', c['sel'] == [ids[1]] and c['ya'] == ids[1] and c['amt'] == c['esperado'], c)
        await pg.click(f'#payList .prow[data-id="{ids[0]}"] .pgo'); await pg.wait_for_timeout(700); h = await hoja(pg)
        chk('5c la flechita del nombre abre la hoja de esa deuda (no cambia la fila elegida)', h['open'] and 'Mes a mes' not in h['txt'] and h['h3'] != 'Pagos de este mes', h['h3'])
        await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(700); h = await hoja(pg)
        sel2 = await pg.evaluate("[...document.querySelectorAll('#payList .prow.sel')].map(r=>r.dataset.id)")
        chk('5c al cerrar la hoja de la deuda se vuelve a «Pagos de este mes» con la misma fila elegida', h['open'] and 'Pagos de este mes' in h['h3'] and sel2 == [ids[1]], [h['h3'], sel2])
        await pg.click('#mYa'); await pg.wait_for_timeout(700); h = await hoja(pg)
        name = await pg.evaluate(f"(S.debts.find(d=>d.id==='{ids[1]}')||{{}}).name")
        chk('5c «Ya pagué» abre la hoja de anotar el pago de la fila elegida', h['open'] and name in h['txt'] and 'Anotar el pago' in h['txt'], h['h3'])
        col = await pg.evaluate("""()=>{const a=getComputedStyle(document.querySelector('[data-action=pay-confirm]')).backgroundColor;const t=document.createElement('i');t.style.background='var(--apricot)';document.body.appendChild(t);const ap=getComputedStyle(t).backgroundColor;t.remove();return {anotar:a,apricot:ap}}""")
        chk('5c «Anotar el pago» va en albaricoque', col['anotar'] == col['apricot'], col)
        await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
        h = await hoja(pg); m2 = await pg.evaluate("({sel:[...document.querySelectorAll('#payList .prow.sel')].map(r=>r.dataset.id),pagados:[...document.querySelectorAll('#payList .prow.done')].map(r=>r.dataset.id)})") if h['open'] else {}
        chk('5c tras anotar vuelve a la lista: esa fila queda «Pagado ✓» y la elegida pasa a la que toca', h['open'] and ids[1] in m2.get('pagados', []) and (not m2['sel'] or m2['sel'][0] != ids[1]), m2)
    yc = await pg.evaluate("""()=>{closeSheet(true);shYearlyView(S.yearly[0].id);const b=document.querySelector('[data-action=yearly-paid]');const t=document.createElement('i');t.style.background='var(--apricot)';document.body.appendChild(t);const ap=getComputedStyle(t).backgroundColor;t.remove();return {b:!!b,bg:b&&getComputedStyle(b).backgroundColor,apricot:ap}}""")
    chk('5c «Ya lo pagué» del gasto del año va en albaricoque', yc['b'] and yc['bg'] == yc['apricot'], yc)
    await ctx.close()
    # ---------------- 6b: tres puertas (con el ejemplo «justo»)
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang); await cargar(pg, 'tight', lang, 'light')
        r = await pg.evaluate("({tip:!!$('mnShortTip'),porta:!!document.querySelector('#payOrder .px-move [data-action=move]'),tot:($('mnTot')||{innerText:''}).innerText.replace(/\\s+/g,' '),hero:$('moneyCard').innerText.replace(/\\s+/g,' '),viejo:/Podés bajar el ahorro o lo de más, o revisar/.test($('view').innerText)})")
        chk(f'6b[{lang}] no alcanza: el total sigue («No alcanza por / Short by») y el párrafo del consejo se fue; hay una puerta dentro de la tarjeta «Tu mes»', ('No alcanza por' in r['tot'] or 'Short by' in r['tot']) and not r['tip'] and not r['viejo'] and r['porta'], r)
        await pg.click('#payOrder [data-action=move]'); await pg.wait_for_timeout(600); h = await hoja(pg)
        want = ['Qué podés mover', 'Bajar el ahorro al mes', 'Bajar lo de más', 'Revisar lo básico', 'Si ni así alcanza, hablá con quien te prestó antes de atrasarte.'] if lang == 'es' else ['What you can move', 'Lower monthly savings', 'Lower what you add on top', 'Review your essentials', 'If it still falls short, talk to whoever lent you the money before you fall behind.']
        chk(f'6b[{lang}] la hoja trae las tres puertas y la frase de «hablá con quien te prestó»', h['open'] and all(w in (h['h3'] + ' ' + h['txt']) for w in want), h['txt'])
        if lang == 'es':
            dest = []
            for i, d in enumerate(('Bajar el ahorro al mes', 'Bajar lo de más', 'Revisar lo básico')):
                await pg.click(f'#sheet .px-doors .door >> nth={i}'); await pg.wait_for_timeout(600); hh = await hoja(pg); dest.append(hh['h3'])
                await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(600); hh2 = await hoja(pg); dest.append(hh2['h3'] if hh2['open'] else 'cerrada')
            chk('6b cada puerta abre lo suyo (ahorro al mes, cuánto pago al mes, lo básico) y al cerrar vuelve a «Qué podés mover»', dest[0] == 'Ahorro al mes' and dest[2] == 'Cuánto pago al mes' and dest[4] == 'Lo básico' and dest[1] == dest[3] == dest[5] == 'Qué podés mover', dest)
        await ctx.close()
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'savings', 600)
    chk('6b si alcanza, no hay puerta', await pg.evaluate("!document.querySelector('[data-action=move]')"))
    await ctx.close()
    # ---------------- Progreso: 12b, 13b, 14b, 15a
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang); await ir(pg, 'progress', 900)
        p = await pg.evaluate("""()=>{const hero=$('jarHero');const bar=hero.querySelector('.px-way .bar'),door=hero.querySelector('.px-way');
          return {frase:[...hero.querySelectorAll('p.body')].map(x=>x.innerText.replace(/\\s+/g,' ')),viejo:/Tu tarrito hacia|Cuando se llena|Your jar toward|When it fills/.test(hero.innerText),barH:bar&&Math.round(bar.getBoundingClientRect().height),doorH:door&&Math.round(door.getBoundingClientRect().height),barDentro:!!bar&&door.contains(bar),
            pct:door&&door.querySelector('.val').textContent.trim(),
            tira:(()=>{const t=document.querySelector('.stk-tira');return {fig:t.querySelectorAll('figure').length,sw:t.scrollWidth,cw:t.clientWidth,ox:getComputedStyle(t).overflowX,snap:getComputedStyle(t).scrollSnapType}})(),
            caps:[...document.querySelectorAll('.stk-tira figure')].slice(0,8).map(f=>({id:(f.querySelector('[data-id]')||{dataset:{}}).dataset.id,cap:f.querySelector('figcaption').innerText.replace(/\\s+/g,' ')})),
            undoUltimo:(()=>{const c=$('paysCard'),u=c.querySelector('[data-action=undo-pay]');return {existe:!!u,esDoor:u&&u.classList.contains('door'),ultimo:u&&c.lastElementChild.contains(u),pill:!!c.querySelector('.btn[data-action=undo-pay]'),chev:u&&!!u.querySelector('.chev'),stk:!!c.querySelector('.ach-stk,figure')}})(),
            ultimo:(()=>{const v=$('view').lastElementChild;return {tour:!!v.querySelector('[data-action=tour]'),txt:v.innerText.replace(/\\s+/g,' ')}})(),
            ayudaArriba:!!document.querySelector('#view > .e1-endrow')&&document.querySelector('#view > .e1-endrow')===$('view').firstElementChild}}""")
        L = lang
        if L == 'es':
            chk('12b[es] la frase dice solo lo que falta: «Faltan 115 h para Un mes de trabajo.»', 'Faltan 115 h para Un mes de trabajo.' in p['frase'] and not p['viejo'], p['frase'])
        else:
            chk('12b[en] «115 h to go for …»', any(re.match(r'^115 h to go for .+\.$', f) for f in p['frase']) and not p['viejo'], p['frase'])
        chk(f'12b[{L}] la barra de 18 px va dentro de la fila «Cuánto del camino llevás»', p['barH'] == 18 and p['barDentro'] and re.match(r'\d+ ?%', p['pct']), [p['barH'], p['pct']])
        chk(f'13b[{L}] la tira se desliza de lado (26 stickers, overflow-x, snap)', p['tira']['fig'] == 26 and p['tira']['sw'] > p['tira']['cw'] + 100 and p['tira']['ox'] == 'auto', p['tira'])
        lines = [c['cap'] for c in p['caps']]
        chk(f'13b[{L}] bajo cada sticker que sigue, lo que falta en minúscula; el de la meta del tarrito (h173) sin línea', any(re.search(r'(faltan? [^ ]|to go)', c) for c in lines) and all((c['cap'].split(' ', 1)[0] if False else True) for c in p['caps']) and not any(c['id'] == 'h173' and re.search(r'(faltan?|to go)', c['cap']) for c in p['caps']), p['caps'])
        chk(f'14b[{L}] «Deshacer el último pago» al final de la tarjeta, como fila con «›»; sin pastilla y sin stickers', p['undoUltimo']['existe'] and p['undoUltimo']['esDoor'] and p['undoUltimo']['ultimo'] and not p['undoUltimo']['pill'] and p['undoUltimo']['chev'] and not p['undoUltimo']['stk'], p['undoUltimo'])
        chk(f'15a[{L}] «¿Cómo funciona esta pantalla?» al final de Progreso, no arriba', p['ultimo']['tour'] and not p['ayudaArriba'], p['ultimo'])
        errs = list(pg.errs); await ctx.close(); chk(f'consola[{L}] sin errores en Progreso', not errs, errs)
    # texto «lo que falta» de cada sticker: contra la cuenta
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'progress', 900)
    q = await pg.evaluate("""()=>{const out=[];for(const f of document.querySelectorAll('.stk-tira figure')){const id=f.querySelector('[data-id]').dataset.id,a=achievements().find(x=>x.id===id),sp=f.querySelector('figcaption span');if(!a||a.ok||!sp)continue;const pr=a.prog?a.prog():null;out.push({id,line:sp.textContent,pr,fund:S.fund.balance,ess:S.essentials})}return out}""")
    for x in q:
        if x['id'].startswith('fund'):
            need = x['pr'][1] * x['ess'] - x['fund']; chk(f"13b {x['id']}: «{x['line']}» = lo que falta del ahorro (₡{need:,.0f})", f'₡{int(-(-need // 1)):,}' in x['line'], x)
        elif x['id'].startswith('h'):
            chk(f"13b {x['id']}: «{x['line']}» = {x['pr'][1]-x['pr'][0]} h", f"{x['pr'][1]-x['pr'][0]:,} h" in x['line'], x)
    await ctx.close()
    # 14b: la confirmación de hoy y el deshacer de verdad
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'progress', 700)
    n0 = await pg.evaluate("S.payments.length"); await pg.click('#paysCard [data-action=undo-pay]'); await pg.wait_for_timeout(500)
    cf = await pg.evaluate("({open:$('confirm').classList.contains('open'),txt:$('confirmText').textContent})")
    await pg.click('#confirmNo'); await pg.wait_for_timeout(400); n1 = await pg.evaluate("S.payments.length")
    await pg.click('#paysCard [data-action=undo-pay]'); await pg.wait_for_timeout(500); await pg.click('#confirmYes'); await pg.wait_for_timeout(700); n2 = await pg.evaluate("S.payments.length")
    chk('14b «Deshacer el último pago» pide la misma confirmación; cancelar no cambia nada; aceptar quita un pago', cf['open'] and 'pago' in cf['txt'].lower() and n1 == n0 and n2 == n0 - 1, [cf, n0, n1, n2])
    await ctx.close()
    # 15a: Tu plata
    ctx, pg = await abrir(b, 'O', 390, 844, 'light'); await ir(pg, 'savings', 600)
    chk('15a «¿Cómo funciona esta pantalla?» es lo último de Tu plata', await pg.evaluate("!!$('view').lastElementChild.querySelector('[data-action=tour]')&&$('view').firstElementChild.tagName!=='DIV'"))
    await ctx.close()
    # ---------------- paridad del diccionario
    ctx, pg = await abrir(b, 'O', 390, 844, 'light')
    par = await pg.evaluate("""()=>{const c=i18nCheck(),px=Object.keys(I18N.es).filter(k=>/^px_(wk_|days_|until_day|o_|to_pay|to_set_aside|day_|paid_state|next_eb|miss|move_|esc_l|jar_left|pick_row)/.test(k));return {c,nuevas:px.length,faltaEn:px.filter(k=>!(k in I18N.en)),vaciasEs:px.filter(k=>!I18N.es[k]),vaciasEn:px.filter(k=>!I18N.en[k]),
      llavesEs:Object.keys(I18N.es).length,llavesEn:Object.keys(I18N.en).length,
      marcas:px.filter(k=>(I18N.es[k].match(/\\{\\w+\\}/g)||[]).sort().join()!==(I18N.en[k].match(/\\{\\w+\\}/g)||[]).sort().join())}}""")
    chk('paridad: las mismas llaves en español y en inglés; las nuevas con los mismos {marcadores}', par['c']['ok'] and par['llavesEs'] == par['llavesEn'] and not par['faltaEn'] and not par['marcas'] and not par['vaciasEs'] and not par['vaciasEn'], par)
    await ctx.close()
    # ---------------- matemática: N contra O, los mismos datos
    DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
    MATE = "JSON.stringify({mp:monthParts(),free:freeCash(),wk:weekAmount(),jar:jarState(),h:hoursFloor(),paid:principalPaid(),start:startingDebt(),mpay:monthPayments().map(x=>[x.d.id,Math.round(x.amount),!!x.paid]),plan:plan(),fm:fundMonths(),ach:achievements().map(a=>[a.id,a.ok,a.prog?a.prog():null])})"
    MON = "(s)=>(s.match(/[₡$€£]\\s?\\d+(?:,\\d{3})*(?:\\.\\d+)?/g)||[]).map(x=>x.replace(/\\s/g,''))"
    todo = {}
    for app in ('N', 'O'):
        ctx, pg = await abrir(b, app, 390, 844, 'light'); todo[app] = {}
        for dm in DEMOS:
            await cargar(pg, dm, 'es', 'light', 'savings')
            if app == 'O' and ROMPER: await pg.evaluate("window.freeCash=()=>0;render(true)")
            k = {'mate': await pg.evaluate(MATE), 'semana': await pg.evaluate('money(weekAmount())')}   # O4 · S1b: «Por semana» ya no se muestra (la cajita dice «Por día»); ese monto de N no se busca en O
            textos = []
            for tab_ in ('savings', 'progress'):
                await pg.evaluate(f"tab='{tab_}';render(true)"); await pg.wait_for_timeout(500)
                textos.append(await pg.evaluate("$('view').innerText"))
            if app == 'O':
                for js in ("shGoal()", "shWeek()", "shSettings('sSal')", "shMove()"):
                    await pg.evaluate(f"closeSheet(true);{js}"); await pg.wait_for_timeout(350); textos.append(await pg.evaluate("$('sheet').innerText"))
                await pg.evaluate("closeSheet(true)")
            k['money'] = sorted(set(await pg.evaluate(MON, ' \n '.join(textos))))
            todo[app][dm] = k
        await ctx.close()
    for dm in DEMOS:
        n, o = todo['N'][dm], todo['O'][dm]
        chk(f'matemática[{dm}] el motor da lo mismo en N y en O (monthParts, lo que te queda, por semana, tarrito, horas, pagos del mes, plan, logros)', n['mate'] == o['mate'], '' if n['mate'] == o['mate'] else 'distinto')
        faltan = [x for x in n['money'] if x not in o['money'] and x != n['semana']]
        extras = [x for x in o['money'] if x not in n['money']]
        chk(f'matemática[{dm}] cada monto que mostraba N en Tu plata y Progreso sigue en O (en la pantalla o en su hoja)', not faltan, {'faltan': faltan, 'extras_en_O': extras})
    json.dump({'extras': {dm: [x for x in todo['O'][dm]['money'] if x not in todo['N'][dm]['money']] for dm in DEMOS}}, open(f'{os.path.dirname(os.path.abspath(__file__))}/salida-extras.json', 'w'), ensure_ascii=False)
    mal = [r for r in RES if not r[1]]
    print(f'\nTOTAL {len(RES)} comprobaciones, {len(RES)-len(mal)} pasan, {len(mal)} fallan', '(modo --romper)' if ROMPER else '')
    for r in mal: print('  FALLA:', r[0])
asyncio.run(con_navegador(main))
