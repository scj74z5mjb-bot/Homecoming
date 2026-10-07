# Medidas de la parte L. python3 medir.py [ancho,...] -> JSON. 1) sin desborde horizontal 2) chev a 347 ± 1 (390) 3) errores de consola 4) paridad px_ (aparte: paridad.py)
import sys, asyncio, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
JS = """()=>{const W=innerWidth,bad=[],small=[];
 document.querySelectorAll('#view *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&r.height>0&&(r.right>W+.5||r.left<-.5))bad.push((e.className&&e.className.baseVal===undefined?e.className:e.tagName).toString().slice(0,30)+'@'+Math.round(r.left)+'-'+Math.round(r.right));
  if(e.children.length===0&&e.textContent.trim()&&r.width>0&&!e.closest('.sr,[hidden],.house-r')){const f=parseFloat(getComputedStyle(e).fontSize);if(f<14)small.push(e.tagName+':'+f)}});
 const btn=[...document.querySelectorAll('#view button,#view .btn')].filter(b=>b.getBoundingClientRect().width>0).map(b=>Math.round(b.getBoundingClientRect().height)).filter(h=>h<44);
 return {sw:document.documentElement.scrollWidth,W,bad:[...new Set(bad)].slice(0,6),small:[...new Set(small)].slice(0,4),btnBajos:btn.length,numOver:[...document.querySelectorAll('.mini .num')].filter(e=>e.scrollWidth>e.clientWidth+1).length,
  chev:[...document.querySelectorAll('#view .chev')].filter(e=>e.getBoundingClientRect().width>0).map(e=>Math.round(e.getBoundingClientRect().right*10)/10)}}"""
CASOS = [  # (escena, clases)
 ('bienv0', ''), ('bienv0', 'bienv-1'), ('bienv0', 'bienv-2'), ('bienv0', 'bienv-3'), ('bienv0', 'bienv-2+menos-texto'),
 ('ob1', ''), ('ob1', 'menos-texto'), ('ob2', ''), ('ob2', 'menos-texto'), ('ob3', ''), ('ob3', 'menos-texto'), ('ob4', ''), ('ob4', 'menos-texto'), ('ob5', ''), ('ob5', 'menos-texto'),
 ('wz0', ''), ('wz0', 'menos-texto'), ('wz1', ''), ('wz1', 'menos-texto'), ('wz2', ''), ('wz2', 'menos-texto'), ('wz3', ''), ('wz3', 'menos-texto'), ('wz4', ''), ('wz4', 'menos-texto'), ('wz5', ''), ('wz5', 'menos-texto'),
 ('why', ''), ('why', 'menos-texto'), ('whatifextra', ''), ('whatifextra', 'menos-texto'), ('whatifraise', 'menos-texto'), ('whatifsurprise', 'menos-texto'), ('whatifjob', 'menos-texto'),
]
async def main():
    anchos = [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else '390,320').split(',')]
    app = VIEJA if (len(sys.argv) > 2 and sys.argv[2] == 'v') else NUEVA
    res = []; errs = []
    async with async_playwright() as p:
        for W in anchos:
            for esc_, cl in CASOS:
                if app == VIEJA and cl: continue
                b, ctx, pg, e = await abrir(p, app, W, 'light', 844, cl.replace('+', ' '))
                await escena(pg, esc_); m = await pg.evaluate(JS); m['esc'] = esc_; m['cl'] = cl or '-'; m['ancho'] = W
                if esc_.startswith('whatif') or esc_ == 'why': m['chev'] = []
                res.append(m); errs += [(esc_, cl, x) for x in e]; await b.close()
    malos = [m for m in res if m['sw'] > m['W'] or m['bad'] or m['small'] or m['btnBajos'] or m['numOver']]
    print('casos', len(res), '| con problema:', len(malos))
    for m in malos: print('  ', m['ancho'], m['esc'], m['cl'], 'sw', m['sw'], 'bad', m['bad'], 'small', m['small'], 'btn<44', m['btnBajos'], 'numOver', m['numOver'])
    print('chev a 390 (esperado 347 ± 1):')
    for m in res:
        if m['ancho'] == 390 and m['chev']:
            ok = all(abs(x - 347) <= 1 for x in m['chev']); print('  ', m['esc'], m['cl'], 'OK' if ok else 'FALLA', sorted(set(m['chev'])))
    print('errores de consola:', errs or 'ninguno')
asyncio.run(main())
