"""ver_pant.py · resume la salida de pantallas_n3.py (meses como AAAA-MM). python3 ver_pant.py <salida>"""
import json, re, sys
def ym(k): return f'{k // 12}-{k % 12 + 1:02d}'
txt = open(sys.argv[1]).read()
for blk in re.split(r'\n(?=\{\n "caso")', txt):
    try: j = json.loads(blk.strip().split('\n{"resumen"')[0])
    except Exception: continue
    print('##', j['caso'], j.get('_resultado'), {k: v for k, v in j.items() if k.startswith('errores') and v} or '')
    for k, v in j.items():
        if not k.startswith('info_') or not isinstance(v, dict) or 'faltan' not in v:
            if k.startswith('info_') : print('   ', k, v)
            continue
        f = v['faltan']
        print('   ', k, '| faltan', sorted(set(f.values())) if len(set(f.values())) == 1 else f, '| próxima:', v['proxima'], '| Tu lista:', v['tu_lista'], '| saldo', v['saldo'])
        print('       Hoy:', v['hoy_ultima_cuota'], '| fila:', v['fila_mes'], '| orden:', v['tus_cuotas_orden'])
        print('       Cambiar:', v['cambiar'], '\n       Arma:', v.get('arma'))
        print('       archivo:', [(e['uid'][11:], ym(e['mes']), e['count'], e['monto']) for e in v['archivo']])
        print('       suscripción:', [(e['uid'][11:], ym(e['mes']), e['count']) for e in v['suscripcion']], 'con monto' if v['sub_con_monto'] else 'sin monto')
