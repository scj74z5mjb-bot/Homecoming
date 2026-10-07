# Pruebas de la igualación de F1, F2 y F3 (6 oct). Cada prueba tiene que poder fallar: con ORIG=1 corren contra las copias de ANTES (orig-F{n}/app) y tienen que fallar con el error que buscan.
# python3 pruebas-igualar.py            -> contra maq-F{n}/app (las igualadas)
# ORIG=1 python3 pruebas-igualar.py     -> contra las de antes (las fallas esperadas)
# SOLO=pildora python3 pruebas-igualar.py     (cajitas, pildora, plural, color, baja, interaccion, codigo, nowrap)
import sys, os, re, json, asyncio, traceback
from playwright.async_api import async_playwright
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ORIG=bool(os.environ.get('ORIG')); SOLO=os.environ.get('SOLO'); MAQS=os.environ.get('MAQS','F1,F2,F3').split(',')
def appdir(m): return f'{SP}/igualar/orig-{m}/app' if ORIG else f'{SP}/maq-{m}/app'
SETUP="loadDemo('base');S.lang='%s';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='%s';render();window.scrollTo(0,0)"
fallas=[]; salida={}
def ok(nombre,cond,detalle=''):
    salida.setdefault(nombre,[]).append(bool(cond))
    if not cond: fallas.append(f'{nombre}: {detalle}')
