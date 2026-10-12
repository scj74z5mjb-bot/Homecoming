# O3 (9 oct) · P2-1: en ningún paso del recorrido un monto lleva raya (text-decoration, borde de abajo, la raya dibujada de .tour-mark ni un ::before/::after fino).
# O4 (12 oct) · W23: la etiqueta D (.tour-mark.rs-D + .tour-tag) ya no cuenta como falla; la etiqueta se mide en o4-etiqueta.py.
# Recorre todos los pasos de las 4 pestañas (Deudas con varias deudas y con una sola), 320/390, día y noche, es y en. Uso: python3 o3-subrayado.py [APP=O|N|v757]
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
J = """()=>{const out=[],hole=$('tourHole').getBoundingClientRect();
 const money=/[₡$€£]\\s?\\d|\\d[\\d,.]*\\s?(h|%)/;
 const els=[...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.right>hole.left&&r.left<hole.right&&r.bottom>hole.top&&r.top<hole.bottom});
 const marcados=[...document.querySelectorAll('.tour-mark')].filter(e=>[...e.classList].filter(c=>/^rs-/.test(c)).join()!=='rs-D').length+[...document.querySelectorAll('.tour-tag')].filter(g=>!(g.previousElementSibling&&g.previousElementSibling.matches('.tour-mark.rs-D'))).length; if(marcados)out.push('hay '+marcados+' elemento(s) .tour-mark/.tour-tag que no son la etiqueta D'); /* O4 · W23 (Wilmer, 10 oct: «la raya se va con la etiqueta»): la etiqueta D («Esto pagás al mes») vuelve; se sigue contando como falla cualquier otra marca (A, B, C, E, rs-line) o una etiqueta suelta. La raya, el fondo y el subrayado se miden abajo igual que antes */
 for(const e of els){const cs=getComputedStyle(e),txt=(e.innerText||'').trim();
  const esMonto=e.matches('.big,.num,.pamt,.amt,.money,.reel')||(e.children.length===0&&money.test(txt)&&txt.length<24);
  if(!esMonto)continue;
  const sig=e.tagName.toLowerCase()+'.'+String(e.className).trim().split(/\\s+/).join('.')+' «'+txt.slice(0,18)+'»';
  if(/underline/.test(cs.textDecorationLine))out.push('subrayado '+sig);
  if(parseFloat(cs.borderBottomWidth)>0&&cs.borderBottomStyle!=='none')out.push('borde abajo '+sig);
  for(const ps of ['::after','::before']){const p=getComputedStyle(e,ps);if(p.content!=='none'&&p.content!=='normal'&&p.position==='absolute'&&parseFloat(p.height)<=6&&parseFloat(p.width)>0)out.push('raya '+ps+' '+sig+' h='+p.height);}
  let a=e;for(let k=0;k<3&&a;k++,a=a.parentElement){const c2=getComputedStyle(a);if(/underline/.test(c2.textDecorationLine)){out.push('subrayado heredado de '+a.tagName.toLowerCase()+'.'+a.className+' en '+sig);break;}}}
 return {paso:tourI,total:tourL.length,out:[...new Set(out)]}}"""
async def main(b):
    res = {}; casos = 0
    for W in (320, 390):
      for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
          for tab, extra in (('debts', ''), ('debts', "S.debts=S.debts.slice(0,1)"), ('savings', ''), ('progress', '')):
            ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
            await pg.evaluate("S.toured=true;S.tips={};save()")
            if extra: await pg.evaluate(extra + ";save();render()")
            await ir(pg, tab, 700)
            for i in range(0, 4):
                try: await pg.evaluate(f"startTour('{tab}',{i})")
                except Exception as e: break
                await pg.wait_for_timeout(1500)
                n = await pg.evaluate("tourI")
                if n < 0: break
                r = await pg.evaluate(J); casos += 1
                if n != i: break
                res[f'{tab}{"-1deuda" if extra else ""}|{W}|{tema}|{lang}|{i}'] = r['out']
            if pg.errs: res[f'errs|{tab}|{W}|{tema}|{lang}'] = sorted(set(pg.errs))[:3]
            await ctx.close()
    mal = {k: v for k, v in res.items() if v}
    print('copia:', APP, '| pasos medidos:', casos, '| con raya en un monto o error:', len(mal))
    vistos = set()
    for k, v in mal.items():
        for x in (v if isinstance(v, list) else [str(v)]):
            if x not in vistos: vistos.add(x); print('  ', k, '->', x[:150])
    print('OK' if not mal else 'FALLA')
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
