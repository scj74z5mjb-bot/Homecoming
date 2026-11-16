# Banda con el nombre completo arriba de cada panel. Letra grande (se lee en un teléfono con la imagen a 0,22): 64 px si cabe en una línea,
# si no 60 px en dos líneas. Todas las bandas de una imagen miden lo mismo.
from PIL import ImageFont
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def partir(d,t,w):
    for s in (68,64,60):
        f=ImageFont.truetype(FP,s)
        if d.textlength(t,font=f)<=w-32: return f,[t]
    f=ImageFont.truetype(FP,60); pal=t.split(' '); mejor=None
    for i in range(1,len(pal)):
        a,b=' '.join(pal[:i]),' '.join(pal[i:]); m=max(d.textlength(a,font=f),d.textlength(b,font=f))
        if mejor is None or m<mejor[0]: mejor=(m,[a,b])
    s=60
    while mejor[0]>w-32 and s>40:
        s-=2; f=ImageFont.truetype(FP,s); mejor=(max(d.textlength(x,font=f) for x in mejor[1]),mejor[1])
    return f,mejor[1]
def alto(lineas): return 112 if lineas==1 else 184
def pintar(d,x,w,B,col,f,L):
    d.rectangle((x,0,x+w,B),fill=col); h=f.size*1.18; y=B/2-h*(len(L)-1)/2
    for l in L:
        tw=d.textlength(l,font=f); d.text((x+(w-tw)/2,y),l,font=f,fill=(255,255,255),anchor='lm'); y+=h
