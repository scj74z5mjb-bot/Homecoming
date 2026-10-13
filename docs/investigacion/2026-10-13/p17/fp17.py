import asyncio,os,json,sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('bp/app/index.html')
ST={'lang':'es','theme':'light','cur':'₡','onboarded':True,'name':'','nameAsked':True,'salary':900000,'hours':173,'essentials':400000,'payday':30,'budget':150000,'method':'snowball','planDone':True,
 'debts':[
  {'id':'o1','onb':True,'name':'Faltan de anotar','type':'loan','balance':3000000,'apr':20,'aprAssumed':True,'min':80000,'due':15,'ins':0,'o0':3000000,'m0':80000},
  {'id':'c1','onb':False,'name':'Ropa','type':'cuotas','balance':40000,'apr':0,'min':20000,'due':10,'ins':0},
  {'id':'c2','onb':False,'name':'Tele','type':'cuotas','balance':100000,'apr':0,'min':50000,'due':10,'ins':0}],
 'fund':{'balance':0,'monthly':0},'yearly':[],'aguinaldo':0,'payments':[],'toured':True,'tips':{'today':True,'debts':True,'money':True,'progress':True}}
BANNER="""(txt)=>{const d=document.createElement('div');d.id='bn';d.style.cssText='position:fixed;left:0;right:0;top:0;z-index:99999;background:#304DB5;color:#fff;font:700 15px/1.25 system-ui,sans-serif;padding:12px 16px;box-sizing:border-box';d.textContent=txt;document.body.appendChild(d);document.body.style.paddingTop='96px';}"""
VAR={
 'D':("D · como está hoy", ""),
 'B':("B · «lo que falta anotar» en las frases (maqueta)", """()=>{const s=document.querySelector('.wz-starts');s.textContent='Tu plan empieza por lo que falta anotar';const ps=[...document.querySelectorAll('.wiz p')].filter(p=>/pasan a/.test(p.textContent));ps.forEach(p=>p.innerHTML=p.innerHTML.replace(/<strong>Faltan de anotar<\\/strong>/,'<strong>lo que falta anotar</strong>'));}"""),
 'A':("A · el nombre y una línea que lo explica (maqueta)", """()=>{const s=document.querySelector('.wz-starts');const n=document.createElement('p');n.className='hint';n.style.margin='4px 0 0';n.textContent='Faltan de anotar: lo que debés y todavía no anotaste.';s.after(n);}"""),
 'C':("C · sin la frase «Tu plan empieza por…» (maqueta)", """()=>{document.querySelector('.wz-starts').remove();}"""),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        for k,(tit,js) in VAR.items():
            ctx=await b.new_context(viewport={'width':390,'height':1180},locale='es-CR',service_workers='block',reduced_motion='reduce')
            pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(APP);await pg.wait_for_timeout(500)
            await pg.evaluate("(s)=>{S=s;save();tab='debts';render()}",ST)
            await pg.wait_for_timeout(400)
            await pg.evaluate("closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<5;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}")
            await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&(/^Logro nuevo/.test(t)||/^\\s*Más abajo\\s*$/.test(t)||/Más abajo/.test(t)&&t.length<20)){const r=e.closest('[role=status],.toast,#toast,.more-btn,button')||e;r.style.display='none';}});}")
            step=await pg.evaluate("wiz?wiz.step:null")
            if js: await pg.evaluate(js)
            await pg.evaluate(BANNER,"Letra "+tit)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'fotos-p17/paso5-{k}.png')
            print(k,'paso',step,errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
