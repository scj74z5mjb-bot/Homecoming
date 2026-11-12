import asyncio,os,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('bp/app/index.html')
def st(theme):
    return {'lang':'es','theme':theme,'cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'debts':[{'id':'o1','onb':True,'name':'Faltan de anotar','type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000},
  {'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0},
  {'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}],
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
BANNER="""(txt)=>{const d=document.createElement('div');d.id='bn';d.style.cssText='position:fixed;left:0;right:0;top:0;z-index:99999;background:#304DB5;color:#fff;font:700 15px/1.25 system-ui,sans-serif;padding:12px 16px;box-sizing:border-box';d.textContent=txt;document.body.appendChild(d);document.body.style.paddingTop='96px';}"""
CJ="""const css=document.createElement('style');css.textContent='.cj{background:var(--card);border:1px solid var(--hair);border-radius:14px;padding:12px 14px;margin:0 0 12px}.cj>*:last-child{margin-bottom:0!important}.cj .lead{margin:0 0 4px!important}.cj #wSum{margin:0!important}.cj .wz-onb-note{margin:0 0 8px!important}';document.head.appendChild(css);
const mk=()=>{const d=document.createElement('div');d.className='cj';return d;};
const art=document.querySelector('.onb-art');if(art)art.style.display='none';"""
VAR={
 'B':("B · dos cajitas celestes, sin balanza", "()=>{"+CJ+"""
 const w=document.querySelector('.wiz');const st=w.querySelector('.wz-starts');const nt=w.querySelector('.wz-onb-note');const sum=w.querySelector('#wSum');
 const b1=mk();b1.style.background='var(--accent-soft)';b1.style.borderColor='transparent';st.before(b1);b1.append(st);if(nt)b1.append(nt);
 const sp=document.createElement('div');sp.style.cssText='height:10px';b1.append(sp);b1.append(sum);
 const L='rgba(128,128,128,.4)';w.querySelectorAll('.cj .brk-row.tot').forEach(e=>e.style.borderTopColor=L);
 const rw=w.querySelector('.wz-rows');rw.style.background='var(--accent-soft)';rw.style.borderColor='transparent';rw.querySelectorAll('.wz-row').forEach(e=>e.style.borderBottomColor=L);
 }"""),
 'A':("A · dos cajitas blancas, sin balanza", "()=>{"+CJ+"""
 const w=document.querySelector('.wiz');const st=w.querySelector('.wz-starts');const nt=w.querySelector('.wz-onb-note');const sum=w.querySelector('#wSum');
 const b1=mk();st.before(b1);b1.append(st);if(nt)b1.append(nt);
 const sp=document.createElement('div');sp.style.cssText='height:10px';b1.append(sp);b1.append(sum);
 }"""),
 'C':("C · solo quitar la balanza", "()=>{const a=document.querySelector('.onb-art');if(a)a.style.display='none';}"),
}
async def main():
    only=sys.argv[1:] 
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for theme in ('light','dark'):
          for k,(tit,js) in VAR.items():
            ctx=await b.new_context(viewport={'width':390,'height':1180},locale='es-CR',color_scheme=theme,service_workers='block',reduced_motion='reduce')
            pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(APP);await pg.wait_for_timeout(500)
            await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",st(theme))
            await pg.wait_for_timeout(400)
            await pg.evaluate("closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}")
            await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&(/^Logro nuevo/.test(t)||/Más abajo/.test(t)&&t.length<20)){const r=e.closest('[role=status],.toast,#toast,.more-btn,button')||e;r.style.display='none';}});}")
            step=await pg.evaluate("wiz?wiz.step:null")
            await pg.evaluate(js)
            await pg.evaluate(BANNER,"Letra "+tit)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'fotos-p19b/paso5-{k}-{theme}.png',full_page=True)
            print(k,theme,'paso',step,errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
