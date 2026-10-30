# Maquetas exploratorias de Progreso (P051). Inyecta HTML en la app real (beta-prueba v7.80.2). Solo fotos.
import asyncio, os, json, sys, math
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('app.html'); OUT='fotos'; os.makedirs(OUT,exist_ok=True)
CL={'g':('#0E9A7C','#16997B'),'o':('#DC6E36','#D66A33'),'b':('#304DB5','#7D97F0'),'v':('#9B4F96','#C27BBC'),'d':('#B98510','#C99A2A')}
def KCSS(dark): return ':root{'+''.join(f'--d{k}:{v[1 if dark else 0]};' for k,v in CL.items())+'}'
# (nombre, color, mes corto, mes largo, % pagado de esa deuda)
HOY=[('Tarjeta BAC','g','feb. 2027','febrero 2027',27),('Préstamo Popular','o','feb. 2029','febrero 2029',2),('Carro','b','feb. 2030','febrero 2030',1)]
DESP=[('Préstamo Popular','o','feb. 2029','febrero 2029',10),('Carro','b','feb. 2030','febrero 2030',3)]; FUE=[('Tarjeta BAC','g','feb. 2027')]
CINCO=[('Tarjeta','g','ene. 2027','enero 2027',41),('Microcrédito','o','abr. 2027','abril 2027',12),('Asociación','v','nov. 2027','noviembre 2027',6),('Carro','d','ago. 2028','agosto 2028',3),('Hipoteca','b','mar. 2032','marzo 2032',1)]
CSS='''.mk-dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:var(--c);margin-right:10px;vertical-align:1px;flex:none}
.mk-bar{display:block;height:10px;border-radius:999px;background:var(--hair);overflow:hidden;margin:12px 0 6px}.mk-bar i{display:block;height:100%;border-radius:999px;background:var(--c)}
.mk-row{display:flex;align-items:center;padding:14px 0;border-top:1px solid var(--hair);font-size:1.0625rem}.mk-row .n{flex:1}.mk-row .d{font-weight:700;font-variant-numeric:tabular-nums}
.mk-name{font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:1.75rem;line-height:1.15;display:flex;align-items:center;margin:4px 0 8px}
.mk-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px}.mk-count{font-size:.875rem;color:var(--muted);font-weight:600;white-space:nowrap}
.mk-bub{position:relative;height:300px;margin-top:6px}.mk-b{position:absolute;border-radius:50%;display:grid;place-items:center;text-align:center;background:var(--card)}
.mk-b svg{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg)}.mk-b .t{position:relative;padding:0 14%;line-height:1.2}
.mk-b .t b{display:block}.mk-b .t small{display:block;color:var(--muted);font-size:.8125rem;margin-top:3px}
.mk-path{position:relative;margin:10px 0 0 6px;padding-left:34px}.mk-path:before{content:"";position:absolute;left:11px;top:8px;bottom:10px;width:3px;border-radius:3px;background:var(--hair)}
.mk-st{position:relative;padding:2px 0 0}.mk-st .p{position:absolute;left:-34px;top:2px;width:25px;height:25px;border-radius:50%;background:var(--card);border:3px solid var(--c);box-sizing:border-box}
.mk-st .p.f{background:var(--c)}.mk-st .w{font-size:.8125rem;color:var(--muted);font-weight:600;letter-spacing:.02em}.mk-st .x{font-size:1.0625rem;margin-top:1px}.mk-st .x b{font-weight:700}
.mk-gap{color:var(--muted);font-size:.8125rem;font-style:italic;padding-left:2px}
.mk-tag{display:inline-block;font-size:.75rem;font-weight:700;border-radius:999px;padding:2px 9px;background:var(--c);color:#fff;margin-left:8px;vertical-align:2px}
.cajita.mk-big{grid-column:1/-1}.cajita .mk-sello{display:inline-block;margin-top:6px;font-size:.8125rem;font-weight:700;color:var(--green);border:2px solid var(--green);border-radius:8px;padding:1px 8px;transform:rotate(-4deg)}
.mk-ban{position:fixed;left:0;right:0;top:0;z-index:99;background:#304DB5;color:#fff;font:600 15px/1.3 -apple-system,system-ui,sans-serif;padding:12px 18px 10px}.mk-ban small{display:block;font-weight:400;opacity:.85;font-size:12px;margin-top:2px}
#toast,.tour,.tour-hole,.tour-block{display:none!important}
'''
def dot(c): return f'<i class="mk-dot" style="--c:var(--d{c})"></i>'
def bar(p,c): return f'<span class="mk-bar" style="--c:var(--d{c})"><i style="width:{max(p,2)}%"></i></span>'
# ---- A: lo aprobado (1A) ----
def A(L,fue=()):
  n,c,ms,ml,p=L[0]
  rows=''.join(f'<div class="mk-row"><span class="n">{dot(c2)}{n2}</span><span class="d">{ms2}</span></div>' for n2,c2,ms2,ml2,p2 in L[1:])
  rows+=''.join(f'<div class="mk-row" style="color:var(--muted)"><span class="n">{dot(c2)}{n2} · ya se fue</span><span class="d">✓ {ms2}</span></div>' for n2,c2,ms2 in fue)
  return f'<section class="card mk" id="mk"><div class="eyebrow">En qué orden se van</div><p class="money" style="margin:10px 0 0">La próxima</p><div class="mk-name">{dot(c)}{n}</div><p class="body" style="margin:0 0 14px">Se va en {ml}, si seguís así.</p>{rows}</section>'
