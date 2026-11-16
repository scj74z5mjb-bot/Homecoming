# Ronda 3 · divisiones arriba: lee tmp3/costura-*.png (texto e iconos transparentes). Mide en la orilla izquierda (x de 2 a 16 px),
# donde no hay bloques ni texto, la mediana de color de cada fila de y = 0 a 140 px; un salto entre filas vecinas mayor que 6
# (suma |ΔR|+|ΔG|+|ΔB|) sería una división. En las pestañas también dice si algo de arriba es pegajoso (eso lo mide analisis3).
import glob, json
from PIL import Image
out={}
for f in sorted(glob.glob('tmp3/costura-*.png')):
    im=Image.open(f).convert('RGB'); W,H=im.size; sc=W/440
    filas=[]
    for y in range(0,int(140*sc)):
        px=sorted([im.getpixel((x,y)) for x in range(int(2*sc),int(16*sc))],key=sum); filas.append(px[len(px)//2])
    saltos=[(sum(abs(a-b) for a,b in zip(filas[i],filas[i+1])),round(i/sc)) for i in range(len(filas)-1)]
    m=max(saltos); out[f.split('/')[-1][8:-4]]={'saltoMax':m[0],'en_y':m[1],'division':m[0]>6}
json.dump(out,open('tmp3/costuras.json','w'),indent=1)
for k,v in out.items(): print(k.ljust(22),v)
