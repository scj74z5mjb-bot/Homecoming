# Maquetas del PRO por categorías: 3 opciones, 3 pantallas cada una, de día y de noche, a 440x956 DPR 3.
# Usa la app v7.70 de beta-prueba (sus estilos reales) y le inyecta el HTML de cada maqueta. Solo para fotos.
import asyncio, os, json, sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath('v770.html'); CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
OUT='maq'; os.makedirs(OUT,exist_ok=True)
def m(n): return '₡'+f'{n:,}'
G=[('Casa',380000,312500,'--cta'),('Comida',220000,96300,'--cta'),('Pasajes o gasolina',90000,41200,'--cta'),('Familia y salud',60000,12000,'--cta'),('Gustitos',50000,58900,'--cta')]
PLAN=sum(g[1] for g in G); GAS=sum(g[2] for g in G); assert PLAN==800000 and GAS==520900
CSS='''.mk-bar{display:block;height:8px;border-radius:999px;background:var(--hair);overflow:hidden;margin-top:10px}
.mk-bar i{display:block;height:100%;border-radius:999px;background:var(--c)}
.mk-seg{display:flex;height:14px;border-radius:999px;overflow:hidden;background:var(--hair);margin:12px 0 6px;gap:2px}
.mk-seg i{display:block;height:100%}
.mk-over{color:var(--text)!important;font-weight:700}
.mk-dot{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--c);margin-right:8px;vertical-align:1px}
.mk-row{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--hair)}
.mk-row .name{flex:1;font-size:.9375rem}.mk-row .name small{display:block;color:var(--muted);font-size:.8125rem;margin-top:2px}
.mk-row .amt{text-align:right;font-variant-numeric:tabular-nums}.mk-row .amt small{display:block;color:var(--muted);font-size:.8125rem;margin-top:2px}
.mk-tot{display:flex;justify-content:space-between;font-weight:700;padding:12px 0 2px}
.mk-pct{color:var(--muted);font-size:.8125rem;margin-left:6px}
.cajita .mk-bar{margin-top:10px}
'''
def bar(p,c,over=False): return f'<span class="mk-bar" style="--c:var({ "--apricot" if over else c})"><i style="width:{min(100,p):.0f}%"></i></span>'
def left(g):
  n,pl,sp,c=g; r=pl-sp
  return (f'Te pasaste {m(-r)}' if r<0 else f'Te quedan {m(r)}')
# ---------- A: una tarjeta «Lo básico, por grupo» con filas y barra ----------
def A1():
  rows=''.join(f'<button class="row-btn" style="flex-wrap:wrap"><div class="name">{n}<small{" class=mk-over" if sp>pl else ""}>{left((n,pl,sp,c))}</small></div><div class="amt">{m(sp)}<small>de {m(pl)}</small></div><span class="chev">›</span>{bar(sp/pl*100,c,sp>pl).replace("mk-bar","mk-bar\" style=\"flex-basis:100%;--c:var("+("--apricot" if sp>pl else c)+")") if False else ""}<span class="mk-bar" style="flex-basis:100%;margin-top:4px;--c:var({"--apricot" if sp>pl else c})"><i style="width:{min(100,sp/pl*100):.0f}%"></i></span></button>' for n,pl,sp,c in G)
  return f'''<h1>Tu plata</h1><p class="lead">Lo que te queda y tu ahorro.</p>
<section class="card" id="mk"><div class="eyebrow">Lo básico, por grupo</div><div class="big">{m(PLAN-GAS)}</div><p class="money">te quedan de {m(PLAN)} este mes</p>
<div class="btnrow" style="margin:14px 0 6px"><button class="btn wide">Anotar un gasto</button></div>{rows}
<button class="add">Cambiar cuánto va a cada grupo</button></section>'''
def A2():
  chips=''.join(f'<button class="chip{" on" if n=="Comida" else ""}" style="display:flex;flex-direction:column;align-items:flex-start;gap:2px;height:auto;padding:10px 12px"><span>{n}</span><small style="font-size:.75rem;opacity:.8">{"pasaste " + m(sp-pl) if sp>pl else "quedan "+m(pl-sp)}</small></button>' for n,pl,sp,c in G)
  return f'<h3>Anotar un gasto</h3><label class="field"><span>¿Cuánto gastaste?</span><input value="12,450" inputmode="decimal"></label><div class="eyebrow" style="margin-top:14px">¿En qué?</div><div class="pf-grid">{chips}</div><div class="btnrow"><button class="btn wide">Anotar</button></div>'
