# Une lo medido en inventario.csv y pruebas.csv finales.
import csv,json,glob,os,sys
from PIL import Image
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/';BASE=P+'../'
disp=json.load(open(P+'inv/mostrado.json'));secs=json.load(open(P+'inv/secciones.json'));inv=list(csv.DictReader(open(P+'inv/inventario.csv')))
total=secs['total'];out=[]
for r in inv:
    d=disp[r['clave']];cm=d['css_max']
    out.append(dict(tipo='imagen en index.html',clave=r['clave'],variante=r['variante'],formato=r['formato'],ancho_px=r['ancho'],alto_px=r['alto'],base64_bytes=r['base64_bytes'],decodificado_bytes=r['decodificado_bytes'],
      pct_del_index=round(int(r['base64_bytes'])/total*100,2),css_mostrado_max=cm or '',x_nativo_sobre_mostrado=(round(int(r['ancho'])/cm,2) if cm else ''),md5=r['md5'],duplicado_de=r['duplicado_de'],
      nota=d['fuente']+(' | alfa: %s%% de pixeles con transparencia' % r['pct_transparente'])+(' | metadatos: %s B'%r['metadatos_bytes'])))
for n,b in secs['secs']:
    if n.startswith('WEBP'): continue
    out.append(dict(tipo='resto de index.html',clave=n,variante='',formato='texto',ancho_px='',alto_px='',base64_bytes='',decodificado_bytes=b,pct_del_index=round(b/total*100,2),css_mostrado_max='',x_nativo_sobre_mostrado='',md5='',duplicado_de='',nota=''))
b64=sum(int(r['base64_bytes']) for r in inv);dec=sum(int(r['decodificado_bytes']) for r in inv)
out.append(dict(tipo='TOTAL index.html',clave='index.html',variante='',formato='',ancho_px='',alto_px='',base64_bytes='',decodificado_bytes=total,pct_del_index=100.0,css_mostrado_max='',x_nativo_sobre_mostrado='',md5='',duplicado_de='',nota=''))
st=0
for f in sorted(glob.glob(BASE+'bp/app/stk/*.webp')):
    im=Image.open(f);sz=os.path.getsize(f);st+=sz
    out.append(dict(tipo='archivo aparte (app/stk/, se baja al abrir un sticker)',clave='stk/'+os.path.basename(f),variante='',formato='WebP',ancho_px=im.size[0],alto_px=im.size[1],base64_bytes='',decodificado_bytes=sz,pct_del_index='',css_mostrado_max=320,x_nativo_sobre_mostrado=3.0,md5='',duplicado_de='',nota='hoja del sticker: 320 px CSS'))
out.append(dict(tipo='TOTAL stk/',clave='26 archivos',variante='',formato='',ancho_px='',alto_px='',base64_bytes='',decodificado_bytes=st,pct_del_index='',css_mostrado_max='',x_nativo_sobre_mostrado='',md5='',duplicado_de='',nota=''))
with open(P+'inv/inventario_final.csv','w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0].keys()));w.writeheader();w.writerows(out)
# pruebas
a=list(csv.DictReader(open(P+'inv/pruebas_fase1.csv')));b=list(csv.DictReader(open(P+'inv/pruebas_fase2.csv')));s=list(csv.DictReader(open(P+'inv/pruebas_stk.csv')))
sel={(r['clave'],r['variante']):r['config'] for r in csv.DictReader(open(P+'inv/seleccion.csv')) if r['accion']!='sin cambio'}
R=a+b+s
for r in R: r['elegida_en_copia']='si' if sel.get((r['clave'],r['variante']))==r['config'] else ''
R.sort(key=lambda r:(r['clave'],r['variante'],r['config']))
with open(P+'inv/pruebas_final.csv','w',newline='',encoding='utf8') as f:
    w=csv.DictWriter(f,fieldnames=list(R[0].keys()));w.writeheader();w.writerows(R)
with open(P+'inv/tamanos_mostrados.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f);w.writerow(['clave','css_px_en_iphone_440','css_px_maximo_(440/768/1280)','fuente'])
    for k,v in disp.items(): w.writerow([k,v['css_phone'] or '',v['css_max'] or '',v['fuente']])
print(len(out),len(R),sum(1 for r in R if r['elegida_en_copia']))
