import json, sys
def objs(path):
    txt = open(path, encoding='utf-8').read()
    dec = json.JSONDecoder(); i = 0; out = []
    while True:
        j = txt.find('{', i)
        if j < 0: break
        try:
            o, k = dec.raw_decode(txt, j); out.append(o); i = k
        except Exception:
            i = j + 1
    return out
def cal(c):
    return '-' if not c else f"{c['meses'][0]}..{c['meses'][-1]} ({c['count']})"
for o in objs(sys.argv[1]):
    if 'caso' not in o: continue
    print('##', o['caso'], '| errores:', o.get('errores'))
    ad = o['info_adelanto']
    for p in ad.get('pagos', []):
        print('   adelanto: fila decía', p.get('fila_decia'), '| Ya pagué traía', p.get('ya_pague_traia'), '| escrito', p.get('escrito'), '| ¿Pagaste todo?', p.get('pregunto_pagaste_todo'), '| aviso', (p.get('aviso') or '')[:80])
    for k in ('info_antes', 'info_dia_adelanto', 'info_1_dic'):
        L = o[k]; m = L['motor'] or {}
        print(f"   {k:18} saldo {L['saldo']} | cal {cal(L['cal'])} | sub {cal(L['cal_sub'])} | faltan {m.get('cuoLeft')} | termina {m.get('termina')} | fila hoy {L.get('fila_hoy')} | motor fila {m.get('fila_amount')} pagada {m.get('fila_pagada')} all {m.get('fila_all')}")
    print('   pagos', o['info_1_dic']['pagos'])
