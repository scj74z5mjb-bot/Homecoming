import asyncio,os,sys
sys.argv=['x',os.path.abspath('p7601'),'/tmp/xx22']
src=open('rev/tools/p5rev.py').read().split('async def main')[0]
exec(src)
BANNER=open('fp21.py').read().split('BANNER="""')[1].split('"""')[0]
APILA="document.querySelector('.wz-top').style.gridTemplateColumns='1fr'"
FECHAB="(()=>{const c=document.querySelectorAll('.wz-top .wz-stat');const v=c[1].querySelector('.wz-v');const m={enero:'ene.',febrero:'feb.',marzo:'mar.',abril:'abr.',mayo:'may.',junio:'jun.',julio:'jul.',agosto:'ago.',septiembre:'sep.',octubre:'oct.',noviembre:'nov.',diciembre:'dic.'};v.textContent=v.textContent.replace(/^(\\S+) de (\\d+)$/,(a,b,y)=>(m[b]||b)+' '+y);const n=document.querySelectorAll('.wz-rows > *').length||2;const h=document.createElement('p');h.className='wz-h';h.textContent=n+' deudas';c[0].appendChild(h)})()"
POP7={'id':'g3','onb':False,'name':'Popular','type':'loan','balance':25000000,'apr':22,'min':30000,'due':20,'ins':0}
GRAN={'id':'g4','onb':False,'name':'Popular','type':'loan','balance':250000000,'apr':22,'min':4500000,'due':20,'ins':0}
FOTOS=[('L7','Límite sin arreglar: «Lo de más» de 7 cifras a 320 px (se parte)',[POP7],1030000,'es','light',320),
       ('M8','Límite sin arreglar: monto de 8 cifras a 320 px (queda más cerca del borde)',[GRAN],12345678,'es','light',320),
       ('ONB','Con «Faltan de anotar»: la línea chica gris debajo de «Empezás por»',CASOS['bienvcuo'][0],150000,'es','light',390)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ['CHROME'])
    for tag,tit,des,bud,lang,theme,w in FOTOS:
      ctx=await b.new_context(viewport={'width':w,'height':1400},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,service_workers='block',reduced_motion='reduce')
      pg=await ctx.new_page();await pg.goto(APP);await pg.wait_for_timeout(300)
      await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",{**BASE,'lang':lang,'theme':theme,'debts':des,'budget':bud})
      await pg.evaluate(STEP5);await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&/Más abajo|Logro nuevo/i.test(t)&&t.length<80){if(getComputedStyle(e).position==='fixed')e.style.display='none'}})}")
      await pg.evaluate(BANNER,tit);await pg.wait_for_timeout(300)
      h=await pg.evaluate("()=>Math.ceil(document.querySelector('.wiz [data-action=wiz-finish]').getBoundingClientRect().bottom+window.scrollY+40)")
      await pg.screenshot(path=f'fotos-p24/{tag}.png',clip={'x':0,'y':0,'width':w,'height':h},full_page=True);await ctx.close()
    await b.close()
asyncio.run(main())