GAST=[('Súper Ñandú','26 de octubre',23400),('Feria del agricultor','25 de octubre',18000),('Panadería','24 de octubre',5100)]
def A3():
  n,pl,sp,c=G[1]
  rows=''.join(f'<div class="mk-row"><div class="name">{a}<small>{d}</small></div><div class="amt">{m(x)}</div><span class="chev">›</span></div>' for a,d,x in GAST)
  return f'<h3>Comida</h3><div class="big">{m(pl-sp)}</div><p class="money">te quedan de {m(pl)} este mes</p>{bar(sp/pl*100,c)}<p class="hint" style="margin-top:6px">Gastaste {m(sp)}</p><div class="btnrow"><button class="btn wide">Anotar en Comida</button></div><div class="eyebrow" style="margin-top:16px">Lo que anotaste</div>{rows}<button class="door"><span>Ver los 14 gastos</span><span class="chev">›</span></button><button class="door"><span>Cambiar cuánto va a Comida</span><span class="chev">›</span></button>'
# ---------- B: cajitas por grupo; tocar una anota en ese grupo ----------
def B1():
  seg=''.join(f'<i style="width:{pl/PLAN*100:.2f}%;background:var({c});opacity:{.35 if True else 1}"></i>' for n,pl,sp,c in G)
  seg2=''.join(f'<i style="width:{min(sp,pl)/PLAN*100:.2f}%;background:var({c})"></i><i style="width:{(pl-min(sp,pl))/PLAN*100:.2f}%;background:transparent"></i>' for n,pl,sp,c in G)
  caj=''.join(f'<button class="cajita"><span class="eyebrow" style="min-height:2.7em">{n}</span><span class="num">{("−"+m(sp-pl)) if sp>pl else m(pl-sp)}</span><span class="sub{" mk-over" if sp>pl else ""}">{"te pasaste" if sp>pl else "de "+m(pl)}</span>{bar(sp/pl*100,c,sp>pl)}<span class="chev" aria-hidden="true">›</span></button>' for n,pl,sp,c in G)
  caj+=f'<button class="cajita"><span class="eyebrow" style="min-height:2.7em">Lo básico al mes</span><span class="num">{m(PLAN)}</span><span class="sub">Cambiar los montos</span><span class="chev" aria-hidden="true">›</span></button>'
  return f'''<h1>Tu plata</h1><p class="lead">Lo que te queda y tu ahorro.</p>
<section class="card" id="mk"><div class="eyebrow">Lo básico este mes</div><div class="big">{m(PLAN-GAS)}</div><p class="money">te quedan de {m(PLAN)}</p>
{bar(GAS/PLAN*100,'--cta')}<p class="hint">Lo que te queda en cada grupo. Tocá uno para anotar ahí.</p>
<div class="cajitas papel" style="margin-top:12px">{caj}</div></section>'''
def B2():
  n,pl,sp,c=G[1]
  rows=''.join(f'<div class="mk-row"><div class="name">{a}<small>{d}</small></div><div class="amt">{m(x)}</div></div>' for a,d,x in GAST[:2])
  return f'<h3>Comida</h3><p class="money" style="margin-top:-4px">Te quedan <b>{m(pl-sp)}</b> de {m(pl)}</p>{bar(sp/pl*100,c)}<label class="field" style="margin-top:16px"><span>¿Cuánto gastaste?</span><input value="12,450" inputmode="decimal"></label><div class="btnrow"><button class="btn wide">Anotar en Comida</button></div><div class="eyebrow" style="margin-top:16px">Lo último</div>{rows}<button class="door"><span>Ver los 14 gastos</span><span class="chev">›</span></button>'
def B3():
  fs=''.join(f'<label class="field"><span><i class="mk-dot" style="--c:var({c})"></i>{n}</span><input value="{pl:,}" inputmode="decimal"></label>' for n,pl,sp,c in G)
  return f'<h3>Cuánto va a cada grupo</h3><p class="body">Al mes. Lo que pongás acá suma lo básico.</p>{fs}<div class="mk-tot"><span>Lo básico al mes</span><span>{m(PLAN)}</span></div><div class="btnrow"><button class="btn wide">Guardar</button></div>'
