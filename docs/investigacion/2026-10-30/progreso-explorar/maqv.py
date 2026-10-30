# Variantes de A, C y D (pedido de Wil 30 oct 02:52Z). Usa shot() y los datos de maqp.py. Solo fotos.
import asyncio, json, sys
from playwright.async_api import async_playwright
import maqp
from maqp import *
from PIL import Image

maqp.CSS += '''
.mk-stampwrap{position:relative}
.mk-stampwrap>.mk-under{opacity:.38}
.mk-stamp{z-index:5;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-9deg);color:var(--green);border:4px solid var(--green);border-radius:12px;padding:6px 16px 5px;text-align:center;line-height:1;font-family:Georgia,"Times New Roman",serif;font-weight:700;letter-spacing:.14em;white-space:nowrap;box-shadow:inset 0 0 0 3px var(--card),inset 0 0 0 5px var(--green);background:color-mix(in srgb,var(--card) 55%,transparent)}
.mk-stamp.flow{position:relative;left:auto;top:auto;transform:rotate(-8deg);display:block;width:max-content;max-width:100%;box-sizing:border-box;margin:14px auto 6px}
.mk-stamp b{display:block;font-size:var(--fs,2.25rem)}
.mk-stamp small{display:block;font-family:-apple-system,system-ui,sans-serif;font-size:.8125rem;letter-spacing:.06em;font-weight:700;margin-top:5px}
.mk-arow{display:flex;align-items:center;padding:14px 0;border-top:1px solid var(--hair);font-size:1.0625rem;position:relative;min-height:28px}
.mk-arow .n{flex:1;display:flex;align-items:center}.mk-arow .d{font-weight:700;font-variant-numeric:tabular-nums}
.mk-ord{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;border:3px solid var(--c);box-sizing:border-box;font-weight:700;font-size:.9375rem;margin-right:12px;flex:none}
.mk-ord.ok{background:var(--c);color:#fff}
.mk-strike .n span{text-decoration:line-through;text-decoration-thickness:2px;color:var(--muted)}
.mk-road{position:relative;height:190px;margin:8px 4px 0}
.mk-road .ln{position:absolute;left:0;right:0;top:92px;height:6px;border-radius:6px;background:var(--hair)}
.mk-road .dn{position:absolute;left:0;top:92px;height:6px;border-radius:6px;background:var(--text)}
.mk-road .pt{position:absolute;top:83px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:var(--card);border:4px solid var(--c);box-sizing:border-box}
.mk-road .pt.f{background:var(--c)}
.mk-road .lb{position:absolute;width:118px;margin-left:-59px;text-align:center;font-size:.875rem;line-height:1.25}
.mk-road .lb .w{font-size:.75rem;color:var(--muted);font-weight:700;letter-spacing:.02em}
.mk-road .lb.l{margin-left:-12px;text-align:left}.mk-road .lb.r{margin-left:-106px;text-align:right}
.mk-road .tk{position:absolute;width:2px;background:var(--hair)}
.mk-casa{position:absolute;right:-4px;top:72px;width:44px;height:44px;border-radius:12px;background:var(--green);display:grid;place-items:center;color:var(--card);font-weight:800;font-family:Georgia,serif;font-size:1.5rem}
.mk-vt{position:relative;margin:12px 0 0 6px;padding-left:38px}
.mk-vt .ln{position:absolute;left:11px;top:6px;width:4px;border-radius:4px;background:var(--hair)}
.mk-vt .dn{position:absolute;left:11px;top:6px;width:4px;border-radius:4px;background:var(--text)}
.mk-vt .it{position:absolute;left:38px;right:0}
.mk-vt .pt{position:absolute;left:-38px;top:0;width:26px;height:26px;border-radius:50%;background:var(--card);border:4px solid var(--c);box-sizing:border-box}
.mk-vt .pt.f{background:var(--c)}
.mk-vt .w{font-size:.8125rem;color:var(--muted);font-weight:700;letter-spacing:.02em}
.mk-vt .x{font-size:1.0625rem;margin-top:1px}
.mk-vt .yr{position:absolute;left:-4px;font-size:.6875rem;color:var(--muted);font-weight:700;transform:translateX(-100%)}
'''

