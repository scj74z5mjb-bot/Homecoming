# Maquetas de tarjetas apiladas en Hoy (P068). Usa la app real de beta-prueba v7.87 y sus estilos; solo reemplaza la tarjeta «Tu próximo pago».
# El arte es el que ya está en la app (no se dibuja nada). Fotos a 440x956, DPR 3, día y noche.
import asyncio, os, base64, json, sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('app/index.html'); OUT=os.environ.get('OUT','pila'); os.makedirs(OUT,exist_ok=True)
def uri(k,v): return 'data:image/webp;base64,'+base64.b64encode(open(f'art/{k}-{v}.webp','rb').read()).decode()
import os
W=os.environ.get('WEAVE') in ('1','2','3','4','5','6','7','8'); W2=os.environ.get('WEAVE') in ('2','3','4','5','6','7','8')
R2=[('r2_t1','Tarjeta BAC','₡140,000','5','50% 47%'),('r2_t2','Tarjeta BAC','₡140,000','5','50% 47%'),('r2_t3','Tarjeta BAC','₡140,000','5','50% 47%'),('r2_t4','Tarjeta BAC','₡140,000','5','50% 47%'),
 ('r2_p1','Préstamo Popular','₡165,000','15','50% 47%'),('r2_p2','Préstamo Popular','₡165,000','15','50% 47%'),('r2_p3','Préstamo Popular','₡165,000','15','50% 47%'),('r2_p4','Préstamo Popular','₡165,000','15','50% 47%'),
 ('w_cuotas','Licuadora a cuotas','₡18,000','10','50% 60%'),('r2_c2','Tele a cuotas','₡18,000','10','50% 47%'),('r2_c3','Refri a cuotas','₡18,000','10','50% 47%'),('r2_c4','Compu a cuotas','₡18,000','10','50% 47%')]
R3=[('r3_t5','Tarjeta BAC','₡140,000','5','50% 62%'),('r3_t6','Tarjeta BAC','₡140,000','5','50% 60%'),('r3_t7','Tarjeta BAC','₡140,000','5','50% 64%'),('r3_t8','Tarjeta BAC','₡140,000','5','50% 66%'),('r3_t9','Tarjeta BAC','₡140,000','5','50% 66%'),('r3_p5','Préstamo Popular','₡165,000','15','50% 55%')]
R4=[('r4_t9b','Tarjeta BAC','₡140,000','5','50% 80%'),('r4_p6','Préstamo Popular','₡165,000','15','50% 50%'),('r4_p7','Préstamo Popular','₡165,000','15','50% 50%'),('r4_p8','Préstamo Popular','₡165,000','15','50% 52%')]
if os.environ.get('WEAVE')=='3': R2=R3
R5=[('r5_g2','Préstamo Popular','₡165,000','15','50% 38%'),('r5_h2','Préstamo Popular','₡165,000','15','50% 28%'),('r5_i2','Préstamo Popular','₡165,000','15','50% 46%')]
if os.environ.get('WEAVE')=='4': R2=R4
if os.environ.get('WEAVE')=='5': R2=R5
R6=[('r6_g3','Préstamo Popular','₡165,000','15','50% 38%'),('r6_h3','Préstamo Popular','₡165,000','15','50% 50%')]  # ronda 6: G sin rueditas, H solo acera
if os.environ.get('WEAVE')=='6': R2=R6
R7=[('r7_j','Préstamo Popular','₡165,000','15','50% 50%'),('r7_k','Préstamo Popular','₡165,000','15','50% 50%'),('r7_l','Préstamo Popular','₡165,000','15','50% 52%')]  # ronda 7: casas con las fotos de Wil
if os.environ.get('WEAVE')=='7': R2=R7
R8=[('n_t3','Tarjeta BAC','₡140,000','5','50% 56%'),('n_t5','Tarjeta BAC','₡140,000','5','50% 45%'),('n_t6','Tarjeta BAC','₡140,000','5','50% 60%'),('n_t7','Tarjeta BAC','₡140,000','5','50% 64%'),('n_t8','Tarjeta BAC','₡140,000','5','50% 30%'),('n_t9b','Tarjeta BAC','₡140,000','5','50% 80%'),
 ('n_p2','Préstamo Popular','₡165,000','15','50% 70%'),('n_p3','Préstamo Popular','₡165,000','15','50% 75%'),('n_p4','Préstamo Popular','₡165,000','15','50% 72%'),('n_j','Préstamo Popular','₡165,000','15','50% 50%'),('n_k2','Préstamo Popular','₡165,000','15','50% 50%'),('n_l2','Préstamo Popular','₡165,000','15','50% 52%'),
 ('n_cuotas','Licuadora a cuotas','₡18,000','10','50% 60%'),('n_c2','Tele a cuotas','₡18,000','10','50% 62%'),('n_c3','Refri a cuotas','₡18,000','10','50% 52%'),('n_c4','Compu a cuotas','₡18,000','10','50% 75%')]  # noche de los 16 elegidos (recortes de la página)
