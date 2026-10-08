# compo(imgs, rotulos, salida, cols=3, ancho_col=None, titulo=None): pega imágenes (rutas o PIL) en columnas con un rótulo arriba; JPG
import io
from PIL import Image, ImageDraw, ImageFont
def _f(sz,bold=False):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
        try: return ImageFont.truetype(p,sz)
        except Exception: pass
    return ImageFont.load_default()
def compo(imgs,rot,salida,cols=3,ancho=None,fila_rot=None,calidad=84,fondo=(255,255,255)):
    ims=[Image.open(i).convert('RGB') if isinstance(i,str) else i.convert('RGB') for i in imgs]
    if ancho:
        ims=[i.resize((ancho,round(i.height*ancho/i.width)),Image.Resampling.LANCZOS) if i.width!=ancho else i for i in ims]
    cw=max(i.width for i in ims); pad=24; gap=24; rh=86
    n=len(ims); rows=(n+cols-1)//cols
    hs=[max(ims[r*cols+c].height for c in range(cols) if r*cols+c<n) for r in range(rows)]
    W=pad*2+cols*cw+(cols-1)*gap; H=pad*2+sum(hs)+rows*rh+(rows-1)*gap
    o=Image.new('RGB',(W,H),fondo); d=ImageDraw.Draw(o); fb=_f(34,True)
    y=pad
    for r in range(rows):
        for c in range(cols):
            k=r*cols+c
            if k>=n: continue
            x=pad+c*(cw+gap)
            lines=str(rot[k]).split('\n')
            for li,l in enumerate(lines): d.text((x,y+4+li*40),l,fill=(30,36,52),font=fb if li==0 else _f(28))
            o.paste(ims[k],(x,y+rh)); d.rectangle([x-1,y+rh-1,x+ims[k].width,y+rh+ims[k].height],outline=(190,190,200))
        y+=rh+hs[r]+gap
    o.save(salida,quality=calidad,optimize=True); return o.size
