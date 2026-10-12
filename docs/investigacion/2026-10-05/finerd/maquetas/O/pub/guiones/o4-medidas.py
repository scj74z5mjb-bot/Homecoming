# Cierre del 12 oct · medidas de cada respuesta de Wilmer aplicada en la maqueta O. Cada una falla con la maqueta de antes (APP=O0, la del 9 oct) y pasa con la nueva (APP=O).
#  o3c   · stickers de Progreso del ancho de la grilla de 3 de v7.57 (±1 px) a 320/360/384/390/414, el cuarto asomado (parcialmente visible) y la tira que se desliza con scroll-snap
#  o4c   · la fila del ahorro de Tu plata, sin apartar, dice «Por apartar» / «To set aside» (y «Tus deudas» sigue con su estado)
#  o6c   · la hoja «Cuánto pago al mes»: «Lo de más, a tus deudas» / «Extra, toward your debts»
#  s1b   · la cajita «Por día» (rótulo, «unos ₡…», «del mes, parejo»), su hoja (texto, filas «Entre N días…», «Redondeado», cierre), sin nada fuera de la cajita; sin cajita si da 0
#  w2    · «Esta deuda ya está en cero.» en una línea a 360/384/390/414 (a 320 se informa) y los montos de las deudas con saldo, del mismo ancho y alineados
#  w4    · la frase de «Ya pagué» es la F3
#  w6    · con body.yp-hoy «Ya pagué» abre la hoja de la v7.57 y el pago guardado es el mismo que con la hoja nueva
#  w7    · las cinco monedas de Ajustes (₡ $ € £ MX$) miden 44 px o más, dentro de la pantalla
#  w8    · «Cuánto va a cada deuda este mes» sin borde ni relleno y sus flechitas alineadas con las demás de Deudas (±1 px)
#  w11   · con ₡0 de ahorro, la cajita de Hoy abre la hoja con «Todavía no tenés ahorro de emergencia…»
#  w19   · al terminar de activar el respaldo (servidor/local.mjs) te quedás en «Tu respaldo» (aj-2) o en Ajustes (aj-1), no en Hoy
#  n585  · «36%» sin espacio en el paso 4 de Armá tu plan y en Tu plan (español); en inglés igual que antes
#  ya    · comprobaciones de lo que «ya estaba en O» (W1, W3, W5, W9, W13, W18): pasan antes y después
# Uso: APP=O|O0 [OUT=salida.json] python3 o4-medidas.py [secciones ...]   (sale 0 si todo pasa; imprime los números de cada caso; OUT guarda todos los casos)
import sys, os, asyncio, json, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
TODAS = ['o3c', 'o4c', 'o6c', 's1b', 'w2', 'w4', 'w6', 'w7', 'w8', 'w11', 'w19', 'n585', 'ya']
SEL = [a for a in sys.argv[1:] if not a.startswith('-')] or TODAS
ANCHOS = (320, 360, 384, 390, 414)
RAIZ_REPO = os.environ.get('REPO', '/home/user/Homecoming')
F = []; C = {}
def falla(m): F.append(m)
def caso(k, v): C.setdefault(k, []).append(v)
EXTRA = "S.toured=true;S.tips={debts:1,progress:1,money:1};S.name='Wilmer';"