if os.environ.get('WEAVE')=='8': R2=R8
POS={'r2_t1':'50% 72%','r2_t2':'50% 75%','r2_t3':'50% 78%','r2_t4':'50% 70%','r2_p1':'50% 55%','r2_p2':'50% 70%','r2_p3':'50% 75%','r2_p4':'50% 72%','r2_c2':'50% 62%','r2_c3':'50% 52%','r2_c4':'50% 75%'}  # recortes usados en la página del 2 nov
POS.update(dict(x.split('=') for x in os.environ.get('POS','').split(',') if '=' in x))
PAY=[('Tarjeta BAC','₡140,000','5','w_tarjeta','50% 66%'),('Préstamo Popular','₡165,000','15','w_prestamo','50% 52%'),('Carro','₡215,000','20','w_prestamo','50% 52%'),('Licuadora a cuotas','₡18,000','10','w_cuotas','50% 60%')] if W else [('Tarjeta BAC','₡140,000','5','cards','50% 42%'),('Préstamo Popular','₡165,000','15','house','50% 48%'),('Carro','₡215,000','20','key','50% 40%')]
CSS='''
.mk-wrap{position:relative;margin:0 0 20px}
.mk-wrap .focus-card{margin:0;position:relative;z-index:3}
.mk-band{position:relative;height:118px;overflow:hidden;margin:-20px -22px 4px;border-radius:19px 19px 0 0}
.mk-band img{width:100%;height:100%;object-fit:cover;display:block}
.mk-band:after{content:"";position:absolute;inset:0;background:linear-gradient(to bottom,transparent 55%,var(--accent-soft) 98%)}
.focus-card.mk-pad{padding:20px 22px}
/* A: bordes que asoman */
.mk-edge{position:absolute;height:60px;bottom:0;border-radius:20px;background:var(--accent-soft);border:1px solid var(--cta)}
.mk-edge.e1{left:12px;right:12px;bottom:-9px;z-index:2;filter:brightness(.97)}
.mk-edge.e2{left:24px;right:24px;bottom:-18px;z-index:1;filter:brightness(.94)}
:root[data-theme=dark] .mk-edge.e1,.dk .mk-edge.e1{filter:brightness(.88)} .dk .mk-edge.e2{filter:brightness(.78)}
.mk-A{margin-bottom:38px}
/* B: las que siguen asoman con su nombre */
.mk-peek{position:relative;display:flex;align-items:center;gap:12px;background:var(--accent-soft);border:1px solid var(--cta);border-radius:0 0 20px 20px;border-top:0;margin:-20px 10px 0;padding:30px 16px 12px;font-size:.9375rem}
.mk-peek.p1{z-index:2;filter:brightness(.97)} .mk-peek.p2{z-index:1;margin:-20px 20px 0;filter:brightness(.94)}
.dk .mk-peek.p1{filter:brightness(.9)} .dk .mk-peek.p2{filter:brightness(.8)}
.mk-peek img{width:38px;height:38px;border-radius:10px;object-fit:cover;background:var(--card)}
.mk-peek .n{flex:1;color:var(--text)} .mk-peek .n small{display:block;color:var(--muted);font-size:.8125rem}
.mk-peek .a{font-variant-numeric:tabular-nums;font-weight:600;color:var(--text)}
/* C: abanico */
.mk-fan{position:absolute;inset:0;border-radius:20px;background:var(--accent-soft);border:1px solid var(--cta)}
.mk-fan.f1{transform:rotate(-3.2deg) translate(-4px,6px);z-index:2;filter:brightness(.96)}
.mk-fan.f2{transform:rotate(2.6deg) translate(5px,10px);z-index:1;filter:brightness(.92)}
.dk .mk-fan.f1{filter:brightness(.88)} .dk .mk-fan.f2{filter:brightness(.78)}
.mk-C{margin:8px 4px 30px}
/* cuadros del pago (A) */
.mk-go{transform:translate(-112%,-10px) rotate(-7deg);transition:none}
.mk-half{transform:translate(36%,-10px) rotate(5deg);box-shadow:0 10px 30px rgba(0,0,0,.18)}
.mk-rise{transform:scale(.97) translateY(5px)}
.mk-ok{position:absolute;left:18px;top:18px;background:var(--card);color:var(--cta);border:1px solid var(--cta);border-radius:999px;padding:4px 12px;font-weight:700;font-size:.875rem;z-index:5}
'''
def card(i,dark,extra_cls='',ok=False,door=True,n=3):
  name,amt,day,k,pos=PAY[i]
  d=f'<button class="door"><span>Ver los {n} pagos del mes</span><span class="chev">›</span></button>' if door else ''
  return f'''<div class="focus-card mk-pad {extra_cls}">{'<span class="mk-ok">Pagado ✓</span>' if ok else ''}<div class="mk-band"><img src="{uri(k,'night' if dark else 'day')}" style="object-position:{pos}"></div><div class="eyebrow">Tu próximo pago</div><div class="big">{amt}</div><p class="linea">{name}<br>Toca pagar el {day}.</p>{'' if ok else '<button class="btn wide apricot">Ya pagué</button>'}{'' if ok else d}</div>'''