async def nueva(b,m,W,H,tema='light',lang='es',tab='today',errs=None):
    ctx=await b.new_context(viewport={'width':W,'height':H},locale='es-CR',color_scheme=tema); pg=await ctx.new_page()
    if errs is not None:
        pg.on('pageerror',lambda e:errs.append(f'{m}: {e}')); pg.on('console',lambda c:errs.append(f'{m}: {c.text}') if c.type=='error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+appdir(m)+'/index.html'); await pg.wait_for_timeout(400)
    await pg.evaluate(SETUP%(lang,tema,tab)); await pg.wait_for_timeout(1200); return ctx,pg
async def cajita(pg,sel):
    try: return await pg.evaluate("""s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect(),c=getComputedStyle(e),n=e.querySelector('.num'),cn=n&&getComputedStyle(n);
      return {tag:e.tagName,w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10,left:Math.round(r.left),pad:c.padding,rad:c.borderRadius,border:c.borderTopWidth+' '+c.borderTopColor,bg:c.backgroundColor,num:cn?cn.fontSize:null,numw:n?Math.round(n.getBoundingClientRect().width):null,
      accion:e.getAttribute('data-action'),chev:!!e.querySelector('.chev'),puerta:!!e.querySelector('.door'),texto:e.innerText.replace(/\\s+/g,' ').trim()}}""",sel)
    except Exception as ex: return None
# ---------------------------------------------------------------
async def t_cajitas(b,errs):
    # 1 y 2: las mismas dos cajitas, el mismo botón entero con ›, mismo alto, mismo aire, misma cifra
    for W in (390,375,360,320):
        got={}
        for m in MAQS:
            ctx,pg=await nueva(b,m,W,844,errs=errs)
            got[m]={'until':await cajita(pg,'#untilCard'),'owed':await cajita(pg,'#owedCard'),'horasCaja':await pg.evaluate("!!document.getElementById('homeCard')")}
            await ctx.close()
        for m in MAQS:
            g=got[m]
            ok('cajitas-existen',g['until'] and g['owed'],f'{m} {W}: faltan #untilCard o #owedCard')
            if not(g['until'] and g['owed']): continue
            ok('cajitas-sin-horas-a-casa',not g['horasCaja'] and 'Horas a casa' not in g['until']['texto']+g['owed']['texto'],f'{m} {W}: sigue «Horas a casa»')
            for k in ('until','owed'):
                c=g[k]; ok('cajita-boton-entero',c['tag']=='BUTTON' and c['accion'] and c['chev'] and not c['puerta'],f'{m} {W} {k}: tag={c["tag"]} accion={c["accion"]} chev={c["chev"]} puerta={c["puerta"]}')
            ok('cajitas-textos',g['until']['texto'].startswith('Hasta que te paguen') and 'hasta el 24' in g['until']['texto'] and g['owed']['texto'].startswith('Debés en total') and '₡16,220,000' in g['owed']['texto'],f'{m} {W}: {g["until"]["texto"]} | {g["owed"]["texto"]}')
        if all(got[m]['until'] and got[m]['owed'] for m in MAQS):
            ref=got[MAQS[0]]
            for m in MAQS[1:]:
                for k in ('until','owed'):
                    for campo in ('w','h','left','pad','rad','border','bg','num','numw'):
                        ok('cajitas-iguales-entre-maquetas',got[m][k][campo]==ref[k][campo],f'{W} {k}.{campo}: {MAQS[0]}={ref[k][campo]} {m}={got[m][k][campo]}')
            salida.setdefault('cajitas-medidas',[]).append({str(W):{m:[got[m]['until']['w'],got[m]['until']['h'],got[m]['until']['num']] for m in MAQS}})
async def t_nowrap(b,errs):
    # «hasta el 24» no se parte en dos líneas (ES y EN, 4 anchos)
    for lang in ('es','en'):
        for W in (390,375,360,320):
            for m in MAQS:
                ctx,pg=await nueva(b,m,W,844,lang=lang,errs=errs)
                r=await pg.evaluate("""()=>{const e=document.querySelector('#untilCard .sub span');if(!e)return null;const n=e.querySelector('.nw')||e;const rg=document.createRange();rg.selectNodeContents(n);const rs=[...rg.getClientRects()].filter(q=>q.width>1);
                  return {txt:n.textContent,lineas:new Set(rs.map(q=>Math.round(q.top))).size,ws:getComputedStyle(n).whiteSpace}}""")
                ok('hasta-el-24-una-linea',r and r['lineas']==1 and r['ws']=='nowrap',f'{m} {lang} {W}: {r}')
                await ctx.close()
async def t_pildora(b,errs):
    # 4: «Más abajo» se va sola a los 6,5 s y no vuelve en esa pantalla; antes, bajar la esconde y subir la trae
    VIS="(()=>{const c=document.getElementById('moreCue');return !!(c&&!c.hidden&&getComputedStyle(c).visibility!=='hidden')})()"
    casos=[('F1','debts',375,667),('F1','today',390,664),('F2','today',375,667),('F2','debts',375,667),('F3','today',320,568),('F3','debts',375,667),('F1','debts',390,844),('F2','debts',390,844),('F3','debts',390,844)]
    for (m,tb,W,H) in casos:
        if m not in MAQS: continue
        ctx,pg=await nueva(b,m,W,H,tab=tb,errs=errs); nm=f'{m} {tb} {W}x{H}'
        await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%tb)
        t0=await pg.evaluate("performance.now()"); linea=[]; 
        for k in range(1,17):   # cada 0,5 s hasta 8 s
            await pg.wait_for_timeout(500)
            v=await pg.evaluate(VIS); t=(await pg.evaluate("performance.now()")-t0)/1000; linea.append((round(t,1),v))
            if abs(t-3.0)<0.3 and k==6:
                # antes de los 6,5 s: bajar la esconde y subir la trae
                await pg.evaluate("window.scrollTo(0,200)"); await pg.wait_for_timeout(300); a=await pg.evaluate(VIS)
                await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(700); c2=await pg.evaluate(VIS)
                ok('pildora-bajar-esconde-subir-trae',(not a) and c2==linea[-1][1],f'{nm}: al bajar={a}, al subir={c2}, antes={linea[-1][1]}')
        vistas=[v for t,v in linea if t<=5.5]; despues=[v for t,v in linea if t>=7.2]
        ok('pildora-se-va-a-los-6,5-s',not any(despues),f'{nm}: sigue visible a los {[t for t,v in linea if t>=7.2 and v]} s: {linea}')
        salida.setdefault('pildora-linea',[]).append({nm:'sale' if any(vistas) else 'no sale (no hay hueco libre)', 'visible_a_los_7s':bool(any(despues))})
        # no vuelve en esa pantalla: bajar y subir después de que se fue
        await pg.evaluate("window.scrollTo(0,300)"); await pg.wait_for_timeout(500); await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(1500)
        ok('pildora-no-vuelve-en-la-misma-pantalla',not await pg.evaluate(VIS),f'{nm}: volvió al subir')
        # una pantalla nueva cuenta de nuevo (spec 6l D2): salir y volver
        otra='savings' if tb!='savings' else 'today'
        await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%otra); await pg.wait_for_timeout(1200)
        await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%tb); await pg.wait_for_timeout(1500)
        v_nueva=await pg.evaluate(VIS)
        if any(vistas): ok('pildora-pantalla-nueva-cuenta-de-nuevo',v_nueva,f'{nm}: al volver a la pantalla no salió')
        await pg.wait_for_timeout(6000)
        ok('pildora-se-va-otra-vez',not await pg.evaluate(VIS),f'{nm}: la segunda vez no se fue')
        await ctx.close()