# ---------- C: «Tu presupuesto», como tu Excel ----------
CE=[('Casa','--cta',[('Alquiler',250000,250000),('Luz',30000,27800),('Agua',15000,13200),('Internet y cable',35000,21500),('Gas',10000,0),('Arreglos de la casa',40000,0)]),
    ('Comida','--cta',[('Súper',160000,71300),('Feria',40000,18000),('Soda y almuerzos',20000,7000)]),
    ('Transporte','--cta',[('Gasolina',60000,35200),('Bus',30000,6000)]),
    ('Familia y salud','--cta',[('Medicinas',20000,12000),('Ayuda a mamá',40000,0),('Salidas en familia',50000,58900)])]
assert sum(x[1] for _,_,r in CE for x in r)==800000 and sum(x[2] for _,_,r in CE for x in r)==520900
DE=[('Tarjeta BAC',140000),('Préstamo Popular',165000),('Carro',215000)]; AH=[('Ahorro de emergencia',60000),('Gastos del año',28708)]
INC=1450000; SAL=800000+520000+60000+28708; QUE=INC-SAL; assert QUE==41292
def pct(x): return f'{x/INC*100:.0f} %'
def grp(n,c,rows,show_sp=True):
  tp=sum(r[1] for r in rows); ts=sum(r[2] for r in rows) if show_sp else None
  rr=''.join(f'<div class="mk-row"><div class="name">{a}{("<small"+(" class=mk-over" if s>p else "")+">gastaste "+m(s)+"</small>") if show_sp else ""}</div><div class="amt">{m(p)}</div><span class="chev">›</span></div>' for a,p,s in rows)
  head=f'<div class="mk-tot" style="padding-top:0"><span><i class="mk-dot" style="--c:var({c})"></i>{n}</span><span>{m(tp)}<span class="mk-pct">{pct(tp)}</span></span></div>'
  return f'<section class="card" style="padding-top:18px">{head}{(bar(ts/tp*100,c)+"<p class=hint style=margin-top:6px>Gastaste "+m(ts)+" de "+m(tp)+"</p>") if show_sp else ""}{rr}<button class="add">+ Agregar en {n}</button></section>'
def C1():
  res=f'''<section class="card"><div class="eyebrow">Tu mes</div>
<div class="mk-row"><div class="name">Entra</div><div class="amt">{m(INC)}</div></div>
<div class="mk-row"><div class="name">Lo básico</div><div class="amt">−{m(800000)}<span class="mk-pct">{pct(800000)}</span></div></div>
<div class="mk-row"><div class="name">Deudas</div><div class="amt">−{m(520000)}<span class="mk-pct">{pct(520000)}</span></div></div>
<div class="mk-row"><div class="name">Ahorro</div><div class="amt">−{m(88708)}<span class="mk-pct">{pct(88708)}</span></div></div>
<div class="mk-tot"><span>Te queda</span><span>{m(QUE)}<span class="mk-pct">{pct(QUE)}</span></span></div></section>'''
  return f'<h1>Tu presupuesto</h1><p class="lead">Como tu Excel: cuánto va a cada cosa y cuánto llevás gastado.</p>{res}'+''.join(grp(n,c,r) for n,c,r in CE[:2])
def C2():
  return '<h3>Súper</h3><p class="money" style="margin-top:-4px">En Comida · al mes <b>₡160,000</b></p>'+bar(71300/160000*100,'--cta')+'<p class="hint" style="margin-top:6px">Gastaste ₡71,300 · te quedan ₡88,700</p><label class="field" style="margin-top:16px"><span>¿Cuánto gastaste?</span><input value="12,450" inputmode="decimal"></label><div class="btnrow"><button class="btn wide">Anotar</button></div><button class="door"><span>Cambiar lo del mes: ₡160,000</span><span class="chev">›</span></button><button class="door"><span>Ver los 6 gastos del Súper</span><span class="chev">›</span></button>'
def C3():
  dd=''.join(f'<div class="mk-row"><div class="name">{a}<small>de Deudas</small></div><div class="amt">{m(p)}</div><span class="chev">›</span></div>' for a,p in DE)
  ah=''.join(f'<div class="mk-row"><div class="name">{a}<small>de Tu plata</small></div><div class="amt">{m(p)}</div><span class="chev">›</span></div>' for a,p in AH)
  return '<h1>Tu presupuesto</h1>'+grp(*CE[2])+grp(*CE[3])+f'<section class="card" style="padding-top:18px"><div class="mk-tot" style="padding-top:0"><span><i class="mk-dot" style="--c:var(--cta)"></i>Deudas</span><span>{m(520000)}<span class="mk-pct">{pct(520000)}</span></span></div>{dd}<p class="hint" style="margin-top:8px">Salen de tu plan. Se cambian en Deudas.</p></section><section class="card" style="padding-top:18px"><div class="mk-tot" style="padding-top:0"><span><i class="mk-dot" style="--c:var(--cta)"></i>Ahorro</span><span>{m(88708)}<span class="mk-pct">{pct(88708)}</span></span></div>{ah}</section>'