def done(dark):
  return f'''<div class="focus-card mk-pad"><div class="mk-band" style="height:128px"><img src="{uri('sunrise','night' if dark else 'day')}" style="object-position:50% 46%"></div><div class="eyebrow">Tu próximo pago</div><div class="focus-title">Todo lo de este mes está pagado</div><p class="focus-body">₡520,000 en total. Nada más que hacer hasta tu día de pago, el 24.</p><button class="door"><span>Ver los 3 pagos del mes</span><span class="chev">›</span></button></div>'''
def A(dk,first=0,left=2,top_cls='',ok=False,n=3):
  e=''.join(f'<div class="mk-edge e{j+1}"></div>' for j in range(left))
  return f'<div class="mk-wrap mk-A" style="margin-bottom:{20+9*left}px">{e}{card(first,dk,top_cls,ok,n=n)}</div>'
def B(dk):
  thumbs=''.join(f'<div class="mk-peek p{j}"><img src="{uri(PAY[j][3],"night" if dk else "day")}" style="object-position:{PAY[j][4]}"><div class="n">{PAY[j][0]}<small>Toca pagar el {PAY[j][2]}.</small></div><div class="a">{PAY[j][1]}</div></div>' for j in (1,2))
  return f'<div class="mk-wrap">{card(0,dk)}{thumbs}</div>'
def C(dk): return f'<div class="mk-wrap mk-C"><div class="mk-fan f2"></div><div class="mk-fan f1"></div>{card(0,dk)}</div>'
def PAYF(dk,step):
  if step==1: # la de arriba se va de lado, la siguiente sube
    return f'<div class="mk-wrap" style="margin-bottom:29px"><div class="mk-edge e1"></div><div style="position:relative;z-index:2">{card(1,dk,"mk-rise")}</div><div style="position:absolute;inset:0;z-index:4">{card(0,dk,"mk-half",ok=True)}</div></div>'
  if step==2: return A(dk,1,1)
SCW={'W-tarjeta':lambda dk:A(dk,0,2),'W-prestamo':lambda dk:A(dk,1,1),'W-cuotas':lambda dk:A(dk,3,0,n=4),'W-pago-1':lambda dk:PAYF(dk,1)}
if W2:
  PAY=[(n,a,d,k,POS.get(k,p)) for k,n,a,d,p in R2]
  SCW={k:(lambda i:(lambda dk:A(dk,i,2,n=4)))(i) for i,(k,*_) in enumerate(R2)}
SC={'A':lambda dk:A(dk),'B':B,'C':C,'A-pago-1':lambda dk:PAYF(dk,1),'A-pago-2':lambda dk:PAYF(dk,2),'A-todo-pagado':lambda dk:'<div class="mk-wrap">'+done(dk)+'</div>'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); rep={}
    for theme in (['dark'] if os.environ.get('NOCHE') else ['light'] if W else ['light','dark']):  # NOCHE=1: solo la foto de noche
      c=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,color_scheme=theme)
      pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{const s=sample();s.theme='auto';localStorage.setItem(KEY,JSON.stringify(s));}")
      for name,fn in (SCW if W else SC).items():
        await pg.reload(); await pg.wait_for_timeout(1400)
        await pg.evaluate("()=>{document.querySelectorAll('.toast,#toast').forEach(e=>e.remove())}")
        html=fn(theme=='dark')
        r=await pg.evaluate("""([css,html,dk])=>{let st=document.getElementById('mkcss');if(!st){st=document.createElement('style');st.id='mkcss';document.head.appendChild(st)}st.textContent=css;
          if(dk)document.body.classList.add('dk');const f=document.querySelector('#view .focus-card');const w=document.createElement('div');w.innerHTML=html;f.replaceWith(w.firstElementChild);
          const out=[...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>440.5||r.left<-0.5)&&!e.closest('.mk-go,.mk-half')}).map(e=>e.className).slice(0,5);
          const t=document.querySelector('.mk-wrap').getBoundingClientRect();return {out,top:t.top,h:t.height}}""",[CSS,html,theme=='dark'])
        await pg.wait_for_timeout(250)
        await pg.screenshot(path=f'{OUT}/{name}-{"noche" if theme=="dark" else "dia"}.png')
        rep[f'{name}-{theme}']=r
      rep['errores-'+theme]=errs
      await c.close()
    await b.close(); print(json.dumps(rep,ensure_ascii=False,indent=0))
asyncio.run(main())
