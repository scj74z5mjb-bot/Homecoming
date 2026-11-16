# d03 · restaurar un archivo que no cabe en localStorage: ¿avisa o dice «listo» y pierde todo al recargar? (save() traga el error)
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import restaurar, esperar, tu_plata
def g(i, d, a, k, m=''): return {'id': i, 'd': d, 'a': a, 'k': k, 'g': 'b', 'm': m, 'src': 'pegado'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        base = est_base(grp=grp_de(MAQUETA_A), gastos=[g('viejo1', '2026-10-25', 4000, 'comida', 'ANTES')])
        N = int(os.environ.get('N', '60000'))
        ctx, pg, errs = await nueva(est=base)
        arch = json.loads(json.dumps(base)); arch['salary'] = 2000000; arch['name'] = 'Archivo'
        arch['pro']['g'] = [g('m%06d' % i, '2026-10-%02d' % (24 + i % 5), 100 + i, 'otros', m='COMERCIO CON NOMBRE LARGO NUMERO %030d' % i) for i in range(N)]
        tam = len(json.dumps(arch, ensure_ascii=False))
        await restaurar(pg, arch)
        toast = await pg.evaluate("()=>document.body.innerText.match(/Listo[^\\n]*|restaur[^\\n]*|No se pudo[^\\n]*/i)?.[0]||''")
        mem = await pg.evaluate("()=>({ng:S.pro.g.length,salary:S.salary,name:S.name})")
        ls = await pg.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'null');return s?{ng:s.pro&&s.pro.g.length,salary:s.salary,name:s.name,largo:localStorage.getItem(k).length}:null}", KEY_POR_DEFECTO)
        # un cambio chico después (anotar a mano un gasto) también se pierde
        await pg.evaluate("()=>{proAdd(1234,'otros','DESPUES','mano');}")
        ls2 = await pg.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'null');return s?{ng:s.pro&&s.pro.g.length,tiene_despues:s.pro.g.some(x=>x.m==='DESPUES')}:null}", KEY_POR_DEFECTO)
        await pg.reload(); await esperar(pg, 1200)
        rec = await pg.evaluate("()=>({ng:S.pro&&S.pro.g.length,salary:S.salary,name:S.name})")
        out(caso='archivo que no cabe', N=N, tam_archivo_chars=tam, aviso_en_pantalla=toast, en_memoria=mem, en_localStorage=ls, despues_de_anotar=ls2, al_recargar=rec, errores=errs[:3])
        await ctx.close(); await b.close()
asyncio.run(main())
