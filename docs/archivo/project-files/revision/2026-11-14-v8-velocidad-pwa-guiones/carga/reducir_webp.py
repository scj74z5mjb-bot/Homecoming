# Estima el peso del bloque WEBP si cada imagen se reduce a caber en 480x360 (sin cambiar dibujos), con Pillow.
# Uso: python3 reducir_webp.py <index.html> <salida.json> [calidad]
import json,sys,base64,io
from PIL import Image
p=sys.argv[1];out=sys.argv[2];Q=int(sys.argv[3]) if len(sys.argv)>3 else 80;BW=int(sys.argv[4]) if len(sys.argv)>4 else 480;BH=int(sys.argv[5]) if len(sys.argv)>5 else 360
lines=open(p,'rb').read().split(b'\n')
PRE='data:image/webp;base64,'
res={};tot_old=tot_new=0;new={}
for k,v in obj.items():
    new[k]={}
    for sub,uri in v.items():
        if not (isinstance(uri,str) and uri.startswith(PRE)): new[k][sub]=uri; continue
        b=base64.b64decode(uri[len(PRE):]); im=Image.open(io.BytesIO(b)); w,h=im.size
        info={'w':w,'h':h,'old':len(uri)}
        if w>BW or h>BH:
            s=min(BW/w,BH/h); im2=im.convert('RGBA').resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS)
            bio=io.BytesIO(); im2.save(bio,'WEBP',quality=Q,method=6); nb=bio.getvalue()
            nu=PRE+base64.b64encode(nb).decode(); info.update(nw=im2.size[0],nh=im2.size[1])
        else: nu=uri
        info['new']=len(nu); new[k][sub]=nu
        tot_old+=info['old']; tot_new+=info['new']; res[k+'.'+sub]=info
dims={}
for k,i in res.items(): dims[(i['w'],i['h'])]=dims.get((i['w'],i['h']),0)+1
json.dump({'calidad':Q,'total_viejo':tot_old,'total_nuevo':tot_new,'por_imagen':res,'tamanos':{f'{a}x{b}':n for (a,b),n in dims.items()}},open(out,'w'),indent=0)
print('calidad',Q,'viejo',tot_old,'nuevo',tot_new, 'tamaños', sorted(dims.items(),key=lambda x:-x[1])[:10])
