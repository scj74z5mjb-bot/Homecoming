# Uso: python3 corre.py <arbol> <salida.jsonl> prueba1 prueba2 ...   (rutas relativas a <arbol>/pruebas; N=3 a la vez; TOPE=900 s)
import sys,os,subprocess,json,time
from concurrent.futures import ThreadPoolExecutor
arbol,sal=sys.argv[1],sys.argv[2]; L=sys.argv[3:]
P=os.path.join(arbol,'pruebas'); os.makedirs(sal+'.d',exist_ok=True)
env=dict(os.environ); env['CHROME']='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
for k in ('SOLO','APP','T15_APP','U4_HTML','N','TOPE'): env.pop(k,None)
env['V7']=os.environ['V7_APP']
def uno(t):
    cmd=['node',t] if t.endswith('.cjs') else ['python3',t]
    t0=time.time()
    try: r=subprocess.run(cmd,cwd=P,env=env,capture_output=True,text=True,timeout=int(os.environ.get('TOPE','900'))); rc=r.returncode; o=r.stdout+r.stderr
    except subprocess.TimeoutExpired as e: rc='tope'; o=(e.stdout or b'').decode(errors='replace') if isinstance(e.stdout,bytes) else (e.stdout or '')
    open(os.path.join(sal+'.d',t.replace('/','__')+'.txt'),'w').write(o)
    d=dict(prueba=t,rc=rc,seg=round(time.time()-t0),cola=o.strip()[-300:])
    with open(sal,'a') as f: f.write(json.dumps(d,ensure_ascii=False)+'\n')
    return d
with ThreadPoolExecutor(int(os.environ.get('PAR','3'))) as ex: list(ex.map(uno,L))
print('fin',len(L))
