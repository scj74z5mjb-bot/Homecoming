"""v7.60.1 · la línea que explica «Faltan de anotar» en el paso 5 de Armá tu plan (spec «Decidido el 13 oct: «Faltan de anotar» explicado en el paso 5»).
Cada caso falla con la v7.60 (60854f6): ahí la línea no existe. APP=ruta/al/index.html para probar otra versión. Usa assert. Sin el caso «solo Todas mis deudas»: Armá tu plan no llega al paso 5 con solo esa deuda (pide anotar una); la guarda `W.some(o=>o!==tg5&&!isOnbDebt(o))` queda sin prueba."""
import asyncio,os,json,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.environ.get('APP',os.path.join(os.path.dirname(__file__),'..','app','index.html')))
BASE={'lang':'es','theme':'light','cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
ONB={'id':'o1','onb':True,'name':'Faltan de anotar','type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000}
ROPA={'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0}
TELE={'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}
BANCO={'id':'b1','onb':False,'name':'Banco','type':'loan','balance':200000,'apr':35,'min':30000,'due':5,'ins':0}
CASOS={
 'onb-con-cuotas':   dict(debts=[ONB,ROPA,TELE],nota=True),
 'onb-con-prestamo-mas-chico':dict(debts=[{**ONB,'balance':900000,'o0':900000,'apr':40,'min':40000,'m0':40000},{**BANCO,'balance':150000,'apr':30}],nota=None),
 'solo-cuotas-sin-onb':  dict(debts=[ROPA,TELE],nota=False),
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
    r=await pg.evaluate("""()=>{const q=s=>document.querySelector(s),st=q('.wz-starts'),n=q('.wz-onb-note'),sum=q('#wSum');
      const rc=e=>e?e.getBoundingClientRect():null;
      return {step:wiz?wiz.step:null,starts:st?st.textContent:null,note:n?n.textContent:null,noteTop:n?rc(n).top:null,noteBottom:n?rc(n).bottom:null,startsBottom:st?rc(st).bottom:null,sumTop:sum?rc(sum).top:null,
        over:document.documentElement.scrollWidth>document.documentElement.clientWidth,noteRight:n?rc(n).right:null,vw:innerWidth}}""")
    await ctx.close(); r['errs']=errs; return r
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for nombre,c in CASOS.items():
            for lang in ('es','en'):
                for w in (390,360,320):
                    r=await paso5(b,c['debts'],lang,w); out[f'{nombre}/{lang}/{w}']=r
                    assert r['step']==5,(nombre,lang,w,'no llegó al paso 5',r)
                    assert not r['errs'],r['errs']
                    assert not r['over'],('desborda',nombre,lang,w)
                    esperada=c['nota']
                    if esperada is None: esperada=bool(r['starts'] and ('Faltan de anotar' in r['starts'] or 'Still to write down' in r['starts']))
                    if esperada:
                        nombre_deuda='Faltan de anotar'
                        txt={'es':f'{nombre_deuda}: lo que debés y todavía no anotaste.','en':f"{nombre_deuda}: what you owe and haven't entered yet."}[lang]
                        assert r['note']==txt,(nombre,lang,w,r['note'],txt)
                        assert r['starts'] and nombre_deuda in r['starts'],(nombre,lang,r['starts'])   # el mismo nombre arriba y en la línea
                        assert r['noteTop']>=r['startsBottom']-0.5,('la línea va debajo de la frase',r)
                        assert r['sumTop']-r['noteBottom']>=8,('aire hasta el recibo',r['sumTop']-r['noteBottom'])
                        assert r['noteRight']<=r['vw']-16+0.5,('la línea no llega al borde',r)
                    else:
                        assert r['note'] is None,(nombre,lang,w,'no debía salir',r['note'])
        await b.close()
    print({k:(v['starts'],v['note']) for k,v in out.items() if k.endswith('/es/390')}); print('OK v7601test',len(out),'combinaciones')
asyncio.run(main())
