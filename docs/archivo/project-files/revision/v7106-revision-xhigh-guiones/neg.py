import sys,os
sys.path.insert(0,'/tmp/claude-0/w7106/pruebas')
os.environ['OUT']=''
import v7106intereses_ref as R
D=R.D
def run(ds,bud,met):
    r=R.plan_vs_minimum(ds,bud,met)
    return r['plan']['intereses_c'],r['minimo']['intereses_c'],r['plan']['intereses'],r['minimo']['intereses'],r['ahorro'],r['plan']['meses'],r['minimo']['meses'],r['caso']
# A: 0% family loan, smallest balance; B: card with céntimos min .01
ds=[D('a','Mamá','loan',50000,1000,0),D('b','Tarjeta','card',500000,25000.01,45)]
bud=sum(R.due_min(d) for d in ds)
print(bud,run(ds,bud,'snowball'))
# search
import random
rnd=random.Random(1)
found=0
for k in range(20000):
    n=rnd.randint(2,3);ds=[]
    for j in range(n):
        apr=rnd.choice([0,0,10,24,36,45])
        b=rnd.randint(10,2000)*1000
        mn=max(1000,round(b*rnd.choice([.01,.02,.03,.05]),-2))+rnd.choice([0,.01,.05,.45,.99])
        ds.append(D(f'd{j}',f'D{j}',rnd.choice(['card','loan']),b,mn,apr))
    bud=sum(R.due_min(d) for d in ds)+rnd.choice([0,0,0,1])
    met=rnd.choice(['snowball','avalanche'])
    r=run(ds,bud,met)
    if r[4] is not None and (r[4]<0 or r[1]<r[0]):
        found+=1
        if found<=5: print('NEG',met,bud,[(d['balance'],d['min'],d['apr']) for d in ds],r)
print('found',found)