async def o3c(b):
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            ref = {}
            for m in ('v757', APP):
                ctx, pg = await abrir(b, m, W, 844, tema, pildora=False); await ir(pg, 'progress', 900)
                ref[m] = await pg.evaluate("""()=>{const t=document.querySelector('#stkCard .stk-tira'),s=[...t.querySelectorAll('.ach-slot')].slice(0,3).map(e=>e.getBoundingClientRect().width);
                  const f=t.querySelectorAll('figure')[3],tr=t.getBoundingClientRect(),cs=getComputedStyle(t);let vis=null,fw=null;if(f){const r=f.getBoundingClientRect();fw=r.width;vis=Math.min(r.right,tr.right,innerWidth)-Math.max(r.left,tr.left);}
                  return {s,vis,fw,snap:cs.scrollSnapType,ov:cs.overflowX,sw:t.scrollWidth,cw:t.clientWidth,page:document.documentElement.scrollWidth}}""")
                if m == APP:
                    ref['scroll'] = await pg.evaluate("""async()=>{const t=document.querySelector('#stkCard .stk-tira');const a=t.scrollLeft;t.scrollBy({left:150,behavior:'instant'});await new Promise(r=>setTimeout(r,700));const b=t.scrollLeft;
                      const pl=parseFloat(getComputedStyle(t).scrollPaddingLeft)||0,tl=t.getBoundingClientRect().left;const starts=[...t.querySelectorAll('figure')].map(f=>f.getBoundingClientRect().left-tl-pl+t.scrollLeft);
                      return {a,b,snapped:starts.some(x=>Math.abs(x-b)<1.5)}}""")
                if pg.errs: falla(f'o3c {m} {W}/{tema}: consola {pg.errs[:2]}')
                await ctx.close()
            v, o = ref['v757'], ref[APP]
            d = max(abs(x - y) for x, y in zip(v['s'], o['s']))
            caso('o3c', {'W': W, 'tema': tema, 'v757': round(v['s'][0], 1), 'O': round(o['s'][0], 1), 'dif': round(d, 1), 'asoma': None if o['vis'] is None else round(o['vis'], 1), 'scroll': ref['scroll']})
            if d > 1: falla(f'o3c {W}/{tema}: sticker {o["s"][0]:.1f} px contra {v["s"][0]:.1f} de v7.57')
            if o['vis'] is None or not (0.5 < o['vis'] < o['fw'] - 0.5): falla(f'o3c {W}/{tema}: el cuarto no asoma a medias (visible {o["vis"]} de {o["fw"]})')
            if 'mandatory' not in (o['snap'] or '') or o['sw'] <= o['cw'] + 10 or o['ov'] not in ('auto', 'scroll'): falla(f'o3c {W}/{tema}: la tira no se desliza {o}')
            if not (ref['scroll']['b'] > ref['scroll']['a'] and ref['scroll']['snapped']): falla(f'o3c {W}/{tema}: deslizar no se acomoda a un sticker {ref["scroll"]}')
            if o['page'] > W: falla(f'o3c {W}/{tema}: la página se desborda {o["page"]}')

async def o4c(b):
    for lang, want, no in (('es', 'Por apartar', 'Por pagar'), ('en', 'To set aside', 'To pay')):
        ctx, pg = await abrir(b, APP, 390, 844, 'light', lang)
        await pg.evaluate(f"loadDemo('tight');{EXTRA}S.lang='{lang}';save();tab='savings';render()"); await pg.wait_for_timeout(900)
        r = await pg.evaluate("""()=>{const rows=[...document.querySelectorAll('#view .row-btn')];const f=rows.find(x=>/Ahorro de emergencia|Emergency savings/.test(x.innerText)),d=rows.find(x=>/Tus deudas|Your debts/.test(x.innerText));
          return {fund:f?(f.querySelector('small')||{}).textContent:null,debts:d?(d.querySelector('small')||{}).textContent:null,done:typeof fundDone!=='undefined'}}""")
        caso('o4c', {lang: r})
        if r['fund'] != want: falla(f'o4c {lang}: la fila del ahorro dice {r["fund"]!r} (se espera {want!r})')
        if not r['debts']: falla(f'o4c {lang}: «Tus deudas» sin estado')
        await ctx.close()

async def o6c(b):
    for lang, want in (('es', 'Lo de más, a tus deudas'), ('en', 'Extra, toward your debts')):
        ctx, pg = await abrir(b, APP, 390, 844, 'light', lang)
        await ir(pg, 'debts', 600); await pg.evaluate('shBudget()'); await pg.wait_for_timeout(500)
        r = await pg.evaluate("(document.querySelector('#sheet label[for=bAmt]')||{}).textContent")
        caso('o6c', {lang: r})
        if r != want: falla(f'o6c {lang}: {r!r}')
        await ctx.close()
    src = open(f'{SP}/maq-{APP}/app/index.html', encoding='utf-8').read() if APP != 'O' else open(f'{SP}/maq-O/index.sinwebp.html', encoding='utf-8').read()
    usos = len(re.findall(r"t\('f_budget'\)", src)); caso('o6c', {'usos_f_budget': usos})
    if usos != 1: falla(f'o6c: f_budget se usa {usos} veces')

