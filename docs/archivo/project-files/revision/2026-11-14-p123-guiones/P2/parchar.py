# Arma copias de app/ con variantes de bud1 (solo para la sonda; la app de verdad no se toca).
import sys, os, shutil
T = sys.argv[1]; OUT = sys.argv[2]
src = open(os.path.join(T, 'app', 'index.html'), encoding='utf8').read()
OLD_B = "const bud1=(ds,budget,g)=>{if(!(g>0))return budget;const b=Math.round(budget);return Math.max(Math.min(b,ds.reduce((a,d)=>a+dueMin(d),0)),b-g);};"
OLD_F = "sp=monthSplit(B,bud1(B,budget,g),method,recInt(ds));"
OLD_T = "const sp=monthSplit(F,bud1(F,S.budget,g),S.method,recInt(S.debts))"
OLD_M = "function more0(F,budget,g){if(!(g>0))return false;const m=F.reduce((a,d)=>a+dueMin(d),0);"
for s in (OLD_B, OLD_F, OLD_T, OLD_M): assert src.count(s) == 1, s[:60]
BI = "const bud1i=(ds,budget,g,i1)=>{if(!(g>0))return budget;const b=Math.round(budget);return Math.max(Math.min(b,ds.reduce((a,d,i)=>a+dueMin(d,i1&&i1[i]),0)),b-g);};"
V = {
 # orig: la app tal cual
 'orig': src,
 # v3: el piso de 8d.1 con el interés anotado (8e.5) solo en la parte de F5 A (f5Base) y en la deuda del mes (targetDebt); more0 igual que hoy (como more0_b del modelo)
 'v3': src.replace(OLD_B, OLD_B + BI).replace(OLD_F, "sp=monthSplit(B,bud1i(B,budget,g,recInt(ds)),method,recInt(ds));").replace(OLD_T, "const sp=monthSplit(F,bud1i(F,S.budget,g,recInt(S.debts)),S.method,recInt(S.debts))"),
 # v1: bud1 mismo con el interés anotado (cambia también more0, que llama a bud1)
 'v1': src.replace(OLD_B, "const bud1=(ds,budget,g)=>{if(!(g>0))return budget;const b=Math.round(budget),i1=recInt(ds);return Math.max(Math.min(b,ds.reduce((a,d,i)=>a+dueMin(d,i1[i]),0)),b-g);};"),
 # v2: v1 y además los mínimos de more0 con el interés anotado
 'v2': src.replace(OLD_B, "const bud1=(ds,budget,g)=>{if(!(g>0))return budget;const b=Math.round(budget),i1=recInt(ds);return Math.max(Math.min(b,ds.reduce((a,d,i)=>a+dueMin(d,i1[i]),0)),b-g);};").replace(OLD_M, "function more0(F,budget,g){if(!(g>0))return false;const i1=recInt(F),m=F.reduce((a,d,i)=>a+dueMin(d,i1[i]),0);"),
 # v4: v1 y more0 mixto: «pago al mes mayor que los mínimos» con dueMin sin el interés anotado; «el pago del mes 1 queda en los mínimos» con el piso de 8e.5
 'v4': src.replace(OLD_B, "const bud1=(ds,budget,g)=>{if(!(g>0))return budget;const b=Math.round(budget),i1=recInt(ds);return Math.max(Math.min(b,ds.reduce((a,d,i)=>a+dueMin(d,i1[i]),0)),b-g);};").replace("function more0(F,budget,g){if(!(g>0))return false;const m=F.reduce((a,d)=>a+dueMin(d),0);return Math.round(budget)>m+.005&&bud1(F,budget,g)<=m+.005;}", "function more0(F,budget,g){if(!(g>0))return false;const i1=recInt(F),m=F.reduce((a,d)=>a+dueMin(d),0),m1=F.reduce((a,d,i)=>a+dueMin(d,i1[i]),0);return Math.round(budget)>m+.005&&bud1(F,budget,g)<=m1+.005;}"),
}
for k, s in V.items():
    d = os.path.join(OUT, 'app_' + k)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(os.path.join(T, 'app'), d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(s)
    print(k, len(s), s.count('bud1i'), 'recInt(ds)' in s)
