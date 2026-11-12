import asyncio,os,sys,json
sys.argv=['x',os.path.abspath('p7601'),'/tmp/xx25']
src=open('rev/tools/p5rev.py').read().split('async def main')[0]
exec(src)
BANNER=r"""([q,o])=>{const d=document.createElement('div');d.id='bn';d.style.cssText='position:fixed;left:0;right:0;top:0;z-index:99999;background:#304DB5;color:#fff;font:600 14px/1.3 system-ui,sans-serif;padding:10px 16px 12px;box-sizing:border-box';
 const a=document.createElement('div');a.textContent=q;a.style.cssText='opacity:.85;margin-bottom:4px';const b=document.createElement('div');b.textContent=o;b.style.cssText='font-weight:800;font-size:16px';d.append(a,b);document.body.appendChild(d);document.body.style.paddingTop=(d.getBoundingClientRect().height+24)+'px';}"""
FIT=r"""(sels)=>{const ok=el=>{const rg=document.createRange();rg.selectNodeContents(el);const rs=[...rg.getClientRects()].filter(r=>r.width>0);const tops=new Set(rs.map(r=>Math.round(r.top)));const box=el.closest('.wz-card,.receipt');const cr=box.getBoundingClientRect(),cs=getComputedStyle(box);const right=Math.max(...rs.map(r=>r.right));return tops.size===1&&right<=cr.right-parseFloat(cs.paddingRight)-parseFloat(cs.borderRightWidth)+0.3;};
 const els=sels.flatMap(s=>[...document.querySelectorAll(s)]);let fs=parseFloat(getComputedStyle(els[0]).fontSize);const f0=fs;while(els.some(e=>!ok(e))&&fs>12){fs-=0.5;els.forEach(e=>e.style.fontSize=fs+'px');}return [f0,fs,els.every(ok)];}"""
