import numpy as np, json
from PIL import Image
O='/mnt/project-files/diseno/franjas-26oct/opciones/'
# cajas (x0,y0,x1,y1) en la imagen 2400x1792; coordenadas estimadas de la vista a 2000 px *1.2
S={
 'D4 escalón grande':('D4',[1000,1320,1500,1360]),
 'D4 camino abajo':('D4',[900,1560,1300,1640]),
 'D4 arbustos celeste-gris izq':('D4',[20,1620,120,1740]),
 'D3 tablas del puente':('D3',[1080,1150,1180,1180]),
 'D3 cielo arriba':('D3',[200,60,2200,120]),
 'D2 madera carreta (tabla frontal)':('D2',[1180,960,1240,990]),
 'D2 suelo':('D2',[200,1500,900,1600]),
 'T1 mesa':('T1',[500,1420,1500,1460]),
 'T1 soporte chorreador':('T1',[895,1120,915,1300]),
 'T2 estantes madera':('T2',[160,540,250,760]),
 'T2 bolsa papel':('T2',[600,1100,700,1180]),
 'T3 naranjas':('T3',[1750,1200,1950,1260]),
 'T3 papaya':('T3',[540,1070,600,1100]),
 'T3 piso':('T3',[200,1500,2200,1700]),
 'T4 sol':('T4',[1420,920,1500,960]),
 'T4 rayos cielo claro':('T4',[1100,400,1300,460]),
 'D1 cielo':('D1',[200,20,2200,80]),
 'D1 sol':('D1',[1450,470,1550,520]),
}
def nearest(c):
    PAL={'tinta':'252B3A','indigo':'304DB5','celeste':'DBE5F1','albaricoque':'F2A97E','durazno':'F8DCC8','papel':'F6F1E7'}
    best=None
    for k,v in PAL.items():
        p=np.array([int(v[i:i+2],16) for i in (0,2,4)])
        d=np.abs(p-c).sum()
        if best is None or d<best[1]: best=(k,int(d))
    return best
cache={}
for name,(f,(x0,y0,x1,y1)) in S.items():
    if f not in cache: cache[f]=np.asarray(Image.open(O+f+'.png').convert('RGB'))
    a=cache[f][y0:y1,x0:x1].reshape(-1,3)
    med=np.median(a,0).astype(int)
    print(name, '#%02X%02X%02X'%tuple(med), 'más cerca:',nearest(med))
