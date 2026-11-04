"""v7.60.1 · la línea que explica «Faltan de anotar» en el paso 5 de Armá tu plan (spec «Decidido el 13 oct: «Faltan de anotar» explicado en el paso 5»).
v7.60.2 (spec «Decidido el 14 oct (madrugada)», p20): la frase «Tu plan empieza por {name}» pasa a la cajita «Empezás por» ({name} en .wz-v) y la línea pierde el nombre y el punto («Lo que debés y todavía no anotaste»); va dentro de la cajita, debajo del nombre, como .wz-h (letra chica gris, la misma de «en N meses»); lo que se verifica es lo mismo: qué deuda encabeza, que la línea salga solo con «Faltan de anotar» (con el nombre guardado), debajo del nombre, con aire hasta el recibo, sin desbordar.
Con la v7.60 (60854f6) falla el caso con línea esperada (onb-con-cuotas, nombre-en-ingles); los casos «no sale» pasan con la v7.60 a propósito: lo que vigilan es que la línea nueva no salga donde no toca (se ven fallar con un mutante que la saca siempre).
Lo esperado de cada caso está escrito aquí, no sale de lo que muestra la pantalla. APP=ruta/al/index.html prueba otro index. Usa assert."""
import asyncio,os,json,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.environ.get('APP',os.path.join(os.path.dirname(__file__),'..','app','index.html')))
BASE={'lang':'es','theme':'light','cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'pro':True,'progress':True,'progress2':True}}
ONB={'id':'o1','onb':True,'name':'Faltan de anotar','type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000}
ALL={**ONB,'name':'Todas mis deudas'}
ROPA={'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0}
TELE={'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}
BANCO={'id':'b1','onb':False,'name':'Banco','type':'loan','balance':200000,'apr':35,'min':30000,'due':5,'ins':0}
CERO={**ROPA,'id':'c9','name':'Pagada','balance':0}
EN_ONB={**ONB,'name':'Still to write down'}   # el nombre guardado en un teléfono en inglés
CASOS={  # nota: nombre de la deuda cuya cajita «Empezás por» lleva la línea, o None si no debe salir; starts: el nombre que encabeza «Empezás por», esperado (v7.60.2)
 'onb-con-cuotas':{'debts':[ONB,ROPA,TELE],'nota':'Faltan de anotar','starts':'Faltan de anotar'},
 'nombre-en-ingles':{'debts':[EN_ONB,ROPA,TELE],'nota':'Still to write down','starts':None,'langs':('en',)},   # el nombre de la línea es el guardado, no uno fijo
 'onb-con-prestamo-mas-chico':{'debts':[{**ONB,'balance':900000,'o0':900000,'apr':40,'min':40000,'m0':40000},{**BANCO,'balance':150000,'apr':30}],'nota':None,'starts':'Banco'},
 'todas-mis-deudas-con-una-pagada':{'debts':[ALL,CERO],'nota':None,'starts':None},   # datos viejos: la deuda de la bienvenida sigue llamándose «Todas mis deudas»
 'solo-cuotas-sin-onb':{'debts':[ROPA,TELE],'nota':None,'starts':None},
}
JS_PASO5="closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"
async def paso5(b,state,lang,w):
    ctx=await b.new_context(viewport={'width':w,'height':1180},locale='es-CR',service_workers='block',reduced_motion='reduce')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(APP);await pg.wait_for_timeout(400)
    await pg.evaluate("(s)=>{S=s;save();tab='debts';render()}",{**BASE,'lang':lang,'debts':state})
    await pg.wait_for_timeout(300)
    await pg.evaluate(JS_PASO5); await pg.wait_for_timeout(700)
    r=await pg.evaluate("""()=>{const q=s=>document.querySelector(s),st=q('.wz-starts .wz-v'),stk=q('.wz-starts .wz-k'),n=q('.wz-onb-note'),sum=q('#wSum'),pista=q('.wz-top .wz-h');
      const rc=e=>e?e.getBoundingClientRect():null,cs=e=>e?getComputedStyle(e):null;
      return {step:wiz?wiz.step:null,starts:st?st.textContent:null,startsK:stk?stk.textContent:null,noteInStarts:!!(n&&n.closest('.wz-starts')),note:n?n.textContent:null,noteBottom:n?rc(n).bottom:null,startsBottom:st?rc(st).bottom:null,noteTop:n?rc(n).top:null,sumTop:sum?rc(sum).top:null,
        over:document.documentElement.scrollWidth>document.documentElement.clientWidth,noteRight:n?rc(n).right:null,vw:innerWidth,
        noteStyle:n?[cs(n).fontSize,cs(n).color,cs(n).lineHeight,cs(n).fontWeight]:null,pistaStyle:pista?[cs(pista).fontSize,cs(pista).color,cs(pista).lineHeight,cs(pista).fontWeight]:null}}""")
    await ctx.close(); r['errs']=errs; return r
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nombre,c in CASOS.items():
            for lang in c.get('langs',('es','en')):
                for w in (390,360,320):
                    r=await paso5(b,c['debts'],lang,w); out[f'{nombre}/{lang}/{w}']=r
                    assert r['step']==5,(nombre,lang,w,'no llegó al paso 5',r)
                    assert not r['errs'],r['errs']
                    assert not r['over'],('desborda',nombre,lang,w)
                    if c['starts'] is not None and lang=='es':
                        assert r['starts']==c['starts'],(nombre,w,'la deuda con la que empieza',r['starts'])
                        assert r['startsK']=='Empezás por',(nombre,w,'el rótulo de la cajita',r['startsK'])
                    if c['nota']:
                        txt={'es':"Lo que debés y todavía no anotaste",'en':"What you owe and haven't written down yet"}[lang]
                        assert r['note']==txt,(nombre,lang,w,r['note'],txt)
                        assert r['starts'] and c['nota']==r['starts'] and r['noteInStarts'],(nombre,lang,r['starts'])   # la línea va en la cajita de esa deuda (el nombre ya no se repite en la línea)
                        assert r['noteTop']>=r['startsBottom']-0.5,('la línea va debajo de la frase',r)
                        assert r['sumTop']-r['noteBottom']>=8,('aire hasta el recibo',r['sumTop']-r['noteBottom'])
                        assert r['noteRight']<=r['vw']-16+0.5,('la línea no llega al borde',r)
                        assert r['noteStyle']==r['pistaStyle'],('estilo de pista de cajita, igual que «en N meses»',r['noteStyle'],r['pistaStyle'])
                    else:
                        assert r['note'] is None,(nombre,lang,w,'no debía salir',r['note'])
        await b.close()
    print({k:(v['starts'],v['note']) for k,v in out.items() if k.endswith('/es/390')}); print('OK v7601test',len(out),'combinaciones')
asyncio.run(main())