NODIV="()=>{const s=[...document.querySelectorAll('.wiz .receipt .rc-row')].find(r=>r.querySelector('[data-action=wiz-more5]')).querySelector('span');s.style.whiteSpace='nowrap';}"
ABAJO="()=>{const r=[...document.querySelectorAll('.wiz .receipt .rc-row')].find(r=>r.querySelector('[data-action=wiz-more5]'));const s=r.querySelector('span'),bt=r.querySelector('button');const w=document.createElement('div');w.style.cssText='display:flex;flex-direction:column;align-items:flex-start;gap:6px;margin-right:auto';r.insertBefore(w,s);w.append(s,bt);bt.style.margin='0';}"
DOS="()=>{document.querySelector('.wz-top .wz-stat .wz-h').textContent='2 deudas'}"
PAGOS="()=>{document.querySelector('.wz-top .wz-stat .wz-h').textContent='3 pagos'}"
SET=r"""()=>{const w=document.createTreeWalker(document.querySelector('.wiz'),NodeFilter.SHOW_TEXT);let n,c=0;while(n=w.nextNode()){const t=n.nodeValue.replace(/\bsep\./g,'set.').replace(/septiembre/g,'setiembre');if(t!==n.nodeValue){n.nodeValue=t;c++}}return c}"""
FILA="()=>{const r=[...document.querySelectorAll('.wiz .receipt .rc-row')].find(r=>r.querySelector('[data-action=wiz-more5]'));r.querySelector('button').remove();const st=r.querySelector('strong');const w=document.createElement('span');w.style.cssText='margin-left:auto;display:flex;align-items:center;gap:8px;white-space:nowrap';r.insertBefore(w,st);w.appendChild(st);const c=document.createElement('span');c.textContent='›';c.style.cssText='color:var(--muted);font-size:20px';w.appendChild(c);r.style.cursor='pointer';}"
APILA="()=>{document.querySelector('.wz-top').style.gridTemplateColumns='1fr'}"
POP7={'id':'g3','onb':False,'name':'Popular','type':'loan','balance':25000000,'apr':22,'min':30000,'due':20,'ins':0}
G9={'id':'g9','onb':False,'name':'Popular','type':'loan','balance':2500000000,'apr':22,'min':50000000,'due':20,'ins':0}
Q1='¿Qué cuenta «N deudas»?'
Q2='¿Cómo escribimos el noveno mes?'
Q3='¿Qué hacemos cuando «Lo de más» no cabe?'
Q4='¿Qué hacemos cuando el monto de «Al mes» no cabe?'
B1,BC,BV=CASOS['bienvcuo'][0],CASOS['sept'][0],None
FOTOS=[
 ('p23-A',Q1,'A · Toda deuda con saldo y «Faltan de anotar» como una, como hoy (3)',B1,150000,390,[]),
 ('p23-B',Q1,'B · Sin contar «Faltan de anotar» (2)',B1,150000,390,[DOS]),
 ('p23-C',Q1,'C · Decir «pagos» en vez de «deudas» (3 pagos)',B1,150000,390,[PAGOS]),
 ('p24-A',Q2,'A · «set.» y «setiembre» en toda la app',BC,30000,390,[SET]),
 ('p24-B',Q2,'B · «sep.» y «septiembre», como hoy',BC,30000,390,[]),
 ('p25-A',Q3,'A · «Lo de más» en un renglón; los montos de esa caja más chicos',[POP7],1030000,320,[NODIV,('fit',['.wiz .receipt:has([data-action=wiz-more5]) strong'])]),
 ('p25-B',Q3,'B · «Cambiar» baja, debajo de «Lo de más»',[POP7],1030000,320,[ABAJO]),
 ('p25-D',Q3,'D · Siempre sin el botón «Cambiar»: se toca toda la fila (con ›)',[POP7],1030000,320,[NODIV,FILA]),
 ('p25-C',Q3,'C · Como hoy: «Lo de más» se parte en dos renglones',[POP7],1030000,320,[]),
 ('p26-A',Q4,'A · Los dos números de arriba más chicos, iguales en las dos cajas',[G9],100000000,320,[('fit',['.wz-top .wz-v'])]),
 ('p26-B',Q4,'B · Cuando no cabe, una caja debajo de la otra',[G9],100000000,320,[APILA]),
 ('p26-C',Q4,'C · Como hoy: el monto pasa el borde de la caja',[G9],100000000,320,[]),
]
async def main():
  res={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ['CHROME'])
    SOLO=os.environ.get('SOLO')
    for tag,q,o,des,bud,w,mods in FOTOS:
      if SOLO and tag!=SOLO: continue
      ctx=await b.new_context(viewport={'width':w,'height':1400},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=UA,service_workers='block',reduced_motion='reduce')
      pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(APP);await pg.wait_for_timeout(300)
      await pg.evaluate("(s)=>{S=s;save();applyTheme();tab='debts';render()}",{**BASE,'lang':'es','theme':'light','debts':des,'budget':bud})
      await pg.evaluate(STEP5);await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{[...document.querySelectorAll('body *')].forEach(e=>{const t=(e.innerText||'');if(e.children.length<=2&&/Más abajo|Logro nuevo/i.test(t)&&t.length<80){if(getComputedStyle(e).position==='fixed')e.style.display='none'}})}")
      out=[]
      for m in mods:
        if isinstance(m,tuple): out.append(await pg.evaluate(FIT,m[1]))
        else: out.append(await pg.evaluate(m))
      top=await pg.evaluate("()=>[...document.querySelectorAll('.wz-top .wz-stat')].map(c=>[...c.children].map(k=>k.textContent).join(' | '))")
      await pg.evaluate(BANNER,[q,o]);await pg.wait_for_timeout(300)
      h=await pg.evaluate("()=>Math.ceil(document.querySelector('.wiz [data-action=wiz-finish]').getBoundingClientRect().bottom+window.scrollY+32)")
      await pg.screenshot(path=f'fotos-p25/{tag}.png',clip={'x':0,'y':0,'width':w,'height':h},full_page=True)
      res[tag]={'mods':out,'top':top,'errs':errs};await ctx.close()
    await b.close()
  print(json.dumps(res,ensure_ascii=False,indent=0))
asyncio.run(main())
