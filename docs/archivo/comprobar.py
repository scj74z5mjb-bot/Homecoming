#!/usr/bin/env python3
"""Comprueba el archivo portable (docs/archivo/). Uso, desde la raíz del repo:
    python3 docs/archivo/comprobar.py            # compara con /mnt/project-files si está montado
Sale con 1 si algo falla. Imprime «X de Y archivos copiados».
Revisa: (1) cada fila «copiado» del manifiesto existe en docs/archivo/project-files/ y, si el original
está a mano, es igual al original sin las líneas const WEBP=; (2) ningún archivo copiado tiene
const WEBP= ni un dato privado; (3) en project-files/ no hay archivos que el manifiesto no nombre;
(4) INDICE.md nombra cada imagen, PDF y video del manifiesto, y cada archivo de texto que quedó fuera."""
import os,re,sys
A='docs/archivo'; PF=A+'/project-files'; RAIZ='/mnt/project-files/'
PRIV=re.compile(r'sk-ant-|ghp_[A-Za-z0-9]{20}|github_pat_|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|wa\.me/\d|\+506[ -]?\d{4}[ -]?\d{4}|\b506\d{8}\b|tel:\+?\d|\b\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}\b|privaterelay\.appleid\.com|estado de cuenta',re.I)
MEDIA={'.png','.jpg','.jpeg','.webp','.gif','.pdf','.mp4','.mov','.svg'}
fallas=[]
filas=[l.rstrip('\n').split('\t') for l in open(A+'/manifiesto.tsv',encoding='utf-8')][1:]
texto=[f for f in filas if f[0]!='no-texto']
copiados=[f for f in filas if f[0]=='copiado']
original=os.path.isdir(RAIZ)
ok=0
for est,mot,b,rel in copiados:
    d=os.path.join(PF,rel)
    if not os.path.isfile(d): fallas.append('falta '+rel); continue
    t=open(d,encoding='utf-8').read()
    if 'const WEBP=' in t: fallas.append('const WEBP= en '+rel); continue
    if PRIV.search(t): fallas.append('dato privado en '+rel); continue
    if original and os.path.isfile(RAIZ+rel):
        o='\n'.join(x for x in open(RAIZ+rel,encoding='utf-8').read().split('\n') if 'const WEBP=' not in x)
        if o!=t: fallas.append('distinto del original (¿cambió después?) '+rel); continue
    ok+=1
nombrados={f[3] for f in copiados}
for r,_,fs in os.walk(PF):
    for f in fs:
        rel=os.path.relpath(os.path.join(r,f),PF)
        if rel not in nombrados: fallas.append('sobra '+rel)
idx=open(A+'/INDICE.md',encoding='utf-8').read() if os.path.isfile(A+'/INDICE.md') else ''
if not idx: fallas.append('falta INDICE.md')
for est,mot,b,rel in filas:
    e=os.path.splitext(rel)[1].lower()
    if (est=='no-texto' and e in MEDIA) or est=='fuera':
        if '`'+rel+'`' not in idx: fallas.append('INDICE no nombra '+rel)
print(f'{ok} de {len(texto)} archivos copiados ({len(texto)-len(copiados)} quedaron fuera a propósito y están en INDICE.md)')
print(f'{len(fallas)} falla(s)'+('' if original else '; sin /mnt/project-files no se compara con el original'))
for f in fallas[:30]: print('FALLA',f)
sys.exit(1 if fallas or ok!=len(copiados) else 0)
