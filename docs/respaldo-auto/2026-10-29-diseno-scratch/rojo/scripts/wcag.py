# Fórmula WCAG 2.1: luminancia relativa y razón de contraste.
def _lin(c):
    c=c/255
    return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def hex2rgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lum(rgb):
    r,g,b=[_lin(x) for x in rgb]; return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
def parse(s):
    """'#RRGGBB' o 'rgb(r, g, b)' / 'rgba(r, g, b, a)' -> (r,g,b)"""
    s=s.strip()
    if s.startswith('#'): return hex2rgb(s)
    n=s[s.index('(')+1:s.index(')')].replace('/',',').replace(' ',',').split(',')
    n=[x for x in n if x!='']
    return tuple(round(float(x)) for x in n[:3])
if __name__=='__main__':
    # CONTROL: lo de hoy
    v=cr(hex2rgb('#F08A82'),hex2rgb('#FFFFFF'));print('#F08A82 / blanco =',round(v,3))
    print('blanco sobre negro =',round(cr((255,255,255),(0,0,0)),2),'(debe ser 21)')
    print('#777 sobre blanco =',round(cr(hex2rgb('#777777'),(255,255,255)),3),'(conocido 4.48)')
