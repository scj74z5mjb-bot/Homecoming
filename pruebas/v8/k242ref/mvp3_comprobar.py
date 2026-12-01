"""K249 (6v8.114 punto 11) · lee la salida de sonda_mvp3.py (Revisión, copiada sin cambios) y falla si en algún estado:
  sale   la línea «Con tu plan te ahorrás» sale o se esconde distinto que con window.__k242=false (punto 11: K249 no cambia cuándo sale)
  base   la base de «solo el mínimo» (f5Base con mn) no es la de sin K242 (punto 11: la parte de monthSplit sin K242)
Lo escribió el Constructor (1 dic) sobre la tabla de Revisión (revision/2026-12-01-k242/INFORME.md: 300 de 300 en las dos con d7888d7d).
El «B» de «solo el mínimo» se cuenta y no falla: puede diferir ₡1 por el interés de este mes que toma de tu plan (6bj.1 A1-bis; estado 147).
Uso: python3 v8/k242ref/mvp3_comprobar.py <salida.jsonl de sonda_mvp3.py>
"""
import json, sys

filas = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
sale = sum(1 for r in filas if r['tal_cual']['sale'] == r['k242_off']['sale'])
base = sum(1 for r in filas if r['tal_cual']['E'] == r['k242_off']['E'])
bB = sum(1 for r in filas if (r['tal_cual']['V'] or {}).get('B') == (r['k242_off']['V'] or {}).get('B'))
n = len(filas)
print(f'mvp3: sale igual que sin K242 {sale} de {n}; base de «solo el mínimo» igual {base} de {n}; B igual {bB} de {n} (no falla)')
malos = [r['k'] for r in filas if r['tal_cual']['sale'] != r['k242_off']['sale'] or r['tal_cual']['E'] != r['k242_off']['E']]
if malos:
    print('distintos:', malos[:20])
sys.exit(0 if n >= 1 and not malos else 1)
