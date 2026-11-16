import sys,csv,gzip,subprocess,json,hashlib,io
sys.path.insert(0,'/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/scripts')
from common import *
from PIL import Image
import numpy as np
OUT='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/inv'
import os;os.makedirs(OUT,exist_ok=True)
s,lines,idx,obj=load()
rows=[];seen={}
for k,v in obj.items():
    for t,d in v.items():
        b64=d.split(',',1)[1];raw=blob(d);im=Image.open(io.BytesIO(raw));im.load()
        a=np.array(im.convert('RGBA'))[...,3]
        ch=chunks(raw);fmt='WebP '+('lossless(VP8L)' if any(c=='VP8L' for c,_ in ch) else 'lossy(VP8)' if any(c=='VP8 ' for c,_ in ch) else '?')
        meta=sum(sz+8 for c,sz in ch if c in('EXIF','XMP ','ICCP'))
        md5=hashlib.md5(raw).hexdigest()
        dup=seen.get(md5,'');seen.setdefault(md5,f'{k}.{t}')
        rows.append(dict(clave=k,variante=t,formato=fmt,ancho=im.size[0],alto=im.size[1],modo=im.mode,alfa_min=int(a.min()),
          pct_transparente=round(float((a<255).mean()*100),1),chunks='+'.join(c.strip() for c,_ in ch),metadatos_bytes=meta,
          base64_bytes=len(b64),decodificado_bytes=len(raw),md5=md5,duplicado_de=dup))
# sections
text=s
bytes_total=len(s.encode('utf8'))
big=lines[idx]; big_b=len(big.encode('utf8'))
def sec(a,b): return sum(len(l.encode('utf8'))+1 for l in lines[a:b])
# line numbers 1-based from rest: style 15..624, script 647..3466
sty=sec(14,624); scr_all=sec(646,3466)
art=len(lines[663].encode('utf8'))+1; jar=len(lines[2085].encode('utf8'))+1; shapes=len(lines[667].encode('utf8'))+1
i18n=sec(673,1500)
es=sec(674,1084); en=sec(1084,1499)
js_rest=scr_all-big_b-1-art-jar-shapes-i18n
html_rest=bytes_total-sty-scr_all
secs=[('WEBP (102 imagenes base64 en una linea)',big_b+1),('CSS (<style>)',sty),('JS: textos I18N es+en',i18n),('JS: ART (SVG en texto, ilustraciones de respaldo)',art),('JS: JAR (SVG del tarrito)',jar),('JS: SHAPES (siluetas de stickers)',shapes),('JS: codigo (el resto del <script>)',js_rest),('HTML (cabecera, cuerpo, etiquetas)',html_rest)]
assert abs(sum(x for _,x in secs)-bytes_total)<5,(sum(x for _,x in secs),bytes_total)
json.dump(dict(total=bytes_total,secs=secs,es=es,en=en),open(OUT+'/secciones.json','w'),ensure_ascii=False,indent=1)
with open(OUT+'/inventario.csv','w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
tb=sum(r['base64_bytes'] for r in rows);td=sum(r['decodificado_bytes'] for r in rows)
print('imagenes',len(rows),'b64',tb,'decod',td,'WEBP linea',big_b)
dups=[r for r in rows if r['duplicado_de']];print('duplicados exactos',len(dups),sum(r['base64_bytes'] for r in dups),[(r['clave']+'.'+r['variante'],r['duplicado_de']) for r in dups])
for n,x in secs:print(f'{x:>10}  {x/bytes_total*100:5.1f}%  {n}')
print('metadatos total',sum(r['metadatos_bytes'] for r in rows))
print('chunks',sorted(set(r['chunks'] for r in rows)))
print('formatos',sorted(set(r['formato'] for r in rows)))
print('top20');
for r in sorted(rows,key=lambda r:-r['base64_bytes'])[:20]:print(r['clave'],r['variante'],r['ancho'],r['alto'],r['base64_bytes'],r['formato'])
