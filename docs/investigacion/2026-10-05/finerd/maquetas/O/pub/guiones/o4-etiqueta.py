# W23 (Wilmer, 10 oct: «maqueta, la raya se va con la etiqueta») · en el recorrido, el monto de «Tu plan» en Deudas lleva la etiqueta «Esto pagás al mes» (forma D, como la v7.60)
# y NUNCA raya, fondo ni crecimiento. Como o3-subrayado.py (ningún monto con text-decoration, borde de abajo ni ::before/::after fino) y como w23test.py (la etiqueta está).
# Recorre los pasos de Deudas (varias deudas y una sola) a 320 y 390, día y noche, es y en; con nada guardado y con A o E guardado en 'homecoming.proto.resalte'
# (en la v7.57 A dibujaba la raya de 3 px; E, los carretes): con cualquiera sale D. Uso: APP=O|O0 python3 o4-etiqueta.py
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
TAG = {'es': 'Esto pagás al mes', 'en': 'Your monthly payment'}
J = """()=>{const out=[],hole=$('tourHole').getBoundingClientRect();
 const money=/[₡$€£]\\s?\\d|\\d[\\d,.]*\\s?(h|%)/;
 const els=[...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.right>hole.left&&r.left<hole.right&&r.bottom>hole.top&&r.top<hole.bottom});
 document.querySelectorAll('.tour-mark').forEach(e=>{const c=[...e.classList].filter(x=>/^rs-/.test(x));if(c.join()!=='rs-D')out.push('marca '+c.join(' '));});
 for(const e of els){const cs=getComputedStyle(e),txt=(e.innerText||'').trim();
  const esMonto=e.matches('.big,.num,.pamt,.amt,.money,.reel')||(e.children.length===0&&money.test(txt)&&txt.length<24);
  if(!esMonto)continue;
  const sig=e.tagName.toLowerCase()+'.'+String(e.className).trim().split(/\\s+/).join('.')+' «'+txt.slice(0,18)+'»';
  if(/underline/.test(cs.textDecorationLine))out.push('subrayado '+sig);
  if(parseFloat(cs.borderBottomWidth)>0&&cs.borderBottomStyle!=='none')out.push('borde abajo '+sig);
  for(const ps of ['::after','::before']){const p=getComputedStyle(e,ps);if(p.content!=='none'&&p.content!=='normal'&&p.position==='absolute'&&parseFloat(p.height)<=6&&parseFloat(p.width)>0)out.push('raya '+ps+' '+sig+' h='+p.height);
   if(p.content!=='none'&&p.content!=='normal'&&p.position==='absolute'&&e.matches('.big'))out.push('fondo o raya '+ps+' en el monto '+sig);}
  if(e.matches('.big')&&cs.transform&&cs.transform!=='none')out.push('el monto crece '+cs.transform);
  let a=e;for(let k=0;k<3&&a;k++,a=a.parentElement){const c2=getComputedStyle(a);if(/underline/.test(c2.textDecorationLine)){out.push('subrayado heredado en '+sig);break;}}}
 const big=document.querySelector('#planHead .big'),g=big&&big.nextElementSibling,tag=g&&g.classList.contains('tour-tag')?g.textContent.replace(/\\s+/g,' ').trim():null;
 let tr=null;if(tag){const q=g.getBoundingClientRect();tr={l:q.left,r:q.right,t:q.top,b:q.bottom,below:g.classList.contains('tag-below'),vis:q.width>0&&q.height>0&&q.left>=0&&q.right<=innerWidth}}
 return {paso:tourI,total:tourL.length,out:[...new Set(out)],tag,tr,big:big?big.textContent.trim():null}}"""
async def main(b):
    res = {}; casos = 0; mal = {}; tags = {}
    for forma in ('', 'A', 'E'):
      for W in (320, 390):
        for tema in ('light', 'dark'):
          for lang in ('es', 'en'):
            for una in (False, True):
              if forma and (tema == 'dark' or lang == 'en'): continue   # con A o E guardado basta de día y en español
              ctx, pg = await abrir(b, APP, W, 844, tema, lang=lang, pildora=False)
              if forma: await pg.evaluate(f"try{{localStorage.setItem('homecoming.proto.resalte','{forma}')}}catch(e){{}}")
              await pg.evaluate("S.toured=true;S.tips={};save()")
              if una: await pg.evaluate("S.debts=S.debts.slice(0,1);save();render()")
              await ir(pg, 'debts', 700)
              for i in range(0, 3):
                  await pg.evaluate(f"startTour('debts',{i})"); await pg.wait_for_timeout(1500)
                  n = await pg.evaluate('tourI')
                  if n < 0 or n != i: break
                  r = await pg.evaluate(J); casos += 1
                  k = f'{forma or "-"}|{"1deuda" if una else "varias"}|{W}|{tema}|{lang}|paso{i + 1}'
                  p = list(r['out'])
                  if i == 0:
                      tags[k] = r['tag']
                      if r['tag'] != TAG[lang]: p.append(f'falta la etiqueta (hay {r["tag"]!r})')
                      elif not r['tr']['vis']: p.append(f'la etiqueta se sale {r["tr"]}')
                  elif r['tag']: p.append('etiqueta en otro paso')
                  if p: mal[k] = p
              if pg.errs: mal[f'errs|{forma}|{W}|{tema}|{lang}|{una}'] = sorted(set(pg.errs))[:3]
              await ctx.close()
    print('copia:', APP, '| pasos medidos:', casos, '| pasos 1 con etiqueta:', sum(1 for v in tags.values() if v), 'de', len(tags), '| con raya, sin etiqueta o error:', len(mal))
    print('  etiquetas vistas:', sorted(set(str(v) for v in tags.values())))
    for k, v in list(mal.items())[:12]: print('  ', k, '->', v[:3])
    if len(mal) > 12: print('   …', len(mal) - 12, 'más')
    print('OK' if not mal else 'FALLA')
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
