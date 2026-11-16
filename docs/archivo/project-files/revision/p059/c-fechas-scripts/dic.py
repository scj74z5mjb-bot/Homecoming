import json, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
async def main(b):
    ctx, pg, errs = await pagina(b, V.est_base())
    D = await V.diccionario(pg)
    json.dump(D, open('/tmp/claude-0/p059/c/dic.json', 'w'), ensure_ascii=False, indent=0)
    print(len(D['es']), len(D['en']), errs[:3])
correr(main)
