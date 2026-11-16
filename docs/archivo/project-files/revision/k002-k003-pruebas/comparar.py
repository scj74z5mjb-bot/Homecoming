# Compara las salidas de sonda_k.py entre copias: por caso K003, «Tus deudas» de Tu mes, el total, lo que pide «Pagos de este mes» y la quincena.
import json, sys
vs = sys.argv[1:]
R = {v: json.load(open(f'salidas/{v}.json')) for v in vs}
casos = [k for k in R[vs[0]] if k.startswith('k3')]
for k in casos:
    print(f"\n== {k}  (Pagos de este mes pide en total: {R[vs[0]][k]['suma_filas']})")
    for v in vs:
        o = R[v].get(k)
        if not o: print(f"  {v}: (sin caso)"); continue
        print(f"  {v}: tu_mes={o['tu_mes_deudas']}  total={o['tu_mes_total']}  debt={o['p']['debt']}  quin={o['quincena']}  err={len(o['errores'])}")
