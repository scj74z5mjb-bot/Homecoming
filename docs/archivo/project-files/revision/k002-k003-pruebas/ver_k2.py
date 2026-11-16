import json, sys
R=json.load(open(sys.argv[1]))
for k,o in R.items():
    if not k.startswith('k2'): continue
    print(f"\n== {k}  err={len(o['errores'])}", o['errores'][:2] if o['errores'] else '')
    for m in ('oct','nov'):
        x=o[m]
        print(f"  [{m}] pagos={x.get('pagos','')} saldos={x['saldos']} cero={x['cero']}")
        print(f"     mp={[(r['id'],r['amount'],r['paid'],r['plan'],r['rest']) for r in x['mp']]} p={x['p']} free={x['free']}")
        print(f"     tu_mes={x['tu_mes_deudas']} total={x['tu_mes_total']} liveName={x['liveName']} meses={x['meses']} termina={x['termina']} meta={x['meta']} masA={x['masA']}")
        print(f"     stickers={x['stickers']} ics={x['ics']}")
        print(f"     hoy={x['hoy']}")
    print('  deshacer', o['deshacer'])