J_DUO = """()=>{const b=document.querySelector('#wkMini'),d=document.querySelector('#dayMini');if(!b)return {sin:true,day:!!d,dayW:d?Math.round(d.getBoundingClientRect().width):0};const r=b.getBoundingClientRect(),o={clip:[]};
 b.querySelectorAll('.eyebrow,.num,.sub').forEach(e=>{if(!e.textContent.trim())return;const er=e.getBoundingClientRect();if(e.scrollWidth>e.clientWidth+1)o.clip.push(e.className+' ancho');if(er.right>r.right-1||er.left<r.left+1||er.bottom>r.bottom-1)o.clip.push(e.className+' fuera');if(parseFloat(getComputedStyle(e).fontSize)<14)o.clip.push(e.className+' <14px');});
 o.t=['.eyebrow','.num','.sub'].map(s=>(b.querySelector(s)||{}).textContent.trim());o.page=document.documentElement.scrollWidth;return o}"""
async def s1b(b):
    TX = {'es': ('Por día', 'del mes, parejo', 'Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.', 'Entre 30 días, de un pago al siguiente', 'Redondeado', 'Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos.', 'unos ₡1,300', '₡1,376 por día'),
          'en': ('Per day', 'of the month, evenly', 'What you have left this month, split evenly over the days from one payday to the next.', 'Over 30 days, payday to payday', 'Rounded', 'This is an even split, not what you have today. If you spend more one day, the others get less.', 'about ₡1,300', '₡1,376 a day')}
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, APP, W, 844, tema, lang, pildora=False); await ir(pg, 'savings', 900)
                r = await pg.evaluate(J_DUO); eb, sub, body, fila, red, cierre, caja, pdia = TX[lang]
                if r.get('sin'): falla(f's1b {W}/{tema}/{lang}: no hay cajita'); await ctx.close(); continue
                if r['t'] != [eb, caja, sub]: falla(f's1b {W}/{tema}/{lang}: la cajita dice {r["t"]}')
                if r['clip'] or r['page'] > W: falla(f's1b {W}/{tema}/{lang}: {r["clip"]} página {r["page"]}')
                if W == 390 and tema == 'light':
                    await pg.click('#wkMini'); await pg.wait_for_timeout(600)
                    h = await pg.evaluate("""()=>{const s=document.querySelector('#sheet');return {h:s.querySelector('h3').textContent,body:[...s.querySelectorAll('p.body')].map(p=>p.textContent),rows:[...s.querySelectorAll('.px-calc .runway')].map(r=>[...r.children].map(c=>c.textContent))}}""")
                    caso('s1b-hoja', {lang: h})
                    if h['h'] != eb or h['body'] != [body, cierre] or len(h['rows']) != 3 or h['rows'][1] != [fila, pdia] or h['rows'][2] != [red, caja]: falla(f's1b hoja {lang}: {h}')
                    txt = ' '.join(h['body'])
                    tour = await pg.evaluate("[t('ct_mn1_b'),t('ct_mn1n_b')]")   # los dos consejos 1 del recorrido de Tu plata (con y sin lo básico) ya no dicen «por semana»
                    if any(re.search(r'semana|week', x, re.I) for x in tour): falla(f's1b recorrido {lang}: {tour}')
                    if re.search(r'no ve lo que gastás|can.t see what you spend|hacia abajo|rounded down', txt, re.I): falla(f's1b hoja {lang}: frase que no va: {txt}')
                caso('s1b', {'W': W, 'tema': tema, 'lang': lang, 'caja': r['t']})
                await ctx.close()
    # sin cajita cuando da 0 (menos de ₡100 por día: lo que te queda < ₡3,000 con 30 días); y en dólares, a la unidad
    ctx, pg = await abrir(b, APP, 390, 844, 'light')
    await pg.evaluate("S.salary=S.salary-freeCash()+2999;save();tab='savings';render()"); await pg.wait_for_timeout(700)
    r = await pg.evaluate(J_DUO); fc = await pg.evaluate('freeCash()'); caso('s1b-cero', {'free': fc, **r})
    if not (r.get('sin') and r.get('day')): falla(f's1b cero: con {fc} de lo que te queda la cajita sale o «Hasta que te paguen» no {r}')
    await pg.evaluate("S.salary=S.salary-freeCash()+3000;save();render()"); await pg.wait_for_timeout(500)
    r = await pg.evaluate(J_DUO); caso('s1b-3000', r)
    if r.get('sin') or r['t'][1] != 'unos ₡100': falla(f's1b 3000: {r}')
    await ctx.close()

