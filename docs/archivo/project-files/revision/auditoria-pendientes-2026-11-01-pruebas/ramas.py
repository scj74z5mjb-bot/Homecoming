# Para cada commit citado en una fila «hecho», dice en qué ramas está (merge-base --is-ancestor).
# Uso, desde el repo: python3 ramas.py hechos2.json
import json,sys,subprocess
d=json.load(open(sys.argv[1]))
refs={'BP':'origin/beta-prueba','App':'origin/claude/dreamy-faraday-wt46rh','Dis':'origin/claude/investigacion-finerd','Tab':'origin/claude/tablero'}
anc=lambda c,r: subprocess.run(['git','merge-base','--is-ancestor',c,r]).returncode==0
for o in d:
    s={h:[k for k,r in refs.items() if anc(h,r)] for h in o['commits']}
    bp='beta-prueba' in o['ev']; mala=bp and s and not any('BP' in v for v in s.values())
    print(o['id'],'bp' if bp else '  ',s,'<== no cuadra' if mala else '')