def stamp(fs='2.25rem',mes=None,word='PAGADA',flow=False,ls=None):
  return f'<span class="mk-stamp{" flow" if flow else ""}" style="--fs:{fs};{f"letter-spacing:{ls};" if ls else ""}" aria-label="{word.capitalize()}"><b>{word}</b>{f"<small>{mes}</small>" if mes else ""}</span>'

# ---------------- D: cajitas con sello grande y centrado ----------------
def smallc(i,n2,c2,ms2):
  return f'<div class="cajita"><span class="eyebrow">{i}.ª en irse</span><span style="display:flex;align-items:flex-start;font-weight:700;margin-top:6px;min-height:2.7em"><i class="mk-dot" style="--c:var(--d{c2});margin-top:6px"></i>{n2}</span><span class="num" style="font-size:1.375rem">{ms2}</span></div>'
def bigc(n,c,ml,eyebrow='La próxima'):
  return f'<span class="eyebrow">{eyebrow}</span><span style="display:flex;align-items:center;font-weight:700;font-size:1.125rem;margin-top:6px">{dot(c)}{n}</span><span class="num" style="margin-top:6px">{ml}</span><span class="sub">si seguís así</span>'
def paidsmall(n2,c2,ms2,fs='1.375rem'):
  inner=f'<span class="eyebrow">Ya se fue</span><span style="display:flex;align-items:flex-start;font-weight:700;margin-top:6px;min-height:2.7em;color:var(--muted)"><i class="mk-dot" style="--c:var(--d{c2});margin-top:6px"></i>{n2}</span>'
  return f'<div class="cajita">{inner}{stamp(fs,ms2,flow=True,ls=".08em")}</div>'
def head(fue,L,t='En qué orden se van'): return f'<div class="mk-head"><div class="eyebrow">{t}</div>{cnt(fue,L)}</div>'
def card(h,body): return f'<section class="card mk" id="mk">{h}{body}</section>'

def rest_after(L):
  # el momento en que se va L[0]: la siguiente pasa a ser «La próxima»
  return ''.join(smallc(i+1,*x[:3]).replace('1.ª en irse','La próxima') for i,x in enumerate(L[1:]))
def head_gone(L): return head([(L[0][0],L[0][1],L[0][2])],L[1:])
# D1: igual que D, la cajita chica de la pagada lleva el sello grande y centrado encima
def D1(L,fue=(),gone=False):
  n,c,ms,ml,p=L[0]
  if gone:
    big=f'<div class="cajita mk-big"><span class="eyebrow">¡Se fue!</span><span style="display:flex;align-items:center;font-weight:700;font-size:1.125rem;margin-top:6px">{dot(c)}{n}</span>{stamp("3rem",ml,flow=True)}</div>'
    return card(head_gone(L),f'<div class="cajitas papel" style="margin-top:12px">{big}{rest_after(L)}</div>')
  else:
    big=f'<div class="cajita mk-big">{bigc(n,c,ml)}</div>'
  sm=''.join(smallc(i+2,*x[:3]) for i,x in enumerate(L[1:]))
  sm+=''.join(paidsmall(*f) for f in fue)
  return card(head(fue,L),f'<div class="cajitas papel" style="margin-top:12px">{big}{sm}</div>')

# D2: lo pagado va abajo, a lo ancho; el sello es enorme y lleva el nombre adentro
def bigstamp(n2,c2,ms2,fs='3rem'):
  return f'<div class="cajita mk-big" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:22px 8px"><span class="mk-stamp flow" style="--fs:{fs};margin:0 auto;padding:10px 22px 9px"><b>PAGADA</b><small style="font-size:1rem;letter-spacing:.03em;margin-top:7px"><i class="mk-dot" style="--c:var(--d{c2});margin-right:7px;vertical-align:0"></i>{n2} · {ms2}</small></span></div>'
