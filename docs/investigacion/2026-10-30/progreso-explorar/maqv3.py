# Ronda 3 (Wil 30 oct 03:34Z): «A3 y c2 profundicemos, el sello no me gustó». Sin sello. Solo fotos.
import asyncio, json, sys
from playwright.async_api import async_playwright
import maqp, maqv
from maqp import shot, dot, HOY, DESP, FUE, CINCO
from maqv import head, card, mi, hoy_de, MO
from PIL import Image

maqp.CSS += '''
.r3-row{display:flex;align-items:center;gap:12px;padding:14px 0;border-top:1px solid var(--hair);font-size:1.0625rem}
.r3-row .n{flex:1;min-width:0}.r3-row .d{font-weight:700;font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
.r3-box{flex:none;width:28px;height:28px;border-radius:8px;border:3px solid var(--c);box-sizing:border-box;display:grid;place-items:center;font-weight:800;font-size:.9375rem;color:#fff}
.r3-box.ok{background:var(--c)}
.r3-num{flex:none;width:30px;height:30px;border-radius:50%;border:3px solid var(--c);box-sizing:border-box;display:grid;place-items:center;font-weight:700;font-size:.9375rem}
.r3-num.ok{background:var(--c);color:#fff}
.r3-stk{position:relative;display:inline}
.r3-stk:after{content:"";position:absolute;left:-2px;top:52%;height:2px;width:calc(var(--w,100%) + 4px);background:currentColor;border-radius:2px}
.r3-done{color:var(--muted)}
.r3-next{background:color-mix(in srgb,var(--c) 13%,transparent);border-radius:14px;padding:16px 12px;margin:2px -12px;border-top-color:transparent}
.r3-next+.r3-row{border-top-color:transparent}
.r3-next .n b{display:block;font-family:Georgia,serif;font-size:1.375rem;line-height:1.2}
.r3-next .n small,.r3-row .n small{display:block;font-size:.8125rem;color:var(--muted);font-weight:700;letter-spacing:.02em}
.r3-chip{display:inline-flex;align-items:center;gap:6px;border-radius:999px;background:var(--hair);padding:4px 11px;margin:6px 6px 0 0;font-size:.9375rem;color:var(--muted)}
.r3-row .d.r3-d2{white-space:normal;max-width:46%}.r3-d2 b{display:block;font-size:1.0625rem}.r3-d2 small{display:block;font-size:.8125rem;color:var(--muted);font-weight:600}
.r3-line{position:relative;margin:4px 2px 0}
.r3-line .ln,.r3-line .dn{position:absolute;height:6px;border-radius:6px}
.r3-line .ln{background:var(--hair)}.r3-line .dn{background:var(--text)}
.r3-line .st{position:absolute;margin-left:-13px;width:26px;height:26px;border-radius:50%;box-sizing:border-box;border:4px solid var(--c);background:var(--card);display:grid;place-items:center;color:#fff;font-weight:800;font-size:.8125rem}
.r3-line .st.ok{background:var(--c)}
.r3-line .st.casa{border-radius:9px;background:var(--green);border-color:var(--green)}
.r3-line .lb{position:absolute;text-align:center;font-size:.875rem;line-height:1.25}
.r3-line .lb .w{display:block;font-size:.75rem;color:var(--muted);font-weight:700;letter-spacing:.02em}
.r3-line .pin{position:absolute;transform:translateX(-50%);background:var(--text);color:var(--card);font-size:.75rem;font-weight:700;border-radius:999px;padding:3px 10px;white-space:nowrap}
.r3-line .pin:after{content:"";position:absolute;left:50%;bottom:-5px;margin-left:-5px;border:5px solid transparent;border-bottom:0;border-top-color:var(--text)}
.r3-line .me{position:absolute;margin-left:-9px;width:18px;height:18px;border-radius:50%;background:var(--text);box-shadow:0 0 0 4px var(--card)}
.r3-dots{display:flex;justify-content:center;gap:7px;margin-top:10px}.r3-dots i{width:7px;height:7px;border-radius:50%;background:var(--hair)}.r3-dots i.on{background:var(--text)}
'''

def falta(desde,hasta):
  m=mi(hasta)-mi(desde)
  if m<=0: return 'este mes'
  a,r=divmod(m,12)
  pa=f'{a} año' + ('s' if a>1 else '') if a else ''
  pm=f'{r} mes' + ('es' if r>1 else '') if r else ''
  return 'en ' + (' y '.join(x for x in (pa,pm) if x))

