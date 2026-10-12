#!/usr/bin/env python3
# Medidas de la hoja del ingreso (variantes A, B y C contra la hoja de hoy). Cada medida tiene que poder fallar:
#   SP=... python medir.py              → todo tiene que pasar (imprime JSON por medida al final)
#   SP=... python medir.py --romper     → se rompe a propósito lo que mide cada una y TODAS tienen que fallar
#   SP=... python medir.py --solo=desbordes   (desbordes, menos, valores, guardar, flujo, flechitas, diccionario, intactas)
# «menos» falla con la hoja de hoy (INGV='hoy'): sin cajitas ni filas y con más texto. Las demás se rompen con --romper.
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
ROMPER = '--romper' in sys.argv
SOLO = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
RES = {}
def chk(med, nombre, cond, det=''):
    RES.setdefault(med, {'ok': 0, 'fallas': []})
    if cond: RES[med]['ok'] += 1
    else: RES[med]['fallas'].append(f'{nombre} | {str(det)[:260]}')
def quiero(m): return not SOLO or m in SOLO
ANCHOS = (320, 360, 384, 390, 414)
# Datos: el ejemplo base con aguinaldo (la sugerencia se ve) y uno de estrés (montos de 8 cifras y un nombre de deuda largo).
DATOS = {'base': ('base', 'S.aguinaldo=650000;S.aguiYear=2026'),
         'estres': ('house', "S.salary=12345678;S.aguinaldo=9876543;S.aguiYear=2026;S.escolar=1234567;S.payday=31;S.debts.forEach(d=>d.name='Préstamo de la asociación solidarista de empleados')")}
# Las vistas: la hoja principal de cada variante y lo que se abre desde ella.
VISTAS = [('hoy', None), ('a', None), ('a', 'editar'), ('b', None), ('b', 'agui'), ('b', 'esc'), ('c', None), ('c', 'sal'), ('c', 'agui')]
async def vista(pg, v, sub):
    await pg.evaluate("closeSheet(true);INGV='%s';tab='savings';render();window.scrollTo(0,0)" % v); await pg.wait_for_timeout(250)
    await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(450)
    if sub == 'editar': await pg.evaluate("document.getElementById('ingChg').click()")
    elif sub: await pg.evaluate("shIngF('%s')" % sub)
    if sub: await pg.wait_for_timeout(450)

