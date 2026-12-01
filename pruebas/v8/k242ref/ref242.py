# ref242.py · referencia aparte de Revisión para K242 (spec 6v8.108 con K179 y K242), escrita desde el spec, sin leer el código de la app.
# El motor del mes (sim, split, dmin, rank) es el de pruebas/modelo_ind_mp.py, copiado sin cambiar: lo escribió el adversario de la revisión
# de la v7.59 desde el spec (regla 12), con el cambio H4 del 16 oct. Lo nuevo aquí: la partición del pago de la bienvenida con respuesta
# (6v8.108 convención 3), su capital en la base del mes (convención 2), las filas del mes con P6 (lo ya pagado), y K242 (cuando llegue el spec).
import math
def c2(x): return math.floor(x*100+0.5)/100
def dmin(d):
    if d['balance']<=.005: return 0
    return math.ceil(min(d['min'],d['ins']+c2(d['balance']+c2(d['balance']*d['apr']/1200)))-.005)
def rank(ds,method):
    idx=[i for i,d in enumerate(ds) if d['balance']>.005 and d.get('type')!='cuotas']
    k=lambda i:(1 if ds[i].get('onb') else 0)
    if method=='avalanche': return sorted(idx,key=lambda i:(k(i),-ds[i]['apr'],ds[i]['balance']))
    return sorted(idx,key=lambda i:(k(i),ds[i]['balance']))