# ---------- A3: lista que se tacha ----------
# A3a: casillas cuadradas; la tachada se queda en su lugar; la próxima resaltada con su color
def A3a(L,fue=(),w=None,tick=False):
  rows=''
  for n2,c2,ms2 in fue:
    rows+=f'<div class="r3-row r3-done"><i class="r3-box ok" style="--c:var(--d{c2})">✓</i><span class="n"><span class="r3-stk">{n2}</span></span><span class="d">{ms2}</span></div>'
  n,c,ms,ml,p=L[0]
  if w is not None:  # el momento: la casilla se marca y la raya se dibuja
    rows+=f'<div class="r3-row r3-next" style="--c:var(--d{c})"><i class="r3-box{" ok" if tick else ""}" style="--c:var(--d{c})">{"✓" if tick else ""}</i><span class="n"><small>LA PRÓXIMA</small><b><span class="r3-stk" style="--w:{w}%">{n}</span></b></span><span class="d">{ms}</span></div>'
  else:
    rows+=f'<div class="r3-row r3-next" style="--c:var(--d{c})"><i class="r3-box" style="--c:var(--d{c})"></i><span class="n"><small>LA PRÓXIMA</small><b>{n}</b></span><span class="d">{ms}</span></div>'
  rows+=''.join(f'<div class="r3-row"><i class="r3-box" style="--c:var(--d{c2})"></i><span class="n">{n2}</span><span class="d">{ms2}</span></div>' for n2,c2,ms2,ml2,p2 in L[1:])
  return card(head(fue,L,'Tu lista'),f'<div style="margin-top:8px">{rows}</div><p class="hint" style="margin:12px 0 0">Cuando terminás de pagar una, se tacha sola.</p>')

# A3b: lo pendiente arriba, numerado; lo tachado se junta abajo en una línea
def A3b(L,fue=()):
  k=len(fue); n,c,ms,ml,p=L[0]
  rows=f'<div class="r3-row r3-next" style="--c:var(--d{c})"><i class="r3-num" style="--c:var(--d{c})">{k+1}</i><span class="n"><small>LA PRÓXIMA</small><b>{n}</b></span><span class="d">{ms}</span></div>'
  rows+=''.join(f'<div class="r3-row"><i class="r3-num" style="--c:var(--d{c2})">{k+i+2}</i><span class="n">{n2}</span><span class="d">{ms2}</span></div>' for i,(n2,c2,ms2,ml2,p2) in enumerate(L[1:]))
  tach=''
  if fue:
    chips=''.join(f'<span class="r3-chip">✓ <span class="r3-stk">{n2}</span></span>' for n2,c2,ms2 in fue)
    tach=f'<div style="border-top:1px solid var(--hair);margin-top:4px;padding-top:12px"><div class="eyebrow">Tachadas</div>{chips}</div>'
  return card(head(fue,L,'Tu lista'),f'<div style="margin-top:8px">{rows}</div>{tach}')

# A3c: cuenta regresiva; cada fila dice cuánto falta, el mes va chiquito
def A3c(L,fue=()):
  hoy=hoy_de(fue); k=len(fue)
  rows=''.join(f'<div class="r3-row r3-done"><i class="r3-num ok" style="--c:var(--d{c2})">✓</i><span class="n"><span class="r3-stk">{n2}</span></span><span class="d" style="font-weight:600">{ms2}</span></div>' for n2,c2,ms2 in fue)
  n,c,ms,ml,p=L[0]
  rows+=f'<div class="r3-row r3-next" style="--c:var(--d{c})"><i class="r3-num" style="--c:var(--d{c})">{k+1}</i><span class="n"><small>LA PRÓXIMA</small><b>{n}</b></span><span class="d r3-d2"><b>{falta(hoy,ms)}</b><small>{ms}</small></span></div>'
  rows+=''.join(f'<div class="r3-row"><i class="r3-num" style="--c:var(--d{c2})">{k+i+2}</i><span class="n">{n2}</span><span class="d r3-d2"><b>{falta(hoy,ms2)}</b><small>{ms2}</small></span></div>' for i,(n2,c2,ms2,ml2,p2) in enumerate(L[1:]))
  return card(head(fue,L,'Tu lista'),f'<div style="margin-top:8px">{rows}</div><p class="hint" style="margin:12px 0 0">Cuánto falta para que se tache cada una, si seguís así.</p>')

