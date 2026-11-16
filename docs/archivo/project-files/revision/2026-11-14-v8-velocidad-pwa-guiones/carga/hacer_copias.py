# Arma copias modificadas de app/ en sitio/ (nunca toca el repo).
#  proxy/   : WEBP envuelto en un Proxy que anota qué claves se leen (para saber qué arte pide cada pantalla)
#  sinwebp/ : WEBP={} (cota inferior: lo que costaría la primera pantalla si el arte no viajara dentro del HTML)
#  sinarte/ : WEBP={} y __V8_FLOTA_ARTE={} (cota inferior de cota inferior: el HTML sin arte en base64)
import sys,shutil,os
SRC='/home/user/Homecoming/app'; W=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(W,'sitio')
raw=open(os.path.join(SRC,'index.html'),'rb').read()
lines=raw.split(b'\n')
ifl=[i for i,l in enumerate(lines) if l.startswith(b'window.__V8_FLOTA_ARTE = ')]; assert len(ifl)==1; ifl=ifl[0]
def copia(nombre,mod):
    d=os.path.join(S,nombre)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(SRC,d,ignore=shutil.ignore_patterns('index.html'))
    L=list(lines); mod(L); open(os.path.join(d,'index.html'),'wb').write(b'\n'.join(L))
    print(nombre,os.path.getsize(os.path.join(d,'index.html')))
def proxy(L):
    l=L[iw]; assert l.endswith(b';')
copia('proxy',proxy); copia('sinwebp',sinwebp); copia('sinarte',sinarte)
#  reducida/ : WEBP con cada imagen reducida a caber en 480x360 (raw/reducir_q80_webp.js, de reducir_webp.py)
if os.path.exists(os.path.join(W,'raw','reducir_q80_webp.js')):
    nuevo=open(os.path.join(W,'raw','reducir_q80_webp.js'),'rb').read()
    def reducida(L): L[iw]=nuevo
    copia('reducida',reducida)
