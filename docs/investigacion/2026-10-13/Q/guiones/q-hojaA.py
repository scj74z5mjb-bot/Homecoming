#!/usr/bin/env python3
# [Q, 13 oct: copia de hoja-ingreso/guiones/oa_medir.py corrida sobre la maqueta Q (la hoja A que llegó con el merge). «Hoy» es la hoja de la O cerrada (maq-O, cbee521a); la copia es maq-Q.
#  Sin «diccionario» (la Q trae las claves de PF y del PRO: la paridad la mide q-func.py) y con el sabotaje de soloA propio (agrega INGV al código). La medida «intactas» dice, además, cuáles funciones de la cuenta cambian contra la O cerrada.]
# Medidas de la hoja del ingreso A sobre la O cerrada (12 oct): medir.py adaptado a A sola. «Hoy» es la hoja de la O cerrada ($SP/maq-O);
# la copia es $SP/maq-Q. Cada medida tiene que poder fallar:
#   SP=…/scratchpad/oa python oa_medir.py              → todo tiene que pasar (imprime JSON por medida al final)
#   SP=…/scratchpad/oa python oa_medir.py --romper     → se rompe a propósito lo que mide cada una y TODAS tienen que fallar
#   SP=… python oa_medir.py --solo=desbordes   (desbordes, menos, valores, guardar, flujo, flechitas, diccionario, intactas, soloA)
# Cambios contra medir.py: sin B, C ni selector INGV; «flechitas» pasa a «A no tiene flechitas y «Cambiar» termina en el borde de las cajitas»;
# «flujo» suma «Guardar» y las cuatro entradas reales (Tu plata, Tu mes, Ajustes y el paso «Tu aguinaldo» de Hoy); «diccionario» suma «twice a month»;
# «soloA» nueva (no queda selector ni código de B y C). OUT=archivo guarda el resultado completo en JSON.
# Para --romper de soloA hace falta $SP/ref-O9/oing9.html: v7.57 sin WEBP + `git show 6a60b16^:docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch`
# + hoja-ingreso/index.html.patch (md5 3cf4c425, la copia de las tres variantes del 9 oct).
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oa_comun import *
ROMPER = '--romper' in sys.argv
SOLO = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
RES = {}
def chk(med, nombre, cond, det=''):
    RES.setdefault(med, {'ok': 0, 'fallas': []})
    if cond: RES[med]['ok'] += 1
    else: RES[med]['fallas'].append(f'{nombre} | {str(det)[:260]}')
def quiero(m): return not SOLO or m in SOLO
ANCHOS = (320, 360, 384, 390, 414)
DATOS = {'base': ('base', 'S.aguinaldo=650000;S.aguiYear=2026'),
         'estres': ('house', "S.salary=12345678;S.aguinaldo=9876543;S.aguiYear=2026;S.escolar=1234567;S.payday=31;S.debts.forEach(d=>d.name='Préstamo de la asociación solidarista de empleados')"),
         # revisión independiente (12 oct): con 25 cifras tecleadas en el aguinaldo, «Para vos» salía con las letras en vertical y la hoja se desbordaba de lado a 320
         'cifras25': ('base', "S.salary=1e24;S.aguinaldo=1e24;S.aguiYear=2026")}