J_LISTA = """()=>{const o=[];document.querySelectorAll('#view .e3-deudas .lst').forEach(l=>{const rows=[...l.querySelectorAll('.lrow')].filter(r=>!r.classList.contains('door-row'));
 const lin=e=>{if(!e)return 0;const rg=document.createRange();rg.selectNodeContents(e);return new Set([...rg.getClientRects()].map(q=>Math.round(q.top))).size};
 rows.forEach(r=>{const s=r.querySelector('.lt small'),a=r.querySelector('.lamt');o.push({done:r.classList.contains('done'),n:r.querySelector('.ltt').textContent,sub:s?s.textContent:'',lin:lin(s),aR:a?a.getBoundingClientRect().right:null,aW:a?a.getBoundingClientRect().width:null})})});return o}"""
async def w2(b):
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, APP, W, 844, tema, lang, pildora=False)
                for dem in ('house', 'small'):
                    await pg.evaluate(f"loadDemo('{dem}');{EXTRA}S.lang='{lang}';save();dList=true;tab='debts';render()"); await pg.wait_for_timeout(600)
                    rows = await pg.evaluate(J_LISTA)
                    z = [r for r in rows if r['done']]; v = [r for r in rows if not r['done']]
                    for r in z:
                        caso('w2', {'W': W, 'tema': tema, 'lang': lang, 'demo': dem, 'lineas': r['lin']})
                        if W >= 360 and r['lin'] != 1: falla(f'w2 {dem} {W}/{tema}/{lang}: «{r["sub"]}» en {r["lin"]} líneas')
                    ar = [r['aR'] for r in rows if r['aR'] is not None]; aw = [r['aW'] for r in v if r['aW'] is not None]
                    if ar and max(ar) - min(ar) > .5: falla(f'w2 {dem} {W}/{tema}/{lang}: montos que no terminan en la misma x ({max(ar)-min(ar):.1f})')
                    if aw and max(aw) - min(aw) > .5: falla(f'w2 {dem} {W}/{tema}/{lang}: montos con saldo de distinto ancho ({max(aw)-min(aw):.1f})')
                if pg.errs: falla(f'w2 {W}/{tema}/{lang}: consola {pg.errs[:2]}')
                await ctx.close()

async def w4(b):
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, APP, 390, 844, 'light', lang)
        await pg.evaluate("shPay(S.debts.find(d=>d.type==='card').id,140000)"); await pg.wait_for_timeout(500)
        await pg.evaluate("document.querySelector('#sheet details.yp-more').open=true"); await pg.wait_for_timeout(200)
        await pg.fill('#pInt', '17000'); await pg.wait_for_timeout(300)
        r = await pg.evaluate("({hint:($('pHint')||{}).textContent,f3:t('px_pf3'),f:ypF()})")
        caso('w4', {lang: r})
        if r['hint'] != r['f3']: falla(f'w4 {lang}: la frase es {r["hint"]!r}')
        await ctx.close()