# ---------- C2: metro de lado ----------
W=352
def _stations(L,fue):
  st=[]
  if not fue: st.append(('ini','OCT. 2026','Empezaste',None,False))
  elif len(fue)==1: st.append(('ok',fue[0][2].upper(),fue[0][0],fue[0][1],True))
  else: st.append(('ok','✓',f'{len(fue)} pagadas','g',True))
  for n,c,ms,ml,p in L[:3]: st.append(('deb',ms.upper(),n,c,False))
  st.append(('casa',L[-1][2].upper(),'Sin deudas',None,False))
  return st
def _line(st,LY,lbtop,me=None,pin=None,big_next=True):
  N=len(st); pad=28; gap=(W-2*pad)/(N-1); X=[pad+k*gap for k in range(N)]
  out=f'<span class="ln" style="left:{X[0]}px;width:{X[-1]-X[0]}px;top:{LY-3}px"></span>'
  if me is not None:
    xm=X[0]+gap*me
    out+=f'<span class="dn" style="left:{X[0]}px;width:{xm-X[0]:.0f}px;top:{LY-3}px"></span>'
  lw=round(gap)-4; first=True
  for k,(kind,w,name,c,ok) in enumerate(st):
    x=X[k]
    if kind=='casa': out+=f'<span class="st casa" style="left:{x}px;top:{LY-15}px;width:30px;height:30px;margin-left:-15px"></span>'
    elif kind=='ini': out+=f'<span class="st ok" style="left:{x}px;top:{LY-9}px;width:18px;height:18px;margin-left:-9px;--c:var(--muted);border-width:0"></span>'
    elif ok: out+=f'<span class="st ok" style="left:{x}px;top:{LY-13}px;--c:var(--d{c})">✓</span>'
    else:
      s=34 if (first and big_next) else 26
      out+=f'<span class="st" style="left:{x}px;top:{LY-s//2}px;width:{s}px;height:{s}px;margin-left:-{s//2}px;--c:var(--d{c});{"border-width:6px" if s==34 else ""}"></span>'
    tag=''
    if kind=='deb' and first: tag=f'<br><span class="mk-tag" style="--c:var(--d{c});margin:3px 0 0">la próxima</span>'; first=False
    al,ml='center',-lw/2
    if k==0: al,ml='left',-13
    if k==N-1: al,ml='right',-lw+13
    out+=f'<span class="lb" style="left:{x}px;top:{lbtop}px;width:{lw}px;margin-left:{ml:.0f}px;text-align:{al}{";color:var(--muted)" if ok or kind=="ini" else ""}"><span class="w">{w}</span><b style="font-weight:{600 if ok else 700}">{name}</b>{tag}</span>'
  if me is not None:
    xm=X[0]+gap*me
    out+=f'<span class="me" style="left:{xm:.0f}px;top:{LY-9}px"></span>'
    if pin: out+=f'<span class="pin" style="left:{min(max(xm,46),W-46):.0f}px;top:{LY-46}px">{pin}</span>'
  return out

