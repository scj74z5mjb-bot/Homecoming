import json, sys
from collections import Counter
VS=['orig','v3','v2']; F=('moreTo','target','extraTarget','wiOrder','Tm','Tint','tl','mvp','ysi','more0')
for arch in sys.argv[1:]:
    o=json.load(open(arch)); cnt=Counter(); errs=0
    for r in o:
        p2=r['info']['p2']; errs+=sum(bool(r[v]['err']) for v in VS)
        d=[f for f in F if len({json.dumps(r[v][f]) for v in VS})>1]
        if not p2: cnt['controles']+=1; cnt['control_con_dif']+=bool(d); continue
        cnt['p2']+=1
        for a,b in (('orig','v3'),('v3','v2')):
            dd=[f for f in F if json.dumps(r[a][f])!=json.dumps(r[b][f])]
            if dd: cnt[a+'!='+b]+=1
            for f in dd: cnt[a+'!='+b+':'+f]+=1
        mo=r['modelo'].get('nombres')
        for v in VS: cnt[v+'_nombres!=modelo']+=r[v]['moreTo']!=mo
        cnt['orig_nombres!=equivocado']+=r['orig']['moreTo']!=r['equivocado'].get('nombres')
        tm=r['modelo'].get('terminas'); cnt['orig_Tm!=modelo']+=tm is not None and r['orig']['Tm']!=tm; cnt['v3_Tm!=modelo']+=tm is not None and r['v3']['Tm']!=tm
        # incoherencia H3: «Lo de más va a» (moreTo[0]) y la deuda del mes / «Me cayó plata extra» distintas
        for v in VS:
            m=r[v]['moreTo']; cnt[v+'_H3_incoherente']+=bool(m) and r[v]['extraTarget'] is not None and r[v]['target'] is not None and r[v]['target']!=m[0]
    print(arch, dict(sorted(cnt.items())), 'errores', errs)