async def w6(b):
    res = {}
    for hoy in (False, True):
        ctx, pg = await abrir(b, APP, 390, 844, 'light')
        if hoy: await pg.evaluate("document.body.classList.add('yp-hoy')")
        await pg.evaluate("shPay(S.debts.find(d=>d.type==='card').id,140000)"); await pg.wait_for_timeout(500)
        r = await pg.evaluate("({h:document.querySelector('#sheet h3').textContent,prev:!!$('pPrev'),hero:!!document.querySelector('#sheet .yp-hero'),hint:(document.querySelector('#sheet p.hint[style]')||{}).textContent||null})")
        await pg.evaluate("(()=>{const d=document.querySelector('#sheet details.yp-more');if(d)d.open=true;})()")
        await pg.fill('#pInt', '17000'); await pg.wait_for_timeout(200)
        await pg.click('#sheet [data-action=pay-confirm]'); await pg.wait_for_timeout(900)
        r['pago'] = await pg.evaluate("(()=>{const p=S.payments[S.payments.length-1];const d=S.debts.find(x=>x.id===p.debt);return {debt:p.debt,total:p.total,interest:p.interest,ins:p.ins,date:p.date,saldo:d.balance}})()")
        res['hoy' if hoy else 'nueva'] = r
        if pg.errs: falla(f'w6 {"hoy" if hoy else "nueva"}: consola {pg.errs[:2]}')
        await ctx.close()
    caso('w6', res)
    if not (res['hoy']['prev'] and not res['hoy']['hero']): falla(f'w6: con yp-hoy no sale la hoja de la v7.57 {res["hoy"]}')
    if not (res['nueva']['hero'] and not res['nueva']['prev']): falla(f'w6: sin yp-hoy no sale la hoja nueva {res["nueva"]}')
    if res['hoy']['pago'] != res['nueva']['pago']: falla(f'w6: el pago guardado cambia {res["hoy"]["pago"]} / {res["nueva"]["pago"]}')

async def w7(b):
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                for aj in ('', 'aj-2'):
                    ctx, pg = await abrir(b, APP, W, 844, tema, lang, pildora=False)
                    if aj: await pg.evaluate(f"document.body.classList.add('{aj}')")
                    await pg.evaluate('shSettings()'); await pg.wait_for_timeout(500)
                    r = await pg.evaluate("[...document.querySelectorAll('#view [data-action=currency]')].map(e=>{const q=e.getBoundingClientRect();return {w:Math.round(q.width*10)/10,h:Math.round(q.height*10)/10,l:q.left,r:q.right}})")
                    caso('w7', {'W': W, 'tema': tema, 'lang': lang, 'aj': aj or 'aj-1', 'anchos': [x['w'] for x in r]})
                    if len(r) != 5 or any(x['w'] < 44 or x['h'] < 44 or x['l'] < 0 or x['r'] > W for x in r): falla(f'w7 {W}/{tema}/{lang}/{aj or "aj-1"}: {r}')
                    await ctx.close()

async def w8(b):
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            ctx, pg = await abrir(b, APP, W, 844, tema, pildora=False); await ir(pg, 'debts', 900)
            r = await pg.evaluate("""()=>{const box=document.querySelector('#splitCard .wz-rows');if(!box)return null;const cs=getComputedStyle(box);
              const mine=[...box.querySelectorAll('.chev')].map(c=>c.getBoundingClientRect().right),other=[...document.querySelectorAll('#view .card .chev')].filter(c=>!box.contains(c)&&c.getBoundingClientRect().width).map(c=>Math.round(c.getBoundingClientRect().right*10)/10);
              const cnt={};other.forEach(x=>cnt[x]=(cnt[x]||0)+1);const mode=+Object.keys(cnt).sort((a,b)=>cnt[b]-cnt[a])[0];
              return {bw:[cs.borderTopWidth,cs.borderRightWidth,cs.borderBottomWidth,cs.borderLeftWidth].map(parseFloat),pad:[cs.paddingTop,cs.paddingRight,cs.paddingBottom,cs.paddingLeft].map(parseFloat),bg:cs.backgroundColor,mine:mine.map(x=>Math.round(x*10)/10),mode,other}}""")
            caso('w8', {'W': W, 'tema': tema, 'flechitas': r and r['mine'][:1], 'las_demas': r and r['mode'], 'borde': r and r['bw'], 'relleno': r and r['pad']})
            if not r: falla(f'w8 {W}/{tema}: no está la caja'); await ctx.close(); continue
            if any(r['bw']) or any(r['pad']): falla(f'w8 {W}/{tema}: borde {r["bw"]} relleno {r["pad"]}')
            if r['bg'] not in ('rgba(0, 0, 0, 0)', 'transparent'): falla(f'w8 {W}/{tema}: fondo {r["bg"]}')
            if any(abs(x - r['mode']) > 1 for x in r['mine']): falla(f'w8 {W}/{tema}: flechitas en {r["mine"][:2]} y las demás en {r["mode"]}')
            await ctx.close()

