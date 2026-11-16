# Arma la copia de index.html con la mejor opcion por imagen que cumple las reglas. No toca nada mas del archivo.
import sys,csv,json,base64,hashlib,collections
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
MIN_SSIM=0.98;MIN_X=3.0
def elegir(rows,disp,min_x=MIN_X,min_ssim=MIN_SSIM,allow_native_lossy=True):
    por=collections.defaultdict(list)
    for r in rows: por[(r['clave'],r['variante'])].append(r)
    sel={}
    for (k,v),rs in por.items():
        d=disp[k]
        if d['css_max'] is None and d['fuente'].startswith('SIN USO'): sel[(k,v)]=None;continue
        cands=[]
        for r in rs:
            c=r['config']
            if c in('quitar_metadatos',) or c.startswith('control') or c.startswith('2x'): continue
            if not allow_native_lossy and c.startswith('nativo_q'): continue
            if float(r['ssim_decision'])<min_ssim: continue
            wn=int(r['ancho_nuevo']);wo=int(r['ancho_orig']);cm=d['css_max']
            if wn<wo and (cm is None or wn<round(min_x*cm)): continue
            if int(r['bytes_despues'])>=int(r['bytes_antes']): continue
            cands.append(r)
        sel[(k,v)]=min(cands,key=lambda r:int(r['bytes_despues'])) if cands else None
    return sel
if __name__=='__main__':
    rows=list(csv.DictReader(open(P+'inv/pruebas.csv')));disp=json.load(open(P+'inv/mostrado.json'))
    sel=elegir(rows,disp)
    s,lines,idx,obj=load();new=json.loads(json.dumps(obj))
    out=[]
    for (k,v),r in sorted(sel.items()):
        orig=blob(obj[k][v])
        if r is None:
            out.append(dict(clave=k,variante=v,accion='sin cambio',config='',bytes_antes=len(orig),bytes_despues=len(orig),ssim_decision='',ancho_nuevo='',motivo=('sin uso en el codigo' if disp[k]['fuente'].startswith('SIN USO') else 'ninguna opcion cumple SSIM>=0.98 y bytes menores')));continue
        raw=open(P+f"cand/{k}.{v}.{r['config']}.webp",'rb').read()
        assert len(raw)==int(r['bytes_despues'])
        new[k][v]='data:image/webp;base64,'+base64.b64encode(raw).decode()
        out.append(dict(clave=k,variante=v,accion='recomprimida' if int(r['ancho_nuevo'])==int(r['ancho_orig']) else 'reescalada',config=r['config'],bytes_antes=len(orig),bytes_despues=len(raw),ssim_decision=r['ssim_decision'],ancho_nuevo=r['ancho_nuevo'],motivo=''))
    import os;os.makedirs(P+'copia',exist_ok=True)
    txt=rebuild(lines,idx,new)
    open(P+'copia/index.html','w',encoding='utf8').write(txt)
    with open(P+'inv/seleccion.csv','w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=list(out[0].keys()));w.writeheader();w.writerows(out)
    print('antes decod',sum(o['bytes_antes'] for o in out),'despues',sum(o['bytes_despues'] for o in out))
    print(collections.Counter(o['accion'] for o in out))
    print(hashlib.md5(open(P+'copia/index.html','rb').read()).hexdigest(),os.path.getsize(P+'copia/index.html'))
