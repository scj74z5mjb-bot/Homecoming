import os, shutil, sys
SRC = '<revisor>/v116/tree/app'
AQUI = os.path.dirname(os.path.abspath(__file__))
MUT = {
 'WD': ("-pv.reduce((a,q)=>a+(inMes(q,ym)&&rowOf(q)===x.d.id?(+q.total||0):0),0)", ""),
 'M6': ("pv=p.live?[]:S.payments.filter(q=>!q.extra&&q.date>=", "pv=p.live?[]:S.payments.filter(q=>q.date>="),
 'M2': ("&&q.date<ym+'-01'),D1=", "&&q.date<ym+'-01'&&!inMes(q,ym)),D1="),
 'M1': ("pv=p.live?[]:S.payments.filter(", "pv=S.payments.filter("),
 'GONE': ("rowOf(q)===x.d.id?(+q.total||0)", "rowOf(q)===x.d.id&&!x.d.gone?(+q.total||0)"),
}
for k, (a, b) in MUT.items():
    dst = os.path.join(AQUI, 'mut', k)
    if os.path.exists(dst): shutil.rmtree(dst)
    shutil.copytree(SRC, dst)
    f = os.path.join(dst, 'index.html')
    s = open(f, encoding='utf-8').read()
    assert s.count(a) == 1, (k, s.count(a))
    open(f, 'w', encoding='utf-8').write(s.replace(a, b))
    print(k, 'ok')
