import json,sys
for l in open(sys.argv[1]):
    o=json.loads(l); print('##',o['esc'],o.get('excepcion',''),o.get('errores'))
    for p in o.get('pasos',[]):
        print('  ',p['paso'],'| anot',p.get('anotado'),'| preg',p.get('pregunta'),'| m',p['m'],'q',p['q'],'| fila',p['fila'] and (p['fila']['amount'],p['fila']['paid'],p['fila']['all']),'| saldo',p['saldo'],'| Fbal',p['F_bal'],'Fii',p['F_ii'],'Fint',p['F_int'],'Ffee',p['F_fee'],'| int',p['interes_plan'])
        print('      modelo',p['modelo'],'| mio',p['mio_6by2'], '| mv',p['mv'] and {k:p['mv'].get(k) for k in ('A','B','save','mA','mB')})
