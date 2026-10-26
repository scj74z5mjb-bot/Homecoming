import json,sys
tag=sys.argv[1]
R=json.load(open(f'fotos/{tag}/analisis.json'))
for r in R:
    if r.get('theme')!='light' or 'a' not in r or not r['a']: continue
    a=r['a'];print(f"=== {r['esc']} / {r['donde']}  cajitas={len(a['cajitas'])} meses={a['meses']}")
    for b in a['bloques']:
        if b['tok']>=1 or b['len']>110:
            print(f"  [{b['tok']}|{b['len']}] {b['tag']}.{b['cls']} : {b['t'][:200]}")
