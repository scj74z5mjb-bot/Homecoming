# Palabras visibles por pantalla (innerText de #view, o de #sheet en las hojas), 390 de ancho, claro. Cuenta palabras con letras, sin las cifras solas.
import sys, asyncio, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from escenas import *
JS = """(sel)=>{const e=document.querySelector(sel);if(!e)return null;const t=e.innerText.replace(/\\s+/g,' ').trim().split(' ').filter(Boolean);return {palabras:t.filter(w=>/[A-Za-zÁÉÍÓÚáéíóúñÑüÜ¿¡]/.test(w)).length,todo:t.length}}"""
CASOS = [('bienv0',''),('bienv0','bienv-1'),('bienv0','bienv-2'),('bienv0','bienv-3')] + [(e,c) for e in ['ob1','ob2','ob3','ob4','ob5','wz0','wz1','wz2','wz3','wz4','wz5','why','whatifextra','whatifraise','whatifsurprise','whatifjob'] for c in ['','menos-texto']]
async def main():
    async with async_playwright() as p:
        for esc_, cl in CASOS:
            b, ctx, pg, errs = await abrir(p, NUEVA, 390, 'light', 844, cl)
            await escena(pg, esc_)
            r = await pg.evaluate(JS, '#sheet' if (esc_.startswith('whatif') or esc_ == 'why') else '#view')
            print(esc_, cl or '-', json.dumps(r)); await b.close()
asyncio.run(main())