async def t_plural(b,errs):
    # 6: una sola frase para las horas, con plural (la cifra va en un span)
    casos=[('es',1.2,'Te falta 1 hora de trabajo para salir'),('es',1935,'Te faltan 1,935 horas de trabajo para salir'),('es',2.4,'Te faltan 2 horas de trabajo para salir'),
           ('en',1.2,'You have 1 hour of work left to get out of debt'),('en',1935,'You have 1,935 hours of work left to get out of debt'),('en',2.4,'You have 2 hours of work left to get out of debt')]
    for m in MAQS:
        for (lang,th,esp) in casos:
            ctx,pg=await nueva(b,m,390,844,lang=lang,errs=errs)
            await pg.evaluate("(()=>{const h=hourly();const d=S.debts.find(x=>x.type!=='cuotas');S.debts=[d];d.balance=%s*h;save();tab='today';Object.keys(rolled).forEach(k=>delete rolled[k]);render();window.scrollTo(0,0)})()"%th); await pg.wait_for_timeout(2600)
            r=await pg.evaluate("(()=>{const e=document.getElementById('hoursCard');return e?{t:e.innerText.replace(/\\s+/g,' ').trim(),spans:e.querySelectorAll('.hh-n').length,roll:e.querySelectorAll('[data-roll]').length}:null})()")
            ok('horas-frase',r and esp in r['t'] and r['spans']==1 and r['roll']==1,f'{m} {lang} th={th}: {r} esperaba «{esp}»')
            await ctx.close()
async def t_color(b,errs):
    # 7: «Ya pagué» del mismo color en todos lados: el botón normal (--cta)
    for tema in ('light','dark'):
        for m in MAQS:
            ctx,pg=await nueva(b,m,390,844,tema=tema,errs=errs)
            cta=await pg.evaluate("(()=>{const d=document.createElement('i');d.style.color='var(--cta)';document.body.appendChild(d);const c=getComputedStyle(d).color;d.remove();return c})()")
            for tb in ('today','debts'):
                await pg.evaluate("tab='%s';render();window.scrollTo(0,0)"%tb); await pg.wait_for_timeout(900)
                r=await pg.evaluate("[...document.querySelectorAll('#view button')].filter(e=>/Ya pagué/.test(e.textContent)).map(e=>getComputedStyle(e).backgroundColor)")
                ok('ya-pague-hay-botones',len(r)>0,f'{m} {tema} {tb}: no encontré «Ya pagué»')
                ok('ya-pague-color-cta',all(x==cta for x in r),f'{m} {tema} {tb}: {r} (cta={cta})')
            await ctx.close()
async def t_baja(b,errs):
    # 5: con menos de 700 px de alto se esconde la fecha de Hoy; nada más se esconde por la altura
    JS_ESCONDIDOS="""()=>{const o=[];for(const e of document.querySelectorAll('#view *, .brand-bar *')){const c=getComputedStyle(e);if(c.display==='none')o.push((e.id?'#'+e.id:'')+'.'+[...e.classList].join('.')+'|'+e.tagName+'|'+(e.textContent||'').trim().slice(0,28))}return o}"""
    for m in MAQS:
        for W in (390,375,320):
            for tb,nombre in (('today','Hoy'),('debts','Deudas'),('savings','Tu plata')):
                res={}
                for H in (844,700,699,568):
                    ctx,pg=await nueva(b,m,W,H,tab=tb,errs=errs); await pg.evaluate("tab='%s';render()"%tb); await pg.wait_for_timeout(500)
                    res[H]=await pg.evaluate(JS_ESCONDIDOS); res[(H,'lead')]=await pg.evaluate("(()=>{const e=document.querySelector('#view .lead');return e?getComputedStyle(e).display:null})()"); await ctx.close()
                base=set(res[844])
                for H in (700,699,568):
                    nuevos=[x for x in res[H] if x not in base]
                    esperado = [x for x in nuevos if '.lead' in x or 'Hoy es' in x] if (tb=='today' and H<700) else []
                    ok('baja-solo-la-fecha-de-hoy',(tb=='today' and H<700 and len(nuevos)==1 and 'Hoy es' in nuevos[0]) or (not(tb=='today' and H<700) and not nuevos),f'{m} {nombre} {W}x{H}: se esconde por la altura {nuevos}')
                ok('fecha-hoy-visible-a-700',tb!='today' or res[(700,'lead')]!='none',f'{m} Hoy {W}x700: la fecha está escondida')
                ok('lead-otras-pantallas-visible-a-568',tb=='today' or res[(568,'lead')]!='none',f'{m} {nombre} {W}x568: lead={res[(568,"lead")]}')
        ctx,pg=await nueva(b,m,375,568,errs=errs)
        if m=='F2':
            ok('f2-ventanita-del-pago-visible-a-568',await pg.evaluate("(()=>{const e=document.querySelector('.f2-pay .card-art');return !!e&&getComputedStyle(e).display!=='none'})()"),'F2: la ventanita del pago se esconde con poca altura')
        await ctx.close()
