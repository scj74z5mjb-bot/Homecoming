# Contraste entre tokens candidatos de la barra del mes, de día y de noche (WCAG). Solo tokens que ya existen.
D={'accent':('#304DB5','#B5C6FF'),'muted':('#53596A','#CFD2DC'),'text':('#252B3A','#F6F1E7'),'green':('#285F55','#A8D4C8'),'apricot':('#F1B38C','#F1B38C'),
'ring-1':('#5277C7','#7BA3F6'),'ring-2':('#B95C3A','#E98664'),'ring-3':('#009276','#21BFA0'),'ring-4':('#9C5EAA','#C889D7'),'ring-5':('#9D7200','#CA9D33'),'ring-6':('#B25785','#E181B0'),
'g-dorado':('#A77612','#B17F21'),'g-verde':('#297A4F','#37875A'),'g-celeste':('#3D93BF','#2794C6'),'g-rosado':('#C0688E','#D06C98'),'g-violeta':('#8867DA','#7B5FC3'),'faint':('#5D6372','#CFD2DC')}
BL=('#FBF8F3','#272E3D')
def h(c):return [int(c[i:i+2],16) for i in (1,3,5)]
def L(c):
  f=lambda v:(v/255/12.92) if v/255<=0.03928 else ((v/255+0.055)/1.055)**2.4
  r,g,b=h(c);return .2126*f(r)+.7152*f(g)+.0722*f(b)
def R(a,b):x,y=L(a),L(b);return (max(x,y)+.05)/(min(x,y)+.05)
import sys
for k,(d,n) in D.items(): print(k.ljust(10),'bloque día %.2f noche %.2f'%(R(d,BL[0]),R(n,BL[1])))
seq=sys.argv[1:] or ['accent','muted','green','g-dorado','ring-2','apricot']
print('vecinos', seq)
for i in range(len(seq)-1):
  a,b=D[seq[i]],D[seq[i+1]]; print(' %s|%s día %.2f noche %.2f'%(seq[i],seq[i+1],R(a[0],b[0]),R(a[1],b[1])))
