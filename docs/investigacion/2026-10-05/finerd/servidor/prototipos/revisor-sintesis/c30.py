import sys, importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location("costos","../S5/costos.py")
m=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
for N in (100,1000,10000):
    for v in (12,30):
        c=m.creditos(N,v)
        c=c if isinstance(c,(int,float)) else c[-1] if isinstance(c,(list,tuple)) else c
        print(N,v,c, m.plan_barato(c) if isinstance(c,(int,float)) else '')
print('---')
for N in (100,1000,10000):
    for v in (4,12,30):
        t=m.creditos(N,v)['total']; print(N,v,round(t),m.plan_barato(t))