async def t_interaccion(b,errs):
    # las cajitas abren lo que abrían; los sobres y la lista de F2 funcionan en F3 igual que en F2
    for m in MAQS:
        ctx,pg=await nueva(b,m,390,844,errs=errs)
        await pg.click('#untilCard'); await pg.wait_for_timeout(700)
        r=await pg.evaluate("[sheetOpen(),document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ').slice(0,90)]"); ok('caja-hasta-abre-su-hoja',r[0],f'{m}: {r}'); h1=r[1]
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(500)
        await pg.click('#owedCard'); await pg.wait_for_timeout(700)
        r=await pg.evaluate("[sheetOpen(),document.getElementById('sheetBody').innerText.replace(/\\s+/g,' ').slice(0,90)]"); ok('caja-debes-abre-su-hoja',r[0] and r[1]!=h1,f'{m}: {r}')
        await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(500)
        if m in ('F2','F3'):
            await pg.evaluate("tab='debts';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(900)
            n1=await pg.evaluate("document.querySelectorAll('.f2-sobre').length"); ok('sobres-3',n1==3,f'{m}: {n1} sobres')
            await pg.click('#f2Tog'); await pg.wait_for_timeout(500)
            n2=await pg.evaluate("[document.querySelectorAll('.f2-lrow').length,document.querySelectorAll('.f2-sobre').length,document.getElementById('f2Tog').innerText.trim()]"); ok('lista-3-filas',n2[0]==3 and n2[1]==0 and 'de a una' in n2[2],f'{m}: {n2}')
            await pg.click('#f2Tog'); await pg.wait_for_timeout(500)
            await pg.evaluate("document.getElementById('f2Car').scrollLeft=9999"); await pg.wait_for_timeout(500)
            n3=await pg.evaluate("document.getElementById('f2Count').textContent.trim()"); ok('puntitos-1-de-3',n3=='3 de 3',f'{m}: {n3}')
            await pg.evaluate("document.getElementById('f2Car').scrollLeft=0"); await pg.wait_for_timeout(400)
            await pg.click('.f2-sobre .btn'); await pg.wait_for_timeout(600)
            ok('ya-pague-del-sobre-abre-el-pago',await pg.evaluate("sheetOpen()&&/pagaste|paid/i.test(document.getElementById('sheetBody').innerText)"),f'{m}: no abrió el pago')
            await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(500)
        if m=='F3':
            await pg.evaluate("tab='today';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(900)
            await pg.click('#hoursCard'); await pg.wait_for_timeout(600); ok('banda-abre-el-anillo',await pg.evaluate("sheetOpen()"),'F3: la banda no abre')
        if m=='F1':
            await pg.click('#hoursCard'); await pg.wait_for_timeout(600); ok('f1-cabecera-abre-el-anillo',await pg.evaluate("sheetOpen()"),'F1: la cabecera no abre')
        await ctx.close()
def lee(m):
    return ''.join(l for l in open(appdir(m)+'/index.html',encoding='utf-8').read().splitlines(True) if not l.startswith('const WEBP='))
def t_codigo():
    # I18N con ES y EN iguales (la mide verificar-maq.py); claves viejas fuera; F3 usa el bloque F2-SOBRE de F2 tal cual y no conserva el carrusel propio
    viejas={'F1':['f1_faltan','f1_horas'],'F2':['f2_falta','f2_salir'],'F3':['f3_list','f3_one','e3_pct']}
    for m in MAQS:
        s=lee(m)
        for k in viejas[m]: ok('claves-viejas-fuera',(k+':') not in s and ("'"+k+"'") not in s,f'{m}: sigue {k}')
        ok('sin-lookbehind','(?<' not in s,f'{m}: (?<')
        ok('hrs_left-en-es-y-en',s.count('hrs_left:"')==2 and s.count('hrs_left_1:"')==2,f'{m}')
        ok('sin-claves-pegadas-de-horas','t(\'f1_faltan\')' not in s and "t('f2_falta')" not in s,f'{m}')
    if 'F3' in MAQS and 'F2' in MAQS:
        a,b=lee('F2'),lee('F3')
        def blk(s,i,f): return s[s.index(i):s.index(f)+len(f)]
        for (i,f,nm) in (('/* --- F2-SOBRE:inicio','/* --- F2-SOBRE:fin --- */','css-sobre'),('/* --- F2-LISTA:inicio','/* --- F2-LISTA:fin --- */','css-lista'),('/* ===== F2-LISTA:inicio','/* ===== F2-LISTA:fin ===== */','js-lista')):
            ok('f3-usa-el-bloque-de-f2-tal-cual',blk(a,i,f)==blk(b,i,f),nm)
        ja,jb=blk(a,'/* ===== F2-SOBRE:inicio','/* ===== F2-SOBRE:fin ===== */'),blk(b,'/* ===== F2-SOBRE:inicio','/* ===== F2-SOBRE:fin ===== */')
        extra='<span class="f3-top"><span class="f2-n">${esc(d.name)}</span><span class="f3-ico" aria-hidden="true">${art(f3Art(d))}</span></span>'
        ok('f3-sobre-js-solo-suma-el-arte',jb.replace(extra,'<span class="f2-n">${esc(d.name)}</span>')==ja and extra in jb,'la función f2Sobre de F3 difiere de la de F2 en algo más que el arte chico')
        ok('f3-sin-carrusel-propio',not any(x in b for x in ('.dcar','f3List','f3-list','dcarDots','e3-deudas')),'F3 conserva algo del carrusel propio: '+str([x for x in ('.dcar','f3List','f3-list','dcarDots','e3-deudas') if x in b]))
        ok('f3-cajita-y-cajas-iguales-a-f1',blk(lee('F1'),'/* ===== F1-CAJITA:inicio','/* ===== F1-CAJITA:fin ===== */')==blk(b,'/* ===== F1-CAJITA:inicio','/* ===== F1-CAJITA:fin ===== */')==blk(a,'/* ===== F1-CAJITA:inicio','/* ===== F1-CAJITA:fin ===== */'),'las funciones de la cajita no son iguales en las tres')
        ok('cajita-css-igual-en-las-tres',blk(lee('F1'),'/* --- F1-CAJITA:inicio','/* --- F1-CAJITA:fin --- */')==blk(b,'/* --- F1-CAJITA:inicio','/* --- F1-CAJITA:fin --- */')==blk(a,'/* --- F1-CAJITA:inicio','/* --- F1-CAJITA:fin --- */'),'el CSS de la cajita no es igual en las tres')
async def main():
    errs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        T={'cajitas':t_cajitas,'nowrap':t_nowrap,'pildora':t_pildora,'plural':t_plural,'color':t_color,'baja':t_baja,'interaccion':t_interaccion}
        for k,f in T.items():
            if SOLO and SOLO!=k: continue
            try: await f(b,errs)
            except Exception as ex: fallas.append(f'{k}: EXCEPCIÓN {type(ex).__name__}: {str(ex)[:1200]}')
        if not SOLO or SOLO=='codigo':
            try: t_codigo()
            except Exception as ex: fallas.append(f'codigo: EXCEPCIÓN {type(ex).__name__}: {str(ex)[:200]}')
        await b.close()
    resumen={k:f'{sum(v)}/{len(v)}' for k,v in salida.items() if v and isinstance(v[0],bool)}
    print(json.dumps({'contra':'ANTES (orig)' if ORIG else 'igualadas','resumen':resumen,'otros':{k:v for k,v in salida.items() if v and not isinstance(v[0],bool)},'errores_consola':sorted(set(errs))[:5]},ensure_ascii=False,indent=1))
    print('FALLAS:',len(fallas))
    for f in fallas[:int(os.environ.get('VER','40'))]: print(' -',f[:1500])
asyncio.run(main())
