from decimal import Decimal as D, getcontext
getcontext().prec=40
C=[('cons',5000000,103480.36,60,8.75),('unif',5000000,104712.68,60,9.25),('hip',5000000,103480.36,60,8.75),
   ('af2',15000000,215620.11,96,8.35),('af4',15000000,217968.74,96,8.65),('sost',15000000,217184.25,96,8.55)]
def q(P,r,n): return P*r/(1-(1+r)**-n)
def bis(P,Q,n,f):
    lo,hi=0.0,50.0
    for _ in range(200):
        m=(lo+hi)/2
        if q(P,f(m),n)<Q: lo=m
        else: hi=m
    return lo
print('--- tasa implícita')
for nm,P,Q,n,a in C:
    t1=bis(P,Q,n,lambda a:a/1200); t2=bis(P,Q,n,lambda a:a/1200*365/360)
    print(nm,'÷1200=%.5f'%t1,' 365/360=%.5f'%t2,' t1*360/365=%.5f'%(t1*360/365))
print('--- residuo banco - fórmula con tasa redonda')
for nm,P,Q,n,a in C:
    for lab,r in [('365/360',a/1200*365/360),('366/360',a/1200*366/360),('efectiva',(1+a/100)**(1/12)-1),
                  ('diaria*30.4167',a/36500*365/12),('r6',round(a/1200*365/360,6)),('r7',round(a/1200*365/360,7)),('r8',round(a/1200*365/360,8))]:
        print(nm,lab,'%.4f'%(Q-q(P,r,n)),end=' | ')
    print()
print('--- comisión en el monto con tasa redonda ÷1200')
for nm,P,Q,n,a in C:
    print(nm,'factor %.5f%%'%((Q/q(P,a/1200,n)-1)*100))
print('--- interés total: banco vs app (8.75 etc, ÷1200 con la cuota del banco)')
import math
for nm,P,Q,n,a in C:
    bank=n*Q-P
    # app-like: amortize at a/1200 paying Q
    b=P;tot=0;k=0
    r=a/1200
    while b>0.005 and k<1000:
        i=round(b*r,2); tot+=i; b=b+i-Q; k+=1
    print(nm,'banco %.0f app %.0f dif %.2f%% meses %d ultimo %.2f'%(bank,tot,(bank-tot)/bank*100,k,Q+b))