def _line2(L,fue,me,pin,LY,lbtop,hoy_station=False,llego=False,nome=False):
  # el inicio es el borde izquierdo de la línea (sin etiqueta); lo pagado lo dice el contador de arriba
  st=[(n,c,ms) for n,c,ms,ml,p in L[:3]]
  X0=10; xs0=74 if hoy_station else 70; xe=W-22
  N=len(st)+1; gap=(xe-xs0)/(N-1); X=[xs0+k*gap for k in range(N)]
  out=f'<span class="ln" style="left:{X0}px;width:{xe-X0}px;top:{LY-3}px"></span>'
  out+=f'<span class="st ok" style="left:{X0}px;top:{LY-6}px;width:12px;height:12px;margin-left:-6px;--c:var(--muted);border-width:0"></span>'
  xm=X0+(X[0]-X0)*me
  out+=f'<span class="dn" style="left:{X0}px;width:{xm-X0:.0f}px;top:{LY-3}px"></span>'
  lw=round(gap)-4
  for k,(n,c,ms) in enumerate(st):
    s_=34 if k==0 else 26
    ok=(k==0 and llego)
    out+=f'<span class="st{" ok" if ok else ""}" style="left:{X[k]:.0f}px;top:{LY-s_//2}px;width:{s_}px;height:{s_}px;margin-left:-{s_//2}px;--c:var(--d{c});{"border-width:6px" if k==0 else ""}">{"✓" if ok else ""}</span>'
    tag=f'<br><span class="mk-tag" style="--c:var(--d{c});margin:4px 0 0;white-space:nowrap">la próxima</span>' if (k==0 and not llego) else ''
    out+=f'<span class="lb" style="left:{X[k]:.0f}px;top:{lbtop}px;width:{lw}px;margin-left:-{lw/2:.0f}px"><span class="w">{ms.upper()}</span><b>{n}</b>{tag}</span>'
  out+=f'<span class="st casa" style="left:{X[-1]:.0f}px;top:{LY-15}px;width:30px;height:30px;margin-left:-15px"></span>'
  out+=f'<span class="lb" style="left:{X[-1]:.0f}px;top:{lbtop}px;width:{lw}px;margin-left:-{lw-15:.0f}px;text-align:right"><span class="w">&nbsp;</span><b>Casa</b></span>'
  if not nome and not llego: out+=f'<span class="me" style="left:{xm:.0f}px;top:{LY-9}px"></span>'
  if pin: out+=f'<span class="pin" style="left:{max(xm,44):.0f}px;top:{LY-46}px">{pin}</span>'
  more=len(L)-3
  return out+'', more

# C2a: la versión limpia: «Vas aquí» al inicio de la línea, 3 paradas y la casa
def C2a(L,fue=()):
  out,more=_line2(L,fue,me=0.0,pin='Vas aquí',LY=50,lbtop=74)
  mp=f'<p class="hint" style="margin:6px 0 0">Antes de casa, {more} más.</p>' if more>0 else ''
  return card(head(fue,L,'Tu camino a casa'),f'<div class="r3-line" style="height:158px;margin-top:10px">{out}</div>{mp}<p class="hint" style="margin:6px 0 0">Las paradas van en orden. No miden el tiempo.</p>')

# C2b: el punto avanza hacia la próxima parada según lo que llevás pagado de ella
def C2b(L,fue=(),pct=None):
  n,c,ms,ml,p=L[0]; q=p if pct is None else pct
  out,more=_line2(L,fue,me=q/100,pin='Vas aquí',LY=50,lbtop=74,llego=q>=100)
  msg=f'Llevás el {q} % de <b>{n}</b>. Cuando el punto llega a la parada, se va.' if q<100 else f'<b>¡Se fue {n}!</b>'
  mp=f' Antes de casa, {more} más.' if more>0 else ''
  return card(head(fue,L,'Tu camino a casa'),f'<div class="r3-line" style="height:158px;margin-top:10px">{out}</div><p class="body" style="margin:4px 0 0">{msg}</p><p class="hint" style="margin:6px 0 0">El punto avanza con lo que pagás de la próxima. Las paradas no miden el tiempo.{mp}</p>')