async def w11(b):
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, APP, 390, 844, 'light', lang)
        await pg.evaluate("S.fund.balance=0;S.fund.log=[];save();tab='today';render()"); await pg.wait_for_timeout(700)
        await pg.click('#fundMini'); await pg.wait_for_timeout(600)
        r = await pg.evaluate("({txt:document.querySelector('#sheet').innerText,zero:t('sav_hero_zero'),empty:px('fl_empty')})")
        caso('w11', {lang: 'con frase' if r['zero'] in r['txt'] else 'sin frase'})
        if r['zero'] not in r['txt'] or r['empty'] in r['txt']: falla(f'w11 {lang}: la hoja con ₡0 no trae «{r["zero"][:30]}…»')
        await pg.evaluate("closeSheet(true);S.fund.balance=50000;S.fund.log=[];save();render()"); await pg.wait_for_timeout(500)
        await pg.click('#fundMini'); await pg.wait_for_timeout(600)
        r = await pg.evaluate("({txt:document.querySelector('#sheet').innerText,zero:t('sav_hero_zero'),empty:px('fl_empty')})")
        if r['empty'] not in r['txt'] or r['zero'] in r['txt']: falla(f'w11 {lang}: con ahorro y sin lista cambió la hoja')
        await ctx.close()

async def w19(b):
    PORT = 8792 + (1 if APP == 'O0' else 0)
    srv = subprocess.Popen(['node', f'{RAIZ_REPO}/servidor/local.mjs', str(PORT)], stdout=subprocess.PIPE, text=True); srv.stdout.readline()
    try:
        for aj in ('aj-2', ''):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1, locale='es-CR', timezone_id='America/Costa_Rica')
            await ctx.add_init_script(f"window.HC_API='http://localhost:{PORT}'")
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(ruta(APP)); await pg.wait_for_timeout(400)
            await pg.evaluate(f"{'document.body.classList.add(\"aj-2\",\"atras-arriba\");' if aj else ''}loadDemo('base');{EXTRA}save();tab='today';render();shSettings()"); await pg.wait_for_timeout(500)
            if aj: await pg.click('#view [data-action=set-sub][data-k=sync]'); await pg.wait_for_timeout(400)
            await pg.click('[data-action=sync-on]'); await pg.wait_for_timeout(400)
            key = (await pg.inner_text('#syncKey')).replace(' ', '')
            await pg.click('[data-action=sync-saved]'); await pg.wait_for_timeout(300)
            await pg.fill('#syConf', key[-4:]); await pg.click('[data-action=sync-confirm]'); await pg.wait_for_timeout(2500)
            r = await pg.evaluate("({set:!!setScr,sub:setScr&&setScr.sub,sheet:sheetOpen(),ver:!!(SY&&SY.ver),h:(document.querySelector('#view h1,#view h2')||{}).textContent,st:(($('setSync')||{}).innerText||'').split(String.fromCharCode(10)).find(l=>/Respaldado|Backed up/.test(l))||null})")
            caso('w19', {aj or 'aj-1': r})
            ok = r['set'] and not r['sheet'] and r['ver'] and (r['sub'] == 'sync' if aj else True) and r['st']
            if not ok: falla(f'w19 {aj or "aj-1"}: al activar el respaldo quedás en {r}')
            if errs: falla(f'w19 {aj or "aj-1"}: {errs[:2]}')
            await ctx.close()
    finally:
        srv.terminate()

