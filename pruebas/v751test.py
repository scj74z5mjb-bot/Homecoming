# v7.51 · corre las pruebas de pruebas/v751/ (una por arreglo de v7.51) en orden, con el mismo CHROME.
# Imprime un JSON con el resultado de cada una (código de salida, segundos y el JSON que imprimió) y termina
# con assert de que todas pasaron. Cada prueba usa assert, reloj fijo y falla con v7.50.
# SOLO=r4-03 corre una (también SOLO=R4-03 o SOLO=r4-03,v750-1). El SOLO de cada prueba (sus casos) no se
# pasa: para un caso suelto, correr la prueba directo (SOLO=c1 python v751/r7-01.py).
# Algunas levantan servidor/local.mjs o un servidor estático en un puerto al azar (necesitan node) y lo apagan.
import os,sys,json,glob,re,subprocess,time
AQUI=os.path.dirname(os.path.abspath(__file__))
CARPETA=os.path.join(AQUI,'v751')
TOPE=int(os.environ.get('TOPE') or 900)   # segundos por prueba

def orden(p):   # r2-03 antes que r10-03
  return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)',os.path.basename(p)[:-3].lower())]

def leer_json(txt):   # el primer JSON que imprime la prueba; lo demás (p. ej. «OK r10-08») va aparte
  i=min([j for j in (txt.find('{'),txt.find('[')) if j>=0] or [-1])
  if i<0: return None,txt.strip()
  try: o,n=json.JSONDecoder().raw_decode(txt,i)
  except Exception: return None,txt.strip()
  return o,(txt[:i]+txt[n:]).strip()

todas=sorted(glob.glob(os.path.join(CARPETA,'*.py')),key=orden)
solo=[x.strip().lower() for x in (os.environ.get('SOLO') or '').split(',') if x.strip()]
elegidas=[p for p in todas if not solo or os.path.basename(p)[:-3].lower() in solo]
assert elegidas,('SOLO no coincide con ninguna prueba de v751/',solo,[os.path.basename(p)[:-3] for p in todas])

env=dict(os.environ); env.pop('SOLO',None)
R=[]
for p in elegidas:
  pid=os.path.basename(p)[:-3]
  t0=time.time()
  try:
    r=subprocess.run([sys.executable,p],cwd=AQUI,env=env,capture_output=True,text=True,timeout=TOPE)
    codigo,out,err=r.returncode,r.stdout,r.stderr
  except subprocess.TimeoutExpired as e:
    codigo,out,err=None,(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or ''),'se pasó de %d s'%TOPE
  fila={'id':pid.upper(),'ok':codigo==0,'codigo':codigo,'segundos':round(time.time()-t0,1)}
  j,resto=leer_json(out)
  fila['json']=j if j is not None else resto[-2000:]
  if j is not None and resto: fila['otras_lineas']=resto[-2000:]
  if codigo!=0: fila['error']=err.strip()[-3000:]
  R.append(fila)
  print('%s %s %.0f s'%('ok  ' if fila['ok'] else 'FALLA',fila['id'],fila['segundos']),file=sys.stderr,flush=True)

malas=[f['id'] for f in R if not f['ok']]
print(json.dumps({'pruebas':R,'corridas':len(R),'pasaron':len(R)-len(malas),'fallaron':malas},ensure_ascii=False,indent=1))
assert not malas,malas
