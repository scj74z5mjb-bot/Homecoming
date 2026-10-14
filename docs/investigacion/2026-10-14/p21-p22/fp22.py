import asyncio,os,sys
sys.argv=['x',os.path.abspath('p7601'),'/tmp/xx22']
src=open('rev/tools/p5rev.py').read().split('async def main')[0]
exec(src)
BANNER=open('fp21.py').read().split('BANNER="""')[1].split('"""')[0]
APILA="document.querySelector('.wz-top').style.gridTemplateColumns='1fr'"
FECHAB="(()=>{const c=document.querySelectorAll('.wz-top .wz-stat');const v=c[1].querySelector('.wz-v');const m={enero:'ene.',febrero:'feb.',marzo:'mar.',abril:'abr.',mayo:'may.',junio:'jun.',julio:'jul.',agosto:'ago.',septiembre:'sep.',octubre:'oct.',noviembre:'nov.',diciembre:'dic.'};v.textContent=v.textContent.replace(/^(\\S+) de (\\d+)$/,(a,b,y)=>(m[b]||b)+' '+y);const n=document.querySelectorAll('.wz-rows > *').length||2;const h=document.createElement('p');h.className='wz-h';h.textContent=n+' deudas';c[0].appendChild(h)})()"
FOTOS=[('A','A · una debajo de la otra (solo cambia el CSS)',APILA),('B','B · lado a lado, con fecha corta y «2 deudas» abajo del monto (texto nuevo)',FECHAB),('C','C · como está hoy (la de la izquierda queda con hueco abajo)',None)]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ['CHROME'])
    for tag,tit,js in FOTOS:
      ctx=await b.new_context(viewport={'width':320,'height':1400},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,service_workers='block',reduced_motion='reduce')
      pg=await ctx.new_page();await pg.goto(APP);await pg.wait_for_timeout(300)
      B1={**fecha(1),'balance':660000,'min':30000};T1={**TAR,'balance':60000,'apr':0,'min':30000};des,den,bud=[B1,T1],[B1,T1],60000
      await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",{**BASE,'lang':'es','theme':'light','debts':des,'budget':bud})
      await pg.evaluate(STEP5);await pg.wait_for_timeout(600)
      if js: await pg.evaluate(js)
      await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&/Más abajo|Logro nuevo/i.test(t)&&t.length<80){const r=e.getBoundingClientRect();if(getComputedStyle(e).position==='fixed')e.style.display='none'}})}")
      await pg.evaluate(BANNER,'Letra '+tit);await pg.wait_for_timeout(300)
      h=await pg.evaluate("()=>Math.ceil(document.querySelector('.wiz [data-action=wiz-finish]').getBoundingClientRect().bottom+window.scrollY+40)");await pg.screenshot(path=f'fotos-p22/{tag}.png',clip={'x':0,'y':0,'width':320,'height':h},full_page=True);await ctx.close()
    await b.close()
asyncio.run(main())
