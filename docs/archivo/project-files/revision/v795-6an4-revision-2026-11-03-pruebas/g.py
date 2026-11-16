import sys,re
pat=re.compile(sys.argv[1]); w=int(sys.argv[3]) if len(sys.argv)>3 else 150
for i,l in enumerate(open(sys.argv[2],encoding='utf-8'),1):
        if len(l)>20000: continue
    if len(l)>200000: continue
    for m in pat.finditer(l):
        s=l[max(0,m.start()-w):m.end()+w].replace('\n',' ')
        if 'data:' in s and 'base64' in s: s='[data omitted]'
        print(f"{i}: {s}")