def sim(ds,budget,method,anot=None):
    ds=[dict(d) for d in ds]; alloc=[0]*len(ds); interest=0; payoff={}
    if sum(d['balance'] for d in ds)<=.005: return dict(ok=True,months=0,interest=0,alloc=alloc,payoff=payoff,base=list(alloc))
    for m in range(1,1201):
        for d in ds:
            it=c2(max(d['balance'],0)*d['apr']/1200)
            if m==1 and anot and d['id'] in anot and d['balance']>.005: it=max(it,c2(anot[d['id']]))
            d['balance']=c2(d['balance']+it); interest=c2(interest+it)
        pot=c2(budget)
        for i,d in enumerate(ds):
            if d['balance']>.005 and d['ins']>0:
                f=c2(min(d['ins'],pot)); pot=c2(pot-f)
                if m==1: alloc[i]=c2(alloc[i]+f)
        for i,d in enumerate(ds):
            p=c2(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=c2(d['balance']-p); pot=c2(pot-p)
            if m==1: alloc[i]=c2(alloc[i]+p)
        if m==1: base=list(alloc)
        for i in rank(ds,method):
            if pot<=.005: break
            p=c2(min(pot,ds[i]['balance'])); ds[i]['balance']=c2(ds[i]['balance']-p); pot=c2(pot-p)
            if m==1: alloc[i]=c2(alloc[i]+p)
        for d in ds:
            if d['balance']<=.005 and d['id'] not in payoff: payoff[d['id']]=m
        if sum(max(d['balance'],0) for d in ds)<=.005: return dict(ok=True,months=m,interest=interest,alloc=alloc,payoff=payoff,base=base)
    return dict(ok=False,months=None,interest=interest,alloc=alloc,payoff=payoff,base=base)
def split(al):
    r=[math.floor(x+1e-9) for x in al]; left=round(sum(al))-sum(r)
    for i in sorted([i for i in range(len(al)) if al[i]>0],key=lambda i:-(al[i]-r[i])):
        if left>0: r[i]+=1; left-=1
    return r
# ---- lo nuevo (desde el spec)
import os
P5=os.environ.get('P5','normales')   # 6v8.114 punto 5: 'normales' (lo construido, bc7fcfbc) o 'bienvenida' (la otra lectura)
def arriba(x): return math.ceil(c2(x)-.005)   # hacia arriba a la unidad, desde el céntimo (dueMin: ceil(x − 0.005))
def mitad(x): return math.floor(x+0.5)       # al entero, la mitad hacia arriba (Math.round)
def split64(ref,ids):
    """6bh.3 (K064): el reparto de siempre (hacia abajo y lo que sobra a los decimales más grandes); después ninguna parte baja de c hacia arriba
    (c = lo que el motor paga antes de lo de más: póliza y mínimo, sin pasar de lo que se debe) ni, si la deuda termina en el mes 1, de lo que falta
    para terminarla hacia arriba. Lo que hace falta sale de la deuda con más «lo de más» primero (no de una que termina); si ninguna puede, el total sube.
    Devuelve (partes, c, termina)."""
    al=ref['alloc']; ba=ref['base']; n=len(al)
    fin=[ref['payoff'].get(ids[i])==1 and al[i]>.005 for i in range(n)]
    r=split(al); piso=[arriba(al[i]) if fin[i] else arriba(ba[i]) for i in range(n)]
    falta=0
    for i in range(n):
        if r[i]<piso[i]: falta+=piso[i]-r[i]; r[i]=piso[i]
    for i in sorted([i for i in range(n) if not fin[i] and al[i]-ba[i]>.005],key=lambda i:-(al[i]-ba[i])):
        if falta<=0: break
        g=min(falta,r[i]-piso[i]); r[i]-=g; falta-=g
    return r,ba,fin
def est(x,apr,cur):  # estInterest: colones enteros en ₡, céntimos en otras monedas (6v8.108 punto 5; 6l U2 regla 3)
    v=x*apr/1200
    return math.floor(v+0.5) if cur=='₡' else math.floor(v*100+0.5)/100
def particion(d,total,bal_d,cur):
    """6v8.108 convención 3 (lectura 1): póliza de d en un préstamo (sin pasar de total), interés estInterest(S0), S0=(B+total−ins)/(1+apr/1200);
    tope de P2: si el interés >= total−ins, interés = total−ins y capital 0. B = saldo de hoy más el capital de otros pagos normales de d este mes."""
    ins=min(d['ins'],total) if d['type']=='loan' else 0
    S0=(bal_d+total-ins)/(1+d['apr']/1200); it=est(S0,d['apr'],cur)
    if it>=total-ins: it=total-ins
    return dict(ins=ins,interest=it,capital=c2(total-it-ins))
def reparto(sub,budget,method,anot):
    """monthSplit sobre las deudas `sub` (saldos de inicio de mes) con `budget`: (partes, c, termina) por deuda de sub."""
    ref=sim(sub,budget,method,{k:v for k,v in anot.items() if v and any(d['id']==k for d in sub)})
    return split64(ref,[d['id'] for d in sub])
def filas(ds,pays,budget,method,ym,cur='₡',k242=None):
    """Lo que pide cada deuda este mes (las filas de «Pagos de este mes»): {id: [pide, pagado al entero, parte]}.
    pays: pagos normales de este mes {debt, total, interest, ins} y el de la bienvenida {pre:1, to, total}. Sin pagos extra.
    k242: None (antes de K242), 'banco' (punto 4: cada una pide lo que cobra el banco) o 'cero' (la otra lectura de la tarjeta del 1 dic 00:54Z:
    tarjetas y préstamos piden 0, las compras a cuotas su cuota, como «cubierto»)."""
    by={d['id']:d for d in ds}; cap={d['id']:0 for d in ds}; anot={d['id']:0 for d in ds}; T={d['id']:0 for d in ds}; onb={d['id']:0 for d in ds}
    for p in pays:
        if not p['date'].startswith(ym) or p.get('extra'): continue
        if p.get('pre') and p.get('to') in by: continue
        if p['debt'] in by:
            cap[p['debt']]+=max(0,p['total']-p['interest']-p['ins']); anot[p['debt']]+=p['interest']; T[p['debt']]+=p['total']
    for p in pays:
        if p.get('pre') and p.get('to') in by and p['date'].startswith(ym):
            d=by[p['to']]; pt=particion(d,p['total'],c2(d['balance']+cap[d['id']]),cur)
            cap[d['id']]+=pt['capital']; anot[d['id']]+=pt['interest']; T[d['id']]+=p['total']; onb[d['id']]+=p['total']
    start=[dict(d,balance=c2(d['balance']+cap[d['id']])) for d in ds]
    parte,c,fin=reparto(start,budget,method,anot)
    parte={d['id']:parte[i] for i,d in enumerate(ds)}; c={d['id']:c[i] for i,d in enumerate(ds)}; fin={d['id']:fin[i] for i,d in enumerate(ds)}
    falta_fin={}
    ref0=sim(start,budget,method,{k:v for k,v in anot.items() if v}); al0={d['id']:ref0['alloc'][i] for i,d in enumerate(ds)}
    # 6v8.108 punto 5: lo pagado se redondea a la unidad antes de repartir (Math.round)
    Tr={k:mitad(v) for k,v in T.items()}
    extra={}
    if k242:
        # 6v8.114 (K242). Puntos 2 y 5: lo que d pasa su parte, hasta el total del pago de la bienvenida, cuenta dentro del pago al mes.
        fijas={}
        while True:
            nuevas=[d['id'] for d in ds if d['id'] not in fijas and onb[d['id']]>0 and Tr[d['id']]>parte[d['id']]]
            if not nuevas: break
            for k in nuevas:
                # punto 5 (bc7fcfbc): los pagos normales llenan la parte primero, así el exceso es primero de la bienvenida (a lo sumo su total).
                # P5=bienvenida es la otra lectura que el spec nombra (la bienvenida llena la parte primero): solo cuenta lo que la bienvenida sola pasa.
                ex=min(mitad(onb[k]),Tr[k]-parte[k]) if P5=='normales' else max(0,min(mitad(onb[k]),mitad(onb[k])-parte[k]))
                fijas[k]=parte[k]+ex
            # punto 3: las demás se reparten Math.round(pago al mes) − lo que cuenta para las fijas, con el mismo reparto (unidades enteras)
            resto=[d for d in start if d['id'] not in fijas]; B2=mitad(budget)-sum(fijas.values())
            if not resto: break
            cobra=sum(dmin(d) for d in resto)
            if B2>=cobra-.005:
                p2,c2_,f2=reparto(resto,B2,method,anot)
                for i,d in enumerate(resto): parte[d['id']]=p2[i]; c[d['id']]=c2_[i]; fin[d['id']]=f2[i]
            else:
                # punto 4: no alcanza para lo que cobran las demás
                for d in resto:
                    if k242=='banco' or d['type']=='cuotas': parte[d['id']]=dmin(d)
                    else: parte[d['id']]=0
                    c[d['id']]=parte[d['id']]; fin[d['id']]=False
            for k,v in fijas.items(): parte[k]=v; c[k]=0; fin[k]=False
        extra['fijas']=fijas
    out={}
    for d in ds:
        k=d['id']
        # 6bh.3, «Pago a medias»: Faltan = máx(0, parte − lo pagado al entero, c − lo pagado hacia arriba, y si termina: lo que falta hacia arriba)
        pide=max(0,parte[k]-Tr[k],arriba(c[k]-T[k]) if c[k]>.005 else 0)
        out[k]=[pide,Tr[k],parte[k]]
    return out
