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
CSS="""const css=document.createElement('style');css.textContent='.cj{background:var(--card);border:1px solid var(--hair);border-radius:14px;padding:12px 14px;margin:0 0 12px}.cj .k{font-size:.8125rem;color:var(--muted);margin:0 0 2px}.cj .v{font-size:1.0625rem;font-weight:700;margin:0}.cj .vb{font-size:1.5rem;font-weight:800;margin:0;letter-spacing:-.01em}.cj .h{font-size:.8125rem;color:var(--muted);margin:2px 0 0}.two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 12px}.two .cj{margin:0}.cj #wSum{margin:0!important}.lbl{font-size:.8125rem;font-weight:650;color:var(--muted);margin:2px 2px 6px}.mini{font-size:.8125rem;color:var(--muted);margin:0 2px 12px}.cj .rowl{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:2px 0}';document.head.appendChild(css);"""
GET="""const w=document.querySelector('.wiz');const art=document.querySelector('.onb-art');if(art)art.style.display='none';
const sum=w.querySelector('#wSum');const rows=w.querySelector('.wz-rows');const btn=w.querySelector('[data-action=wiz-finish]');
const eb=w.querySelector('.eyebrow');const h1=w.querySelector('h1');
[...w.children].forEach(e=>{if(e!==eb&&e!==h1&&e!==sum&&e!==rows&&e!==btn&&!e.matches('[data-action=wiz-back],.back,a,button'))e.remove();});
const mk=(cls,html)=>{const d=document.createElement('div');d.className=cls;d.innerHTML=html;return d;};"""
CJ="""const css=document.createElement('style');css.textContent='.cj{background:var(--card);border:1px solid var(--hair);border-radius:14px;padding:12px 14px;margin:0 0 12px}.cj>*:last-child{margin-bottom:0!important}.cj .lead{margin:0 0 4px!important}.cj #wSum{margin:0!important}.cj .wz-onb-note{margin:0 0 8px!important}';document.head.appendChild(css);
const mk=()=>{const d=document.createElement('div');d.className='cj';return d;};
const art=document.querySelector('.onb-art');if(art)art.style.display='none';"""
VAR={
 'A':("A · datos en cajitas chicas, textos cortos", "()=>{"+CSS+GET+"""
 const two=mk('two','<div class="cj"><p class="k">Al mes</p><p class="vb">₡150,000</p></div><div class="cj"><p class="k">Terminás</p><p class="v">octubre de 2028</p><p class="h">en 25 meses</p></div>');
 const emp=mk('cj','<p class="k">Empezás por</p><p class="v">Faltan de anotar</p><p class="h">Lo que debés y todavía no anotaste</p>');
 const det=mk('cj','');det.append(sum);
 const lab=mk('lbl','Este mes');
 const nx=mk('cj','<p class="k">Ropa queda en cero en noviembre de 2026</p><p class="v" style="font-size:.9375rem">₡20,000 pasan a Faltan de anotar</p>');
 const hint=mk('mini','Podés cambiarlo en Deudas.');
 h1.after(two);two.after(emp);emp.after(det);det.after(lab);lab.after(rows);rows.after(nx);nx.after(hint);
 const tot=sum.querySelector('.brk-row.tot');if(tot)tot.remove();
 }"""),
 'B':("B · una tarjeta grande de resumen y la lista", "()=>{"+CSS+GET+"""
 const hero=mk('cj','<p class="k">Al mes</p><p class="vb">₡150,000</p><p class="h" style="margin-bottom:10px">Terminás en octubre de 2028 · 25 meses</p>');
 const tot=sum.querySelector('.brk-row.tot');if(tot)tot.remove();
 hero.append(sum);
 const emp=mk('mini','Empezás por <strong>Faltan de anotar</strong>: lo que debés y todavía no anotaste.');
 const lab=mk('lbl','Este mes');
 const nx=mk('mini','Ropa queda en cero en noviembre de 2026. Sus ₡20,000 pasan a Faltan de anotar.');
 h1.after(hero);hero.after(emp);emp.after(lab);lab.after(rows);rows.after(nx);
 }"""),
 'C':("C · la que elegiste: dos cajitas blancas", "()=>{"+CJ+"""
 const w=document.querySelector('.wiz');const st=w.querySelector('.wz-starts');const nt=w.querySelector('.wz-onb-note');const sum=w.querySelector('#wSum');
 const b1=mk();st.before(b1);b1.append(st);if(nt)b1.append(nt);
 const sp=document.createElement('div');sp.style.cssText='height:10px';b1.append(sp);b1.append(sum);
 }"""),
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
            await pg.screenshot(path=f'fotos-p20b/paso5-{k}-{theme}.png',full_page=True)
            print(k,theme,'paso',step,errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