# ---- B: burbujas (tamaño = orden, no monto) ----
def ring(p,c,w):
  r=50-w/2; C=2*math.pi*r
  return f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="{r}" fill="none" stroke="var(--hair)" stroke-width="{w}"/><circle cx="50" cy="50" r="{r}" fill="none" stroke="var(--d{c})" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{C*max(p,2)/100:.1f} {C:.1f}"/></svg>'
def cnt(fue,L): return f'<span class="mk-count">Ya se fueron {len(fue)} de {len(L)+len(fue)}</span>' if fue else ''
def B(L,fue=(),bymonto=False):
  pos=[(0,20,236),(232,0,128),(246,140,104),(194,256,64),(266,262,56)]
  out=''
  for i,(n,c,ms,ml,p) in enumerate(L[:5]):
    x,y,s=pos[i]
    if i==0 and p>=100: t=f'<span class="t"><b style="font-size:1.375rem">¡Se fue!</b><b style="font-size:1.125rem;margin-top:4px">{n}</b><small>{ms}</small></span>'
    elif i==0: t=f'<span class="t"><small style="margin:0 0 4px">La próxima</small><b style="font-size:1.25rem">{n}</b><small>se va en</small><b style="font-size:1.125rem">{ms}</b><small>llevás {p} %</small></span>'
    elif s>=100: t=f'<span class="t" style="font-size:.875rem"><b>{n}</b><small>{ms}</small></span>'
    else: t=f'<span class="t" style="font-size:.75rem"><b>{i+1}.ª</b></span>'
    out+=f'<div class="mk-b" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px">{ring(p,c,7 if i==0 else 9)}{t}</div>'
  extra=''.join(f'<div class="mk-row"><span class="n">{dot(c2)}{n2}</span><span class="d">{ms2}</span></div>' for j,(n2,c2,ms2,ml2,p2) in enumerate(L) if j>=3) if len(L)>3 else ''
  fu=''.join(f'<p class="hint" style="margin:6px 0 0">{dot(c2)}{n2} ya se fue ✓ {ms2}</p>' for n2,c2,ms2 in fue)
  return f'<section class="card mk" id="mk"><div class="mk-head"><div class="eyebrow">En qué orden se van</div>{cnt(fue,L)}</div><div class="mk-bub" style="height:{330 if len(L)>3 else 290}px">{out}</div><p class="hint" style="margin:0">La grande es la próxima en irse. El anillo es lo que llevás de cada una.</p>{fu}{extra}</section>'