def D2(L,fue=(),gone=False):
  n,c,ms,ml,p=L[0]
  if gone:
    big=bigstamp(n,c,ml)
    return card(head_gone(L),f'<div class="cajitas papel" style="margin-top:12px">{big}{rest_after(L)}</div>')
  big=f'<div class="cajita mk-big">{bigc(n,c,ml)}</div>'
  sm=''.join(smallc(i+2,*x[:3]) for i,x in enumerate(L[1:]))
  paid=''.join(bigstamp(*f,fs='2.5rem') for f in fue)
  ya=f'<div class="eyebrow" style="margin:20px 0 0">Ya se fueron</div><div class="cajitas papel" style="margin-top:10px">{paid}</div>' if fue else ''
  return card(head(fue,L),f'<div class="cajitas papel" style="margin-top:12px">{big}{sm}</div>{ya}')

# D3: sellos redondos, como de pasaporte; se van juntando abajo
def roundstamp(n2,c2,ms2,d=124):
  return f'<div style="display:flex;flex-direction:column;align-items:center;width:{d+16}px"><span style="display:grid;place-items:center;width:{d}px;height:{d}px;border-radius:50%;border:4px solid var(--green);box-shadow:inset 0 0 0 4px var(--card),inset 0 0 0 6px var(--green);color:var(--green);transform:rotate(-12deg);text-align:center;line-height:1"><span><b style="display:block;font-family:Georgia,serif;letter-spacing:.08em;font-size:1.125rem">PAGADA</b><small style="display:block;font-weight:700;font-size:.8125rem;margin-top:6px">{ms2}</small></span></span><span style="display:flex;align-items:center;font-weight:700;margin-top:10px;text-align:center">{dot(c2)}{n2}</span></div>'
def D3(L,fue=(),gone=False):
  n,c,ms,ml,p=L[0]
  if gone:
    big=f'<div class="cajita mk-big" style="display:flex;flex-direction:column;align-items:center;padding:18px 8px">{roundstamp(n,c,ml,150)}</div>'
    return card(head_gone(L),f'<div class="cajitas papel" style="margin-top:12px">{big}{rest_after(L)}</div>')
  else:
    big=f'<div class="cajita mk-big">{bigc(n,c,ml)}</div>'
  sm=''.join(smallc(i+2,*x[:3]) for i,x in enumerate(L[1:]))
  paid=''
  if fue:
    paid=f'<div class="eyebrow" style="margin:20px 0 0">Tus sellos</div><div class="cajita" style="margin-top:10px;display:flex;flex-direction:row;flex-wrap:wrap;justify-content:center;gap:14px 18px;padding:20px 8px">{"".join(roundstamp(*f) for f in fue)}</div>'
  return card(head(fue,L),f'<div class="cajitas papel" style="margin-top:12px">{big}{sm}</div>{paid}')

# ---------------- A: filas ----------------
def A2(L,fue=()):
  n,c,ms,ml,p=L[0]
  rows=''.join(f'<div class="mk-arow"><span class="n">{dot(c2)}{n2}</span><span class="d">{ms2}</span></div>' for n2,c2,ms2,ml2,p2 in L[1:])
  rows+=''.join(f'<div class="mk-arow" style="padding:16px 0"><span class="n" style="flex:none;color:var(--muted)">{dot(c2)}{n2}</span><span style="flex:1;display:flex;justify-content:center"><span class="mk-stamp flow" style="--fs:1.375rem;margin:0;border-width:3px;padding:5px 12px 4px"><b>PAGADA</b></span></span><span class="d" style="color:var(--muted)">{ms2}</span></div>' for n2,c2,ms2 in fue)
  return card(head(fue,L),f'<p class="money" style="margin:10px 0 0">La próxima</p><div class="mk-name">{dot(c)}{n}</div><p class="body" style="margin:0 0 14px">Se va en {ml}, si seguís así.</p>{rows}')