JS_DESB = """()=>{const R=document.querySelector('#sheet');const W=innerWidth,o={W,scrollW:document.documentElement.scrollWidth,hojaScroll:R.scrollWidth>R.clientWidth+.5,fuera:[],chica:[],bajos:[],angostos:[],cajaMal:[],cambiar:[]};
 const sig=el=>(el.tagName.toLowerCase()+'.'+String(el.className||'').trim().split(/\\s+/).join('.')+(el.id?'#'+el.id:'')+' «'+((el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24))+'»');
 const vis=el=>{const r=el.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(el).visibility!=='hidden'&&!el.closest('[hidden]')};
 for(const el of R.querySelectorAll('button,.btn,.door,.card,.mini .num,.mini .eyebrow,.mini .sub,h3,p,input,label,small,.ing-r,.ing-r span,.ing-r strong,.val')){if(!vis(el)||el.closest('.sr'))continue;const r=el.getBoundingClientRect();if(r.right>W+.5||r.left<-.5)o.fuera.push(sig(el)+' '+Math.round(r.left)+'-'+Math.round(r.right));}
 const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let n;const vistos=new Set();
 while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||vistos.has(el)||el.closest('.sr'))continue;vistos.add(el);const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;const r=el.getBoundingClientRect();if(!r.width||!r.height)continue;const fs=parseFloat(cs.fontSize);if(fs<13.99)o.chica.push(sig(el)+' '+fs.toFixed(2)+'px');}
 for(const el of R.querySelectorAll('button,.btn,.door,input')){if(!vis(el))continue;const r=el.getBoundingClientRect();if(r.height<43.5)o.bajos.push(sig(el)+' '+Math.round(r.height)+'px');if(el.matches('button')&&r.width<43.5)o.angostos.push(sig(el)+' '+Math.round(r.width)+'px');}
 for(const c of R.querySelectorAll('.mini')){if(!vis(c))continue;const cr=c.getBoundingClientRect();for(const k of c.querySelectorAll('.eyebrow,.num,.sub')){const rg=document.createRange();rg.selectNodeContents(k);const tr=rg.getBoundingClientRect();if(tr.width&&(tr.right>cr.right-2+.5||tr.left<cr.left-.5||tr.bottom>cr.bottom+.5))o.cajaMal.push((c.id||'mini')+'.'+k.className+':'+Math.round(tr.right)+'>'+Math.round(cr.right));}}
 for(const r0 of R.querySelectorAll('.ing-r')){const cr=r0.getBoundingClientRect();for(const k of r0.children){const tr=k.getBoundingClientRect();if(tr.right>cr.right+.5||tr.left<cr.left-.5)o.cajaMal.push('fila '+k.textContent.slice(0,16));}}
 const ch=R.querySelector('.ing-h .rc-edit');if(ch){const r=ch.getBoundingClientRect(),h=R.querySelector('.ing-h h3'),rg=document.createRange();rg.selectNodeContents(h);const hr=rg.getClientRects(),mal=[];
   if(r.height<43.5||r.width<43.5)mal.push('chico '+r.width.toFixed(0)+'x'+r.height.toFixed(0));for(const q of hr){if(q.right>r.left-.5&&q.left<r.right&&q.bottom>r.top&&q.top<r.bottom)mal.push('pisa el título');}
   const d=R.querySelector('.ing-duo');if(d&&r.bottom>d.getBoundingClientRect().top+.5)mal.push('pisa las cajitas');if(mal.length)o.cambiar.push(mal.join(', '));}
 return o}"""
CSS_ROMPER = ('.ing-duo .mini .num{font-size:70px!important}#sheet .ing-q,.ing-list .door small,.ing-r{font-size:11px!important}'
              '#sheet .ing-h .rc-edit{min-height:26px!important;padding:0 2px!important}.ing-list .door{min-height:30px!important;padding:0!important}.ing-r strong{margin-right:-60px}')

async def desbordes(b):
    casos = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, 'Oing', W, 844, tema, lang)
                if ROMPER: await pg.add_style_tag(content=CSS_ROMPER); await pg.evaluate("delete I18N.en.ing_esc_when;delete I18N.es.ing_esc_when")
                for dn, (demo, dat) in DATOS.items():
                    await pg.evaluate(CARGA % (demo, lang, tema, dat)); await pg.wait_for_timeout(300)
                    for v, sub in VISTAS:
                        if ROMPER and v == 'hoy': continue
                        await vista(pg, v, sub); r = await pg.evaluate(JS_DESB); casos += 1
                        mal = {k: r[k] for k in ('fuera', 'chica', 'bajos', 'angostos', 'cajaMal', 'cambiar') if r[k]}
                        if r['scrollW'] > W or r['hojaScroll']: mal['scroll'] = [r['scrollW'], r['hojaScroll']]
                        chk('desbordes', f'{W}/{tema}/{lang}/{dn}/{v}{"-" + sub if sub else ""}', not mal, mal)
                chk('consola', f'{W}/{tema}/{lang}', not pg.errs, pg.errs[:3])
                await ctx.close()
    RES['desbordes']['casos'] = casos