# ---- C: el camino a casa (línea de tiempo) ----
def Cpath(L,fue=(),fin=None):
  hoy='mar. 2027' if fue else 'oct. 2026'
  st=''
  for n2,c2,ms2 in fue: st+=f'<div class="mk-st" style="--c:var(--d{c2});margin-bottom:18px"><span class="p f"></span><div class="w">{ms2}</div><div class="x" style="color:var(--muted)">{n2} se fue ✓</div></div>'
  st+=f'<div class="mk-st" style="--c:var(--text);margin-bottom:18px"><span class="p f" style="width:25px;height:25px"></span><div class="w">HOY · {hoy}</div><div class="x"><b>Vas aquí</b></div></div>'
  prev=None
  for i,(n,c,ms,ml,p) in enumerate(L):
    gap={0:'', }.get(i,'')
    st+=f'<div class="mk-st" style="--c:var(--d{c});margin-bottom:{10 if i<len(L)-1 else 18}px"><span class="p"></span><div class="w">{ms.upper()}</div><div class="x"><b>{n}</b> se va{"<span class=mk-tag style=--c:var(--d"+c+")>la próxima</span>" if i==0 else ""}</div></div>'
    if i<len(L)-1: st+=f'<div class="mk-gap" style="margin:0 0 10px">{GAPS[len(L)][i]}</div>'
  st+=f'<div class="mk-st" style="--c:var(--green)"><span class="p f"></span><div class="w">{L[-1][2].upper()}</div><div class="x"><b>Sin deudas</b> · llegaste a casa</div></div>'
  return f'<section class="card mk" id="mk"><div class="eyebrow">Tu camino a casa</div><div class="mk-path">{st}</div><p class="hint" style="margin:14px 0 0">Las fechas se mueven si pagás más o menos.</p></section>'
GAPS={3:['después, unos 2 años','después, 1 año'],2:['después, 1 año'],5:['3 meses','7 meses','9 meses','3 años y medio']}
# ---- D: cajitas (la próxima grande, las demás chicas) ----
def D(L,fue=(),gone=False):
  n,c,ms,ml,p=L[0]
  sello='<span class="mk-sello" style="align-self:flex-start;font-size:1rem">PAGADA ✓</span>' if gone else ''
  big=f'<div class="cajita mk-big"{" style=opacity:.95" if gone else ""}><span class="eyebrow">{"¡Se fue!" if gone else "La próxima"}</span><span style="display:flex;align-items:center;font-weight:700;font-size:1.125rem;margin-top:6px">{dot(c)}{n}</span><span class="num" style="margin-top:6px">{ml}</span><span class="sub">{"" if gone else "Se va en " + ml + ", si seguís así."}</span>{sello}</div>'
  big=big.replace('<span class="sub">Se va en '+ml+', si seguís así.</span>','<span class="sub">si seguís así</span>')
  sm=''.join(f'<div class="cajita"><span class="eyebrow">{i+2}.ª en irse</span><span style="display:flex;align-items:flex-start;font-weight:700;margin-top:6px;min-height:2.7em"><i class="mk-dot" style="--c:var(--d{c2});margin-top:6px"></i>{n2}</span><span class="num" style="font-size:1.375rem">{ms2}</span></div>' for i,(n2,c2,ms2,ml2,p2) in enumerate(L[1:]))
  sm+=''.join(f'<div class="cajita" style="opacity:.92"><span class="eyebrow">Ya se fue</span><span style="display:flex;align-items:flex-start;font-weight:700;margin-top:6px;min-height:2.7em"><i class="mk-dot" style="--c:var(--d{c2});margin-top:6px"></i>{n2}</span><span class="mk-sello" style="align-self:flex-start">PAGADA ✓</span><span class="sub">{ms2}</span></div>' for n2,c2,ms2 in fue)
  return f'<section class="card mk" id="mk"><div class="mk-head"><div class="eyebrow">En qué orden se van</div>{cnt(fue,L)}</div><div class="cajitas papel" style="margin-top:12px">{big}{sm}</div></section>'