def A3(L,fue=()):
  n,c,ms,ml,p=L[0]; k=len(fue)
  rows=''.join(f'<div class="mk-arow mk-strike"><span class="n"><i class="mk-ord ok" style="--c:var(--d{c2})">✓</i><span>{n2}</span></span><span class="d" style="color:var(--muted)">{ms2}</span></div>' for n2,c2,ms2 in fue)
  rows+=f'<div class="mk-arow" style="padding:18px 0"><span class="n"><i class="mk-ord" style="--c:var(--d{c});width:38px;height:38px;font-size:1.125rem">{k+1}</i><span><span style="font-size:.8125rem;color:var(--muted);font-weight:700;display:block">LA PRÓXIMA</span><b style="font-size:1.375rem;font-family:Georgia,serif">{n}</b></span></span><span class="d">{ms}</span></div>'
  rows+=''.join(f'<div class="mk-arow"><span class="n"><i class="mk-ord" style="--c:var(--d{c2})">{k+i+2}</i><span>{n2}</span></span><span class="d">{ms2}</span></div>' for i,(n2,c2,ms2,ml2,p2) in enumerate(L[1:]))
  return card(head(fue,L,'Tu lista'),f'<div style="margin-top:8px">{rows}</div><p class="hint" style="margin:12px 0 0">Cuando pagás una, se tacha.</p>')

# ---------------- C: camino ----------------
MO={'ene.':1,'feb.':2,'mar.':3,'abr.':4,'may.':5,'jun.':6,'jul.':7,'ago.':8,'set.':9,'oct.':10,'nov.':11,'dic.':12}
def mi(ms): m,y=ms.split(' '); return int(y)*12+MO[m]
# C2: línea de metro de lado; estaciones parejas (no es tiempo), etiquetas arriba y abajo por turnos, la casa al final
INV={v:k for k,v in MO.items()}
def hoy_de(fue):
  if not fue: return 'oct. 2026'
  t=max(mi(f[2]) for f in fue)+1; y,m=divmod(t-1,12); return f'{INV[m+1]} {y}'
