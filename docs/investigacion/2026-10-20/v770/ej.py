from datetime import date
def semana(free,G,d,st=1000):
    if free<=0: return None
    r=free-G
    if r<0: return ('short',-r)
    if d<7: return ('until',(r//st)*st)
    pd=r//d; return ('week',(7*pd)//st*st,pd)
# ej 1: free 650000, G 35000, hoy 20 oct, pago 30
print(semana(650000,35000,10))
print(semana(650000,35000,5))
print(semana(650000,700000,10))
print(semana(5000,0,20))
# R10 N2 example
inc,a,ess,fund,yr,debt=1000000,700000,400000,200000,0,0
a1=min(a,inc);a2=inc-a1;e1=ess//2;e2=ess-e1;y1=yr//2;y2=yr-y1;dA=0;dB=debt-dA
q1=a1-(e1+dA+y1);q2=a2-(e2+dB+y2+fund);print(q1,q2,q1+q2, inc-ess-debt-fund-yr)
def pasa(x,y):
    if x<0 and y>=-x: return ('pasa',-x)
    if y<0 and x>=-y: return ('pasa',-y)
    return None
for G in (0,450000,520000):
    q1p=q1-G; print(G,q1p,pasa(q1p,q2), 'short' if (q1>=0 and q1p<0) else '')
# ej1 R10b
inc,a,ess=1450000,700000,800000
a1=a;a2=inc-a;e1=ess//2;e2=ess-e1;q1=a1-e1;q2=a2-e2;print('ej1',q1,q2,q1+q2)
# odd essentials
ess=400001;print(ess//2, ess-ess//2)
# weekday of 2026-10-20
print(date(2026,10,20).strftime('%A'), date(2026,10,19).strftime('%A'))
# --- versión 2 del borrador (20 oct): los casos de P3 ---
def quin(inc,a,ess,dA=0,fund=0,yr=0,debt=0):
    a1=min(a,inc);a2=inc-a1;e1=ess//2;e2=ess-e1;y1=yr//2;y2=yr-y1;dB=debt-dA
    return a1-(e1+dA+y1), a2-(e2+dB+y2+fund)
def p3(q1,q2,Gh):
    q1p=q1-Gh
    short=('no alcanza',-q1p) if (q1>=0 and q1p<0) else None
    litA=('pasa',-q2) if (q2<0 and q1p>=-q2) else None           # A: solo si q1' alcanza
    extB=pasa(q1p,q2)                                             # B: la regla de R10 con q1' y q2
    return q1p,short,litA,extB
# caso 1: el plan alcanza en la primera y lo anotado la deja en negativo (hoy el 10)
q1,q2=quin(1000000,300000,400000,fund=200000);print('P3 caso 1',q1,q2,q1+q2,p3(q1,q2,150000))
# caso 2: el plan ya es negativo en la primera (una deuda de 150,000 vence el 10), hoy el 10
q1,q2=quin(1000000,300000,400000,dA=150000,debt=150000);print('P3 caso 2',q1,q2,q1+q2,p3(q1,q2,0),p3(q1,q2,30000))
# el plan de N2 con 520,000 (las dos lecturas dan lo mismo)
q1,q2=quin(1000000,700000,400000,fund=200000);print('N2 520000',p3(q1,q2,520000))
# M29: dA sin min(debt, ...) con la deuda quitada de 300,000 el 5 y pago al mes 50,000 (la parte de la fila quitada = lo pagado)
inc,a,ess,debt=1000000,300000,400000,50000
for dA in (min(debt,300000),300000):
    print('M29 dA',dA,quin(inc,a,ess,dA=dA,debt=debt))
# --- versión 4 del borrador (20 oct) ---
# M29, control sin la Tarjeta (versión 4; desde la versión 5 dA = 0 es M50): sin deudas con saldo, dA = 0 (R10, pro-reglas l. 191); debt = lo pagado = 300,000
print('M29 control R10', quin(1000000,300000,400000,dA=0,debt=300000), 'con filas (la M50 de la versión 4; desde la versión 5, la cuenta buena)', quin(1000000,300000,400000,dA=300000,debt=300000))
# M29, la cubierta: pago de la bienvenida de 60,000 el 3, debt 50,000
for dA in (min(50000,60000),60000):
    print('M29 cubierta dA',dA,quin(1000000,300000,400000,dA=dA,debt=50000))
# C3: el borde del millar (7 × por día es múltiplo de 7)
for pd in (999,1000):
    print('borde millar', pd, 7*pd, (7*pd)//1000*1000)
# --- versión 5 del borrador (20 oct): dA de las filas siempre; «sin deudas con saldo, dA = 0» pasa a ser M50 ---
# El control de M29 (sin la Tarjeta): debt = lo pagado = 300,000, la fila vence el 5 -> dA = 300,000
print('v5 control filas', quin(1000000,300000,400000,dA=min(300000,300000),debt=300000), 'M50', quin(1000000,300000,400000,dA=0,debt=300000))
# Pagar la última deuda (S1 y S3 de la revisión): debt sigue en 50,000; las filas que vencen el 15 o antes no cambian
for nombre,le15 in (('S1',50000),('S3',30000)):
    print('v5',nombre,'antes y después',quin(1000000,300000,400000,dA=min(50000,le15),debt=50000),'M50 después',quin(1000000,300000,400000,dA=0,debt=50000))
# --- versión 6 del borrador (20 oct): sin deudas con saldo, una deuda ya pagada pesa con lo pagado; M53 = con la parte del plan ---
# S4 y S5 de la revisión de la versión 5: pagar la última cuando lo pagado desde el día de pago no es el pago al mes (₡50,000)
# (nombre, partes del plan que vencen el 15 o antes, lo pagado de esas, lo pagado desde el día de pago = debt después)
for nombre,parte,pagado,debt in (('S4',50000,80000,80000),('S5',30000,40000,60000)):
    print('v6',nombre,'antes',quin(1000000,300000,400000,dA=min(50000,parte),debt=50000),
          'después',quin(1000000,300000,400000,dA=min(debt,pagado),debt=debt),
          'M53',quin(1000000,300000,400000,dA=min(debt,parte),debt=debt),'M50',quin(1000000,300000,400000,dA=0,debt=debt))