VISTAS = [None, 'editar']
async def vista(pg, sub=None):
    await pg.evaluate("closeSheet(true);tab='savings';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(250)
    await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(450)
    if sub == 'editar': await pg.evaluate("document.getElementById('ingChg').click()"); await pg.wait_for_timeout(450)

JS_DESB = """()=>{const R=document.querySelector('#sheet');const W=innerWidth,o={W,scrollW:document.documentElement.scrollWidth,hojaScroll:R.scrollWidth>R.clientWidth+.5,fuera:[],chica:[],bajos:[],angostos:[],cajaMal:[],cambiar:[],partida:[]};
 const sig=el=>(el.tagName.toLowerCase()+'.'+String(el.className||'').trim().split(/\\s+/).join('.')+(el.id?'#'+el.id:'')+' «'+((el.innerText||'').replace(/\\s+/g,' ').trim().slice(0,24))+'»');
 const vis=el=>{const r=el.getBoundingClientRect();return r.width&&r.height&&getComputedStyle(el).visibility!=='hidden'&&!el.closest('[hidden]')};
 for(const el of R.querySelectorAll('button,.btn,.door,.card,.mini .num,.mini .eyebrow,.mini .sub,h3,p,input,label,small,.ing-r,.ing-r span,.ing-r strong,.val')){if(!vis(el)||el.closest('.sr'))continue;const r=el.getBoundingClientRect();if(r.right>W+.5||r.left<-.5)o.fuera.push(sig(el)+' '+Math.round(r.left)+'-'+Math.round(r.right));}
 const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let n;const vistos=new Set();
 while(n=w.nextNode()){if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||vistos.has(el)||el.closest('.sr'))continue;vistos.add(el);const cs=getComputedStyle(el);if(cs.display==='none'||cs.visibility==='hidden')continue;const r=el.getBoundingClientRect();if(!r.width||!r.height)continue;const fs=parseFloat(cs.fontSize);if(fs<13.99)o.chica.push(sig(el)+' '+fs.toFixed(2)+'px');}
 for(const el of R.querySelectorAll('button,.btn,.door,input')){if(!vis(el))continue;const r=el.getBoundingClientRect();if(r.height<43.5)o.bajos.push(sig(el)+' '+Math.round(r.height)+'px');if(el.matches('button')&&r.width<43.5)o.angostos.push(sig(el)+' '+Math.round(r.width)+'px');}
 for(const c of R.querySelectorAll('.mini')){if(!vis(c))continue;const cr=c.getBoundingClientRect();for(const k of c.querySelectorAll('.eyebrow,.num,.sub')){const rg=document.createRange();rg.selectNodeContents(k);const tr=rg.getBoundingClientRect();if(tr.width&&(tr.right>cr.right-2+.5||tr.left<cr.left-.5||tr.bottom>cr.bottom+.5))o.cajaMal.push((c.id||'mini')+'.'+k.className+':'+Math.round(tr.right)+'>'+Math.round(cr.right));}}
 /* una palabra del rótulo de una fila partida en dos líneas (la revisión vio «Para vos» letra por letra): dos letras seguidas a distinta altura */
 for(const sp of R.querySelectorAll('.ing-r span')){for(const n of sp.childNodes){if(n.nodeType!==3)continue;const s=n.textContent;let pt=null;for(let i=0;i<s.length;i++){if(/\\s/.test(s[i])){pt=null;continue}const rg=document.createRange();rg.setStart(n,i);rg.setEnd(n,i+1);const q=rg.getBoundingClientRect();if(!q.height)continue;if(pt!==null&&Math.abs(q.top-pt)>2){o.partida.push(s.trim().slice(0,24));break}pt=q.top}}}
 for(const r0 of R.querySelectorAll('.ing-r')){const cr=r0.getBoundingClientRect();for(const k of r0.children){const tr=k.getBoundingClientRect();if(tr.right>cr.right+.5||tr.left<cr.left-.5)o.cajaMal.push('fila '+k.textContent.slice(0,16));}}
 const ch=R.querySelector('.ing-h .rc-edit');if(ch){const r=ch.getBoundingClientRect(),h=R.querySelector('.ing-h h3'),rg=document.createRange();rg.selectNodeContents(h);const hr=rg.getClientRects(),mal=[];
   if(r.height<43.5||r.width<43.5)mal.push('chico '+r.width.toFixed(0)+'x'+r.height.toFixed(0));for(const q of hr){if(q.right>r.left-.5&&q.left<r.right&&q.bottom>r.top&&q.top<r.bottom)mal.push('pisa el título');}
   const d=R.querySelector('.ing-duo');if(d&&r.bottom>d.getBoundingClientRect().top+.5)mal.push('pisa las cajitas');if(mal.length)o.cambiar.push(mal.join(', '));}
 return o}"""
CSS_ROMPER = ('.ing-duo .mini .num{font-size:70px!important}#sheet .ing-q,.ing-r{font-size:11px!important}'
              '#sheet .ing-h .rc-edit{min-height:26px!important;padding:0 2px!important}.ing-r strong{margin-right:-60px}')

async def desbordes(b):
    casos = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, 'Q', W, 844, tema, lang)
                if ROMPER: await pg.add_style_tag(content=CSS_ROMPER); await pg.evaluate("delete I18N.en.ing_esc_when;delete I18N.es.ing_esc_when")
                for dn, (demo, dat) in DATOS.items():
                    await pg.evaluate(CARGA % (demo, lang, tema, dat)); await pg.wait_for_timeout(300)
                    for sub in VISTAS:
                        await vista(pg, sub); r = await pg.evaluate(JS_DESB); casos += 1
                        mal = {k: r[k] for k in ('fuera', 'chica', 'bajos', 'angostos', 'cajaMal', 'cambiar', 'partida') if r[k]}
                        if r['scrollW'] > W or r['hojaScroll']: mal['scroll'] = [r['scrollW'], r['hojaScroll']]
                        chk('desbordes', f'{W}/{tema}/{lang}/{dn}/a{"-" + sub if sub else ""}', not mal, mal)
                chk('consola', f'{W}/{tema}/{lang}', not pg.errs, pg.errs[:3])
                await ctx.close()
    RES['desbordes']['casos'] = casos

