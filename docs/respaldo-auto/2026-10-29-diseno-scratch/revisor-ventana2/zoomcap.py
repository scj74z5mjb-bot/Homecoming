from PIL import Image
import numpy as np
for w in (440,320):
    n=Image.open(f'cap-nueva-{w}.png').convert('RGB'); a=Image.open(f'cap-aprob-{w}.png').convert('RGB')
    # franja: top ~ first 320 px at DPR3 (440) ; crop right half where the jamba is
    h=330 if w==440 else 260
    box=(int(n.size[0]*0.6),0,n.size[0],h)
    cn=n.crop(box); ca=a.crop(box)
    s=2; cn=cn.resize((cn.size[0]*s,cn.size[1]*s),Image.NEAREST); ca=ca.resize((ca.size[0]*s,ca.size[1]*s),Image.NEAREST)
    out=Image.new('RGB',(cn.size[0]*2+12,cn.size[1]),(255,0,255)); out.paste(ca,(0,0)); out.paste(cn,(cn.size[0]+12,0)); out.save(f'zcap-jamba-aprob-vs-nueva-{w}.png')
    # columnas claras en la franja nueva: por columna, cuenta de px claros (min>190) en filas 0-h
    arr=np.asarray(n)[:h].astype(int); cl=(arr.min(-1)>190)
    col=cl.sum(0); x0=int(n.size[0]*0.7)
    top=[(int(x),int(col[x])) for x in np.argsort(col)[::-1][:8]]
    print(w,'columnas con más px claros (x, n filas) en franja 0-%d:'%h, sorted(top))
    # franja completa lado a lado
    fn=n.crop((0,0,n.size[0],h)); fa=a.crop((0,0,n.size[0],h))
    out=Image.new('RGB',(fn.size[0],h*2+12),(255,0,255)); out.paste(fa,(0,0)); out.paste(fn,(0,h+12)); out.save(f'zcap-franja-aprob-arriba-nueva-abajo-{w}.png')
