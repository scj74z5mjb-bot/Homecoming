import os as _os
APP='file://'+_os.path.abspath(_os.environ.get('APP_HTML') or _os.path.join(_os.path.dirname(__file__),'..','app','index.html'))   # APP_HTML=ruta: correrla contra otra copia (para ver que falla con la versión anterior)
CHROME=_os.environ.get('CHROME') or None
# Independent re-implementation of the engine rules (spec §3 / v6.15 port) to cross-check the app's simulate()
import asyncio,json,random,math
from playwright.async_api import async_playwright
def cents(x): return math.floor(x*100+0.5)/100
def rank(ds,method):
    idx=[i for i,d in enumerate(ds) if d['balance']>.005]
    # spec 6l (D1 = no): una compra a cuotas (type 'cuotas') va de última mientras haya otra deuda con interés; si solo quedan cuotas, manda el orden normal (la más chica)
    hot=any(ds[i]['apr']>0 for i in idx)
    # spec 6l Q (decidido 5 oct, «dale a todo»): lo de más nunca va a «Faltan de anotar» (la deuda de la bienvenida, onb) mientras quede una deuda tuya;
    # va antes a tus compras a cuotas, aunque «Faltan de anotar» cobre intereses. Ella recibe solo su pago (el mínimo de la vuelta de arriba)
    c=lambda i: 2 if ds[i].get('onb') is True else (1 if hot and ds[i].get('type')=='cuotas' else 0)
    if method=='avalanche': return sorted(idx,key=lambda i:(c(i),-ds[i]['apr'],ds[i]['balance']))
    return sorted(idx,key=lambda i:(c(i),ds[i]['balance']))
def rank_x(ds,method):
    # spec 6l S (8, P2 b, Wilmer 6 oct, v7.59) · el reparto de lo de más nunca incluye una compra a cuotas (type 'cuotas'): si solo quedan compras a cuotas, lo de más queda libre.
    # rank (arriba) sigue ordenando para decir cuál va primera; solo el reparto las deja fuera. «Faltan de anotar» sigue de última (6l Q)
    return [i for i in rank(ds,method) if ds[i].get('type')!='cuotas']
def est_interest(balance,apr,cur):
    """6l U2 regla 1 · el interés del mes que trae «Ya pagué»: saldo × tasa ÷ 1200 a la unidad que se muestra. Colones: al colón con floor(x+0.5) (Math.round de la app; NO el round() de Python, que
    redondea las mitades al par: round(1234.5)=1234 y la app da 1235); toda otra moneda: al céntimo con cents(), el de arriba (US$2.675 → 2.68, no 2.67)."""
    x=balance*apr/1200
    return math.floor(x+0.5) if cur=='₡' else cents(x)
def due_min(d):
    """Lo que el banco puede cobrar este mes (6e5 B): el mínimo, o lo que se debe si es menos."""
    if d['balance']<=.005: return 0
    return math.ceil(min(d['min'],d['ins']+cents(d['balance']+cents(max(d['balance'],0)*d['apr']/1200)))-.005)   # colones enteros, hacia arriba
