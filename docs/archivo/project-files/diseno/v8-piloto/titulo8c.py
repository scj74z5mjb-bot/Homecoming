# Ronda 8 (c) · contraste del peor píxel del título (en la barra o bajo la barra), por captura. Uso: python3 titulo8c.py tmp8c
import json, sys, glob
from collections import Counter
from PIL import Image
exec(open('contraste8.py').read().split("hx=")[0])  # lum y ratio, los mismos de contraste8.py
for f in sorted(glob.glob(sys.argv[1]+'/c-*.png')):
    im=Image.open(f).convert('RGB'); d=json.load(open(f+'.json')); sc=im.size[0]/d['w']; peor=None
    for it in d['items']:
        if not it['t'].startswith('título'): continue
        x0,y0,x1,y1=[int(v*sc) for v in (it['x'],it['y'],it['x']+it['w'],it['y']+it['h'])]
        px=list(im.crop((x0,y0,x1,y1)).getdata()); cnt=Counter(px); cand=[c for c,n in cnt.items() if n>=0.03*len(px)] or [cnt.most_common(1)[0][0]]
        fo=min(cand,key=lambda c:ratio(it['c'],c)); r=ratio(it['c'],fo)
        if peor is None or r<peor[0]: peor=(r,it['t'],fo,it['fs'])
    print(f.split('/')[-1][2:-4].ljust(52),'%.2f:1 · %s · fondo #%02X%02X%02X · %spx'%(peor[0],peor[1],*peor[2],peor[3]),'' if peor[0]>=4.5 else 'NO PASA')
