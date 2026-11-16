# P: dónde vive la versión y si APP_V coincide con CACHE. Solo lee. Uso: python3 -I t7_versiones.py
import re, os, subprocess, glob
R='/home/user/Homecoming'; W=os.path.dirname(os.path.abspath(__file__))
def appv(p):
    with open(p,encoding='utf-8') as f:
        for i,l in enumerate(f,1):
            if i==2341: continue  # const WEBP (11 MB)
            m=re.search(r"const APP_V='([^']*)'",l)
            if m: return m.group(1), i
    return None, None
def cache(p):
    m=re.findall(r"const CACHE='homecoming-v([^']*)'",open(p,encoding='utf-8').read()); return m
print('repo app/: APP_V', appv(R+'/app/index.html'), '· CACHE', cache(R+'/app/sw.js'))
for v in sorted(os.listdir(W+'/v')):
    a,_=appv(f'{W}/v/{v}/index.html'); c=cache(f'{W}/v/{v}/sw.js')
    print(f'copia {v}: APP_V={a!r} CACHE={c} -> {"IGUALES" if c==[a] else "DISTINTAS"}')
print('\nArchivos que fijan el nombre de la versión (sin index.html):')
out=subprocess.run(['grep','-rn','-E',r"vista2|homecoming-v8|8\.0-vista",R+'/pruebas',R+'/v8',R+'/herramientas',R+'/app/sw.js','--include=*.py','--include=*.js','--include=*.cjs','--include=*.mjs'],capture_output=True,text=True).stdout
for l in out.splitlines(): print('  '+l.replace(R+'/','')[:170])
lista=open(R+'/CLAUDE.md',encoding='utf-8').read()
print('\n¿u4_contanos.py (la que compara APP_V con CACHE) está en la lista de CLAUDE.md?', 'u4_contanos' in lista)
