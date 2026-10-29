import sys
from PIL import Image
import numpy as np
R=sys.argv[1]; NOM=sys.argv[2].split(',')
M={}
for n in NOM:
    im=Image.open(R+n+'.png').convert('RGBA'); M[n]=np.array(im)[:,:,3]>128
print({n:M[n].shape for n in NOM[:1]}, len(set(M[n].shape for n in NOM)))
for x,y in zip(NOM,NOM[1:]+NOM[:1]):
    a,b=M[x],M[y]; print(f'{x:>15} -> {y:<15} xor/union={ (a^b).sum()/(a|b).sum():.3f}')
