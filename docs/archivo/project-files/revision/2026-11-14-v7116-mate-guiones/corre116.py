# Uso: python3 corre116.py <arbol> <salida.jsonl> prueba1 ...  (rutas relativas a <arbol>/pruebas; PAR a la vez; TOPE s por prueba)
import sys,os,subprocess,json,time
from concurrent.futures import ThreadPoolExecutor
arbol,sal=sys.argv[1],sys.argv[2]; L=sys.argv[3:]
P=os.path.join(arbol,'pruebas'); os.makedirs(sal+'.d',exist_ok=True)
TOPE=int(os.environ.get('TOPE','2400')); PAR=int(os.environ.get('PAR','2'))
env=dict(os.environ)
for k in ('SOLO','APP','T15_APP','U4_HTML','N','TOPE','PAR','SEMILLA','APPDIR'): env.pop(k,None)
env['CHROME']='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
env['APP']=os.path.join(arbol,'app','index.html')
env['V115']=os.environ['V115']
def uno(t):
    cmd=['node',t] if t.endswith('.cjs') else ['python3',t]
    t0=time.time()
    try: r=subprocess.run(cmd,cwd=os.path.join(P,os.path.dirname(t)) if os.environ.get('CWDLOCAL') else P,env=env,capture_output=True,text=True,timeout=TOPE); rc=r.returncode; o=r.stdout+r.stderr
    except subprocess.TimeoutExpired as e: rc='tope'; o=(e.stdout.decode(errors='replace') if isinstance(e.stdout,bytes) else (e.stdout or ''))
    open(os.path.join(sal+'.d',t.replace('/','__')+'.txt'),'w').write(o)
    d=dict(prueba=t,rc=rc,seg=round(time.time()-t0),cola=o.strip()[-300:])
    with open(sal,'a') as f: f.write(json.dumps(d,ensure_ascii=False)+'\n')
    return d
with ThreadPoolExecutor(PAR) as ex: list(ex.map(uno,L))
print('fin',len(L))