async def menos(b):
    # Menos texto y con cajitas o filas: cuenta los caracteres y las palabras visibles de la hoja principal y de lo que se abre desde ella.
    out = {}
    for lang in ('es', 'en'):
        for v, sub in VISTAS:
            m = 'O' if v == 'hoy' else 'Oing'
            ctx, pg = await abrir(b, m, 390, 844, 'light', lang, v, datos=DATOS['base'][1])
            if m == 'O': await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(500)
            else: await vista(pg, v, sub)
            r = await pg.evaluate(JS_TEXTO)
            r['cajitas'] = await pg.evaluate("document.querySelectorAll('#sheet .ing-duo .mini,#sheet .ing-list .door,#sheet .ing-sug').length")
            out[f'{lang}/{v}{"-" + sub if sub else ""}'] = r; await ctx.close()
    hoy = out['es/hoy']['chars']
    # la «variante» que se compara: con --romper, la hoja de hoy dentro de la copia (INGV='hoy') tiene que fallar
    for lang in ('es', 'en'):
        h = out[f'{lang}/hoy']
        for v in ('a', 'b', 'c'):
            r = out[f'{lang}/{v}']
            if ROMPER:
                ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', lang, 'hoy', datos=DATOS['base'][1]); await vista(pg, 'hoy', None)
                r = await pg.evaluate(JS_TEXTO); r['cajitas'] = await pg.evaluate("document.querySelectorAll('#sheet .ing-duo .mini,#sheet .ing-list .door,#sheet .ing-sug').length"); await ctx.close()
            chk('menos', f'{lang}/{v}: menos caracteres que hoy y con cajitas o filas', r['chars'] < h['chars'] and r['words'] < h['words'] and r['cajitas'] >= 3, f"{r['chars']} contra {h['chars']}; {r['words']} palabras contra {h['words']}; {r['cajitas']} cajitas")
    RES['menos']['conteo'] = {k: {'caracteres': x['chars'], 'palabras': x['words'], 'cajitas': x['cajitas']} for k, x in out.items()}
    json.dump(out, open(os.path.join(AQUI, '..', 'conteo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

NUM = lambda s: int(re.sub(r'[^\d]', '', s)) if re.search(r'\d', s or '') else 0
async def valores(b):
    # Lo que muestra la hoja (monto, día, aguinaldo, salario escolar y la sugerencia) igual a lo de la hoja de hoy, con los 7 ejemplos, con y sin aguinaldo.
    for lang in ('es', 'en'):
        for demo in DEMOS:
            for dat in ('0', 'S.aguinaldo=650000;S.aguiYear=2026;S.escolar=120000', 'S.aguinaldo=1234567;S.aguiYear=2026'):
                ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang, 'hoy', demo=demo, datos=dat)
                await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(450)
                h = await pg.evaluate("""()=>{const b=document.querySelector('#sheet .px-extra .body');return {sal:$('sSal').value,agui:$('sAgui').value,esc:$('sEsc').value,plan:b?[...b.querySelectorAll('strong')].map(s=>s.textContent):[],name:b?b.textContent:''}}""")
                await pg.evaluate("closeSheet(true);shSetField('pay')"); await pg.wait_for_timeout(450)
                h['pay'] = await pg.evaluate("$('sPay').value"); await ctx.close()
                hoy = {'sal': NUM(h['sal']), 'pay': NUM(h['pay']), 'agui': NUM(h['agui']), 'esc': NUM(h['esc']), 'plan': [NUM(x) for x in h['plan'][1:]]}
                ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', lang, 'a', demo=demo, datos=dat)
                if ROMPER: await pg.evaluate("ingV=(k=>k==='pay'?String(+S.payday+1):k==='agui'?(S.aguinaldo>0?money(S.aguinaldo+1000):'—'):k==='esc'?(S.escolar>0?money(S.escolar):'—'):setVal(k));const _ap=aguiParts;aguiParts=()=>{const p=_ap();if(p)p.you+=1;return p}")
                got = {}
                for v in ('a', 'b', 'c'):
                    await vista(pg, v, None)
                    if v == 'a': x = await pg.evaluate("[...document.querySelectorAll('#ingDuo .num')].map(n=>n.textContent)"); g = {'sal': NUM(x[0]), 'pay': NUM(x[1]), 'agui': NUM(x[2]), 'esc': NUM(x[3])}
                    elif v == 'b': x = await pg.evaluate("[$('sSal').value,...[...document.querySelectorAll('#ingDuo .num')].map(n=>n.textContent)]"); g = {'sal': NUM(x[0]), 'pay': NUM(x[1]), 'agui': NUM(x[2]), 'esc': NUM(x[3])}
                    else: x = await pg.evaluate("['sal','pay','agui','esc'].map(k=>$('ingR-'+k).querySelector('.val').textContent)"); g = {'sal': NUM(x[0]), 'pay': NUM(x[1]), 'agui': NUM(x[2]), 'esc': NUM(x[3])}
                    # la sugerencia: en A en la hoja; en B y C en la hoja del aguinaldo
                    if v != 'a': await vista(pg, v, 'agui')
                    g['plan'] = [NUM(s) for s in await pg.evaluate("[...document.querySelectorAll('#ingSug .ing-r strong')].map(s=>s.textContent)")]
                    if v != 'a': g['agui_campo'] = NUM(await pg.evaluate("$('sAgui').value"))
                    got[v] = g
                await ctx.close()
                for v, g in got.items():
                    ph = hoy['plan']
                    if len(g['plan']) == 2 and len(ph) == 3 and ph[1] == 0: ph = [ph[0], ph[2]]   # sin deuda a la que mandar plata, la fila «A …» no sale (hoy dice «₡0 a —»)
                    ok = all(g[k] == hoy[k] for k in ('sal', 'pay', 'agui', 'esc')) and g['plan'] == ph and g.get('agui_campo', hoy['agui']) == hoy['agui']
                    chk('valores', f'{lang}/{demo}/{dat[:22]}/{v}', ok, {'hoy': hoy, v: g})

async def guardar(b):
    # Guardar lo mismo en la hoja de hoy y en cada variante deja los mismos datos y las mismas cuentas (lo que te queda, por semana, día de pago, plan del aguinaldo).
    ENTRA = {'sSal': '1.234.567', 'sAgui': '₡700,000', 'sEsc': '150000', 'sPay': '15,5'}
    CUENTA = "JSON.stringify({sal:S.salary,pay:S.payday,ag:S.aguinaldo,ay:S.aguiYear,esc:S.escolar,free:freeCash(),wk:weekAmount(),next:paydays().next.toISOString(),plan:aguiPlan()})"
    for demo in ('base', 'tight', 'cuotas'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', 'es', 'hoy', demo=demo)
        await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(400)
        for k in ('sSal', 'sAgui', 'sEsc'): await pg.fill('#' + k, ENTRA[k])
        await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        await pg.evaluate("shSetField('pay')"); await pg.wait_for_timeout(400); await pg.fill('#sPay', ENTRA['sPay']); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        ref = json.loads(await pg.evaluate(CUENTA)); await ctx.close()
        for v in ('a', 'b', 'c'):
            ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', v, demo=demo)
            if ROMPER: await pg.evaluate("const _s=ingSave;ingSave=()=>{if($('sSal'))$('sSal').value=String(num('sSal')+1);_s()};const _t=setSave;setSave=k=>{if($('sAgui'))$('sAgui').value='1';_t(k)}")
            await vista(pg, v, None)
            if v == 'a':
                await pg.click('#ingChg'); await pg.wait_for_timeout(400)
                for k in ('sSal', 'sAgui', 'sEsc', 'sPay'): await pg.fill('#' + k, ENTRA[k])
                await pg.click('[data-action=ing-save]')
            else:
                if v == 'b': await pg.fill('#sSal', ENTRA['sSal'])
                for k, sel in (('sAgui', 'agui'), ('sEsc', 'esc'), ('sPay', 'pay')) + ((('sSal', 'sal'),) if v == 'c' else ()):
                    await pg.click(f'#ingR-{sel}' if v == 'c' else {'agui': '#ingAgui', 'esc': '#ingEsc', 'pay': '#ingPay'}[sel]); await pg.wait_for_timeout(400)
                    await pg.fill('#' + k, ENTRA[k]); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
                if v == 'b': await pg.click('[data-action=ing-save]')
            await pg.wait_for_timeout(400)
            got = json.loads(await pg.evaluate(CUENTA))
            chk('guardar', f'{demo}/{v}', got == ref and not pg.errs, {'hoy': ref, v: got, 'errs': pg.errs[:2]})
            await ctx.close()

async def flujo_a(b):
    # Lo que tiene que pasar al tocar: A «Cambiar» abre los campos y «Atrás» vuelve a las cajitas; B lo escrito sobrevive a la hoja chica;
    # C cada fila abre su hoja y vuelve a la lista; con cambios, «Atrás» pregunta; el paso «Tu aguinaldo» de Hoy abre el aguinaldo (B y C) o la hoja (A).
    ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', 'a', datos=DATOS['base'][1])
    if ROMPER: await pg.evaluate("ingBack=()=>closeSheet();const _i=shIngF;shIngF=k=>{ingDraft=null;_i(k)};const _f=ingFit;ingFit=()=>{}")
    await vista(pg, 'a', None); await pg.click('#ingChg'); await pg.wait_for_timeout(400)
    e1 = await pg.evaluate("({campos:['sSal','sPay','sAgui','sEsc'].every(i=>!!$(i)),cajitas:!!$('ingDuo')})")
    await pg.click('[data-action=ing-back]'); await pg.wait_for_timeout(400)
    e2 = await pg.evaluate("({abierta:$('sheet').classList.contains('open'),cajitas:!!$('ingDuo')})")
    chk('flujo', 'A: «Cambiar» abre los 4 campos y «Atrás» vuelve a las cajitas', e1 == {'campos': True, 'cajitas': False} and e2 == {'abierta': True, 'cajitas': True}, [e1, e2])
    await vista(pg, 'a', None); await pg.click('#ingChg'); await pg.wait_for_timeout(300); await pg.fill('#sPay', '9'); await pg.click('[data-action=ing-back]'); await pg.wait_for_timeout(400)
    pide = await pg.evaluate("$('confirm').classList.contains('open')&&$('confirmNo').textContent==='Seguir aquí'")
    chk('flujo', 'A: con un cambio, «Atrás» pregunta antes de salir', pide, pide)
    await ctx.close()

async def flujo_b(b):
    ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', 'b', datos=DATOS['base'][1])
    if ROMPER: await pg.evaluate("const _i=shIngF;shIngF=k=>{ingDraft=null;_i(k)}")
    await vista(pg, 'b', None)
    foco = await pg.evaluate("document.activeElement&&document.activeElement.id")
    await pg.fill('#sSal', '1500000'); await pg.click('#ingAgui'); await pg.wait_for_timeout(400); await pg.click('[data-action=ing-back]'); await pg.wait_for_timeout(400)
    r = await pg.evaluate("({v:$('sSal')&&$('sSal').value,sal:S.salary})")
    chk('flujo', 'B: lo que escribiste en el monto sigue ahí al volver del aguinaldo, sin guardarse solo', r == {'v': '1500000', 'sal': 1450000}, r)
    chk('flujo', 'B: al abrir, el monto no toma el foco (el teclado no tapa las cajitas)', foco != 'sSal', foco)
    await ctx.close()

async def flujo_c(b):
    ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', 'c', datos=DATOS['base'][1])
    if ROMPER: await pg.evaluate("shIngF=k=>{closeSheet(true)}")
    await vista(pg, 'c', None); await pg.click('#ingR-esc'); await pg.wait_for_timeout(400)
    h1 = await pg.evaluate("$('sheet').querySelector('h3')&&$('sheet').querySelector('h3').textContent")
    await pg.fill('#sEsc', '90000'); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(500)
    r = await pg.evaluate("({h:$('sheet').querySelector('h3')&&$('sheet').querySelector('h3').textContent,v:$('ingR-esc')&&$('ingR-esc').querySelector('.val').textContent,e:S.escolar})")
    chk('flujo', 'C: «Salario escolar ›» abre su hoja; al guardar vuelve a la lista con el monto nuevo', h1 == 'Salario escolar' and r == {'h': 'Lo que te llega al mes', 'v': '₡90,000', 'e': 90000}, [h1, r])
    await ctx.close()

async def flujo_hoy(b):
    for v in ('a', 'b', 'c'):
        ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', v, datos=DATOS['base'][1])
        if ROMPER: await pg.evaluate("INGV='hoy'")
        await pg.evaluate("closeSheet(true);tab='today';render();const x=document.createElement('button');x.dataset.action='agui-open';x.id='pruebaAgui';document.body.appendChild(x)")
        await pg.evaluate("document.getElementById('pruebaAgui').click()"); await pg.wait_for_timeout(500)
        r = await pg.evaluate("({h:$('sheet').querySelector('h3')&&$('sheet').querySelector('h3').textContent,campo:!!$('sAgui'),duo:!!$('ingDuo')})")
        await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(450)
        r2 = await pg.evaluate("({abierta:$('sheet').classList.contains('open'),h:$('sheet').querySelector('h3')&&$('sheet').querySelector('h3').textContent})")
        esp = ({'h': 'Lo que te llega al mes', 'campo': False, 'duo': True}, {'abierta': False, 'h': None}) if v == 'a' else ({'h': 'Tu aguinaldo', 'campo': True, 'duo': False}, {'abierta': True, 'h': 'Lo que te llega al mes'})
        if r2['abierta'] is False: r2['h'] = None
        chk('flujo', f'{v}: el paso «Tu aguinaldo» de Hoy abre ' + ('la hoja con sus cajitas' if v == 'a' else 'el aguinaldo encima de la hoja del ingreso'), (r, r2) == esp, [r, r2])
        await ctx.close()

async def flujo(b):
    for fn in (flujo_a, flujo_b, flujo_c, flujo_hoy):
        try: await fn(b)
        except Exception as e: chk('flujo', fn.__name__ + ' reventó', False, str(e).split('\n')[0][:160])

async def flechitas(b):
    # Flechitas alineadas (LENGUAJE 11): las filas de C terminan en 347 a 390; las cajitas de B a 22 px de su borde derecho, en las dos columnas igual.
    ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', 'c', datos=DATOS['base'][1])
    if ROMPER: await pg.add_style_tag(content='#sheet .ing-list .door{padding-right:4px!important}.ing-duo .mini .chev{right:8px!important}')
    await vista(pg, 'c', None)
    xs = await pg.evaluate("[...document.querySelectorAll('.ing-list .chev')].map(c=>Math.round(c.getBoundingClientRect().right*10)/10)")
    chk('flechitas', 'C: las cuatro flechitas terminan en 347 (± 1) a 390', len(xs) == 4 and all(abs(x - 347) <= 1 for x in xs), xs)
    await vista(pg, 'b', None)
    d = await pg.evaluate("[...document.querySelectorAll('#ingDuo .mini')].map(m=>Math.round((m.getBoundingClientRect().right-m.querySelector('.chev').getBoundingClientRect().right)*10)/10)")
    chk('flechitas', 'B: las tres flechitas a 22 px (± 1) del borde derecho de su cajita', len(d) == 3 and all(abs(x - 22) <= 1 for x in d), d)
    await ctx.close()

async def diccionario(b):
    # Paridad ES/EN: mismas claves; las nuevas (ing_) con los mismos {marcadores}; ninguna vacía. Y que ninguna sobre: todas se usan en la copia.
    ctx, pg = await abrir(b, 'Oing', 390, 844, 'light', 'es', 'a')
    if ROMPER: await pg.evaluate("delete I18N.en.ing_esc_when;I18N.en.ing_sug_debt='To your debt'")
    r = await pg.evaluate("""()=>{const a=Object.keys(I18N.es),b=Object.keys(I18N.en),m=s=>(String(s).match(/\\{\\w+\\}/g)||[]).sort().join(',');
      const nuevas=a.filter(k=>k.startsWith('ing_'));return {es:a.length,en:b.length,solo_es:a.filter(k=>!(k in I18N.en)),solo_en:b.filter(k=>!(k in I18N.es)),nuevas:nuevas.length,
      marcas:nuevas.filter(k=>m(I18N.es[k])!==m(I18N.en[k])),vacias:nuevas.filter(k=>!String(I18N.es[k]).trim()||!String(I18N.en[k]||'').trim())}}""")
    await ctx.close()
    src = open(f'{ING}/maq-Oing/index.sinwebp.html', encoding='utf-8').read()
    sin_uso = [k for k in re.findall(r'\b(ing_\w+):"', src) if src.count(f"'{k}'") == 0]
    chk('diccionario', 'mismas claves en español e inglés, las 10 nuevas con los mismos {marcadores}', r['es'] == r['en'] and not r['solo_es'] and not r['solo_en'] and r['nuevas'] == 10 and not r['marcas'] and not r['vacias'], r)
    chk('diccionario', 'cada clave nueva se usa en el código', not sin_uso, sin_uso)
    RES['diccionario']['claves'] = {'es': r['es'], 'en': r['en'], 'nuevas': r['nuevas']}

async def intactas(b):
    # La cuenta no cambió: el código de las funciones de la matemática es el mismo en O y en la copia con las variantes.
    F = ['simulate', 'freeCash', 'paydays', 'weekAmount', 'aguiPlan', 'fundGoal', 'targetDebt', 'monthParts', 'setSave', 'salExtra', 'daysToPay', 'plan']
    cod = {}
    for m in ('O', 'Oing'):
        ctx, pg = await abrir(b, m, 390, 844, 'light')
        if ROMPER and m == 'Oing': await pg.evaluate("freeCash=function(){return 0}")
        cod[m] = await pg.evaluate("(F)=>F.map(f=>typeof window[f]==='function'?window[f].toString():'(no está)')", F); await ctx.close()
    distintas = [f for f, a, c in zip(F, cod['O'], cod['Oing']) if a != c]
    faltan = [f for f, a in zip(F, cod['O']) if a == '(no está)']
    chk('intactas', 'mismas funciones de la cuenta en O y en la copia', not distintas and not faltan, {'distintas': distintas, 'faltan': faltan})

async def main(b):
    for nom, fn in (('desbordes', desbordes), ('menos', menos), ('valores', valores), ('guardar', guardar), ('flujo', flujo), ('flechitas', flechitas), ('diccionario', diccionario), ('intactas', intactas)):
        if not quiero(nom): continue
        try: await fn(b)
        except Exception as e: chk(nom, 'reventó', False, str(e).split('\n')[0][:160])   # una medida que revienta cuenta como falla
asyncio.run(con_navegador(main))
print(json.dumps({k: {**v, 'fallas': v['fallas'][:4], 'n_fallas': len(v['fallas'])} for k, v in RES.items()}, ensure_ascii=False, indent=1))
malas = [k for k, v in RES.items() if v['fallas']]
if ROMPER:
    sin = [k for k, v in RES.items() if not v['fallas']]
    print('ROMPER: fallaron', len(malas), 'de', len(RES), '| no fallaron:', sin or 'ninguna')
    sys.exit(1 if sin else 0)
print('RESULTADO:', 'todo bien' if not malas else 'fallas en ' + ', '.join(malas))
sys.exit(1 if malas else 0)