# ---------- B con color por grupo (Wil 28 oct 06:16Z: «Las dos»; la barra grande de arriba queda azul) ----------
KL=['#304DB5','#DC6E36','#0E9A7C','#9B4F96','#B98510','#C2578F']; KD=['#4F72E8','#D66A33','#16997B','#B25CA8','#BA870F','#C95C94']
if os.environ.get('PAL')=='dorado':
  KL=KL[:4]+['#9C700D']+KL[5:]
if os.environ.get('PAL')=='nueva':  # paleta nueva para grupos (validada con el validador de dataviz, todos los pares)
  KL=['#304DB5','#A77612','#297A4F','#C0688E','#3D93BF','#8867DA']; KD=['#B5C6FF','#B17F21','#37875A','#D06C98','#2794C6','#7B5FC3']
def KCSS(dark): return ':root{'+''.join(f'--k{i+1}:{c};' for i,c in enumerate(KD if dark else KL))+'}'
GC=[(n,pl,sp,k) for (n,pl,sp,_),k in zip(G,['--k2','--k3','--k5','--k4','--k6'])]
def B1c():
  caj=''.join(f'<button class="cajita"><span class="eyebrow" style="min-height:2.7em"><i class="mk-dot" style="--c:var({c})"></i>{n}</span><span class="num">{("−"+m(sp-pl)) if sp>pl else m(pl-sp)}</span><span class="sub{" mk-over" if sp>pl else ""}">{"te pasaste" if sp>pl else "de "+m(pl)}</span>{bar(sp/pl*100,c)}<span class="chev" aria-hidden="true">›</span></button>' for n,pl,sp,c in GC)
  caj+=f'<button class="cajita"><span class="eyebrow" style="min-height:2.7em">Lo básico al mes</span><span class="num">{m(PLAN)}</span><span class="sub">Cambiar montos y colores</span><span class="chev" aria-hidden="true">›</span></button>'
  return f'''<h1>Tu plata</h1><p class="lead">Lo que te queda y tu ahorro.</p>
<section class="card" id="mk"><div class="eyebrow">Lo básico este mes</div><div class="big">{m(PLAN-GAS)}</div><p class="money">te quedan de {m(PLAN)}</p>
{bar(GAS/PLAN*100,'--cta')}<p class="hint">Lo que te queda en cada grupo. Tocá uno para anotar ahí.</p>
<div class="cajitas papel" style="margin-top:12px">{caj}</div></section>'''
def B2c():
  n,pl,sp,c=GC[1]
  rows=''.join(f'<div class="mk-row"><div class="name">{a}<small>{d}</small></div><div class="amt">{m(x)}</div></div>' for a,d,x in GAST[:2])
  return f'<h3><i class="mk-dot" style="--c:var({c});width:14px;height:14px"></i>Comida</h3><p class="money" style="margin-top:-4px">Te quedan <b>{m(pl-sp)}</b> de {m(pl)}</p>{bar(sp/pl*100,c)}<label class="field" style="margin-top:16px"><span>¿Cuánto gastaste?</span><input value="12,450" inputmode="decimal"></label><div class="btnrow"><button class="btn wide">Anotar en Comida</button></div><div class="eyebrow" style="margin-top:16px">Lo último</div>{rows}<button class="door"><span>Ver los 14 gastos</span><span class="chev">›</span></button>'
def B3c():
  fs=''.join(f'<div style="display:flex;gap:10px;align-items:flex-end"><button aria-label="Color de {n}" style="flex:none;width:48px;height:48px;border-radius:14px;border:1px solid var(--hair);background:var(--card);display:grid;place-items:center"><i style="display:block;width:22px;height:22px;border-radius:50%;background:var({c})"></i></button><label class="field" style="flex:1;margin:0"><span>{n}</span><input value="{pl:,}" inputmode="decimal"></label></div>' for n,pl,sp,c in GC)
  return f'<h3>Cuánto va a cada grupo</h3><p class="body">Al mes. Tocá el color para cambiarlo.</p><div style="display:grid;gap:12px">{fs}</div><div class="mk-tot"><span>Lo básico al mes</span><span>{m(PLAN)}</span></div><div class="btnrow"><button class="btn wide">Guardar</button></div>'