def C2(L,fue=()):
  st=[]
  if fue:
    lab=fue[0][0] if len(fue)==1 else f'{len(fue)} deudas'
    st.append(('paid','✓ PAGADA' if len(fue)==1 else '✓ PAGADAS',lab,None))
  st.append(('hoy','HOY · '+hoy_de(fue).upper(),'Vas aquí',None))
  for n,c,ms,ml,p in L[:3]: st.append(('deb',ms.upper(),n,c))
  more=len(L)-3
  st.append(('casa',L[-1][2].upper(),'Sin deudas',None))
  N=len(st); W=352; pad=26; gap=(W-2*pad)/(N-1); LY=96; H=200
  X=[round(pad+k*gap) for k in range(N)]
  kh=[s[0] for s in st].index('hoy')
  out=f'<span class="ln" style="left:{X[0]}px;right:{W-X[-1]}px;top:{LY-3}px"></span><span class="dn" style="left:{X[0]}px;width:{X[kh]-X[0]}px;top:{LY-3}px"></span>'
  lw=round(2*gap)-10; first=True
  for k,(kind,w,name,c) in enumerate(st):
    x=X[k]
    if kind=='paid': out+=f'<span class="pt f" style="left:{x}px;top:{LY-15}px;width:30px;height:30px;margin-left:-15px;--c:var(--green);display:grid;place-items:center;color:var(--card);font-weight:800;font-size:.875rem">✓</span>'
    elif kind=='hoy': out+=f'<span class="pt f" style="left:{x}px;top:{LY-13}px;width:26px;height:26px;margin-left:-13px;--c:var(--text)"></span>'
    elif kind=='casa': out+=f'<span class="pt f" style="left:{x}px;top:{LY-17}px;width:34px;height:34px;margin-left:-17px;border-radius:10px;--c:var(--green)"></span>'
    else:
      s=34 if first else 26
      out+=f'<span class="pt" style="left:{x}px;top:{LY-s//2}px;width:{s}px;height:{s}px;margin-left:-{s//2}px;--c:var(--d{c});{"border-width:6px" if first else ""}"></span>'
    tag=''
    if kind=='deb' and first: tag=f'<span class="mk-tag" style="--c:var(--d{c});margin:0;display:inline-block">la próxima</span>'; first=False
    al='center'; ml=-lw//2
    if k==0: al='left'; ml=-14
    if k==N-1: al='right'; ml=-lw+16
    up=(k%2==1)
    body=f'<span class="w">{w}</span><br><b>{name}</b>'
    body=(tag+'<br>'+body if up else body+'<br>'+tag) if tag else body
    pos=f'bottom:{H-LY+22}px' if up else f'top:{LY+22}px'
    out+=f'<span class="lb" style="left:{x}px;{pos};width:{lw}px;margin-left:{ml}px;text-align:{al}{";color:var(--muted)" if kind=="paid" else ""}">{body}</span>'
    out+=f'<span class="tk" style="left:{x-1}px;{"top:"+str(LY-21)+"px" if up else "top:"+str(LY+15)+"px"};height:6px"></span>'
  morep=f'<p class="hint" style="margin:6px 0 0">Antes de casa, {more} más.</p>' if more>0 else ''
  return card(head(fue,L,'Tu camino a casa'),f'<div class="mk-road" style="height:{H}px">{out}</div>{morep}<p class="hint" style="margin:8px 0 0">Las paradas van en orden. No miden el tiempo.</p>')


# C3: camino hacia abajo, más abajo = más tiempo; las fechas cercanas se separan un poco para leerse; sello en lo que ya pasaste
def C3(L,fue=()):
  hoy=hoy_de(fue); t0=mi('oct. 2026')
  PX=8; MIN=60
  items=[('paid',n2,c2,ms2) for n2,c2,ms2 in fue]+[('hoy','Vas aquí','text',hoy)]+[('deb',n,c,ms) for n,c,ms,ml,p in L]+[('casa','Sin deudas','green',L[-1][2])]
  items.sort(key=lambda t:(mi(t[3]),{'paid':0,'hoy':1,'deb':2,'casa':3}[t[0]]))
  ys=[]; prev=-999
  for t in items:
    y=max(round((mi(t[3])-t0)*PX),prev+MIN); ys.append(y); prev=y
  yh=ys[[t[0] for t in items].index('hoy')]
  out=f'<span class="ln" style="top:{ys[0]+6}px;height:{ys[-1]-ys[0]}px"></span><span class="dn" style="top:{ys[0]+6}px;height:{yh-ys[0]}px"></span>'
  first=True
  for (kind,n,c,ms),y in zip(items,ys):
    if kind=='paid':
      out+=f'<div class="it" style="top:{y-4}px;display:flex;align-items:flex-start;justify-content:space-between"><span class="pt f" style="--c:var(--d{c})"></span><div style="color:var(--muted)"><div class="w">{ms.upper()}</div><div class="x">{n}</div></div><span class="mk-stamp flow" style="--fs:1.25rem;margin:2px 4px 0 0;border-width:3px;padding:4px 10px"><b>PAGADA</b></span></div>'
    elif kind=='hoy':
      out+=f'<div class="it" style="top:{y-4}px"><span class="pt f" style="--c:var(--text)"></span><div class="w">HOY · {ms.upper()}</div><div class="x"><b>Vas aquí</b></div></div>'
    elif kind=='casa':
      out+=f'<div class="it" style="top:{y-4}px"><span class="pt f" style="--c:var(--green)"></span><div class="w">{ms.upper()}</div><div class="x"><b>Sin deudas</b> · llegás a casa</div></div>'
    else:
      tag=f'<span class="mk-tag" style="--c:var(--d{c})">la próxima</span>' if first else ''; first=False
      out+=f'<div class="it" style="top:{y-4}px"><span class="pt" style="--c:var(--d{c})"></span><div class="w">{ms.upper()}</div><div class="x"><b>{n}</b> se va{tag}</div></div>'
  return card(head(fue,L,'Tu camino a casa'),f'<div class="mk-vt" style="height:{ys[-1]+50}px">{out}</div><p class="hint" style="margin:14px 0 0">Más abajo es más tiempo. Si dos fechas están cerca, se separan un poco para que se lean.</p>')