CUENTA_CAJ = "document.querySelectorAll('#sheet .ing-duo .mini,#sheet .ing-sug').length"
async def menos(b):
    # Menos texto y con cajitas: caracteres y palabras visibles de la hoja A (y de A abierta) contra la hoja de hoy de la O cerrada.
    out = {}
    for lang in ('es', 'en'):
        for m, sub in (('O', None), ('Q', None), ('Q', 'editar')):
            ctx, pg = await abrir(b, m, 390, 844, 'light', lang, datos=DATOS['base'][1])
            await vista(pg, sub)
            r = await pg.evaluate(JS_TEXTO); r['cajitas'] = await pg.evaluate(CUENTA_CAJ)
            out[f'{lang}/{"hoy" if m == "O" else "a"}{"-" + sub if sub else ""}'] = r; await ctx.close()
    for lang in ('es', 'en'):
        h = out[f'{lang}/hoy']; r = out[f'{lang}/a']
        if ROMPER: r = h   # la hoja de hoy contra sí misma: no tiene menos texto ni cajitas
        chk('menos', f'{lang}/a: menos caracteres y palabras que hoy y con 3 o más cajitas', r['chars'] < h['chars'] and r['words'] < h['words'] and r['cajitas'] >= 3, f"{r['chars']} contra {h['chars']}; {r['words']} palabras contra {h['words']}; {r['cajitas']} cajitas")
    RES['menos']['conteo'] = {k: {'caracteres': x['chars'], 'palabras': x['words'], 'cajitas': x['cajitas']} for k, x in out.items()}
    json.dump(out, open(f'{SP}/conteo-oa.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

NUM = lambda s: int(re.sub(r'[^\d]', '', s)) if re.search(r'\d', s or '') else 0
async def valores(b):
    # Lo que muestra A (monto, día, aguinaldo, salario escolar y la sugerencia) igual a la hoja de hoy de la O cerrada (el día, al de Ajustes).
    for lang in ('es', 'en'):
        for demo in DEMOS:
            for dat in ('0', 'S.aguinaldo=650000;S.aguiYear=2026;S.escolar=120000', 'S.aguinaldo=1234567;S.aguiYear=2026'):
                ctx, pg = await abrir(b, 'O', 390, 844, 'light', lang, demo=demo, datos=dat)
                await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(450)
                h = await pg.evaluate("""()=>{const b=document.querySelector('#sheet .px-extra .body');return {sal:$('sSal').value,agui:$('sAgui').value,esc:$('sEsc').value,plan:b?[...b.querySelectorAll('strong')].map(s=>s.textContent):[],name:b?b.textContent:''}}""")
                await pg.evaluate("closeSheet(true);shSetField('pay')"); await pg.wait_for_timeout(450)
                h['pay'] = await pg.evaluate("$('sPay').value"); await ctx.close()
                hoy = {'sal': NUM(h['sal']), 'pay': NUM(h['pay']), 'agui': NUM(h['agui']), 'esc': NUM(h['esc']), 'plan': [NUM(x) for x in h['plan'][1:]]}
                ctx, pg = await abrir(b, 'Q', 390, 844, 'light', lang, demo=demo, datos=dat)
                if ROMPER: await pg.evaluate("ingV=(k=>k==='pay'?String(+S.payday+1):k==='agui'?(S.aguinaldo>0?money(S.aguinaldo+1000):'—'):k==='esc'?(S.escolar>0?money(S.escolar):'—'):setVal(k));const _ap=aguiParts;aguiParts=()=>{const p=_ap();if(p)p.you+=1;return p}")
                await vista(pg)
                x = await pg.evaluate("[...document.querySelectorAll('#ingDuo .num')].map(n=>n.textContent)")
                g = {'sal': NUM(x[0]), 'pay': NUM(x[1]), 'agui': NUM(x[2]), 'esc': NUM(x[3])}
                g['plan'] = [NUM(s) for s in await pg.evaluate("[...document.querySelectorAll('#ingSug .ing-r strong')].map(s=>s.textContent)")]
                await ctx.close()
                ph = hoy['plan']
                if len(g['plan']) == 2 and len(ph) == 3 and ph[1] == 0: ph = [ph[0], ph[2]]   # sin deuda a la que mandar plata, la fila «A …» no sale (hoy dice «₡0 a —»)
                ok = all(g[k] == hoy[k] for k in ('sal', 'pay', 'agui', 'esc')) and g['plan'] == ph
                chk('valores', f'{lang}/{demo}/{dat[:22]}', ok, {'hoy': hoy, 'a': g})

async def guardar(b):
    # Guardar lo mismo en la hoja de hoy (O cerrada) y en A deja los mismos datos y las mismas cuentas.
    ENTRA = {'sSal': '1.234.567', 'sAgui': '₡700,000', 'sEsc': '150000', 'sPay': '15,5'}
    CUENTA = "JSON.stringify({sal:S.salary,pay:S.payday,ag:S.aguinaldo,ay:S.aguiYear,esc:S.escolar,free:freeCash(),wk:weekAmount(),day:dayAmount(),next:paydays().next.toISOString(),plan:aguiPlan()})"
    for demo in ('base', 'tight', 'cuotas'):
        ctx, pg = await abrir(b, 'O', 390, 844, 'light', 'es', demo=demo)
        await pg.evaluate("shSettings('sSal')"); await pg.wait_for_timeout(400)
        for k in ('sSal', 'sAgui', 'sEsc'): await pg.fill('#' + k, ENTRA[k])
        await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        await pg.evaluate("shSetField('pay')"); await pg.wait_for_timeout(400); await pg.fill('#sPay', ENTRA['sPay']); await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(400)
        ref = json.loads(await pg.evaluate(CUENTA)); await ctx.close()
        ctx, pg = await abrir(b, 'Q', 390, 844, 'light', 'es', demo=demo)
        if ROMPER: await pg.evaluate("const _s=ingSave;ingSave=()=>{if($('sSal'))$('sSal').value=String(num('sSal')+1);_s()}")
        await vista(pg)
        await pg.click('#ingChg'); await pg.wait_for_timeout(400)
        for k in ('sSal', 'sAgui', 'sEsc', 'sPay'): await pg.fill('#' + k, ENTRA[k])
        await pg.click('[data-action=ing-save]'); await pg.wait_for_timeout(500)
        got = json.loads(await pg.evaluate(CUENTA))
        chk('guardar', f'{demo}/a', got == ref and not pg.errs, {'hoy': ref, 'a': got, 'errs': pg.errs[:2]})
        await ctx.close()

async def flujo_a(b):
    # «Cambiar» abre los 4 campos y «Atrás» vuelve a las cajitas; con un cambio pregunta; «Salir» vuelve a las cajitas sin guardar; «Guardar» vuelve a las cajitas con el dato nuevo.
    ctx, pg = await abrir(b, 'Q', 390, 844, 'light', 'es', datos=DATOS['base'][1])
    if ROMPER: await pg.evaluate("ingBack=()=>closeSheet();const _g=ingSave;ingSave=()=>{_g();closeSheet(true)}")
    await vista(pg); await pg.click('#ingChg'); await pg.wait_for_timeout(400)
    e1 = await pg.evaluate("({campos:['sSal','sPay','sAgui','sEsc'].every(i=>!!$(i)),cajitas:!!$('ingDuo')})")
    await pg.click('[data-action=ing-back]'); await pg.wait_for_timeout(400)
    e2 = await pg.evaluate("({abierta:$('sheet').classList.contains('open'),cajitas:!!$('ingDuo')})")
    chk('flujo', 'A: «Cambiar» abre los 4 campos y «Atrás» vuelve a las cajitas', e1 == {'campos': True, 'cajitas': False} and e2 == {'abierta': True, 'cajitas': True}, [e1, e2])
    await vista(pg); await pg.click('#ingChg'); await pg.wait_for_timeout(300); await pg.fill('#sPay', '9'); await pg.click('[data-action=ing-back]'); await pg.wait_for_timeout(400)
    pide = await pg.evaluate("$('confirm').classList.contains('open')&&$('confirmNo').textContent==='Seguir aquí'")
    chk('flujo', 'A: con un cambio, «Atrás» pregunta antes de salir', pide, pide)
    if pide: await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    e3 = await pg.evaluate("({abierta:$('sheet').classList.contains('open'),cajitas:!!$('ingDuo'),dia:S.payday,caja:$('ingDuo')?$('ingDuo').querySelectorAll('.num')[1].textContent:null})")
    chk('flujo', 'A: «Salir» vuelve a las cajitas sin guardar', e3 == {'abierta': True, 'cajitas': True, 'dia': 24, 'caja': '24'}, e3)
    await vista(pg); await pg.click('#ingChg'); await pg.wait_for_timeout(300); await pg.fill('#sPay', '9'); await pg.click('[data-action=ing-save]'); await pg.wait_for_timeout(500)
    e4 = await pg.evaluate("({abierta:$('sheet').classList.contains('open'),cajitas:!!$('ingDuo'),dia:S.payday,caja:$('ingDuo')?$('ingDuo').querySelectorAll('.num')[1].textContent:null})")
    chk('flujo', 'A: «Guardar» vuelve a las cajitas con el dato nuevo', e4 == {'abierta': True, 'cajitas': True, 'dia': 9, 'caja': '9'}, e4)
    await ctx.close()

async def flujo_entradas(b):
    # Las entradas reales de shSetField('sal') abren A: la cajita «Hasta que te paguen» y la fila «Te llega al mes» de Tu plata, la fila de Ajustes (aj-2, como la navegable)
    # y el paso «Tu aguinaldo» de Hoy (reloj en el 5 nov, sin aguinaldo anotado: el paso sale solo). Con --romper se miran en la O cerrada: abren la hoja de hoy.
    m = 'O' if ROMPER else 'Q'
    ctx, pg = await abrir(b, m, 390, 844, 'light', 'es')
    await pg.evaluate("document.body.classList.add('menos-texto','aj-2','atras-arriba')")
    HA = "({h:($('sheet').querySelector('h3')||{}).textContent,duo:!!$('ingDuo'),cambiar:!!$('ingChg'),abierta:$('sheet').classList.contains('open')})"
    async def entra(nom, prep, sel):
        await pg.evaluate("closeSheet(true);setScr=null;" + prep); await pg.wait_for_timeout(700)
        n = await pg.evaluate("(s)=>document.querySelectorAll(s).length", sel)
        if n != 1: chk('flujo', f'entrada {nom}: el botón está una vez', False, f'{sel}: {n}'); return
        await pg.click(sel); await pg.wait_for_timeout(700)
        r = await pg.evaluate(HA)
        chk('flujo', f'entrada {nom}: abre la hoja A', r == {'h': 'Lo que te llega al mes', 'duo': True, 'cambiar': True, 'abierta': True}, r)
    await entra('Tu plata, «Hasta que te paguen»', "tab='savings';render();window.scrollTo(0,0)", '#dayMini')
    await entra('Tu plata, «Te llega al mes»', "tab='savings';render();window.scrollTo(0,0)", '#view [data-action=settings][data-f=sSal]:not(#dayMini)')
    await entra('Ajustes, «Lo que te llega al mes»', "tab='today';render();shSettings()", '#view [data-action=set-f][data-k=sal]')
    await ctx.close()
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme='light', has_touch=True)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.clock.set_fixed_time('2026-11-05T15:00:00'); await pg.goto(ruta(m)); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.aguinaldo=0;save();document.body.classList.add('menos-texto','aj-2','atras-arriba');tab='today';render();window.scrollTo(0,0)")
    await pg.add_style_tag(content='.toast{display:none!important}#moreCue{display:none!important}'); await pg.wait_for_timeout(1200)
    n = await pg.evaluate("document.querySelectorAll('#view [data-action=agui-open]').length")
    if n != 1: chk('flujo', 'entrada Hoy, paso «Tu aguinaldo»: el paso está una vez (5 nov, sin aguinaldo)', False, n)
    else:
        await pg.click('#view [data-action=agui-open]'); await pg.wait_for_timeout(700)
        r = await pg.evaluate(HA)
        await pg.evaluate("closeSheet()"); await pg.wait_for_timeout(500)
        r2 = await pg.evaluate("$('sheet').classList.contains('open')")
        chk('flujo', 'entrada Hoy, paso «Tu aguinaldo»: abre la hoja A y al cerrar no queda otra hoja abierta', r == {'h': 'Lo que te llega al mes', 'duo': True, 'cambiar': True, 'abierta': True} and r2 is False and not pg.errs, [r, r2, pg.errs[:2]])
    await ctx.close()

async def flujo(b):
    for fn in (flujo_a, flujo_entradas):
        try: await fn(b)
        except Exception as e: chk('flujo', fn.__name__ + ' reventó', False, str(e).split('\n')[0][:160])

async def flechitas(b):
    # A no tiene flechitas (las cajitas no se tocan: se cambia con «Cambiar») y «Cambiar» termina en el mismo borde derecho que las cajitas (± 1 px), a los 5 anchos.
    for W in ANCHOS:
        ctx, pg = await abrir(b, 'Q', W, 844, 'light', 'es', datos=DATOS['base'][1])
        if ROMPER: await pg.add_style_tag(content='#sheet .ing-h .rc-edit{margin-right:12px!important}'); await pg.evaluate("const _k=kMini;kMini=(a,b,c,d)=>_k(a,b,c,d).replace('</section>','<span class=\"chev\" aria-hidden=\"true\">›</span></section>')")
        await vista(pg)
        r = await pg.evaluate("""()=>{const c=$('ingChg').getBoundingClientRect(),m=[...document.querySelectorAll('#ingDuo .mini')].map(x=>x.getBoundingClientRect().right);
          return {chev:document.querySelectorAll('#sheet .chev').length+[...document.querySelectorAll('#sheet *')].filter(e=>e.children.length===0&&e.textContent.trim()==='›').length,
            cambiar:Math.round(c.right*10)/10,cajitas:Math.round(Math.max(...m)*10)/10,botones:document.querySelectorAll('#ingDuo button,#ingDuo [data-action]').length}}""")
        chk('flechitas', f'{W}: sin «›», cajitas que no son botones y «Cambiar» en el borde de las cajitas', r['chev'] == 0 and r['botones'] == 0 and abs(r['cambiar'] - r['cajitas']) <= 1, r)
        await ctx.close()

async def diccionario(b):
    # Paridad ES/EN: mismas claves (las de la O cerrada + 10); las 10 ing_ con los mismos {marcadores}, ninguna vacía, todas usadas; la quincena en inglés es «twice a month».
    ctx, pg = await abrir(b, 'O', 390, 844, 'light', 'es')
    base = await pg.evaluate("[Object.keys(I18N.es).length,Object.keys(I18N.en).length]"); await ctx.close()
    ctx, pg = await abrir(b, 'Q', 390, 844, 'light', 'es')
    if ROMPER: await pg.evaluate("delete I18N.en.ing_esc_when;I18N.en.ing_sug_debt='To your debt';I18N.en.ing_quin='If you are paid every two weeks, add both.';I18N.en.px_ob_h3note='Paid every two weeks: add both. If it changes, use a slow month.'")
    r = await pg.evaluate("""()=>{const a=Object.keys(I18N.es),b=Object.keys(I18N.en),m=s=>(String(s).match(/\\{\\w+\\}/g)||[]).sort().join(',');
      const nuevas=a.filter(k=>k.startsWith('ing_'));return {es:a.length,en:b.length,solo_es:a.filter(k=>!(k in I18N.en)),solo_en:b.filter(k=>!(k in I18N.es)),nuevas:nuevas.length,
      marcas:nuevas.filter(k=>m(I18N.es[k])!==m(I18N.en[k])),vacias:nuevas.filter(k=>!String(I18N.es[k]).trim()||!String(I18N.en[k]||'').trim()),
      quin:I18N.en.ing_quin,ob:I18N.en.ob_h3note,obes:I18N.es.ob_h3note,quines:I18N.es.ing_quin,pxob:I18N.en.px_ob_h3note,pxobes:I18N.es.px_ob_h3note,
      dos:Object.keys(I18N.en).filter(k=>/every two weeks/i.test(I18N.en[k]))}}""")
    await ctx.close()
    src = open(f'{SP}/maq-Q/index.sinwebp.html', encoding='utf-8').read()
    if ROMPER: src += '\nI18N.es.x={ing_sobra:"sin uso"};'   # una clave que nadie usa
    sin_uso = [k for k in re.findall(r'\b(ing_\w+):"', src) if src.count(f"'{k}'") == 0]
    chk('diccionario', 'mismas claves en español e inglés (O cerrada + 10), las 10 nuevas con los mismos {marcadores}', r['es'] == r['en'] == base[0] + 10 and base[0] == base[1] and not r['solo_es'] and not r['solo_en'] and r['nuevas'] == 10 and not r['marcas'] and not r['vacias'], {**r, 'base': base})
    chk('diccionario', 'cada clave nueva se usa en el código', not sin_uso, sin_uso)
    chk('diccionario', 'la quincena en inglés es «twice a month» (ing_quin, ob_h3note y px_ob_h3note, la que muestra la bienvenida); el español sin cambio; «every two weeks» solo queda en sal_hint, que ya no se ve',
        r['quin'] == 'If you are paid twice a month, add both.' and r['ob'] == 'If you are paid twice a month, add both. If it changes, use a slow month.'
        and r['pxob'] == 'Paid twice a month: add both. If it changes, use a slow month.' and r['pxobes'] == 'Quincena: sumá las dos. Si cambia, poné un mes flojo.'
        and r['obes'] == 'Si te pagan por quincena, sumá las dos. Si cambia, poné lo de un mes flojo.' and r['quines'] == 'Si te pagan por quincena, sumá las dos.' and r['dos'] == ['sal_hint'], r)
    RES['diccionario']['claves'] = {'es': r['es'], 'en': r['en'], 'nuevas': r['nuevas'], 'O': base}

async def intactas(b):
    # La cuenta no cambió: el código de las funciones de la matemática es el mismo en la O cerrada y en la copia con A.
    F = ['simulate', 'freeCash', 'paydays', 'weekAmount', 'dayAmount', 'aguiPlan', 'fundGoal', 'targetDebt', 'monthParts', 'setSave', 'salExtra', 'daysToPay', 'plan']
    cod = {}
    for m in ('O', 'P', 'Q'):
        ctx, pg = await abrir(b, m, 390, 844, 'light')
        if ROMPER and m == 'Q': await pg.evaluate("freeCash=function(){return 0}")
        cod[m] = await pg.evaluate("(F)=>F.map(f=>typeof window[f]==='function'?window[f].toString():'(no está)')", F); await ctx.close()
    # setSave lleva las líneas de la quincena del PRO (ppQOk, ppQSave) desde la P (9b): contra la P tiene que ser igual; todas las demás, iguales a la O cerrada
    distintas = [f for f, a, pp_, c in zip(F, cod['O'], cod['P'], cod['Q']) if (pp_ if f == 'setSave' else a) != c]
    faltan = [f for f, a in zip(F, cod['O']) if a == '(no está)']
    chk('intactas', 'mismas funciones de la cuenta en la O cerrada y en la copia', not distintas and not faltan, {'distintas': distintas, 'faltan': faltan})

async def soloA(b):
    # Solo A: en la copia no queda el selector INGV, ni ?ingv=, ni el código de B y C (shIngF, ing-f, ingDraft, .ing-hero, .ing-list), y shSetField('sal') va siempre a shIng.
    # Con --romper se mira la copia de las tres variantes del 9 oct (ref-O9/oing9.html, la del parche viejo): tiene que fallar.
    src = open(f'{SP}/maq-Q/index.sinwebp.html', encoding='utf-8').read() + ('\nconst INGV=1;' if ROMPER else '')
    quedan = [x for x in ('INGV', 'ingv=', 'shIngF', "'ing-f'", 'ingDraft', '.ing-hero', '.ing-list', 'ing-nofoco') if x in src]
    chk('soloA', 'no queda nada de B, C ni del selector', not quedan, quedan)
    chk('soloA', "shSetField('sal') abre siempre A", "if(k==='sal'){shIng();return;}" in src, '')

async def main(b):
    for nom, fn in (('desbordes', desbordes), ('menos', menos), ('valores', valores), ('guardar', guardar), ('flujo', flujo), ('flechitas', flechitas), ('intactas', intactas), ('soloA', soloA)):
        if not quiero(nom): continue
        try: await fn(b)
        except Exception as e: chk(nom, 'reventó', False, str(e).split('\n')[0][:160])   # una medida que revienta cuenta como falla
asyncio.run(con_navegador(main))
if os.environ.get('OUT'): json.dump(RES, open(os.environ['OUT'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: {**v, 'fallas': v['fallas'][:4], 'n_fallas': len(v['fallas'])} for k, v in RES.items()}, ensure_ascii=False, indent=1))
malas = [k for k, v in RES.items() if v['fallas']]
if ROMPER:
    sin = [k for k, v in RES.items() if not v['fallas']]
    print('ROMPER: fallaron', len(malas), 'de', len(RES), '| no fallaron:', sin or 'ninguna')
    sys.exit(1 if sin else 0)
print('RESULTADO:', 'todo bien' if not malas else 'fallas en ' + ', '.join(malas))
sys.exit(1 if malas else 0)
