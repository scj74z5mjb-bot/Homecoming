import sys,os,random,math
sys.path.insert(0,'/tmp/claude-0/w7106/pruebas')
import v7106intereses_ref as R
cents=R.cents;D=R.D
def una(d):
    bal=float(d['balance']);I=0.0
    for m in range(1,1201):
        antes=bal;it=cents(max(bal,0)*d['apr']/1200);bal=cents(bal+it);I=cents(I+it)
        pot=cents(min(d['min'],d['ins']+bal))            # (a): el mínimo tal cual (sin subir al colón), o lo que se debe
        f=cents(min(d['ins'],pot));pot=cents(pot-f)
        bal=cents(bal-cents(min(bal,max(0,d['min']-d['ins']),pot)))
        if bal<=.005:return True,m,I
        if bal>=antes-.005:return False,None,I
    return False,None,I
rnd=random.Random(1);neg_now=neg_fix=tot=0;maxdiff=0
for k in range(20000):
    n=rnd.randint(2,3);ds=[]
    for j in range(n):
        apr=rnd.choice([0,0,10,24,36,45,51.5]);b=rnd.randint(10,2000)*1000
        ty=rnd.choice(['card','loan','cuotas']);ins=rnd.choice([0,0,1500.25]) if ty=='loan' else 0
        mn=max(1000,round(b*rnd.choice([.01,.02,.03,.05]),-2))+rnd.choice([0,.01,.05,.45,.99])+ins
        ds.append(D(f'd{j}',f'D{j}',ty,b,mn,apr,ins))
    bud=sum(R.due_min(d) for d in ds)+rnd.choice([0,0,0,1,500])
    met=rnd.choice(['snowball','avalanche'])
    ok,nm,I,*_=R.sim(ds,bud,met)
    if not ok:continue
    rs=[una(d) for d in ds if d['balance']>.005]
    if not all(r[0] for r in rs):continue
    rc=[R.solo_minimo_una(d,R.due_min(d)) for d in ds if d['balance']>.005]
    if not all(r[0] for r in rc):continue
    tot+=1;A=math.floor(I+.5);Bf=math.floor(sum(r[2] for r in rs)+.5);Bn=math.floor(sum(r[2] for r in rc)+.5)
    neg_now+=Bn<A;neg_fix+=Bf<A;maxdiff=max(maxdiff,abs(Bf-Bn))
print('casos',tot,'negativos hoy (dueMin)',neg_now,'negativos con (a) min sin subir',neg_fix,'máx cambio de B',maxdiff)