async def n585(b):
    for lang in ('es', 'en'):
        ctx, pg = await abrir(b, APP, 390, 844, 'light', lang)
        await pg.evaluate(f"loadDemo('cards');{EXTRA}S.lang='{lang}';S.method='avalanche';save();render();wizOpen()"); await pg.wait_for_timeout(400)
        await pg.evaluate("wiz.step=4;wiz.method='avalanche';render()"); await pg.wait_for_timeout(700)
        p4 = [l for l in (await pg.evaluate("document.querySelector('#view').innerText")).split('\n') if '%' in l]
        await pg.evaluate("wiz=null;tab='debts';render()"); await pg.wait_for_timeout(700)
        tp = [l for l in (await pg.evaluate("document.querySelector('#planCard').innerText")).split('\n') if '%' in l]
        caso('n585', {lang: {'paso4': p4, 'tuplan': tp}})
        for nom, ls in (('paso 4', p4), ('Tu plan', tp)):
            if not ls: falla(f'n585 {lang} {nom}: no hay porcentaje')
            if any(re.search(r'\d[   ]%', l) for l in ls): falla(f'n585 {lang} {nom}: porcentaje con espacio {ls}')
        await ctx.close()

async def ya(b):
    ctx, pg = await abrir(b, APP, 390, 844, 'light')
    r = {}
    await pg.evaluate("shYearlyView(S.yearly.find(y=>y.month===12).id)"); await pg.wait_for_timeout(500)
    r['W1_frase'] = [l for l in (await pg.evaluate("document.querySelector('#sheet').innerText")).split('\n') if 'iciembre' in l]
    await pg.evaluate("closeSheet(true);shFund('add')"); await pg.wait_for_timeout(400)
    r['W3'] = await pg.evaluate("document.querySelector('#sheet p.hint').textContent")
    await pg.evaluate("closeSheet(true);shPay(S.debts.find(d=>d.type==='card').id,140000)"); await pg.wait_for_timeout(500)
    r['W5'] = await pg.evaluate("[$('ypB').textContent,$('ypH').textContent]")
    await pg.evaluate("closeSheet(true)"); await ir(pg, 'debts', 700)
    r['W9'] = await pg.evaluate("(()=>{const a=[...document.querySelectorAll('#view button,#view a')].filter(e=>e.getBoundingClientRect().height);return a[a.length-1].innerText.trim()})()")
    r['W13'] = await pg.evaluate("[t('px_miss_mo_one'),t('px_miss_mo',{n:3})]")
    await pg.evaluate("document.body.classList.add('aj-2');shSettings()"); await pg.wait_for_timeout(500)
    r['W18'] = await pg.evaluate("document.querySelector('#view [data-action=set-sub][data-k=sync]').innerText.trim()")
    await ctx.close()
    caso('ya', r)
    if not any('en diciembre' in l or 'hasta diciembre' in l for l in r['W1_frase']): falla(f'ya W1: {r["W1_frase"]}')
    if r['W3'] != 'Cualquier monto cuenta.': falla(f'ya W3: {r["W3"]}')
    if r['W5'] != ['—', '—']: falla(f'ya W5: {r["W5"]}')
    if '¿Cómo funciona esta pantalla?' not in r['W9']: falla(f'ya W9: {r["W9"]}')
    if r['W13'] != ['falta 1 mes', 'faltan 3 meses']: falla(f'ya W13: {r["W13"]}')
    if r['W18'].replace('›', '').strip() != 'Tu respaldo': falla(f'ya W18: {r["W18"]}')

async def main(b):
    for k in SEL:
        try: await globals()[k](b)
        except Exception as e: falla(f'{k}: la medida se cayó: ' + str(e).split(chr(10))[0][:200])
    print('copia:', APP, '| secciones:', ' '.join(SEL))
    for k, v in C.items():
        print(f'  {k}: {len(v)} casos'); 
        for x in v[:3]: print('    ', json.dumps(x, ensure_ascii=False)[:400])
        if len(v) > 3: print('     …')
    print('fallas:', len(F))
    vistos = {}
    for x in F:
        k = x.split(' ')[0]; vistos[k] = vistos.get(k, 0) + 1
        if vistos[k] <= 4: print('  ', x[:300])
    for k, v in vistos.items():
        if v > 4: print(f'   … {k}: {v - 4} más')
    print('OK' if not F else 'FALLA')
    if os.environ.get('OUT'): json.dump({'copia': APP, 'casos': C, 'fallas': F}, open(os.environ['OUT'], 'w'), ensure_ascii=False, indent=0)
    return not F
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
