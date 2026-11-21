# Control de exhaustivo.py: la misma grilla 1) con la línea de Kimi cambiada a propósito.
# Si la comparación no encontrara diferencias con estos cambios, no serviría para ver un error.
import importlib.util, os, math
S=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('regla',os.path.join(S,'regla.py')); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def ceilM(a):   # M con Math.ceil en vez de Math.round
    M=int(math.ceil(a)); p=M//2; return (M,p,M-p)
def planArriba(a):   # el plan se lleva la mitad hacia arriba
    M=R.money_num(a); p=-(-M//2); return (M,p,M-p)
for nombre,f in (('ceilM',ceilM),('planArriba',planArriba)):
    tot=bad=0
    for sal in list(range(10000,40001))+list(range(20,10001)):
        for p in range(1,101):
            a=sal*float(p)/100; tot+=1
            if R.mia(a)!=f(a): bad+=1
    print(f'{nombre}: distintas {bad} de {tot}')
