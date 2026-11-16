# Para cada fila «hecho»: (1) los commits nombrados en una frase que dice «beta-prueba» están en beta-prueba;
# (2) cada par «rama @ hash» cuadra (el hash es ancestro de esa rama). Uso, desde el repo: python3 ramas_frase.py hechos3.json
import json,sys,re,subprocess
d=json.load(open(sys.argv[1]))
anc=lambda h,r: subprocess.run(['git','merge-base','--is-ancestor',h,r],capture_output=True).returncode==0
ex=lambda r: subprocess.run(['git','rev-parse','-q','--verify',r],capture_output=True).returncode==0
H=r'(?<![0-9a-zA-Z_])[0-9a-f]{7,8}(?![0-9a-zA-Z_])'
n1=n2=0; m1=[]; m2=[]
for r in d:
    for s in re.split(r'(?<=[.;])\s+(?=[A-ZÁÉÍÓÚ«(0-9])',r['ev']):
        if 'beta-prueba' in s:
            for h in re.findall(H,s):
                if h in r['commits'] and r['commits'][h]!='NO EXISTE':
                    n1+=1
                    if not anc(h,'origin/beta-prueba'): m1.append((r['id'],h,s[:160]))
        for b,h in re.findall(r'((?:proto|claude)/[A-Za-z0-9._-]+)`?\s*@\s*`?([0-9a-f]{7,8})\b',s):
            ref='origin/'+b.rstrip('.,;)')
            if not ex(ref): continue
            n2+=1
            if not anc(h,ref): m2.append((r['id'],b,h))
print('frase con beta-prueba:',n1,'pares; fuera de beta-prueba:',len(m1)); [print(' ',x) for x in m1]
print('rama @ hash:',n2,'pares; no cuadran:',len(m2)); [print(' ',x) for x in m2]
