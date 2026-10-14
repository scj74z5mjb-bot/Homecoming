"""v7.60.2 · paso 5 de Armá tu plan en cajitas (spec «Decidido el 14 oct (madrugada), tarjeta app-p20-paso5-modular»: A, con la nota de la simetría).
Qué vigila: sin balanza; las dos cajitas de arriba (Al mes / Terminás) con el mismo borde de arriba, la misma altura y las mismas letras (la nota de Wilmer: «hay falta de simetría en las cajas de arriba»); cada frase exacta en español y en inglés;
«Empezás por» solo si el plan empieza por una deuda y no con solo compras a cuotas; sin la fila «Al mes, en total»; la cajita de «queda en cero» con las mismas condiciones de v7.60 (con una sola deuda no sale; con un empate de cuotas no sale);
sin desbordes a 390, 360 y 320 de día y de noche. Lo esperado está escrito aquí (los meses se calculan con la fecha de hoy y los plazos conocidos: 25 meses y 2 meses en el ejemplo), no sale de la pantalla.
Con la v7.60.1 (76c66f3) falla todo. APP=ruta/al/index.html prueba otro index. Usa assert."""
import asyncio,os,datetime
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.environ.get('APP',os.path.join(os.path.dirname(__file__),'..','app','index.html')))
BASE={'cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
ONB={'id':'o1','onb':True,'name':'Faltan de anotar','type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000}
EN_ONB={**ONB,'name':'Still to write down'}
ROPA={'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0}
TELE={'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}
TELE5={**TELE,'min':20000}      # 100 000 / 20 000 = 5 meses: Ropa (2 meses) es la única que queda en cero primero
BANCO={'id':'b1','onb':False,'name':'Banco','type':'loan','balance':200000,'apr':35,'min':30000,'due':5,'ins':0}
MES={'es':['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],
     'en':['January','February','March','April','May','June','July','August','September','October','November','December']}
def fecha(lang,n):   # mes y año en que cae el mes número n (1 = este mes), calculado aquí
    t=datetime.date.today(); i=t.month-1+n-1; y=t.year+i//12; m=MES[lang][i%12]
    return f'{m} de {y}' if lang=='es' else f'{m} {y}'
T={'es':{'mes':'Al mes','fin':'Terminás','en':'en {n} meses','emp':'Empezás por','nota':'Lo que debés y todavía no anotaste','lbl':'Este mes','cero':'{name} queda en cero en {date}','pasan':'{min} pasan a {next}','cambio':'Podés cambiarlo en Deudas.','tot':'Al mes, en total','pagos':'Tus pagos','mas':'Lo de más'},
   'en':{'mes':'Each month','fin':'You finish','en':'in {n} months','emp':'You start with','nota':"What you owe and haven't written down yet",'lbl':'This month','cero':'{name} reaches zero in {date}','pasan':'{min} move to {next}','cambio':'You can change it in Debts.','tot':'Each month, in total','pagos':'Your payments','mas':'On top'}}
# cada caso: deudas; n: meses del plan (de la pantalla de la v7.60.1); emp: nombre de «Empezás por» o None; nota: bool; cero: (nombre, meses, 'sigue' o None) o None
CASOS={
 'onb-con-cuotas':{'debts':{'es':[ONB,ROPA,TELE],'en':[EN_ONB,ROPA,TELE]},'n':25,'emp':{'es':'Faltan de anotar','en':'Still to write down'},'nota':True,'cero':('Ropa',2,{'es':'Faltan de anotar','en':'Still to write down'}),'pagos':'₡146,267'},
 'una-sola-deuda':{'debts':{'es':[BANCO],'en':[BANCO]},'n':None,'emp':{'es':'Banco','en':'Banco'},'nota':False,'cero':None},
 'solo-cuotas-con-una-primera':{'budget':40000,'debts':{'es':[ROPA,TELE5],'en':[ROPA,TELE5]},'n':5,'emp':None,'nota':False,'cero':('Ropa',2,None)},
 'solo-cuotas-con-empate':{'budget':40000,'debts':{'es':[ROPA,{**TELE,'min':20000,'balance':40000,'id':'c3'}],'en':[ROPA,{**TELE,'min':20000,'balance':40000,'id':'c3'}]},'n':2,'emp':None,'nota':False,'cero':None},
}
JS_PASO5="closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"
JS_LEER="""()=>{const q=s=>document.querySelector(s),qa=s=>[...document.querySelectorAll(s)],rc=e=>{const r=e.getBoundingClientRect();return{t:r.top,b:r.bottom,l:r.left,r:r.right,h:r.height,w:r.width}},cs=e=>getComputedStyle(e);
 const w=q('.wiz'),st=qa('.wz-top .wz-stat'),tx=e=>e?e.textContent.trim():null;
 const sty=e=>e?[cs(e).fontSize,cs(e).fontWeight,cs(e).color,cs(e).lineHeight,cs(e).marginTop].join('|'):null;
 const box=e=>e?[cs(e).paddingTop,cs(e).paddingLeft,cs(e).paddingRight,cs(e).paddingBottom,cs(e).borderTopWidth,cs(e).borderRadius,cs(e).backgroundColor].join('|'):null;
 return {step:wiz?wiz.step:null,art:!!q('.wiz .onb-art, .wiz .onb-door, .wiz svg[data-art=scale]'),nst:st.length,
  stats:st.map(e=>({r:rc(e),k:tx(e.querySelector('.wz-k')),v:tx(e.querySelector('.wz-v')),h:tx(e.querySelector('.wz-h')),kr:rc(e.querySelector('.wz-k')),vr:rc(e.querySelector('.wz-v')),ks:sty(e.querySelector('.wz-k')),vs:sty(e.querySelector('.wz-v')),box:box(e)})),
  emp:q('.wz-starts')?{k:tx(q('.wz-starts .wz-k')),v:tx(q('.wz-starts .wz-v')),note:tx(q('.wz-starts .wz-onb-note')),r:rc(q('.wz-starts'))}:null,
  sum:q('#wSum')?tx(q('#wSum')):null,sumr:q('#wSum')?rc(q('#wSum')):null,lbl:q('.wiz .wz-lbl')?tx(q('.wiz .wz-lbl')):null,
  zero:q('.wz-zero')?{k:tx(q('.wz-zero .wz-k')),v:q('.wz-zero .wz-moves')?tx(q('.wz-zero .wz-moves')):null,r:rc(q('.wz-zero'))}:null,
  hint:tx([...qa('.wiz p.hint')].pop()),btn:rc(q('.wiz [data-action=wiz-finish]')),
  over:document.documentElement.scrollWidth>document.documentElement.clientWidth,vw:innerWidth,
  oldlines:qa('.wiz p.body').map(tx).join(' | ')}}"""
async def paso5(b,debts,lang,theme,w,budget=150000):
    ctx=await b.new_context(viewport={'width':w,'height':1180},locale='es-CR',color_scheme=theme,service_workers='block',reduced_motion='reduce')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(APP);await pg.wait_for_timeout(400)
    await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",{**BASE,'lang':lang,'theme':theme,'debts':debts,'budget':budget})
    await pg.wait_for_timeout(300)
    await pg.evaluate(JS_PASO5); await pg.wait_for_timeout(700)
    r=await pg.evaluate(JS_LEER); await ctx.close(); r['errs']=errs; return r
def eq(a,b,tol=0.6): return abs(a-b)<=tol
async def main():
    n=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nombre,c in CASOS.items():
            for lang in ('es','en'):
              for theme in ('light','dark'):
                for w in (390,360,320):
                    bud=c.get('budget',150000); r=await paso5(b,c['debts'][lang],lang,theme,w,bud); n+=1; id_=(nombre,lang,theme,w); t=T[lang]
                    assert r['step']==5,(id_,'no llegó al paso 5')
                    assert not r['errs'],(id_,r['errs'])
                    assert not r['over'],(id_,'desborda')
                    assert not r['art'],(id_,'la balanza sigue en el paso 5')
                    # --- las dos cajitas de arriba: simétricas
                    assert r['nst']==2,(id_,'cajitas de arriba',r['nst'])
                    a,bb=r['stats']
                    assert eq(a['r']['t'],bb['r']['t']),(id_,'borde de arriba distinto',a['r']['t'],bb['r']['t'])
                    assert eq(a['r']['h'],bb['r']['h']),(id_,'alto distinto',a['r']['h'],bb['r']['h'])
                    assert eq(a['r']['w'],bb['r']['w'],1.1),(id_,'ancho distinto',a['r']['w'],bb['r']['w'])
                    assert eq(a['kr']['t'],bb['kr']['t']),(id_,'rótulos a distinta altura')
                    assert eq(a['vr']['t'],bb['vr']['t']),(id_,'valores a distinta altura')
                    assert a['ks']==bb['ks'] and a['vs']==bb['vs'] and a['box']==bb['box'],(id_,'letra o relleno distinto',a['ks'],bb['ks'],a['vs'],bb['vs'],a['box'],bb['box'])
                    assert 8<=bb['r']['l']-a['r']['r']<=12,(id_,'separación entre las dos',bb['r']['l']-a['r']['r'])
                    assert a['r']['l']>=16-0.5 and bb['r']['r']<=r['vw']-16+0.5,(id_,'margen',a['r']['l'],bb['r']['r'],r['vw'])
                    # --- textos
                    assert (a['k'],a['v'])==(t['mes'],f'₡{bud:,}'),(id_,a['k'],a['v'])
                    assert bb['k']==t['fin'],(id_,bb['k'])
                    if c['n']:
                        assert bb['v']==fecha(lang,c['n']),(id_,'fecha de fin',bb['v'],fecha(lang,c['n']))
                        assert bb['h']==t['en'].format(n=c['n']),(id_,bb['h'])
                    else: assert bb['v'] and bb['h'],(id_,'fecha de fin vacía')
                    # --- Empezás por
                    if c['emp']:
                        e=r['emp']; assert e,(id_,'falta «Empezás por»')
                        assert (e['k'],e['v'])==(t['emp'],c['emp'][lang]),(id_,e)
                        assert e['note']==(t['nota'] if c['nota'] else None),(id_,'línea de «Faltan de anotar»',e['note'])
                        assert e['r']['t']>=bb['r']['b']+8-0.5,(id_,'«Empezás por» va debajo de las dos')
                    else: assert r['emp'] is None,(id_,'«Empezás por» no debía salir',r['emp'])
                    # --- recibo y rótulo
                    assert t['tot'] not in r['sum'],(id_,'sigue la fila «Al mes, en total»')
                    if nombre=='onb-con-cuotas':
                        assert r['sum'].startswith(t['pagos']) and r['sum'].replace(' ','').replace('\n','').find(c['pagos'])>=0 and t['mas'] in r['sum'],(id_,r['sum'])
                    assert r['lbl']==t['lbl'],(id_,'rótulo de la lista',r['lbl'],r['oldlines'])
                    # --- queda en cero
                    if c['cero']:
                        nm,m,sig=c['cero']; z=r['zero']; assert z,(id_,'falta la cajita de «queda en cero»')
                        assert z['k']==t['cero'].format(name=nm,date=fecha(lang,m)),(id_,z['k'])
                        if sig: assert z['v']==t['pasan'].format(min='₡20,000',next=sig[lang]),(id_,z['v'])
                        else: assert z['v'] is None,(id_,'«pasan a» sin otra deuda',z['v'])
                    else: assert r['zero'] is None,(id_,'la cajita de «queda en cero» no debía salir',r['zero'])
                    assert 'Terminás todo' not in r['oldlines'] and 'Everything is paid' not in r['oldlines'],(id_,r['oldlines'])
                    assert r['hint']==t['cambio'],(id_,r['hint'])
                    assert r['btn']['b']<=3000 and r['btn']['r']<=r['vw'],(id_,'botón')
        await b.close()
    print('OK v7602test',n,'combinaciones')
asyncio.run(main())
