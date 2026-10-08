# n-camino.jpg: «Cuánto del camino llevás» con caja-2, antes (Nold = N sin el arreglo A3) y después (N). Sale de las capturas de g_camino.py (SHOTS=../cap-cierre).
# Máximo 3 columnas, rótulo arriba. Día arriba, noche abajo. Uso: python3 n-camino-img.py
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from compo import compo
C=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'cap-cierre')
OUT='/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes/n-camino.jpg'
ims=[];rot=[]
for tema,nt in (('light','día'),('dark','noche')):
    for m,w,lab in (('Nold',390,'antes · 390 px\nsangría y sin línea'),('N',390,'después · 390 px\ncolumnas parejas y línea'),('N',320,'después · 320 px\nen columna, sin línea')):
        ims.append(os.path.join(C,f'camino-{m}-{w}-{tema}.png')); rot.append(f'{nt} · {lab}')
print(compo(ims,rot,OUT,cols=3))
