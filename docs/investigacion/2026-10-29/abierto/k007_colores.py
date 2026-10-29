# ΔE OKLab (×100) con simulación de daltonismo (Machado 2009, severidad 1, RGB lineal) y contraste WCAG.
import math, sys
M={'deutan':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
   'protan':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]]}
def lin(c): c/=255; return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def hx(h): return [lin(int(h[i:i+2],16)) for i in (1,3,5)]
def oklab(r,g,b):
  l=0.4122214708*r+0.5363325363*g+0.0514459929*b; m=0.2119034982*r+0.6806995451*g+0.1073969566*b; s=0.0883024619*r+0.2817188376*g+0.6299787005*b
  l,m,s=[math.copysign(abs(x)**(1/3),x) for x in (l,m,s)]
  return (0.2104542553*l+0.7936177850*m-0.0040720468*s,1.9779984951*l-2.4285922050*m+0.4505937099*s,0.0259040371*l+0.7827717662*m-0.8086757660*s)
def sim(c,k): return [max(0,min(1,sum(M[k][i][j]*c[j] for j in range(3)))) for i in range(3)] if k else c
def dE(a,b,k=None): return 100*math.dist(oklab(*sim(hx(a),k)),oklab(*sim(hx(b),k)))
def Y(h): r,g,b=hx(h); return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b): A,B=sorted((Y(a),Y(b)),reverse=True); return (A+0.05)/(B+0.05)
if __name__=='__main__':
  for n,a,b in [('noche','#B17F21','#E32C1E'),('día','#A77612','#B3261E')]:
    print(n,'dorado/rojo ΔE normal %.1f deutan %.1f protan %.1f'%(dE(a,b),dE(a,b,'deutan'),dE(a,b,'protan')))
  for red in ('#E32C1E','#F47C7C','#FF7A70'):
    print(red,'sobre tarjeta #272E3D %.2f:1, fondo #202532 %.2f:1, ΔE deutan contra dorado %.1f'%(cr(red,'#272E3D'),cr(red,'#202532'),dE('#B17F21',red,'deutan')))