def sim(debts,budget,method,one_time=0,seq=None,hits=None):
    """Reglas del spec §3 y 6e5, escritas aparte del código de la app.
    Devuelve (ok, meses, intereses, payoff, short, alloc_mes1, target_mes1)."""
    ds=[dict(d) for d in debts]; interest=0; payoff={}; alloc=[0]*len(ds); target=None
    if sum(d['balance'] for d in ds)<=.005: return (True,0,0,payoff,False,alloc,None)
    budget=cents(budget)
    if budget < cents(sum(due_min(d) for d in ds))-.005:   # pago bajo los mínimos (lo que se puede cobrar): no se simula
        return (False,None,0,payoff,True,None,None)
    carry=0
    for month in range(1,1201):
        opening=sum(d['balance'] for d in ds)
        for d in ds:
            it=cents(max(d['balance'],0)*d['apr']/1200); d['balance']=cents(d['balance']+it); interest=cents(interest+it)
        pot=cents(budget+(one_time if month==1 else 0)+carry); full=pot>=budget-.005; carry=0
        if pot<0: carry=pot; pot=0                      # el gasto que no alcanza sigue el mes siguiente
        for i,d in enumerate(ds):
            if d['balance']>.005 and d['ins']>0:
                f=cents(min(d['ins'],pot)); pot=cents(pot-f)
                if month==1: alloc[i]=cents(alloc[i]+f)
        for i,d in enumerate(ds):
            p=cents(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=cents(d['balance']-p); pot=cents(pot-p)
            if month==1: alloc[i]=cents(alloc[i]+p)
        order=rank_x(ds,method); hit=[]
        if month==1: target=order[0] if order else None
        for i in order:
            if pot<=.005: break
            p=cents(min(pot,ds[i]['balance'])); ds[i]['balance']=cents(ds[i]['balance']-p); pot=cents(pot-p)
            if seq is not None and p>.005 and i not in seq: seq.append(i)   # 6l · orden de ataque (el paso 4 lo compara)
            if p>.005: hit.append(i)
            if month==1: alloc[i]=cents(alloc[i]+p)
        if month==1 and one_time>0:   # v7.61 · spec 17b (p10 A): lo que sobra de un pago de una sola vez, después de las que reciben lo de más, va a las compras a cuotas, en el orden de rank con los saldos de hoy
            one=cents(min(pot,one_time))
            for i in [j for j in rank(debts,method) if debts[j].get('type')=='cuotas']:
                if one<=.005: break
                p=cents(min(one,ds[i]['balance'])); ds[i]['balance']=cents(ds[i]['balance']-p); one=cents(one-p); pot=cents(pot-p)
                if p>.005: hit.append(i)
                if month==1: alloc[i]=cents(alloc[i]+p)
        if hits is not None: hits.append(hit)   # 6l · mes a mes, a qué deudas les llega plata de más (el paso 4 ve dónde se separan los caminos)
        for d in ds:
            if d['balance']<=.005 and d['id'] not in payoff: payoff[d['id']]=month
        bal=cents(sum(max(d['balance'],0) for d in ds))
        if bal<=.005: return (True,month,interest,payoff,False,alloc,target)
        if full and carry==0 and month>2 and bal>=opening-.005: return (False,None,interest,payoff,False,alloc,target)
    return (False,None,interest,payoff,False,alloc,target)
def cobro_mes1(debts,budget):
    """spec 6bh.3 (K064) · c de cada deuda: lo que el motor le paga en el mes 1 antes de lo de más (la póliza y el mínimo, sin pasar de lo
    que se debe), con las mismas vueltas de sim(): primero el interés del mes, después las pólizas y después los mínimos, del pago del mes."""
    ds=[dict(d) for d in debts]; c=[0]*len(ds); pot=cents(budget)
    for d in ds:
        d['balance']=cents(d['balance']+cents(max(d['balance'],0)*d['apr']/1200))
    for i,d in enumerate(ds):
        if d['balance']>.005 and d['ins']>0:
            f=cents(min(d['ins'],pot)); pot=cents(pot-f); c[i]=cents(c[i]+f)
    for i,d in enumerate(ds):
        p=cents(min(d['balance'],max(0,d['min']-d['ins']),pot)); d['balance']=cents(d['balance']-p); pot=cents(pot-p); c[i]=cents(c[i]+p)
    return c
def split(alloc,c=None,clears=None):
    """Colones enteros; la suma es la de antes (round de la suma exacta). Hasta la v7.108: cada parte hacia abajo y los colones que
    faltan, de a uno, a las de más fracción. spec 6bh.3 (K064, v7.109, con las correcciones de 8d6e0ab8): ninguna parte queda bajo
    c hacia arriba al colón (c: lo que cobra el banco, cobro_mes1), y la de una deuda que el plan deja en cero este mes (clears) no
    baja de lo que falta para terminarla (su parte exacta) hacia arriba. Cada colón que eso pide sale de otra que recibe lo de más
    (alloc − c) y no termina este mes, la de más lo de más primero, sin bajarla de su piso. Si nadie puede darlo, el total sube
    (como mucho ₡1 por deuda). Escrito desde el texto de 6bh.3, no desde el código. Sin c, la regla de antes."""
    r=[math.floor(x+1e-9) for x in alloc]; left=round(sum(alloc))-sum(r)
    for i in sorted([i for i in range(len(alloc)) if alloc[i]>0],key=lambda i:-(alloc[i]-r[i])):
        if left>0: r[i]+=1; left-=1
    if c is None: return r
    clears=clears or [False]*len(alloc)
    lo=[max(math.ceil(c[i]-1e-9),math.ceil(alloc[i]-1e-9) if clears[i] else 0) if alloc[i]>0 else 0 for i in range(len(alloc))]; falta=0
    for i in range(len(r)):
        if alloc[i]>0 and r[i]<lo[i]: falta+=lo[i]-r[i]; r[i]=lo[i]
    for i in sorted([i for i in range(len(alloc)) if alloc[i]-c[i]>.005 and not clears[i]],key=lambda i:-(alloc[i]-c[i])):
        while falta>0 and r[i]>lo[i]: r[i]-=1; falta-=1
    return r
def termina(ds,payoff):
    """Las que el plan deja en cero en el mes 1 (para el piso de split)."""
    return [d['balance']>.005 and payoff.get(d['id'])==1 for d in ds]
random.seed(7); cases=[]
for k in range(120):
    n=random.randint(1,5); debts=[]
    for j in range(n):
        loan=random.random()<.5; bal=random.choice([random.randint(50,2000)*1000,random.randint(1,40)*250000])
        apr=round(random.uniform(0,40),2) if random.random()<.9 else 0
        mn=max(5000,round(bal*random.uniform(.02,.08),-3)); ins=round(random.uniform(0,15000),-2) if loan and random.random()<.5 else 0
        debts.append({'id':f'd{j}','name':f'D{j}','balance':bal,'apr':apr,'min':mn,'due':random.randint(1,28),'ins':min(ins,mn)})
    mins=sum(d['min'] for d in debts); budget=mins+random.choice([0,0,10000,50000,150000,400000])
    cases.append((debts,budget))
# v7.25 · casos nuevos: gasto sorpresa mayor que el pago, pago bajo los mínimos, deudas ya en cero
random.seed(11); extra_cases=[]
for k in range(60):
    debts,budget=random.choice(cases); debts=[dict(d) for d in debts]
    extra_cases.append(('sorpresa',debts,budget,-round(random.uniform(.2,4)*budget,-3)))
for k in range(40):
    debts,budget=random.choice(cases); debts=[dict(d) for d in debts]; m=sum(d['min'] for d in debts)
    extra_cases.append(('bajo_minimos',debts,max(0,m-random.randint(1,int(m//1000))*1000),0))   # int(): Python 3.12+ ya no acepta un float en randint (m es float); misma serie al azar
for k in range(60):
    debts,budget=random.choice(cases); debts=[dict(d) for d in debts]
    for d in debts:
        r=random.random()
        if r<.25: d['balance']=0
        elif r<.45: d['balance']=random.randint(1,90)*1000
    extra_cases.append(('en_cero',debts,budget,0))
# v7.25 (revisión): una deuda debe menos que su mínimo y el pago cubre lo que se cobra pero no los mínimos de cara
random.seed(13)
for k in range(40):
    debts,budget=random.choice([c for c in cases if len(c[0])>1]); debts=[dict(d) for d in debts]
    d=random.choice(debts); d['balance']=round(random.uniform(.1,.9)*max(0,d['min']-d['ins']),-2)+100
    lo=cents(sum(due_min(x) for x in debts)); hi=sum(x['min'] for x in debts if x['balance']>.005)
    extra_cases.append(('bajo_su_minimo',debts,random.choice([lo,round((lo+hi)/2),hi]),0))
# spec 6l · compras a cuotas (type 'cuotas'): tasa 0, saldo = cuota × cuotas que faltan, mínimo = cuota. Lo de más no les llega mientras haya una deuda con interés; si solo quedan cuotas, va a la más chica
random.seed(17); cuotas_cases=[]
for k in range(44):
    debts=[]; nc=random.randint(1,4); nh=random.randint(0,2) if k<36 else 0   # las últimas 8: solo compras a cuotas
    for j in range(nc):
        cuota=random.randint(5,60)*1000; left=random.randint(1,24)
        debts.append({'id':f'c{j}','name':f'C{j}','type':'cuotas','balance':cuota*left,'apr':0,'min':cuota,'due':random.randint(1,28),'ins':0})
    for j in range(nh):
        bal=random.randint(100,3000)*1000; apr=round(random.uniform(8,40),2)
        debts.append({'id':f'h{j}','name':f'H{j}','type':random.choice(['card','loan']),'balance':bal,'apr':apr,'min':max(5000,round(bal*random.uniform(.02,.08),-3)),'due':random.randint(1,28),'ins':0})
    random.shuffle(debts); mins=sum(d['min'] for d in debts)
    cuotas_cases.append((debts,mins+random.choice([0,10000,20000,50000,150000])))
# v7.59 (P2 b) · un préstamo al 0 % (type 'loan') no es compra a cuotas: SÍ recibe lo de más. Compras a cuotas con tarjeta, préstamo al 0 % y «Faltan de anotar»
random.seed(29)
for k in range(40):
    debts=[]
    for j in range(random.randint(1,3)):
        cuota=random.randint(5,60)*1000; left=random.randint(1,24)
        debts.append({'id':f'c{j}','name':f'C{j}','type':'cuotas','balance':cuota*left,'apr':0,'min':cuota,'due':random.randint(1,28),'ins':0})
    bal=random.randint(50,900)*1000; debts.append({'id':'z0','name':'Z0','type':'loan','balance':bal,'apr':0,'min':max(5000,round(bal*.05,-3)),'due':random.randint(1,28),'ins':0})
    if k%2: debts.append({'id':'h9','name':'H9','type':'card','balance':random.randint(100,900)*1000,'apr':round(random.uniform(8,40),2),'min':20000,'due':9,'ins':0})
    random.shuffle(debts); mins=sum(due_min(d) for d in debts)
    cuotas_cases.append((debts,mins+random.choice([0,10000,30000,80000,200000])))
# v7.61 · spec 17b · un pago de una sola vez con compras a cuotas (¿Y si…? «Pongo un pago extra»): chico (no llega a las cuotas), mediano (a algunas) y grande (a todas). Fallan con la v7.60.2, donde lo que sobra se perdía
random.seed(1761)
for k in range(90):
    debts,budget=random.choice(cuotas_cases); debts=[dict(d) for d in debts]; tot=sum(d['balance'] for d in debts)
    extra_cases.append(('extra_cuotas',debts,budget,round(random.choice([.05,.2,.4,.6,.8,1.1])*tot,-3)))
# spec 6l Q (1) · «Faltan de anotar» (onb:true) con tus deudas: tarjetas, préstamos y compras a cuotas; ella cobra intereses (a veces la más cara o la más pequeña)
random.seed(23); faltan_cases=[]
for k in range(120):
    own=[]
    for j in range(random.randint(1,3)):
        ty=random.choice(['card','loan','cuotas'])
        if ty=='cuotas':
            cuota=random.randint(5,60)*1000; left=random.randint(1,24)
            own.append({'id':f'm{j}','name':f'M{j}','type':'cuotas','balance':cuota*left,'apr':0,'min':cuota,'due':random.randint(1,28),'ins':0})
        else:
            bal=random.choice([random.randint(20,900)*1000,random.randint(1,12)*250000]); apr=random.choice([0,8,12,20,30,36.48,45])
            own.append({'id':f'm{j}','name':f'M{j}','type':ty,'balance':bal,'apr':apr,'min':max(2000,round(bal*random.uniform(.03,.1),-3)),'due':random.randint(1,28),'ins':0})
    ob=random.choice([10000,40000,150000,700000]); f={'id':'onb','name':'Faltan de anotar','type':'loan','onb':True,'balance':ob,'apr':random.choice([20,36.48,50]),'min':max(1000,round(ob*.05,-3)),'due':15,'ins':0}
    ds=own+[f] if random.random()<.5 else [f]+own
    faltan_cases.append((ds,sum(d['min'] for d in ds)+random.choice([1000,15000,60000,250000])))
# v7.61 · la fecha quieta (spec «Reglas exactas de la fecha quieta», F1 a F7, Wilmer 14 oct). Reemplaza la prueba B6 de la v7.59, que marcaba «pagada» sin bajar el saldo (pagos con ₡1,000,000,000 de interés).
# Cada escenario: las deudas como estaban el 1.º del mes; pagos normales de este mes (enteros, a medias o de más, F5), extra de este mes (bajan el saldo y no vuelven a la base, F3) y normales del mes pasado (no cuentan);
# el saldo de hoy = el del 1.º − el capital de lo pagado. La fecha y N los da el modelo aparte (fechaquieta_ref.py, escrito por otro agente solo desde el spec, sin ver el código) y se comparan con lo que usan los pasos 2 y 5.
import sys as _sys; _sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__))); import fechaquieta_ref as FQ
def fq_casos(n=300,seed=761):
    rnd=random.Random(seed); out=[]
    while len(out)<n:
        base=[]
        for i in range(rnd.randint(1,4)):
            if rnd.random()<.18:
                k=rnd.randint(2,14); q=rnd.choice([8000,15000,32000]); base.append({'id':f'q{i}','name':f'Q{i}','type':'cuotas','onb':False,'balance':q*k,'apr':0,'min':q,'due':rnd.randint(1,28),'ins':0}); continue
            b=rnd.randint(20,2500)*1000; apr=rnd.choice([0,12,18,24,30,36.48,rnd.randint(1,45)]); ins=rnd.choice([0,0,0,1500,3200])
            mn=max(ins+1000,math.floor(b*rnd.choice([.03,.05,.1]))+rnd.choice([0,0,.45]))
            if rnd.random()<.15: b=rnd.randint(2,9)*1000; mn=max(mn,b+ins+500)   # debe menos que su mínimo
            base.append({'id':f'd{i}','name':f'D{i}','type':rnd.choice(['card','loan']),'onb':False,'balance':b,'apr':apr,'min':mn,'due':rnd.randint(1,28),'ins':ins})
        bud=sum(due_min(d) for d in base)+rnd.choice([0,0,1000,15000,60000,250000])
        out.append((base,bud,rnd.choice(['snowball','avalanche']),rnd.random()))
    return out
def fq_ref_debt(d): return FQ.deuda(d['id'],d['balance'],d['apr'],d['min'],d['ins'],cuota=d['type']=='cuotas')
def fq_armar(caso,ym,prev):
    """Arma deudas de hoy y pagos a partir de las deudas del 1.º del mes (caso). Determinista por la semilla del caso."""
    base,bud,met,s=caso; rnd=random.Random(int(s*1e9)); plan=FQ.simular([fq_ref_debt(d) for d in base],bud,met); m1=plan['pagos'][0] if plan['ok'] and plan['pagos'] else {}
    hoy=[]; pays=[]; kinds=[]
    for d in base:
        bal=float(d['balance']); it=round(bal*d['apr']/1200); r=rnd.random(); dia=f"{rnd.randint(1,9):02d}"
        parte=float(m1.get(d['id'],0)) or float(due_min(d))
        if r<.30: tot=parte; kd='entero'                       # lo planeado del mes, entero
        elif r<.45: tot=math.floor(parte*rnd.uniform(.2,.9)); kd='medias'  # a medias
        elif r<.55: tot=math.floor(parte*rnd.uniform(1.1,2)); kd='demas'   # de más (F5)
        else: tot=0
        tot=min(tot,bal+it+d['ins'])                           # nadie paga más de lo que debe
        cap=0
        if tot>0:
            cap=max(0,tot-it-d['ins']); pays.append({'id':f"p{d['id']}",'debt':d['id'],'date':f'{ym}-{dia}','total':tot,'interest':it,'ins':d['ins'],'extra':False}); kinds.append(kd)
        bal=max(0,bal-cap)
        if tot>0 and bal<=.005: kinds.append('cero_este_mes')
        if bal>1000 and rnd.random()<.2:                       # «Me cayó plata extra» (F3)
            x=math.floor(bal*rnd.uniform(.1,.6)); pays.append({'id':f"x{d['id']}",'debt':d['id'],'date':f'{ym}-{dia}','total':x,'interest':0,'ins':0,'extra':True}); bal-=x; kinds.append('extra')
        if rnd.random()<.25: pays.append({'id':f"v{d['id']}",'debt':d['id'],'date':f'{prev}-20','total':rnd.randint(5,90)*1000,'interest':0,'ins':0,'extra':False}); kinds.append('mes_pasado')   # el mes pasado: no cuenta
        hoy.append(dict(d,balance=round(bal,2)))
    return hoy,pays,bud,met,kinds
# v7.59 (6l S «Pago a medias», P6 a, y 6l U2 regla 2 b) · lo que falta del pago del mes de cada deuda = lo que el plan le da (calculado con los saldos de INICIO del mes: lo de hoy + el capital pagado este mes)
# menos la suma del total de sus pagos regulares de este mes, sin bajar de 0. Los pagos «extra» y los de otros meses no cuentan. La que no recibió nada pide su parte. Escrito aparte del código de la app
random.seed(61); p6_cases=[]
for k in range(80):
    ds=[]
    for j in range(random.randint(2,4)):
        bal=random.randint(200,3000)*1000; mn=max(8000,round(bal*random.uniform(.03,.06),-3)); ty=random.choice(['card','loan','cuotas'] if k%4==0 else ['card','loan'])
        if ty=='cuotas': cuota=random.randint(5,60)*1000; bal=cuota*random.randint(2,12); ds.append({'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':0,'min':cuota,'due':random.randint(1,28),'ins':0})
        else: ds.append({'id':f'd{j}','name':f'D{j}','type':ty,'balance':bal,'apr':round(random.uniform(8,40),2),'min':mn,'due':random.randint(1,28),'ins':0})
    budget=sum(d['min'] for d in ds)+random.choice([0,15000,60000,120000]); method=random.choice(['snowball','avalanche'])
    if budget<sum(due_min(d) for d in ds): continue
    # saldos de inicio: los de la lista; después de los pagos, los de hoy bajan en el capital pagado
    ref=sim(ds,budget,method); cuota=split(ref[5],cobro_mes1(ds,budget),termina(ds,ref[3])) if ref[5] else [due_min(d) for d in ds]
    pays=[]; today_ds=[]
    for i,d in enumerate(ds):
        paid=0
        if random.random()<.6 and cuota[i]>2000:
            paid=math.floor(cuota[i]*random.choice([.3,.5,.8,1.0,1.2])); it=min(paid,round(d['balance']*d['apr']/1200)); pays.append({'id':f'x{i}','debt':d['id'],'date':'@mes','total':paid,'interest':it,'ins':0})
            if random.random()<.3: pays.append({'id':f'e{i}','debt':d['id'],'date':'@mes','total':7777,'interest':0,'ins':0,'extra':True})   # un «extra»: no cuenta
            if random.random()<.3: pays.append({'id':f'o{i}','debt':d['id'],'date':'@antes','total':9999,'interest':0,'ins':0})            # de otro mes: no cuenta
        today_ds.append(dict(d,balance=d['balance']-(paid-(min(paid,round(d['balance']*d['apr']/1200)) if paid else 0))))
    p6_cases.append((today_ds,pays,budget,method,ds))
# v7.59 (revisión del adversario, hallazgo 1) · una deuda que se pagó entera este mes con «Intereses incluidos» en 0 (contado, o pagos viejos) queda en ₡0 y sale pagada: no pide el interés que nunca se anotó
_r=random.Random(77); p6_zero=[]
for k in range(40):
    ds=[]
    for j in range(_r.randint(2,3)):
        bal=_r.randint(20,300)*1000; ds.append({'id':f'd{j}','name':f'D{j}','type':_r.choice(['card','loan']),'balance':bal,'apr':round(_r.uniform(12,40),2),'min':max(8000,round(bal*.05,-3)),'due':_r.randint(1,28),'ins':0})
    budget=sum(due_min(d) for d in ds)+_r.choice([0,20000,100000]); z=_r.randrange(len(ds))
    p6_zero.append((ds,budget,_r.choice(['snowball','avalanche']),z))
# v7.59 (revisión del adversario, hallazgo 4) · dos trampas de 6l U2 que solo cubría v759test: (1) con la fecha de un mes pasado, el saldo de inicio suma el capital de TODOS los pagos regulares desde el día 1
# de ese mes, también los de meses después (con monthRegular, que da solo los de ese mes, falta el de este mes); (2) «No la sé» (d.aprUnknown) se revisa antes que la tasa supuesta (aprAssumed también es verdadera para «No la sé»)
_r2=random.Random(5); u2b_cases=[]
for k in range(24):
    u2b_cases.append((_r2.randint(100,900)*1000,_r2.choice([18,24,30,36]),k%2==0,_r2.randint(5,60)*1000,_r2.randint(5,60)*1000,200000))
# v7.59 (6l U2, prueba 19) · el campo «Intereses incluidos» de «Ya pagué» contra est_interest, en cinco monedas; el empate fijo ₡123,450 al 12 % (x = 1234.5) sin tolerancia; y anotar cada fila de
# «Pagos de este mes» sin tocar la hoja deja los saldos del mes 1 de la reimplementación (±₡1 en colones, exactos al céntimo en las demás monedas). En dólares se descartan los empates exactos de medio céntimo
# (ni la app y cents() de aquí redondean igual en ellos: es el flotante)
random.seed(1959); u2_cases=[]
for k in range(110):
    cur=random.choice(['₡','₡','$','€','£','MX$']); apr=round(random.uniform(1,45),2)
    bal=random.randint(2000,3000000) if cur=='₡' else round(random.uniform(50,40000),2); x=bal*apr/1200
    if cur!='₡' and abs(x*100-math.floor(x*100)-0.5)<1e-6: continue
    u2_cases.append((cur,bal,apr,random.choice(['card','loan']),math.ceil(x)+random.randint(1,2000)))
random.seed(7); u2_rows=[]
for k in range(30):
    cur=random.choice(['₡','₡','$']); ds=[]
    for j in range(random.randint(1,3)):
        bal=random.randint(150,2500)*1000 if cur=='₡' else round(random.uniform(500,9000),2); apr=round(random.uniform(5,40),2); mn=max(8000,round(bal*random.uniform(.03,.07),-3)) if cur=='₡' else round(max(80,bal*random.uniform(.03,.07)),2)
        ds.append({'id':f'd{j}','name':f'D{j}','type':random.choice(['card','loan']),'balance':bal,'apr':apr,'min':mn,'due':random.randint(1,28),'ins':0})
    u2_rows.append((cur,ds,sum(d['min'] for d in ds)+random.choice([0,20000 if cur=='₡' else 200,90000 if cur=='₡' else 900])))
# v7.59 (6l S, D1) · un pago a la deuda de la bienvenida anotado antes de armar el plan (pre:1) cuyo débito ya se fue. B = pago del mes, NC = B − lo que cobran las compras a cuotas (el pago de antes no las cubre, P1 c),
# P = lo pagado, R = NC − P, A = deudas vivas que no son compras a cuotas. R ≤ 0: A queda cubierta (no pide nada); R ≥ lo que cobra A: el plan reparte B − P entre todas (P1 a); si no, sin respuesta cada una pide su
# pago completo, y con la respuesta (to) ese pago cuenta como de esa deuda: el plan de B se calcula completo y a ella le falta su parte − P (sin bajar de 0). Colones y dólares; P de 0,2 a 1,5 veces el pago. Escrito aparte del código
random.seed(31); d1_cases=[]
for k in range(300):
    cur='₡' if k%3 else '$'; sc=1 if cur=='₡' else .01; ds=[]
    for j in range(random.randint(1,3)):
        bal=random.randint(150,2500)*1000*sc; mn=round(max(8000*sc,bal*random.uniform(.03,.06)),2 if cur=='$' else -3)
        ds.append({'id':f'd{j}','name':f'D{j}','type':random.choice(['card','loan']),'balance':round(bal,2),'apr':round(random.uniform(8,40),2),'min':mn,'due':random.randint(1,28),'ins':0})
    if random.random()<.4:
        cuota=random.randint(5,60)*1000*sc; ds.append({'id':'q0','name':'Q0','type':'cuotas','balance':cuota*random.randint(2,10),'apr':0,'min':cuota,'due':random.randint(1,28),'ins':0})
    mas=random.choice([0,0,15000*sc,60000*sc,250000*sc]); budget=sum(due_min(d) for d in ds)+mas; method=random.choice(['snowball','avalanche'])
    P=round(budget*random.choice([.05,.1,.2,.35,.5,.75,1.0,1.5]),0); 
    if cur=='$': P=round(P,0)
    a=[d for d in ds if d['type']!='cuotas']; to=random.choice(a)['id'] if random.random()<.5 else None
    d1_cases.append((cur,ds,budget,method,P,to))
# v7.114 · spec 6l K-2 a, «Cambia en la v7.114» (Wil, 11 nov) · el pago al mes de «Faltan de anotar». La regla, escrita desde el spec (no desde la app):
#   L = o0 − p0, con p0 = lo que le habías pagado cuando se anotó la primera deuda tuya (se guarda en la deuda junto con o0 y m0; en datos de antes sin p0, lo pagado con pre:1)
#   pago = min(saldo, redondeo(m0 × (L − anotado − pagado a quitadas) ÷ L));  saldo = o0 − todo lo que le pagaste − anotado − pagado a quitadas; con saldo en 0 o menos se va.
#   Redondeo: colones enteros en ₡, centavos en $. Lo pagado después de p0 no le baja el pago, con el plan armado o sin armar.
#   Tres detalles (Revisión, 12 nov, f8): (1) el tope min(saldo, …) usa el saldo con que empezó el mes (saldo + lo pagado a ella este mes): pagar su última parte no corre plata a otra fila;
#   (2) en datos de antes con o0 sin p0, p0 se fija UNA vez con lo pagado con pre:1 (un pago con pre:1 de después ya no entra); (3) si lo pagado a ella baja de p0 (Deshacer), p0 baja con él.
#   Para eso: «la cola» (uno de cada 5 escenarios con pagos de después le deja entre 1.05 y 1.9 pagos de saldo), 'viejo' también sin plan armado, y en 'captura' se deshace el último pago de antes.
# Antes era m0 × saldo ÷ (o0 − todo lo que le pagaste): al pagarle su fila, su pago bajaba y la diferencia pasaba a otra fila ese mismo mes.
# Cada escenario: la bienvenida (o0, m0), 1 a 3 deudas tuyas ya anotadas (b0), pagos a ella de antes y de después de anotar la primera, y a veces un pago a una deuda que quitaste. Tres clases:
#   'p0'      · la deuda trae o0, m0 y p0 (lo de antes); la marca pre de cada pago va al azar y no tiene que importar
#   'viejo'   · datos de antes: o0 y m0 sin p0; lo de antes es lo que lleva pre:1
#   'captura' · todavía sin o0: todos los pagos son de antes y dropOnb() anota o0 = saldo + pagado, m0 = su pago y p0 = lo pagado
# Y con el plan armado o SIN armar (deudas agregadas desde Deudas: ahí «Ya pagué» guarda el pago con pre:1 y aun así es de después).
# Se compara lo que deja dropOnb() con la regla y, además, dos invariantes con «Ya pagué» de su fila del mes (shPay + payConfirm):
#   1) su pago no cambia y la fila de ninguna otra deuda cambia ese mes;  2) las filas del mes suman lo mismo antes y después.
def k2a_cap(p): return max(0,p['total']-p['interest']-p['ins'])
def k2a_ref(cur,ds,ps,o0,m0,p0,este_mes=0,fijo=None):
    """p0: lo pagado a ella cuando se anotó la primera deuda tuya. este_mes: el capital de un pago normal a ella de este mes que no viene marcado en ps (el de «Ya pagué» de los invariantes).
    Detalle 1 del spec: «el tope min(saldo, …) usa el saldo con que empezó el mes (saldo + los pagos normales a ella de este mes, adelanto incluido; la plata extra no, porque ya bajó lo
    que debe) […]; con minFix igual». En ps, un pago de este mes lleva hoy:1 y la plata extra lleva extra:True: al tope entran los que llevan hoy y no llevan extra.
    fijo: el pago que la persona puso en su hoja (minFix), que se respeta y lleva el mismo tope."""
    o=next(d for d in ds if d.get('onb')); ids={d['id'] for d in ds}
    anotado=sum(d['b0'] for d in ds if not d.get('onb')); suyos=[p for p in ps if p['debt']==o['id']]
    quitadas=sum(k2a_cap(p) for p in ps if p['debt'] not in ids)
    saldo=cents(o0-sum(k2a_cap(p) for p in suyos)-anotado-quitadas)
    if saldo<=.005: return None
    L=o0-min(p0,cents(sum(k2a_cap(p) for p in suyos)))          # detalle 3: p0 nunca es más que lo pagado
    x=m0*max(0,L-anotado-quitadas)/L
    este_mes=este_mes+sum(k2a_cap(p) for p in suyos if p.get('hoy') and not p.get('extra'))     # detalle 1: los pagos normales de este mes sí; la plata extra no
    return saldo,min(cents(saldo+este_mes),fijo if fijo is not None else math.floor(x+.5) if cur=='₡' else cents(x))
random.seed(7114); k2a_cases=[]
for k in range(480):
    cur='$' if k%4==3 else '₡'; u=1000 if cur=='₡' else 1; clase=['p0','viejo','captura'][k%3]; plan=random.random()<.5
    o0=random.randint(600,9000)*u+(random.choice([0,.37,.5]) if cur=='$' else 0); m0=round(o0*random.choice([.03,.05,.08]))+(random.choice([0,.25]) if cur=='$' else 0)
    n=random.randint(1,3); anot=o0*random.uniform(.2,.9); ds=[]
    for j in range(n):
        b0=round(anot/n/u)*u; ds.append({'id':f't{j}','onb':False,'name':f'T{j}','type':random.choice(['card','loan']),'balance':b0,'b0':b0,'apr':random.choice([0,12,24,36]),'min':max(5*u,round(b0*.05)),'due':random.randint(1,28),'ins':0})
    falta=o0-sum(d['b0'] for d in ds); ps=[]
    lleno=k%20==19                                                # uno de cada 20: le pagaste todo lo que faltaba y se va
    n_antes=random.choice([0,0,1,2]); n_desp=0 if clase=='captura' else random.choice([0,1,2,4])+(1 if lleno else 0)
    for i in range(n_antes+n_desp):
        antes=i<n_antes
        cap=round(falta*(1.05 if lleno and i==n_antes else random.uniform(.02,.1)),0 if cur=='₡' else 2); it=round(cap*random.choice([0,.2,.5]),0 if cur=='₡' else 2)
        pre=antes if clase=='viejo' else random.random()<.4       # en 'viejo' la marca ES lo de antes; en las otras no dice nada
        ps.append({'id':f'p{i}','debt':'onbk','total':cents(cap+it),'interest':it,'ins':0,**({'pre':1} if pre else {})})
    p0=cents(sum(k2a_cap(p) for p in ps[:n_antes])) if clase!='viejo' else cents(sum(k2a_cap(p) for p in ps if p.get('pre')))   # en 'viejo': lo que lleva pre:1 (detalle 2)
    cola=False
    if clase!='captura' and not lleno and k%5<2:                  # la cola: un pago más de después que le deja poco más de un pago de saldo
        ds0=ds+[{'id':'onbk','onb':True}]; w=k2a_ref(cur,ds0,ps,o0,m0,p0)
        if w and w[0]>w[1]*2.2 and w[1]>20*(u/1000 if cur=='₡' else 1):
            cap=round(w[0]-w[1]*random.uniform(1.05,1.9),0 if cur=='₡' else 2); ps.append({'id':'pc','debt':'onbk','total':cap,'interest':0,'ins':0}); cola=True
    if random.random()<.3: ps.append({'id':'g','debt':'quitada','total':round(falta*random.uniform(.02,.1)),'interest':0,'ins':0})
    onb={'id':'onbk','onb':True,'name':'Faltan de anotar','type':'loan','balance':cents(falta),'apr':20,'aprAssumed':True,'min':m0,'due':15,'ins':0}
    if clase=='captura': onb['balance']=cents(o0-p0)              # como estaba «Todas mis deudas» justo antes de anotar la primera tuya
    else: onb.update(o0=o0,m0=m0,**({'p0':p0} if clase=='p0' else {}))
    ds.insert(random.randint(0,n),onb)
    k2a_cases.append((cur,ds,ps,random.choice([0,0,10,50])*u,plan,clase,o0,m0,p0,cola,n_antes if clase=='captura' else 0))
# v7.114 · K-2 a, detalle 1 (Revisión, 12 nov, f8) · «la plata extra no». Los 480 de arriba no traen plata extra ni pagos de este mes: el tope solo se medía con el «Ya pagué» de los
# invariantes, y una app que sumara la plata extra al tope pasaba igual. Estos estados traen «Me cayó plata extra» (extra:True) a «Faltan de anotar», de después de anotar la primera:
#   'tope'        · plata extra de ESTE mes que le deja menos saldo que su pago: el pago es el saldo que queda (si la plata extra contara, sería más)
#   'tope_normal' · lo mismo y además un pago normal de este mes: el tope es el saldo + el pago normal, sin la plata extra
#   'otro_mes'    · la plata extra es de hace dos meses y le deja menos saldo que su pago: el pago es el saldo (control: ahí no hay nada de este mes que sumar)
#   'holgado'     · plata extra de este mes que le deja más saldo que su pago: el pago no baja (lo pagado después de anotar no le baja el pago, tampoco la plata extra)
# Uno de cada cuatro con el pago cambiado en su hoja (minFix: «con minFix igual»). Semilla propia: no mueve los escenarios de arriba ni sus pisos.
rx=random.Random(71142); k2x_cases=[]; K2X_TIPOS=['tope','tope_normal','otro_mes','holgado']
for k in range(400):
    tipo=K2X_TIPOS[k%4]; cur='$' if (k//4)%4==3 else '₡'; u=1000 if cur=='₡' else 1; clase=['p0','viejo'][(k//16)%2]; plan=rx.random()<.5; dec=0 if cur=='₡' else 2
    o0=rx.randint(600,9000)*u+(rx.choice([0,.37,.5]) if cur=='$' else 0); m0=round(o0*rx.choice([.03,.05,.08]))+(rx.choice([0,.25]) if cur=='$' else 0)
    n=rx.randint(1,3); anot=o0*rx.uniform(.2,.8); ds=[]
    for j in range(n):
        b0=round(anot/n/u)*u; ds.append({'id':f't{j}','onb':False,'name':f'T{j}','type':rx.choice(['card','loan']),'balance':b0,'b0':b0,'apr':rx.choice([0,12,24,36]),'min':max(5*u,round(b0*.05)),'due':rx.randint(1,28),'ins':0})
    falta=o0-sum(d['b0'] for d in ds); ps=[]; n_antes=rx.choice([0,1,2]); n_desp=rx.choice([0,1,2])
    for i in range(n_antes+n_desp):                               # pagos normales de hace dos meses, de antes y de después de anotar la primera
        antes=i<n_antes; cap=round(falta*rx.uniform(.02,.06),dec); it=round(cap*rx.choice([0,.2,.5]),dec)
        pre=antes if clase=='viejo' else rx.random()<.4
        ps.append({'id':f'p{i}','debt':'onbk','total':cents(cap+it),'interest':it,'ins':0,**({'pre':1} if pre else {})})
    p0=cents(sum(k2a_cap(p) for p in ps[:n_antes]))
    if rx.random()<.3: ps.append({'id':'g','debt':'quitada','total':round(falta*rx.uniform(.02,.06)),'interest':0,'ins':0})
    saldo,x=k2a_ref(cur,ds+[{'id':'onbk','onb':True}],ps,o0,m0,p0)
    fijo=None
    if rx.random()<.25: fijo=round(x*rx.uniform(.5,1.4),dec)      # el pago que puso en su hoja
    T=x if fijo is None else fijo; assert saldo>T*2 and T>(20 if cur=='₡' else 2), (k,saldo,T)   # si no, el estado no sirve para medir el tope
    en_pre=lambda: ({'pre':1} if clase=='p0' and rx.random()<.4 else {})   # en 'p0' la marca pre no dice nada; en 'viejo' es lo de antes, y estos son de después
    if tipo=='holgado': ps.append({'id':'x','debt':'onbk','total':round((saldo-T)*rx.uniform(.1,.8),dec),'interest':0,'ins':0,'extra':True,'hoy':1,**en_pre()})
    else:
        queda=round(T*rx.uniform(.15,.95),dec); nor=round(T*rx.uniform(.1,.6),dec) if tipo=='tope_normal' else 0   # queda: el saldo al final, menos que su pago
        if nor: it=round(nor*rx.choice([0,.2]),dec); ps.append({'id':'n','debt':'onbk','total':cents(nor+it),'interest':it,'ins':0,'hoy':1,**en_pre()})
        ps.insert(rx.randint(n_antes,len(ps)) if tipo=='otro_mes' else len(ps),{'id':'x','debt':'onbk','total':cents(saldo-nor-queda),'interest':0,'ins':0,'extra':True,**({} if tipo=='otro_mes' else {'hoy':1}),**en_pre()})
    onb={'id':'onbk','onb':True,'name':'Faltan de anotar','type':'loan','balance':cents(falta),'apr':20,'aprAssumed':True,'min':m0,'due':15,'ins':0,'o0':o0,'m0':m0,**({'p0':p0} if clase=='p0' else {}),**({'min':fijo,'minFix':True} if fijo is not None else {})}
    ds.insert(rx.randint(0,n),onb)
    k2x_cases.append((cur,ds,ps,rx.choice([0,0,10,50])*u,plan,clase,o0,m0,p0,False,0,tipo,fijo))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); pg=await b.new_page()
        await pg.goto(APP); await pg.wait_for_timeout(300)
        res=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m);return [R.ok,R.ok?R.months:null,R.interest,R.payoff];}))",cases)
        res2=await pg.evaluate("cs=>cs.map(([k,d,b,o])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m,{oneTime:o,trace:true}),sp=monthSplit(d,b,m);return [R.ok,R.ok?R.months:null,R.interest,R.payoff,!!R.short,R.alloc,R.target,sp.amount];}))",[[k,d,b,o] for k,d,b,o in extra_cases])
        res3=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const R=simulate(d,b,m,{trace:true});return [R.ok,R.ok?R.months:null,R.interest,R.payoff,R.alloc,R.target];}))",cuotas_cases)
        # 6l · opts.hits: la lista de cada mes; el orden de ataque (cada deuda la primera vez que recibe plata de más) sale de ella
        res4=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const h=[],R=simulate(d,b,m,{hits:h}),R0=simulate(d,b,m),q=[];h.forEach(l=>l.forEach(i=>{if(!q.includes(i))q.push(i)}));return [q,R.ok===R0.ok&&R.months===R0.months&&R.interest===R0.interest&&JSON.stringify(R.payoff)===JSON.stringify(R0.payoff),h];}))",cases+cuotas_cases)
        # cierre (B6) · la fecha de «Terminás todo» con los pagos de este mes anotados (S.payments solo mientras se lee la fecha); hoy y los nombres de los meses salen de la página
        ym,prev=await pg.evaluate("()=>{const n=today(),p=new Date(n.getFullYear(),n.getMonth()-1,1);return [localISO().slice(0,7),p.getFullYear()+'-'+String(p.getMonth()+1).padStart(2,'0')]}")
        fq=[fq_armar(c,ym,prev) for c in fq_casos()]; fqk=[x[4] for x in fq]; fq=[x[:4] for x in fq]
        # K269 (spec regla 10; medida de K265, 1 dic): cada estado se abre como la app, guardado con la clave de la app y leído con load() (que deja en 0 un saldo de menos de ₡1, 6y.2), bgBoot, capTexts, dropOnb y el cierre del mes
        # (K287), en el orden del arranque de la app y con la bienvenida terminada (nota 1 de la revisión de K269: sin onboarded, dropOnb no corría nunca); la referencia recibe los saldos que quedaron (FQ_CARGA=0 escribe S directo, como antes). Después se dejan S y localStorage como estaban
        resfq=await pg.evaluate("""([cs,carga])=>{const keepS=S,keepL=localStorage.getItem(KEY),keep=[S.debts,S.payments,S.budget,S.method],out=cs.map(([ds,ps,b,m])=>{
          if(carga){localStorage.setItem(KEY,JSON.stringify({...keepS,debts:ds,payments:ps,budget:b,method:m,onboarded:true}));load();bgBoot();capTexts();if(S.onboarded&&dropOnb())save(true);if(typeof k287Paso==='function'&&k287Paso())save(true);}
          else{S.debts=ds.map(d=>({...d}));S.payments=ps.map(p=>({...p}));S.budget=b;S.method=m;}
          const R=simulate(S.debts,b,m),mp=monthPayments(S.debts,b,m),e=typeof planEndQ==='function'?planEndQ(S.debts,b,m,R,mp):(R.ok?{...planEnd(S.debts,R,mp),q:false}:null); /* lo que usan los pasos 2 y 5 (en la v7.60.2, planEnd) */
          return [R.ok,e?e.m:null,e?e.sh:null,Object.fromEntries(S.debts.map(d=>[d.id,d.balance]))];});S=keepS;[S.debts,S.payments,S.budget,S.method]=keep;if(keepL===null)localStorage.removeItem(KEY);else localStorage.setItem(KEY,keepL);return out;}""",[fq,_os.environ.get('FQ_CARGA')!='0'])
        res6=await pg.evaluate("cs=>cs.map(([d,b])=>['snowball','avalanche'].map(m=>{const h=[],R=simulate(d,b,m,{trace:true,hits:h});return [R.ok,R.ok?R.months:null,R.interest,R.payoff,R.alloc,R.target,h,rank(d,m)];}))",faltan_cases)
        res7z=await pg.evaluate("cs=>{const ym=localISO().slice(0,7);const out=cs.map(([ds,b,m,z])=>{S.debts=ds.map((d,i)=>({...d,balance:i===z?0:d.balance}));S.budget=b;S.method=m;S.payments=[{id:'z',debt:ds[z].id,date:ym+'-02',total:ds[z].balance,interest:0,ins:0}];return monthPayments().map(x=>[x.d.id,x.amount,!!x.paid]);});S.payments=[];return out;}",[[a,b,c,d] for a,b,c,d in p6_zero])
        res7=await pg.evaluate("cs=>{const ym=localISO().slice(0,7),prev=ym.slice(0,4)+'-01-15';const out=cs.map(([ds,ps,b,m])=>{S.debts=ds;S.budget=b;S.method=m;S.payments=ps.map(p=>({...p,date:p.date==='@mes'?ym+'-02':prev}));return monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0]);});S.payments=[];return out;}",[[a,b,c,d] for a,b,c,d,e in p6_cases])
        res8=await pg.evaluate("""cs=>{const o=[];S.payments=[];S.lang='es';
          S.cur='₡';S.debts=[{id:'t1',name:'T',type:'card',balance:123450,apr:12,min:5000,due:15,ins:0}];shPay('t1',5000);o.push(['fijo',num('pInt')]);closeSheet(true);
          for(const [cur,bal,apr,ty,monto] of cs){S.cur=cur;S.debts=[{id:'t1',name:'T',type:ty,balance:bal,apr,min:Math.max(1,Math.round(bal*.03)),due:15,ins:0}];shPay('t1',monto);o.push([cur,bal,apr,num('pInt')]);closeSheet(true);}
          return o;}""",u2_cases)
        res8b=await pg.evaluate("""cs=>{const o=[],now=new Date(),ym=localISO().slice(0,7),pm=new Date(now.getFullYear(),now.getMonth()-1,1),prev=pm.getFullYear()+'-'+String(pm.getMonth()+1).padStart(2,'0');S.lang='es';S.cur='₡';
          for(const [bal,apr,unk,pThis,pPrev,monto] of cs){S.debts=[{id:'t1',name:'T',type:'card',balance:bal,apr,min:5000,due:15,ins:0,...(unk?{aprUnknown:true,aprAssumed:true}:{})}];
            S.payments=[{id:'p1',debt:'t1',date:ym+'-02',total:pThis,interest:0,ins:0},{id:'p2',debt:'t1',date:prev+'-20',total:pPrev,interest:0,ins:0}];
            shPay('t1',monto);const d=$('pDate');d.value=prev+'-28';d.dispatchEvent(new Event('input'));const h=$('pHint').innerHTML;
            o.push([num('pInt'),h===t(unk?'pay_int_est_guess':'pay_int_est_card',{apr:String(apr),date:'',interest:money(estInterest(bal+pThis+pPrev,apr,'₡'))}),h===t('pay_int_est_assumed',{apr:String(apr),date:'',interest:money(estInterest(bal+pThis+pPrev,apr,'₡'))})]);closeSheet(true);}
          S.payments=[];return o;}""",u2b_cases)
        res9=await pg.evaluate("""cs=>{const out=[];for(const [cur,ds,b] of cs){S.cur=cur;S.debts=ds.map(d=>({...d}));S.budget=b;S.method='snowball';S.payments=[];S.planDone=true;const rows=monthPayments().map(x=>[x.d.id,x.amount]),antes={};ds.forEach(d=>antes[d.id]=d.balance);
          const done=[];for(const [id,m] of rows){const d=S.debts.find(x=>x.id===id);if(m<=estInterest(d.balance,d.apr,cur))continue;shPay(id,m);payConfirm(id);done.push([id,m]);}
          out.push([cur,antes,done,S.debts.map(d=>[d.id,d.balance])]);}return out;}""",u2_rows)
        res10=await pg.evaluate("""cs=>{const ym=localISO().slice(0,7),out=[];for(const [cur,ds,b,m,P,to] of cs){S.cur=cur;S.debts=ds.map(d=>({...d}));S.budget=b;S.method=m;S.planDone=true;S.payments=[{id:'g1',debt:'gone',date:ym+'-02',total:P,interest:0,ins:0,pre:1,...(to?{to}:{})}];
          out.push(monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0]));}S.payments=[];S.cur='₡';return out;}""",d1_cases)
        resk2a=await pg.evaluate("""cs=>{const n=today(),antes=localISO(new Date(n.getFullYear(),n.getMonth()-2,15)),hoyISO=localISO(),out=[];S.lang='es';S.method='snowball';
          for(const [cur,ds,ps,mas,plan,clase,o0,m0,p0,cola,nAntes] of cs){S.cur=cur;S.planDone=plan;let des=null;
            if(nAntes>0){S.debts=ds.map(d=>({...d}));S.payments=ps.map(({hoy,...p})=>({...p,date:hoy?hoyISO:antes}));delete S.onbGone;S.budget=0;dropOnb();const o=S.debts.find(d=>d.onb===true);
              if(o){const i=S.payments.map(p=>p.debt).lastIndexOf(o.id),k=principalOf(S.payments[i]);o.balance=cents(o.balance+k);S.payments.splice(i,1);dropOnb();const o2=S.debts.find(d=>d.onb===true);des=o2?[o2.balance,o2.min]:'se fue';}}   /* Deshacer el último pago de antes: como el botón, el saldo vuelve y el pago se quita */
S.debts=ds.map(d=>({...d}));S.payments=ps.map(({hoy,...p})=>({...p,date:hoy?hoyISO:antes}));delete S.onbGone;S.budget=0;dropOnb();
            const o=S.debts.find(d=>d.onb===true);if(!o){out.push(null);continue;}
            const r=[o.balance,o.min,des];S.budget=cents(mins()+mas);const rows=()=>monthPayments().map(x=>[x.d.id,x.amount,!!x.paid,x.part||0]),r0=rows(),f=r0.find(x=>x[0]===o.id);let inv=null;
            if(f&&f[1]>estInterest(o.balance,o.apr,cur)+(cur==='₡'?1:.01)){const np=S.payments.length;shPay(o.id,f[1]);payConfirm(o.id);const o2=S.debts.find(d=>d.id===o.id),P=S.payments[S.payments.length-1];
              inv=S.payments.length===np+1&&P.debt===o.id?[r0,rows(),o2?[o2.balance,o2.min]:null,{debt:P.debt,total:P.total,interest:P.interest,ins:P.ins||0,pre:P.pre||0}]:'no_anotado';}
            out.push([r,inv]);}
          S.payments=[];S.cur='₡';S.planDone=true;return out;}""",k2a_cases+k2x_cases)
        resk2x=resk2a[len(k2a_cases):]; resk2a=resk2a[:len(k2a_cases)]
        await b.close()
    bad=0; worst=0; checked=0; okcount=0
    for (debts,budget),r in zip(cases,res):
        for m,(ok,months,interest,payoff) in zip(['snowball','avalanche'],r):
            pok,pm,pi,pp=sim(debts,budget,m)[:4]; checked+=1
            if ok!=pok or (ok and (months!=pm or payoff!=pp)): bad+=1
            if ok: okcount+=1; worst=max(worst,abs(interest-pi))
    bad2={}; n2=0; split_bad=0
    for (kind,debts,budget,one),r in zip(extra_cases,res2):
        for m,(ok,months,interest,payoff,short,alloc,target,amount) in zip(['snowball','avalanche'],r):
            pok,pm,pi,pp,ps,pa,pt=sim(debts,budget,m,one); n2+=1
            wrong = ok!=pok or short!=ps or (ok and (months!=pm or payoff!=pp or abs(interest-pi)>.5))
            if not ps and one==0: wrong = wrong or target!=pt or any(abs(a-b)>.01 for a,b in zip(alloc,pa)) or amount!=split(pa,cobro_mes1(debts,budget),termina(debts,pp))
            if kind=='bajo_minimos' and not ps: wrong=True          # el spec dice que no se simula
            if kind=='bajo_su_minimo' and ps: wrong=True            # lo que se cobra está cubierto: sí se simula
            if ps and amount!=[round(due_min(d)) for d in debts]: wrong=True   # sin plan, Hoy lista lo que se cobra
            if one==0 and not ps and sum(amount)!=sum(split(pa,cobro_mes1(debts,budget),termina(debts,pp))): split_bad+=1   # 6bh.3: si nadie puede dar el colón, el total sube
            if wrong: bad2[kind]=bad2.get(kind,0)+1
    # cuotas: el motor coincide con la reimplementación y, además, el extra del mes 1 nunca cae en una compra a cuotas si hay una deuda con interés con saldo
    bad3=0; n3=0; extra_to_cuota=0; only_cuotas_smallest=0
    for (debts,budget),r in zip(cuotas_cases,res3):
        for m,(ok,months,interest,payoff,alloc,target) in zip(['snowball','avalanche'],r):
            pok,pm,pi,pp,ps,pa,pt=sim(debts,budget,m); n3+=1
            if ok!=pok or (ok and (months!=pm or payoff!=pp or abs(interest-pi)>.5)) or target!=pt or any(abs(a-b)>.01 for a,b in zip(alloc,pa)): bad3+=1
            # v7.59 (P2 b): lo de más NUNCA llega a una compra a cuotas (haya o no deudas con intereses): la meta no es una compra a cuotas, y si solo quedan compras a cuotas no hay meta
            if target is not None and debts[target].get('type')=='cuotas': extra_to_cuota+=1
            if all(d.get('type')=='cuotas' for d in debts if d['balance']>.005):
                if target is not None: only_cuotas_smallest+=1
                if ok and any(abs(a-min(d['min'],d['balance']))>.005 for a,d in zip(alloc,debts)): only_cuotas_smallest+=1   # cada una paga su cuota y nada más
            if ok:   # cada compra a cuotas termina en ceil(saldo ÷ cuota) meses
                for d in debts:
                    if d.get('type')=='cuotas' and d['balance']>.005 and payoff.get(d['id'])!=math.ceil(d['balance']/d['min']-1e-9): extra_to_cuota+=1
    # 6l · orden de ataque: coincide con la reimplementación y pedirlo no cambia ningún número
    seq_bad=0; seq_changes=0; hits_bad=0; hits_months=0
    for (debts,budget),r in zip(cases+cuotas_cases,res4):
        for m,(q,same,h) in zip(['snowball','avalanche'],r):
            pq=[]; ph=[]; pr=sim(debts,budget,m,seq=pq,hits=ph)
            if q!=pq: seq_bad+=1
            if not same: seq_changes+=1
            if h!=ph or (pr[0] and len(ph)!=pr[1]): hits_bad+=1   # la misma lista mes a mes, y una por cada mes del plan
            hits_months+=len(h)
    # spec 6l Q (1) · con «Faltan de anotar»: el motor coincide con la reimplementación (mes a mes, a quién le llega lo de más) y, además, mientras quede una deuda tuya
    # con saldo, «Faltan de anotar» no es la primera de rank ni recibe lo de más (opts.hits); lo que pasa el mes en que la última tuya queda en cero, el spec no lo dice
    faltan_n=0; faltan_bad=0; faltan_first=0; faltan_extra=0
    for (debts,budget),r in zip(faltan_cases,res6):
        k=next(i for i,d in enumerate(debts) if d.get('onb'))
        for m,(ok,months,interest,payoff,alloc,target,h,rk) in zip(['snowball','avalanche'],r):
            ph=[]; pok,pm,pi,pp,ps,pa,pt=sim(debts,budget,m,hits=ph); faltan_n+=1
            if ok!=pok or (ok and (months!=pm or payoff!=pp or abs(interest-pi)>.5)) or target!=pt or any(abs(a-b)>.01 for a,b in zip(alloc,pa)) or h!=ph or rk!=rank(debts,m): faltan_bad+=1
            if len(rk)>1 and rk[0]==k: faltan_first+=1
            own=[d for d in debts if not d.get('onb') and d.get('type')!='cuotas']   # v7.59 (P2 b): las compras a cuotas no reciben lo de más, así que no lo frenan; solo cuentan tus deudas que sí lo reciben
            last=max([payoff.get(d['id'],10**6) for d in own] or [0])
            if any(k in l and j+1<last for j,l in enumerate(h)): faltan_extra+=1
    # v7.61 (F7) · «Terminás» y «en N meses» de los pasos 2 y 5 contra el modelo aparte: fin = este mes + (N − 1) desde la base del mes. Un pago de este mes (entero, a medias o de más) no la mueve
    fq_n=0; fq_bad=0; fq_ex=[]; fq_kinds={'medias':0,'demas':0,'cero_este_mes':0,'extra':0,'mes_pasado':0}; Y,Mo=map(int,ym.split('-'))
    fq_carga=0
    for j,((hoy,pays,bud,met),(aok,m,sh,cargado)) in enumerate(zip(fq,resfq)):
        if any(abs(cargado.get(d['id'],-1)-d['balance'])>.005 for d in hoy) or len(cargado)!=len(hoy): fq_carga+=1   # K269 · la app lo abrió distinto (un saldo de menos de ₡1 queda en 0)
        hoy=[dict(d,balance=cargado.get(d['id'],d['balance'])) for d in hoy]   # la referencia cuenta con los saldos que tiene la app
        if not aok: continue                                    # sin plan los pasos no dicen fecha
        r=FQ.terminas([fq_ref_debt(d) for d in hoy],[FQ.pago_normal(p['debt'],p['date'],p['total'],p['interest'],p['ins'],p['extra']) for p in pays],f'{ym}-15',bud,met,h4=True,h8=True)   # 16 oct: 8e.5 (H4) y 8e.9 (H8, el orden del mes 1 con los saldos con que empezó el mes), las reglas que rigen hoy
        k=Mo-1+m-1+sh; got=(f"{Y+k//12}-{k%12+1:02d}",m)
        want=(r['fin'],r['N']) if r['ok'] else (None,None); fq_n+=1
        for kd in fqk[j]:
            if kd in fq_kinds: fq_kinds[kd]+=1
        if got!=want:
            fq_bad+=1
            if len(fq_ex)<4: fq_ex.append({'app':got,'modelo':want,'sh':sh,'hoy':[[d['id'],d['type'],d['balance'],d['apr'],d['min'],d['ins']] for d in hoy],'pagos':[[p['debt'],p['date'][5:],p['total'],p['interest'],p['extra']] for p in pays],'pago':bud,'orden':met})
    # P6: para cada deuda, lo que pide la app = max(0, su parte del plan (saldos de inicio de mes) − lo pagado); con la parte cubierta sale pagada
    p6_n=0; p6_bad=0; p6_partial=0
    for (today_ds,pays,budget,method,start_ds),rows in zip(p6_cases,res7):
        inicio=[dict(d) for d in start_ds]; ref=sim(inicio,budget,method); cob=cobro_mes1(inicio,budget); plan=split(ref[5],cob,termina(inicio,ref[3])) if ref[5] else [due_min(d) for d in inicio]; por={r[0]:r for r in rows}
        for i,d in enumerate(start_ds):
            T=sum(p['total'] for p in pays if p['debt']==d['id'] and not p.get('extra') and p['date']=='@mes'); tm=termina(inicio,ref[3])[i] if ref[5] else False; falta=max(0,plan[i]-math.floor(T+.5),math.ceil(cob[i]-T-1e-9),math.ceil(ref[5][i]-T-1e-9) if tm else 0); r=por.get(d['id']); p6_n+=1   # 6bh.3 (texto final, 588077e1): Faltan = máx(0, parte − pagado al colón, c − pagado hacia arriba, lo que falta para terminar hacia arriba), sin descontar u
            if T>0 and falta>0: p6_partial+=1
            if falta>0: good=r is not None and not r[2] and abs(r[1]-falta)<=1 and abs(r[3]-T)<=1
            elif T>0: good=r is not None and r[2]
            else: good=r is None or r[1]<=1
            if not good: p6_bad+=1
    p6z_bad=0
    for (ds,budget,method,z),rows in zip(p6_zero,res7z):
        r=[x for x in rows if x[0]==ds[z]['id']]
        if not (r and r[0][2] and abs(r[0][1]-ds[z]['balance'])<=1): p6z_bad+=1
    # U2: el campo contra est_interest (el fijo del empate, sin tolerancia; el resto exacto en colones y al céntimo en las demás monedas)
    u2_bad=0; u2_n=0; fijo=res8[0][1]
    if fijo!=est_interest(123450,12,'₡') or fijo!=1235: u2_bad+=1
    for (cur,bal,apr,ty,monto),(c2,b2,a2,got) in zip(u2_cases,res8[1:]):
        u2_n+=1
        if abs(got-est_interest(bal,apr,cur))>(0 if cur=='₡' else 1e-6): u2_bad+=1
    u2b_bad=0
    for (bal,apr,unk,pT,pP,monto),(campo,okk,mal) in zip(u2b_cases,res8b):
        if campo!=est_interest(bal+pT+pP,apr,'₡') or not okk or (unk and mal): u2b_bad+=1
    u2_rows_bad=0; u2_rows_n=0; u2_rows_ex=[]
    for (cur,ds,b),(c2,antes,done,after) in zip(u2_rows,res9):
        fin=dict(after); apr={d['id']:d['apr'] for d in ds}
        for did,m in done:
            u2_rows_n+=1; esp=max(0,antes[did]+est_interest(antes[did],apr[did],cur)-m)   # 6bh.3: la fila de una deuda que termina pide su saldo hacia arriba; lo de más no deja saldo negativo
            if abs(fin[did]-esp)>(1.01 if cur=='₡' else 0.011): u2_rows_bad+=1; u2_rows_ex.append([cur,did,antes[did],apr[did],m,fin[did],round(esp,2),b]) if len(u2_rows_ex)<3 else None
    # D1: lo que pide cada deuda este mes contra el modelo de arriba
    d1_n=0; d1_bad=0; d1_modes={'covered':0,'share':0,'ask':0,'ask_to':0}; d1_ex=[]
    for (cur,ds,budget,method,P,to),rows in zip(d1_cases,res10):
        d1_n+=1; B=round(budget); cu=[d for d in ds if d['type']=='cuotas']; A=[d for d in ds if d['type']!='cuotas']
        NC=B-sum(due_min(d) for d in cu); sumA=sum(due_min(d) for d in A); R=NC-P; got={r[0]:r for r in rows}; want={}
        if to:
            # 6v8.108 (K179; Wil 29 nov 18:46:15Z «Sí, ya lo tiene restado»; convención 3, Wil 30 nov 15:51:36Z, lectura 1): el pago es un pago regular
            # de `to` este mes, ya restado de su saldo. Se parte con la tasa y la póliza de `to` (punto 3, con el tope de P2) y su capital va a la base
            # del mes de `to` (convención 2). Antes el plan salía del saldo crudo y el pago bajaba dos veces lo que falta. El interés ya anotado (H4)
            # cambia la fila a lo sumo en ₡1: la base ≈ S0, así que el interés del mes sobre la base es el del pago ± el redondeo.
            d1_modes['ask_to']+=1; k=next(i for i,d in enumerate(ds) if d['id']==to); dt=ds[k]; ins=min(dt.get('ins',0) or 0,P) if dt['type']=='loan' else 0
            it=est_interest((dt['balance']+P-ins)/(1+dt['apr']/1200),dt['apr'],cur); it=min(it,P-ins); bs=[dict(d) for d in ds]; bs[k]['balance']=cents(dt['balance']+P-it-ins)
            ref=sim(bs,B,method); plan=split(ref[5],cobro_mes1(bs,B),termina(bs,ref[3])) if ref[5] else [due_min(d) for d in bs]
            if P>plan[k] and ref[5]:
                # 6v8.114 (K242; Wil 1 dic 00:46:48Z, «El mes suma el plan»): lo que el pago pasa la parte de `to` cuenta dentro del pago al mes
                # (puntos 2 y 3): `to` cuenta P y las demás se reparten B − P con el mismo reparto, nunca menos de lo que cobra el banco (punto 4)
                rs=[d for i,d in enumerate(bs) if i!=k]
                if rs:
                    b2=max(sum(due_min(d) for d in rs),B-P); r2=sim(rs,b2,method); p2=split(r2[5],cobro_mes1(rs,b2),termina(rs,r2[3])) if r2[5] else [due_min(d) for d in rs]
                    it2=iter(p2); plan=[P if i==k else next(it2) for i in range(len(bs))]
            for i,d in enumerate(ds): want[d['id']]=max(0,plan[i]-(P if d['id']==to else 0))
        elif R<=0:
            d1_modes['covered']+=1
            for d in cu: want[d['id']]=due_min(d)
            for d in A: want[d['id']]=0
        elif R>=sumA:
            d1_modes['share']+=1; bud=B-P; ref=sim(ds,bud,method)
            plan=split(ref[5],cobro_mes1(ds,bud),termina(ds,ref[3])) if ref[5] else [due_min(d) for d in ds]
            for i,d in enumerate(ds): want[d['id']]=plan[i]
        else:
            d1_modes['ask']+=1
            for d in ds: want[d['id']]=due_min(d)
        for d in ds:
            g=got.get(d['id']); a=0 if g is None or g[2] else g[1]   # una fila pagada (la parte cubierta, o pagada de más) no pide nada
            if abs(a-want[d['id']])>1: d1_bad+=1; d1_ex.append([cur,d['id'],a,want[d['id']],R,sumA,P,to]) if len(d1_ex)<3 else None
    # v7.114 · K-2 a · el pago al mes de «Faltan de anotar» contra la regla del spec, y los dos invariantes al pagarle su fila
    k2a_n=0; k2a_bad=0; k2a_ex=[]; k2a_se_fue=0; k2a_inv=0; k2a_inv_pago=0; k2a_inv_filas=0; k2a_inv_suma=0; k2a_con={'pre':0,'despues':0,'quitada':0,'dolares':0,'p0':0,'viejo':0,'captura':0,'sin_plan':0,'cola':0}; k2a_inv_sin_plan=0; k2a_inv_cola=0; k2a_inv_viejo_sin_plan=0; k2a_des=0; k2a_des_bad=0
    for (cur,ds,ps,mas,plan,clase,o0,m0,p0,cola,n_antes),r in zip(k2a_cases,resk2a):
        want=k2a_ref(cur,ds,ps,o0,m0,p0); k2a_n+=1; tol=.01 if cur=='₡' else .006; k2a_con[clase]+=1; k2a_con['sin_plan']+=not plan; k2a_con['cola']+=cola
        if any(p['debt']=='onbk' and p.get('pre') for p in ps): k2a_con['pre']+=1
        if cents(sum(k2a_cap(p) for p in ps if p['debt']=='onbk'))>p0+.005: k2a_con['despues']+=1   # con pagos de después de anotar la primera
        if any(p['debt']=='quitada' for p in ps): k2a_con['quitada']+=1
        if cur=='$': k2a_con['dolares']+=1
        if want is None or r is None:
            k2a_se_fue+=want is None
            if (want is None)!=(r is None): k2a_bad+=1; k2a_ex.append([cur,clase,'se va',r and r[0],want]) if len(k2a_ex)<3 else None
            continue
        if abs(r[0][0]-want[0])>tol or abs(r[0][1]-want[1])>tol: k2a_bad+=1; k2a_ex.append([cur,clase,'pago',r[0],list(want)]) if len(k2a_ex)<3 else None
        if n_antes>0 and r[0][2] is not None:                     # detalle 3 · Deshacer el último pago de antes (en 'captura' todos los de ella son de antes): p0 baja con lo pagado
            i=max(j for j,p in enumerate(ps) if p['debt']=='onbk'); ps2=ps[:i]+ps[i+1:]; wd=k2a_ref(cur,ds,ps2,o0,m0,p0); k2a_des+=1
            if wd is None or r[0][2]=='se fue' or abs(r[0][2][0]-wd[0])>tol or abs(r[0][2][1]-wd[1])>tol: k2a_des_bad+=1; k2a_ex.append([cur,clase,'deshacer',r[0][2],wd]) if len(k2a_ex)<3 else None
        inv=r[1]
        if not inv or inv=='no_anotado' or inv[2] is None: continue
        r0,r1,(bal2,min2),P=inv; k2a_inv+=1; k2a_inv_sin_plan+=not plan; k2a_inv_cola+=bal2<r[0][1]-tol; k2a_inv_viejo_sin_plan+=clase=='viejo' and not plan
        want2=k2a_ref(cur,ds,ps+[P],o0,m0,p0,este_mes=k2a_cap(P))   # con el pago que la app guardó: sin pre con el plan armado, con pre:1 sin armar (control); el tope, con el saldo de inicio de mes
        if bool(P['pre'])!=(not plan) or want2 is None or abs(bal2-want2[0])>tol or abs(min2-want2[1])>tol or abs(min2-r[0][1])>tol: k2a_inv_pago+=1; k2a_ex.append([cur,clase,'plan' if plan else 'sin plan','inv pago',r[0],[bal2,min2],want2]) if len(k2a_ex)<3 else None
        a={x[0]:x[1] for x in r0 if x[0]!='onbk'}; d={x[0]:x[1] for x in r1 if x[0]!='onbk'}
        if a.keys()!=d.keys() or any(abs(a[i]-d[i])>.011 for i in a): k2a_inv_filas+=1; k2a_ex.append([cur,'inv filas',a,d]) if len(k2a_ex)<3 else None
        suma=lambda rr: sum(x[1]+(0 if x[2] else x[3]) for x in rr)
        if abs(suma(r0)-suma(r1))>.011: k2a_inv_suma+=1; k2a_ex.append([cur,'inv suma',suma(r0),suma(r1)]) if len(k2a_ex)<3 else None
    # v7.114 · K-2 a, detalle 1 · con plata extra: el pago contra la regla del spec. «distingue» cuenta los estados donde sumar la plata extra de este mes al tope daría OTRO pago:
    # esos son los que hacen fallar a una app que la sume (sin ellos el bloque pasaría en vacío).
    k2x_n=0; k2x_bad=0; k2x_ex=[]; k2x_distingue=0; k2x_con={**{t:0 for t in K2X_TIPOS},'dolares':0,'sin_plan':0,'viejo':0,'min_fijo':0,'con_pago_normal_este_mes':0}; k2x_inv=0; k2x_inv_bad=0
    for (cur,ds,ps,mas,plan,clase,o0,m0,p0,_c,_n,tipo,fijo),r in zip(k2x_cases,resk2x):
        want=k2a_ref(cur,ds,ps,o0,m0,p0,fijo=fijo); k2x_n+=1; tol=.01 if cur=='₡' else .006
        extra_mes=sum(k2a_cap(p) for p in ps if p['debt']=='onbk' and p.get('extra') and p.get('hoy')); mal=k2a_ref(cur,ds,ps,o0,m0,p0,este_mes=extra_mes,fijo=fijo)   # mal: si la plata extra contara
        k2x_con[tipo]+=1; k2x_con['dolares']+=cur=='$'; k2x_con['sin_plan']+=not plan; k2x_con['viejo']+=clase=='viejo'; k2x_con['min_fijo']+=fijo is not None
        k2x_con['con_pago_normal_este_mes']+=any(p.get('hoy') and not p.get('extra') for p in ps); k2x_distingue+=abs(mal[1]-want[1])>tol
        if r is None or abs(r[0][0]-want[0])>tol or abs(r[0][1]-want[1])>tol: k2x_bad+=1; k2x_ex.append([cur,clase,tipo,fijo,'pago',r and r[0][:2],list(want),'si la plata extra contara',mal[1]]) if len(k2x_ex)<3 else None
        inv=r and r[1]
        if not inv or inv=='no_anotado' or inv[2] is None: continue
        r0,r1,(bal2,min2),P=inv; k2x_inv+=1                       # los dos invariantes de arriba, con «Ya pagué» de su fila después de la plata extra
        want2=k2a_ref(cur,ds,ps+[P],o0,m0,p0,este_mes=k2a_cap(P),fijo=fijo); a={i[0]:i[1] for i in r0 if i[0]!='onbk'}; d={i[0]:i[1] for i in r1 if i[0]!='onbk'}; suma=lambda rr: sum(i[1]+(0 if i[2] else i[3]) for i in rr)
        if want2 is None or abs(bal2-want2[0])>tol or abs(min2-want2[1])>tol or abs(min2-r[0][1])>tol or a.keys()!=d.keys() or any(abs(a[i]-d[i])>.011 for i in a) or abs(suma(r0)-suma(r1))>.011:
            k2x_inv_bad+=1; k2x_ex.append([cur,clase,tipo,fijo,'inv',r[0][:2],[bal2,min2],want2,a,d,suma(r0),suma(r1)]) if len(k2x_ex)<3 else None
    out={'d1_scenarios':d1_n,'d1_mismatches':d1_bad,'d1_modes':d1_modes,'d1_examples':d1_ex,'u2_fields':u2_n,'u2_field_mismatches':u2_bad,'u2_trap_mismatches':u2b_bad,'u2_rows':u2_rows_n,'u2_row_mismatches':u2_rows_bad,'u2_row_examples':u2_rows_ex,'p6_debts':p6_n,'p6_partial':p6_partial,'p6_mismatches':p6_bad,'p6_zero_mismatches':p6z_bad,'cuotas_scenarios':n3,'cuotas_mismatches':bad3,'extra_to_cuota_with_interest_debt':extra_to_cuota,'only_cuotas_not_smallest':only_cuotas_smallest,'scenarios':checked,'mismatches':bad,'paid_off_scenarios':okcount,'max_interest_diff_colones':round(worst,2),'new_scenarios':n2,'new_mismatches':bad2,'split_sum_bad':split_bad,'seq_mismatches':seq_bad,'seq_changes_numbers':seq_changes,'hits_mismatches':hits_bad,'hits_months':hits_months,
         'faltan_scenarios':faltan_n,'faltan_mismatches':faltan_bad,'faltan_first_in_rank':faltan_first,'faltan_extra_while_own_debts':faltan_extra,
         'k2a_scenarios':k2a_n,'k2a_mismatches':k2a_bad,'k2a_se_fue':k2a_se_fue,'k2a_con':k2a_con,'k2a_inv_pagos':k2a_inv,'k2a_inv_sin_plan':k2a_inv_sin_plan,'k2a_inv_cola':k2a_inv_cola,'k2a_inv_viejo_sin_plan':k2a_inv_viejo_sin_plan,'k2a_deshacer':k2a_des,'k2a_deshacer_mismatches':k2a_des_bad,'k2a_inv_su_pago_cambia':k2a_inv_pago,'k2a_inv_otra_fila_cambia':k2a_inv_filas,'k2a_inv_suma_cambia':k2a_inv_suma,'k2a_examples':k2a_ex,
         'k2a_extra_scenarios':k2x_n,'k2a_extra_mismatches':k2x_bad,'k2a_extra_distingue':k2x_distingue,'k2a_extra_con':k2x_con,'k2a_extra_inv_pagos':k2x_inv,'k2a_extra_inv_mismatches':k2x_inv_bad,'k2a_extra_examples':k2x_ex,
         'fecha_quieta_scenarios':fq_n,'fecha_quieta_mismatches':fq_bad,'fecha_quieta_pagos':fq_kinds,'fecha_quieta_examples':fq_ex,'fecha_quieta_carga':fq_carga}
    print(json.dumps(out,ensure_ascii=False))
    assert bad==0 and not bad2 and split_bad==0 and bad3==0 and extra_to_cuota==0 and only_cuotas_smallest==0 and seq_bad==0 and seq_changes==0 and hits_bad==0 and hits_months>0 and fq_bad==0 and (fq_carga>0 or _os.environ.get('FQ_CARGA')=='0') and fq_n>200 and min(fq_kinds.values())>10 and faltan_n>0 and faltan_bad==0 and faltan_first==0 and faltan_extra==0 and p6_bad==0 and p6z_bad==0 and p6_partial>20 and p6_n>p6_partial and u2_bad==0 and u2b_bad==0 and u2_rows_bad==0 and d1_bad==0 and min(d1_modes.values())>10 and u2_n>60 and u2_rows_n>20 and k2a_bad==0 and k2a_inv_pago==0 and k2a_inv_filas==0 and k2a_inv_suma==0 and k2a_inv>150 and k2a_inv_sin_plan>60 and k2a_inv_cola>30 and k2a_inv_viejo_sin_plan>30 and k2a_des>50 and k2a_des_bad==0 and k2a_se_fue>5 and min(k2a_con.values())>50 and k2x_bad==0 and k2x_inv_bad==0 and k2x_distingue>150 and min(k2x_con.values())>60 and k2x_inv>60, out
asyncio.run(main())
