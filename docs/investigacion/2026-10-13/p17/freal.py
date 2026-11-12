import asyncio,os,json
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('p7601/app/index.html')
def st(lang,theme):
    nm='Faltan de anotar' if lang=='es' else 'Still to write down'
    return {'lang':lang,'theme':theme,'cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'debts':[{'id':'o1','onb':True,'name':nm,'type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000},
  {'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0},
  {'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}],
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
JS="closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for tag,lang,theme,w in [('es-390','es','light',390),('es-320','es','light',320),('es-390-noche','es','dark',390)]:
            ctx=await b.new_context(viewport={'width':w,'height':1000},locale='es-CR',color_scheme=theme if theme in ('dark','light') else 'light',service_workers='block',reduced_motion='reduce')
            pg=await ctx.new_page(); await pg.goto(APP); await pg.wait_for_timeout(400)
            await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",st(lang,theme)); await pg.wait_for_timeout(300)
            await pg.evaluate(JS); await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&(/^Logro nuevo/.test(t)||/Más abajo|More below/.test(t)&&t.length<20)){const r=e.closest('[role=status],.toast,#toast,.more-btn,button')||e;r.style.display='none';}});}")
            await pg.wait_for_timeout(1200); await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&(/^Logro nuevo/.test(t)||/Más abajo|More below/.test(t)&&t.length<20)){const r=e.closest('[role=status],.toast,#toast,.more-btn,button')||e;r.style.display='none';}});}")
            await pg.screenshot(path=f'fotos-real/paso5-{tag}.png'); await ctx.close()
        await b.close()
asyncio.run(main())
