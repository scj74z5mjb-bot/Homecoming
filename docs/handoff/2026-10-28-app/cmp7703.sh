#!/bin/bash
SP=/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad
for f in "$@"; do
 b=$SP/m7702b/$f.log; n=$SP/m7703/$f.log
 python3 - "$b" "$n" <<'PY'
import sys,re
def keys(p):
    try: s=open(p,encoding='utf-8',errors='replace').read()
    except FileNotFoundError: return None
    out=set(); caso=''
    for line in s.splitlines():
        m=re.search(r'"(caso|nombre|prueba|id)":\s*"([^"]+)"',line)
        if m: caso=m.group(2)
        for k in re.findall(r'"(ok[_A-Za-z0-9]*)":\s*false',line): out.add(caso+'/'+k)
        if 'Traceback' in line or 'Error' in line[:30]: out.add(caso+'/ERR:'+line.strip()[:80])
    return out
b,n=keys(sys.argv[1]),keys(sys.argv[2])
print('==',sys.argv[2].split('/')[-1],'base' if b is not None else 'SIN BASE', 'nuevas falsas:', sorted(n-(b or set()))[:20], '| ya en base:', len(n&(b or set())))
PY
done