def B4c():
  sel='--k3'
  NM={'nueva':['','Dorado','Verde','Rosado','Celeste','Violeta']}.get(os.environ.get('PAL'),['','Naranja','Verde','Morado','Dorado','Rosado'])
  cs=''.join(f'<span style="display:grid;justify-items:center;gap:4px"><button aria-label="{NM[i]}" style="width:52px;height:52px;border-radius:50%;padding:0;border:{"3px solid var(--text)" if f"--k{i+1}"==sel else "1px solid var(--hair)"};background:var(--card);display:grid;place-items:center"><i style="display:block;width:36px;height:36px;border-radius:50%;background:var(--k{i+1})"></i></button><small style="font-size:.8125rem;color:var(--text){";font-weight:700" if f"--k{i+1}"==sel else ""}">{NM[i]}</small></span>' for i in range(1,6))
  n,pl,sp,c=GC[1]
  prev=f'<div class="cajitas papel" style="grid-template-columns:1fr;margin-top:16px;background:transparent;padding:0"><div class="cajita" style="background:var(--ink);border-color:var(--hair)"><span class="eyebrow"><i class="mk-dot" style="--c:var({sel})"></i>{n}</span><span class="num">{m(pl-sp)}</span><span class="sub">de {m(pl)}</span>{bar(sp/pl*100,sel)}</div></div>'
  return f'<h3>Color de Comida</h3><p class="body">Se ve en su cajita y en su barrita.</p><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:12px;justify-items:center">{cs}</div>{prev}<div class="btnrow"><button class="btn wide">Listo</button></div>'
SCR=[('A1','view',A1,'#mk'),('A2','sheet',A2,None),('A3','sheet',A3,None),
     ('B1','view',B1,'#mk'),('B2','sheet',B2,None),('B3','sheet',B3,None),
     ('D1','view',B1c,'#mk'),('D2','sheet',B2c,None),('D3','sheet',B3c,None),('D4','sheet',B4c,None),
     ('C1','view',C1,None),('C2','sheet',C2,None),('C3','view',C3,None)]
async def main():
  only=sys.argv[1:] 
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    for theme in ('light','dark'):
      for name,kind,fn,anchor in SCR:
        if only and name not in only: continue
        ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme=theme)
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda c: errs.append(c.text) if c.type=='error' else None)
        await pg.goto(APP); await pg.wait_for_timeout(400)
        await pg.evaluate("S=sample();S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:true,g:[],q:{on:false,a:0}};save();tab='savings';render()")
        await pg.wait_for_timeout(900)
        await pg.evaluate("()=>{try{endTour()}catch(e){}}")
        await pg.add_style_tag(content=KCSS(theme=='dark')+CSS+'#toast,.tour,.tour-hole,.tour-block{display:none!important}')
        html=fn()
        if kind=='view':
          await pg.evaluate("h=>{const v=document.getElementById('view');v.innerHTML=h;}",html)
          await pg.evaluate("()=>window.scrollTo(0,0)")
        else:
          if name.startswith('C'):
            await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",C1())
          elif name.startswith('A'):
            await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",A1())
          elif name.startswith('D'):
            await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",B1c())
          else:
            await pg.evaluate("h=>{document.getElementById('view').innerHTML=h;window.scrollTo(0,0)}",B1())
          await pg.evaluate("h=>openSheet(h)",html)
        await pg.wait_for_timeout(900)
        ov=await pg.evaluate("()=>{const W=innerWidth;return [...document.querySelectorAll('#view *, #sheet *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)}).slice(0,5).map(e=>e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().right))}")
        f=f'{OUT}/{({"nueva":"E","dorado":"F"}[os.environ["PAL"]]+name[1:]) if os.environ.get("PAL") in ("nueva","dorado") and name[0]=="D" else name}-{"dia" if theme=="light" else "noche"}.png'
        await pg.screenshot(path=f)
        print(json.dumps({'s':name,'t':theme,'errs':errs,'fuera':ov},ensure_ascii=False))
        await ctx.close()
    await br.close()
asyncio.run(main())
