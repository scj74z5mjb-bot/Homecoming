import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from collections import Counter
PAL={'ink':(0x25,0x2B,0x3A),'indigo':(0x30,0x4D,0xB5),'celeste':(0xDB,0xE5,0xF1),'apricot':(0xF2,0xA9,0x7E),'peach':(0xF8,0xDC,0xC8),'paper':(0xF6,0xF1,0xE7)}
NOCHE={'ink':(246,241,231),'indigo':(45,82,182),'celeste':(49,64,94),'apricot':(245,175,128),'peach':(250,220,194),'paper':(247,242,235)}
BG=np.array([31,36,48])  # fondo oscuro aprox
for name in ['mug-A_peltre','tendedero-A_libreta','envelope-A_estado','receipt-B_clip']:
    d=np.asarray(Image.open(f'/mnt/project-files/diseno/audio-27oct/opciones/{name}.png').convert('RGBA')).astype(int)
    n=np.asarray(Image.open(f'/mnt/project-files/diseno/audio-27oct/elegidas-noche/{name}.png').convert('RGBA')).astype(int)
    print(name, 'alpha igual:', bool((d[...,3]==n[...,3]).all()), 'tam', n.shape)
    op=n[...,3]>128
    # contorno exterior: píxeles opacos a <=2 px del borde de la silueta rellena
    sil=nd.binary_fill_holes(op)
    dist=nd.distance_transform_edt(sil)
    borde=op&(dist<=2.5)
    lum=n[...,:3].mean(-1)
    print('  contorno: px',int(borde.sum()),'luminancia media %.0f'%lum[borde].mean(),'frac oscuros(<90): %.3f'%(lum[borde]<90).mean())
    # ink de día que quedó oscuro en el borde exterior (contorno perdido)
    inkd=(np.abs(d[...,:3]-np.array(PAL['ink'])).max(-1)<40)&borde
    print('  ink de día en el borde:',int(inkd.sum()),'de los cuales siguen oscuros de noche:',int(((lum<90)&inkd).sum()))
    # interior: píxeles distintos a día
    inter=op&(dist>8)
    dif=np.abs(n[...,:3]-d[...,:3]).max(-1)
    print('  interior (dist>8): px',int(inter.sum()),'cambiados(>12): %.4f'%(dif[inter]>12).mean())
    # colores de noche fuera de ambas paletas
    c=n[...,:3][op]
    dd=np.stack([np.abs(c-np.array(v)).max(-1) for v in list(PAL.values())+list(NOCHE.values())],1).min(1)
    print('  frac opacos lejos (>40) de paleta día+noche: %.3f'%(dd>40).mean())
    far=c[dd>40]
    if len(far):
        q=(far//24*24).tolist(); print('  colores lejanos más comunes:',Counter(map(tuple,q)).most_common(4))
    # celeste de día dentro: ¿quedó celeste o pizarra?
    celd=(np.abs(d[...,:3]-np.array(PAL['celeste'])).max(-1)<20)&op
    cn=n[...,:3][celd]
    print('  celeste de día px',int(celd.sum()),'-> de noche: celeste %.3f pizarra %.3f'%((np.abs(cn-np.array(PAL['celeste'])).max(-1)<25).mean(),(np.abs(cn-np.array(NOCHE['celeste'])).max(-1)<25).mean()))
    # ink day px: fraction dark at night (inside) vs light
    inkall=(np.abs(d[...,:3]-np.array(PAL['ink'])).max(-1)<40)&op
    ln=lum[inkall]
    print('  tinta de día px',int(inkall.sum()),'-> noche oscura %.3f clara %.3f'%((ln<90).mean(),(ln>180).mean()))