# C2c: de a tres paradas, grandes; se desliza de lado para ver las demás
def C2c(L,fue=()):
  st=_stations(L,fue)
  # ventana: la última pasada (o el inicio), la próxima y la siguiente
  win=st[:3]; rest=len(st)-3
  pad=40; gap=(W-2*pad)/2; X=[pad+k*gap for k in range(3)]; LY=54
  out=f'<span class="ln" style="left:0;width:{W}px;top:{LY-4}px;height:8px"></span>'
  n,c,ms,ml,p=L[0]
  xm=X[0]+gap*p/100
  out+=f'<span class="dn" style="left:0;width:{xm:.0f}px;top:{LY-4}px;height:8px"></span>'
  for k,(kind,w,name,cc,ok) in enumerate(win):
    x=X[k]; s=44 if k==1 else 32
    if kind=='ini': out+=f'<span class="st ok" style="left:{x}px;top:{LY-11}px;width:22px;height:22px;margin-left:-11px;--c:var(--muted);border-width:0"></span>'
    elif ok: out+=f'<span class="st ok" style="left:{x}px;top:{LY-16}px;width:32px;height:32px;margin-left:-16px;--c:var(--d{cc});font-size:1rem">✓</span>'
    elif kind=='casa': out+=f'<span class="st casa" style="left:{x}px;top:{LY-18}px;width:36px;height:36px;margin-left:-18px"></span>'
    else: out+=f'<span class="st" style="left:{x}px;top:{LY-s//2}px;width:{s}px;height:{s}px;margin-left:-{s//2}px;--c:var(--d{cc});border-width:{7 if k==1 else 5}px"></span>'
    big=(k==1)
    out+=f'<span class="lb" style="left:{x}px;top:{LY+34}px;width:{gap-6:.0f}px;margin-left:-{(gap-6)/2:.0f}px;{"color:var(--muted)" if ok or kind=="ini" else ""}"><span class="w">{w}</span><b style="font-size:{"1.25rem;font-family:Georgia,serif" if big else "1rem"};line-height:1.2">{name}</b>{"<br><span class=mk-tag style=--c:var(--d"+cc+");margin:4px 0 0>la próxima</span>" if big else ""}</span>'
  out+=f'<span class="me" style="left:{xm:.0f}px;top:{LY-9}px"></span><span class="pin" style="left:{max(xm,44):.0f}px;top:{LY-46}px">Vas aquí</span>'
  dots=''.join(f'<i class="{"on" if i==0 else ""}"></i>' for i in range(1+(rest+2)//3))
  more=f'<p class="hint" style="margin:6px 0 0;text-align:right">Deslizá para ver {rest} {"parada" if rest==1 else "paradas"} más ›</p>' if rest>0 else ''
  return card(head(fue,L,'Tu camino a casa'),f'<div class="r3-line" style="height:178px;margin:12px -24px 0;overflow:hidden"><div style="position:relative;left:24px">{out}</div></div>{more}<div class="r3-dots">{dots}</div>')

V={
 'A3a':('A3a · Lista con casillas',A3a),
 'A3b':('A3b · Lo tachado se junta abajo',A3b),
 'A3c':('A3c · Lista con cuenta regresiva',A3c),
 'C2a':('C2a · Metro, versión limpia',C2a),
 'C2b':('C2b · El punto avanza con lo que pagás',C2b),
 'C2c':('C2c · Metro grande, de a tres paradas',C2c),
}
DESP5=[x for x in CINCO[2:]]; FUE5=[('Tarjeta','g','ene. 2027'),('Microcrédito','o','abr. 2027')]
JOBS=[]
for k in V:
  JOBS.append((f'{k}-hoy',k,HOY,(),'hoy',{}))
  JOBS.append((f'{k}-despues',k,DESP,FUE,'cuando ya se fue la Tarjeta BAC',{}))
  JOBS.append((f'{k}-cinco',k,DESP5,FUE5,'5 deudas, 2 ya se fueron',{}))
# el momento
JOBS+= [('A3a-m1','A3a',HOY,(),'el momento: marcás la casilla',{'w':0,'tick':True}),
        ('A3a-m2','A3a',HOY,(),'el momento: se tacha',{'w':55,'tick':True}),
        ('A3a-m3','A3a',HOY,(),'el momento: tachada',{'w':100,'tick':True}),
        ('C2b-m1','C2b',HOY,(),'el momento: casi llegás',{'pct':88}),
        ('C2b-m2','C2b',HOY,(),'el momento: llegaste a la parada',{'pct':100})]
async def main():
  only=sys.argv[1:]
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for name,k,L,fue,lab,kw in JOBS:
      if only and name not in only and k not in only: continue
      themes=('light','dark') if name.endswith(('hoy','despues')) else ('light',)
      for theme in themes:
        title,fn=V[k]
        r=await shot(br,'r3-'+name,fn(L,fue,**kw),theme,f'{title} · {lab}')
        bad=[x for x in r['fuera'] if not x.startswith(('FIGURE','BUTTON.ach','SPAN.ach','IMG.stk','FIGCAPTION'))]
        if r['errs']!=['Failed to load resource: net::ERR_FILE_NOT_FOUND'] or bad: print(name,theme,r['errs'],bad)
    await br.close()
  for k,seq,dur in (('A3a',['hoy','m1','m2','m3','despues'],[1500,500,300,900,2000]),('C2b',['hoy','m1','m2','despues'],[1400,700,1300,2000])):
    fr=[Image.open(f'fotos/r3-{k}-{s}-dia.png').convert('RGB').resize((440,956)) for s in seq]
    fr[0].save(f'fotos/r3-{k}-anim.gif',save_all=True,append_images=fr[1:],duration=dur,loop=0,optimize=True)
if __name__=='__main__': asyncio.run(main())
