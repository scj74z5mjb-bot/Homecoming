import sys,os,random
sys.path.insert(0,'/tmp/claude-0/w7106/pruebas')
import v7106intereses_ref as R
D=R.D
rnd=random.Random(5);worst=(0,None)
for k in range(4000):
    a=D('a','Mamá','loan',rnd.randint(20,200)*1000,rnd.choice([500,1000,2000]),0)
    bs=[]
    for j in range(rnd.randint(1,3)):
        b=rnd.randint(300,3000)*1000;apr=rnd.choice([24,36,45,51.5])
        mn=round(b*rnd.uniform(.035,.06),-2)+rnd.choice([.01,.02,.05])
        bs.append(D(f'b{j}',f'T{j}','card',max(b,a['balance']+1000),mn,apr))
    ds=[a]+bs;bud=sum(R.due_min(d) for d in ds)
    r=R.plan_vs_minimum(ds,bud,'snowball')
    if r['ahorro'] is not None and r['ahorro']<worst[0]: worst=(r['ahorro'],[(d['balance'],d['min'],d['apr']) for d in ds],bud,r['plan']['meses'],r['minimo']['meses'])
print(worst)
