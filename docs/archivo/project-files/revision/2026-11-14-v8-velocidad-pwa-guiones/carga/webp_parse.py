import json,sys,re,gzip,base64,subprocess
p=sys.argv[1]
lines=open(p,'rb').read().split(b'\n')
print('WEBP line', idx[0]+1)
l=lines[idx[0]].decode()
# may end with ; and maybe comments
end=body.rfind('}')
tail=body[end+1:]
obj=json.loads(body[:end+1])
print('tail after json:',repr(tail[:80]))
print('entries',len(obj))
rows=[]
def sz(v):
    if isinstance(v,str): return len(v)
    if isinstance(v,dict): return sum(sz(x) for x in v.values())
    if isinstance(v,list): return sum(sz(x) for x in v)
    return 0
for k,v in obj.items():
    sub = list(v.keys()) if isinstance(v,dict) else type(v).__name__
    rows.append((k,sz(v),sub))
rows.sort(key=lambda r:-r[1])
tot=sum(r[1] for r in rows)
print('total chars of data',tot)
for r in rows: print(f"{r[0]:40s} {r[1]:>9d} {r[2]}")
json.dump({k:{'size':s,'sub':sub} for k,s,sub in rows},open(sys.argv[2],'w'),indent=0)