BAL={'Tarjeta BAC':620000,'Préstamo Popular':6400000,'Carro':9200000}
BAL2={'Préstamo Popular':5900000,'Carro':8900000}
def B2(L,fue=()):
  bal=BAL2 if fue else BAL; mx=max(bal.values()); D0=186
  dia={n:max(56,round(D0*(bal[n]/mx)**.5)) for n,*_ in L}
  # la más grande a la izquierda, la siguiente a la derecha, la chica abajo
  order=sorted(L,key=lambda x:-bal[x[0]]); xy={}
  x=0
  for i,(n,c,ms,ml,p) in enumerate(order):
    d=dia[n]
    if i==0: xy[n]=(0,10)
    elif i==1: xy[n]=(360-d,0)
    else: xy[n]=(360-d-30,dia[order[1][0]]+14)
  out=''
  for i,(n,c,ms,ml,p) in enumerate(L):
    d=dia[n];x,y=xy[n]
    lab=f'<span class="t" style="font-size:.875rem"><b>{n}</b><small>{ms}</small></span>' if d>=110 else ''
    out+=f'<div class="mk-b" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{"box-shadow:0 0 0 4px var(--d"+c+")" if i==0 else ""}">{ring(p,c,8)}{lab}</div>'
    if d<110: out+=f'<div style="position:absolute;left:{x-150}px;top:{y+d/2-24}px;width:142px;text-align:right;line-height:1.25"><span class="mk-tag" style="--c:var(--d{c});margin:0 0 4px">la próxima</span><br><b>{n}</b><br><small style="color:var(--muted)">{ms}</small></div>'
  H=max(xy[n][1]+dia[n] for n,*_ in L)+10
  fu=''.join(f'<p class="hint" style="margin:6px 0 0">{dot(c2)}{n2} ya se fue ✓ {ms2}</p>' for n2,c2,ms2 in fue)
  return f'<section class="card mk" id="mk"><div class="mk-head"><div class="eyebrow">En qué orden se van</div>{cnt(fue,L)}</div><div class="mk-bub" style="height:{H}px">{out}</div><p class="hint" style="margin:0">El tamaño es cuánto debés en cada una. La de borde grueso es la próxima en irse.</p>{fu}</section>'
FORMS={'A':('A · La próxima grande y las demás en filas (lo que elegiste, 1A)',A),'B':('B · Burbujas: la grande es la próxima',B),'C':('C · El camino a casa',Cpath),'D':('D · Cajitas: la próxima grande, las demás chicas',D),'E':('B2 · Burbujas del tamaño de cada deuda',B2)}
JOBS=[]
for k in 'ABCDE':
  JOBS.append((f'{k}-hoy',k,HOY,(),'hoy'))
  JOBS.append((f'{k}-despues',k,DESP,FUE,'cuando se va la Tarjeta BAC'))
  if k!='E': JOBS.append((f'{k}-cinco',k,CINCO,(),'con 5 deudas'))
async def shot(br,name,html,theme,banner,where='after-jar',tabname='progress',full=False,extra_js=None):
  ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=2,locale='es-CR',color_scheme=theme)
  pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda c: errs.append(c.text) if c.type=='error' else None)
  await pg.goto(APP); await pg.wait_for_timeout(400)
  await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};save();tab='%s';render()"%tabname)
  await pg.wait_for_timeout(1400); await pg.evaluate("()=>{try{endTour()}catch(e){}}")
  await pg.add_style_tag(content=KCSS(theme=='dark')+CSS)
  if html: await pg.evaluate("h=>{const j=document.getElementById('jarHero');j.insertAdjacentHTML('afterend',h)}",html)
  if extra_js: await pg.evaluate(extra_js)
  if banner: await pg.evaluate("b=>document.body.insertAdjacentHTML('beforeend','<div class=mk-ban>'+b+'<small>Maqueta sobre la v7.80.2 a 440 px · datos de ejemplo · textos sin aprobar · no comprobado en iPhone</small></div>')",banner)
  if full: await pg.add_style_tag(content='nav,.tabbar,#nav{position:absolute!important;bottom:auto!important;top:-999px!important}.mk-ban{position:absolute}')
  await pg.wait_for_timeout(700)
  if not full: await pg.evaluate("()=>{const m=document.getElementById('mk');if(m){window.scrollTo(0,m.getBoundingClientRect().top+scrollY-150)}}")
  await pg.wait_for_timeout(300)
  ov=await pg.evaluate("()=>{const W=innerWidth;return [...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)}).slice(0,5).map(e=>e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().right))}")
  H=await pg.evaluate("()=>document.documentElement.scrollHeight")
  f=f'{OUT}/{name}-{"dia" if theme=="light" else "noche"}.png'
  await pg.screenshot(path=f,full_page=full)
  await ctx.close(); return {'f':f,'errs':errs,'fuera':ov,'H':H}
async def main():
  only=sys.argv[1:]
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for name,k,L,fue,lab in JOBS:
      if only and name not in only and k not in only: continue
      for theme in (('light','dark') if not name.endswith('cinco') else ('light',)):
        title,fn=FORMS[k]
        r=await shot(br,name,fn(L,fue),theme,f'{title} · {lab}')
        print(json.dumps(r,ensure_ascii=False))
    await br.close()
if __name__=='__main__': asyncio.run(main())
