# Maquetas de la segunda tanda (2 nov, respuestas de Wilmer 21:47Z). Solo CSS y texto inyectados en una copia; app/index.html no se toca.
import asyncio, json, os, sys
from playwright.async_api import async_playwright
S=sys.argv[1]; APP='file://'+S+'/app/index.html'; OUT=S+'/shots3'; os.makedirs(OUT,exist_ok=True)
HIDE="nav.tabs{display:none!important}"
ROT=".eyebrow,.ach-g,.stk-meta,.tl-n small{text-transform:none!important;letter-spacing:normal!important}"
CEN=".card .big{margin:7px 0 10px}.focus-card .eyebrow{margin-bottom:3px}.focus-card .big{margin:3px 0 5px}.cajita .num+.sub{margin-top:7px}.dcar-amt{margin:3px 0 5px}"
RIT="#jarHero{margin-bottom:18px}.doors.pf-doors{margin-top:18px}"
ROT15=".eyebrow,.ach-g,.stk-meta,.tl-n small{text-transform:none!important;letter-spacing:0!important;font-size:.9375rem!important;font-weight:600!important}"  # la de la primera página
SINB=".cajitas.papel{gap:0 16px}.cajitas.papel .cajita{background:transparent!important;border:0!important;border-top:1px solid var(--hair)!important;border-radius:0!important;padding:12px 0 4px!important;min-height:0}.cajitas.papel .cajita>.chev{right:0!important;top:9px!important}"  # cajas dentro de tarjetas sin caja: raya arriba, como la skill
SINBO=".cajitas.papel .cajita{border-color:transparent!important}"  # la otra salida de la skill: fondo apagado sin borde
CSS={'base':'','sinbox':SINB,'sinborde':SINBO,'rotulos':ROT,'rotulos15':ROT15,'centrar':CEN,'ritmo':RIT,'juntos':ROT+CEN+RIT}
# números con contexto: el mismo cálculo del tarrito (capital de los pagos anotados ÷ la hora de trabajo)
CTX=r"""(v)=>{const hr=hourly();if(!(hr>0))return null;const P=S.payments.reduce((a,x)=>a+principalOf(x),0),down=Math.floor(P/hr);
 const bal=S.debts.reduce((a,d)=>a+Math.max(0,d.balance),0),th=bal/hr;
 const c=document.querySelector('#hoursCard');const out={down,th:Math.round(th),meses:th/173,P};
 if(c&&v!=='deudas'){c.querySelectorAll('.sub,.mk').forEach(e=>e.remove());const n=c.querySelector('.num');
  let h='';
  if(v==='A')h=`<span class="sub mk">${down} h menos desde que empezaste</span>`;
  if(v==='B')h=`<span class="sub mk">unos ${Math.round(th/173)} meses de trabajo</span>`;
  if(v==='C'){const now=new Date(),pts=[];for(let k=5;k>=0;k--){const e=new Date(now.getFullYear(),now.getMonth()-k+1,0);const iso=e.toISOString().slice(0,10);const after=S.payments.filter(x=>x.date>iso).reduce((a,x)=>a+principalOf(x),0);pts.push((bal+after)/hr)}
   out.pts=pts.map(Math.round);const mx=Math.max(...pts),mn=Math.min(...pts),W=120,H=26,sp=(mx-mn)||1;const xy=pts.map((y,i)=>[i*W/(pts.length-1),2+(H-4)*(mx-y)/sp]);
   const mon=new Date(now.getFullYear(),now.getMonth()-5,1).toLocaleDateString('es-CR',{month:'long'});
   h=`<svg class="mk" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="display:block;margin-top:8px;overflow:visible" aria-hidden="true"><polyline points="${xy.map(p=>p.join(',')).join(' ')}" fill="none" stroke="var(--green)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${xy[5][0]}" cy="${xy[5][1]}" r="3" fill="var(--green)"/></svg><span class="sub mk" style="margin-top:4px">${Math.floor((P-S.payments.filter(x=>x.date<=new Date(now.getFullYear(),now.getMonth()-5,0).toISOString().slice(0,10)).reduce((a,x)=>a+principalOf(x),0))/hr)} h menos desde ${mon}</span>`;}
  n.insertAdjacentHTML('afterend',h);}
 const tc=document.querySelector('#totalCard .money');if(tc&&(v==='deudas'))tc.textContent=`En ${S.debts.length} deudas. Ya le bajaste ${money(P)}.`;
 const jar=document.querySelector('#jarHero');out.jar=jar?jar.textContent.trim().slice(0,12):null;
 return out}"""
JOBS=[]
for v in CSS:
  for t in range(4): JOBS.append((v,t,'light',440))
for v in ('base','juntos'):
  for t in range(4): JOBS.append((v,t,'dark',440))
for v in ('A','B','C'):
  JOBS+= [('ctx'+v,0,'light',440),('ctx'+v,0,'dark',440),('ctx'+v,0,'light',320)]
JOBS+=[('sinborde',2,'light',440),('sinborde',3,'light',440),('sinborde',3,'dark',440)]
JOBS+=[('sinbox',2,'light',440),('sinbox',3,'light',440),('sinbox',2,'dark',440),('sinbox',3,'dark',440),('sinbox',3,'light',320)]
JOBS+=[('ctxdeudas',1,'light',440),('ctxdeudas',1,'dark',440),('base',0,'light',320),('base',0,'dark',440),('base',1,'light',440)]
JOBS=list(dict.fromkeys(JOBS))
if os.environ.get('SOLO'): JOBS=[j for j in JOBS if j[0] in os.environ['SOLO'].split(',')]
async def main():
  info={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    groups={}
    for j in JOBS: groups.setdefault((j[2],j[3]),[]).append(j)
    for (theme,w),js in groups.items():
      c=await b.new_context(viewport={'width':w,'height':956},device_scale_factor=2,color_scheme=theme); pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda x:errs.append(str(x)))
      await pg.goto(APP); await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{const s=sample();s.theme='auto';localStorage.setItem(KEY,JSON.stringify(s));}")
      for v,t,_,_ in js:
        await pg.reload(); await pg.wait_for_timeout(1400)
        await pg.evaluate("i=>document.querySelectorAll('#nav button')[i].click()",t); await pg.wait_for_timeout(4500 if t==3 else 1600)
        css=CSS.get(v,'')
        await pg.evaluate("([c])=>{let s=document.getElementById('mk');if(!s){s=document.createElement('style');s.id='mk';document.head.appendChild(s)}s.textContent=c;document.querySelectorAll('.toast').forEach(x=>x.classList.remove('show'))}",[HIDE+css])
        if v.startswith('ctx'): info[f'{v}-{t}-{theme}-{w}']=await pg.evaluate(CTX,v[3:])
        await pg.wait_for_timeout(300)
        sw=await pg.evaluate("document.documentElement.scrollWidth")
        if sw>w: info[f'DESBORDE {v}-{t}-{theme}-{w}']=sw
        await pg.screenshot(path=f'{OUT}/{v}-tab{t}-{theme}-{w}.png',full_page=True)
      info[f'errores {theme} {w}']=errs; await c.close()
    await b.close()
  print(json.dumps(info,ensure_ascii=False,default=str))
asyncio.run(main())
