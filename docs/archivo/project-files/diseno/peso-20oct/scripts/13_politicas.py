# Alternativas (NO entregadas como copia): cuanto pesaria el index.html con otras reglas. Usa lo ya probado en pruebas.csv.
import sys,csv,json,base64,gzip,subprocess,os,importlib.util
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *
spec=importlib.util.spec_from_file_location('cons','/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts/06_construir.py');cons=importlib.util.module_from_spec(spec);spec.loader.exec_module(cons)
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
rows=list(csv.DictReader(open(P+'inv/pruebas.csv')));disp=json.load(open(P+'inv/mostrado.json'))
s,lines,idx,obj=load()
os.makedirs(P+'politicas',exist_ok=True)
def armar(sel,quitar_sin_uso=False,quitar_dup=False):
    new=json.loads(json.dumps(obj))
    for (k,v),r in sel.items():
        if r is not None: new[k][v]='data:image/webp;base64,'+base64.b64encode(open(P+f"cand/{k}.{v}.{r['config']}.webp",'rb').read()).decode()
    if quitar_sin_uso:
        for k in ('clock','scale','window','plant','domino'): del new[k]
    if quitar_dup:   # night igual a day: la prueba de bytes ya lo dice; se quitaria 'night' y el codigo usaria day (cambio de codigo, no entregado)
        for k,vv in list(new.items()):
            if 'night' in vv and 'day' in vv and vv['night']==vv['day']: del vv['night']
    return rebuild(lines,idx,new)
pol={
 'A. regla pedida: >=3x, SSIM>=0.98 (la copia entregada)':dict(min_x=3.0,min_ssim=0.98),
 'B. margen: >=4x, SSIM>=0.98':dict(min_x=4.0,min_ssim=0.98),
 'C. solo recomprimir, sin reducir tamano, SSIM>=0.98':dict(min_x=99,min_ssim=0.98),
 'D. estricta: >=3x, SSIM>=0.99':dict(min_x=3.0,min_ssim=0.99),
 'E. regla A + quitar 10 piezas sin uso en el codigo':dict(min_x=3.0,min_ssim=0.98,sin_uso=True),
 'F. regla A + sin uso + night duplicado (cambia codigo)':dict(min_x=3.0,min_ssim=0.98,sin_uso=True,dup=True),
}
out=[]
orig_txt=open(P+'../bp/app/index.html',encoding='utf8').read()
out.append(('0. original',orig_txt))
for n,kw in pol.items():
    sel=cons.elegir(rows,disp,min_x=kw['min_x'],min_ssim=kw['min_ssim'])
    out.append((n,armar(sel,kw.get('sin_uso',False),kw.get('dup',False))))
res=[]
for n,t in out:
    b=t.encode('utf8');open(P+'politicas/tmp.html','wb').write(b)
    j=json.loads(subprocess.check_output(['node',P+'scripts/medir_comprimido.mjs',P+'politicas/tmp.html']))
    res.append(dict(politica=n,**j))
    print(n.ljust(62),j)
with open(P+'inv/politicas.csv','w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,fieldnames=list(res[0].keys()));w.writeheader();w.writerows(res)
