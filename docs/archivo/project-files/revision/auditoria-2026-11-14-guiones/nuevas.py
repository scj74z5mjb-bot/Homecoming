# Filas «hecho» nuevas desde la auditoría del 1 nov, y viejas con el texto cambiado. Uso: python3 nuevas.py hechos2.json hechos3.json
# hechos2.json está en ../auditoria-pendientes-2026-11-01-pruebas/
import json, sys
old = {r['id']: r for r in json.load(open(sys.argv[1]))}; new = json.load(open(sys.argv[2]))
n = [r['id'] for r in new if r['id'] not in old]; c = [r['id'] for r in new if r['id'] in old and old[r['id']]['ev'] != r['ev']]
print('nuevas', len(n), n); print('cambiadas', len(c), c); print('viejas que dejaron de ser hecho', sorted(set(old) - {r['id'] for r in new}))
