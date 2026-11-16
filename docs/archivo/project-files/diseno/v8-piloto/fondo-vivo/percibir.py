import sys
from PIL import Image, ImageChops
import numpy as np
out=[]
for modo in ['dia','noche']:
    for t in [0,8,20]:
        a=np.asarray(Image.open(f'cuadros/p-{modo}-{t}-a.png').convert('RGB')).astype(int)
        b=np.asarray(Image.open(f'cuadros/p-{modo}-{t}-b.png').convert('RGB')).astype(int)
        d=np.abs(a-b).max(axis=2)
        out.append((modo,t,round(100*(d>=6).mean(),1),int(d.max())))
        print(modo,f't={t}s','% de píxeles que cambian >=6 niveles en 3 s:',out[-1][2],'cambio máximo:',out[-1][3])
peor=min(o[2] for o in out)
print('PEOR',peor,'UMBRAL 8 ->','PASA' if peor>=8 else 'FALLA')
