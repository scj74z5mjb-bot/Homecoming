import os, shutil, sys
SRC='<revisor>/v116/tree/app'
AQUI='<revisor>/v116/wf/6bu'
M={
 'm1_g_sin_i1':[("i1?(+i1[j]||0):0","0")],
 'm2_bamt_sin_int1':[("owedAll(x=>simulate(B,x,S.method,{int1:I}).months===1","owedAll(x=>simulate(B,x,S.method).months===1")],
 'm3_sin_busqueda':[("let lo=0,H=Math.ceil(hi);if(f(lo))return 0;while(H-lo>1){const m=Math.floor((lo+H)/2);if(f(m))H=m;else lo=m;}return H;}","return null;}")],
 'm4_bamt_con_saldos_de_hoy':[("const v=Math.max(0,num('bAmt')),m=mins(),B=monthBase(S.debts)","const v=Math.max(0,num('bAmt')),m=mins(),B=S.debts")],
}
src=open(os.path.join(SRC,'index.html'),encoding='utf-8').read()
for k,reps in M.items():
    s=src
    for a,b in reps:
        n=s.count(a)
        assert n==1,(k,a,n)
        s=s.replace(a,b)
    d=os.path.join(AQUI,'mut',k)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(SRC,d,ignore=shutil.ignore_patterns('index.html'))
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(s)
    print(k,'ok')