V={
 'D1':('D1 · Cajitas, sello grande sobre la que se fue',D1),
 'D2':('D2 · Sello enorme a lo ancho, con el nombre adentro',D2),
 'D3':('D3 · Sellos redondos, como de pasaporte',D3),
 'A2':('A2 · Filas, con sello sobre la que se fue',A2),
 'A3':('A3 · Lista que se tacha',A3),
 'C2':('C2 · Línea de metro de lado',C2),
 'C3':('C3 · Camino hacia abajo, más abajo es más tiempo',C3),
}
DESP5=[x for x in CINCO[2:]]; FUE5=[('Tarjeta','g','ene. 2027'),('Microcrédito','o','abr. 2027')]
JOBS=[]
for k in V:
  JOBS.append((f'{k}-hoy',k,HOY,(),'hoy',{}))
  JOBS.append((f'{k}-despues',k,DESP,FUE,'cuando ya se fue la Tarjeta BAC',{}))
  JOBS.append((f'{k}-cinco',k,DESP5,FUE5,'5 deudas, 2 ya se fueron',{}))
JOBS.append(('D1-sefue','D1',HOY,(),'el momento en que se va la Tarjeta BAC',{'gone':True}))
JOBS.append(('D2-sefue','D2',HOY,(),'el momento en que se va la Tarjeta BAC',{'gone':True}))
JOBS.append(('D3-sefue','D3',HOY,(),'el momento en que se va la Tarjeta BAC',{'gone':True}))
async def main():
  only=sys.argv[1:]
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for name,k,L,fue,lab,kw in JOBS:
      if only and name not in only and k not in only: continue
      themes=('light','dark') if name.endswith(('hoy','despues','sefue')) else ('light',)
      for theme in themes:
        title,fn=V[k]
        html=fn(L,fue,**kw)
        r=await shot(br,'v-'+name,html,theme,f'{title} · {lab}')
        print(json.dumps({k2:r[k2] for k2 in ('f','errs','fuera')},ensure_ascii=False))
    await br.close()
if __name__=='__main__' and sys.argv[1:]!=['anim']: asyncio.run(main())

LAND="()=>{document.querySelectorAll('#mk .mk-stamp').forEach(e=>{e.style.transform=(e.classList.contains('flow')?'':'translate(-50%,-50%) ')+'rotate(-14deg) scale(1.7)';e.style.opacity='.3'})}"
async def anims():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for k in ('D1','D2'):
      title,fn=V[k]
      await shot(br,f'v-{k}-cae',fn(HOY,(),gone=True),'light',f'{title} · el sello cae',extra_js=LAND)
    await br.close()
  for k in ('D1','D2','D3'):
    seq=['hoy','cae','sefue','despues'] if k!='D3' else ['hoy','sefue','despues']
    dur=[1600,260,1500,2200] if k!='D3' else [1600,1500,2200]
    fr=[Image.open(f'fotos/v-{k}-{s}-dia.png').convert('RGB').resize((440,956)) for s in seq]
    fr[0].save(f'fotos/v-{k}-anim.gif',save_all=True,append_images=fr[1:],duration=dur,loop=0,optimize=True)
if __name__=='__main__' and sys.argv[1:]==['anim']: asyncio.run(anims())
