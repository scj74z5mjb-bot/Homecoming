import importlib.util, os, sys, math
S=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('regla',os.path.join(S,'regla.py')); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
tot=bad=0
# 1) salarios enteros 10,000..40,000 (₡) y 20..10,000 ($) con cada porcentaje entero 1..100
for sal in list(range(10000,40001))+list(range(20,10001)):
    for p in range(1,101):
        a=sal*float(p)/100; tot+=1
        if R.mia(a)!=R.kimi(a): bad+=1
# 2) cada porcentaje con 3 decimales de 1.000 a 100.000, con 6 salarios (con y sin céntimos)
for sal in (10000.0, 450000.5, 1450000.0, 49999999.99, 20.0, 1000.12):
    for i in range(1000,100001):
        a=sal*(i/1000)/100; tot+=1
        if R.mia(a)!=R.kimi(a): bad+=1
# 3) cada entero M de 0 a 2,000,000 y M+0.5, M+0.4999999999
for M in range(0,2000001):
    for f in (0.0,0.5,0.4999999999):
        a=M+f; tot+=1
        if R.mia(a)!=R.kimi(a): bad+=1
print(f'iguales: {tot-bad} de {tot}')
