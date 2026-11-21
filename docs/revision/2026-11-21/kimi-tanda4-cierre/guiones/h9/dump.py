import sys, json, random, math
sys.argv=['x','916','40000']
import importlib.util
spec=importlib.util.spec_from_file_location('regla','regla.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
rnd=random.Random(5)
vals=[]
fr=[0,0.25,0.4,0.49999,0.4999999999,0.49999999999999994,0.5,0.5000000001,0.6,0.99999]
for k in list(range(0,300))+[100001,175812,15001,49999999,50000000,2**52-1]:
    for f in fr: vals.append(float(k)+f)
for i in range(30000):
    s=rnd.choice([round(rnd.uniform(1e4,5e7),2),round(rnd.uniform(20,1e5),2),float(rnd.randint(10000,50000000))])
    p=R.wipct(f'{rnd.randint(1,99)}.{rnd.randint(0,999):03d}') if rnd.random()<.7 else float(rnd.randint(1,100))
    vals.append(s*p/100)
out=[{'a':v.hex(),'r':R.money_num(v),'m':R.mia(v)} for v in vals]
json.dump(out,open('vals.json','w'))
print(len(out))
