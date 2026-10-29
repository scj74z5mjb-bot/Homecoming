import json,sys
from PIL import Image
import numpy as np
R=sys.argv[1]; NOM=sys.argv[2].split(',')
A=json.load(open(R+'cuadros.json'))
def m(n):
    c=A['cuadros'][n]['caja']; im=Image.open(R+n+'.png').convert('RGBA')
    big=np.zeros((1100,1100),bool)
    a=np.array(im)[:,:,3]>128
    # place by caja
    h,w=a.shape; big[c[1]:c[1]+h,c[0]:c[0]+w]=a[:1100-c[1],:1100-c[0]]
    return big
M={n:m(n) for n in NOM}
for x,y in zip(NOM,NOM[1:]+NOM[:1]):
    a,b=M[x],M[y]; print(f'{x:>15} -> {y:<15} xor/union={ (a^b).sum()/(a|b).sum():.3f}')
