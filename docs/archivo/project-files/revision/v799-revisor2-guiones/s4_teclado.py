"""s4: teclado falso con offsetTop > 0, cambio de foco, blur, Esc y atrás con el teclado abierto, otra hoja después"""
from _r2 import *
from s2_arrastre import abre, tipo, st
MIDE = """([top])=>{const s=document.getElementById('sheet'),vv=visualViewport,r=s.getBoundingClientRect();const V0=vv.offsetTop,V1=vv.offsetTop+vv.height;
 const vis=e=>{const q=e.getBoundingClientRect();return q.width>2&&q.height>2&&getComputedStyle(e).visibility!=='hidden'};
 let btn=null;for(const f of s.querySelectorAll('.btnrow')){if(!vis(f))continue;const x=[...f.querySelectorAll('button.btn:not(.soft)')].filter(vis)[0];if(x){btn=x;break}}
 const a=document.activeElement;const ar=a&&a!==document.body?a.getBoundingClientRect():null;
 const tapa=(e,r)=>{if(!e||!r)return null;const cy=r.top+r.height/2,cx=r.left+Math.min(20,r.width/2);if(cy<0||cy>innerHeight)return 'fuera';const el=document.elementFromPoint(cx,cy);return el===e||e.contains(el)?'ok':(el?(el.id||el.tagName)+'.'+String(el.className).split(' ')[0]:'nada')};
 const br=btn&&btn.getBoundingClientRect();
 return {kb:s.classList.contains('kb'),V:[Math.round(V0),Math.round(V1)],hoja:[Math.round(r.top),Math.round(r.bottom)],
  hoja_ok:r.top>=V0-0.5&&Math.abs(r.bottom-V1)<=1,btn:btn?[btn.textContent.trim().slice(0,22),Math.round(br.top),Math.round(br.bottom),br.top>=V0&&br.bottom<=V1,tapa(btn,br)]:null,
  foco:a?[a.id||a.tagName,ar&&Math.round(ar.top),ar&&Math.round(ar.bottom),ar?(ar.top>=V0&&ar.bottom<=V1):null,tapa(a,ar)]:null,vars:['--kb-b','--kb-t','--kb-h'].map(k=>s.style.getPropertyValue(k)).join(','),
  hscroll:s.scrollWidth>s.clientWidth}}"""
async def mide(pg,top=0): return await pg.evaluate(MIDE,[top])
async def main(b):
    out=[]
    for (W,H,KBH) in [(320,568,260),(390,844,336),(440,956,378)]:
      for top in (0,120):
        for tema in ('light','dark'):
          ctx,pg,errs=await pagina(b,W,H,tema=tema,kb=True)
          tag=f'{W}x{H} kb{KBH} top{top} {tema}'
          # Ya pagué, campo total
          await abre(pg,"shPay('d1')"); await pg.focus('#pTotal'); await pg.evaluate("([k,t])=>__kb(k,t)",[KBH,top]); await esperar(pg,300)
          out.append((tag,'pay pTotal',await mide(pg)))
          # abrir intereses o fecha, foco en pInt y luego pDate
          await pg.evaluate("(()=>{const x=document.querySelector('#sheetBody .yp-more');if(x)x.click()})()"); await esperar(pg,500)
          await pg.focus('#pInt'); await esperar(pg,300); out.append((tag,'pay pInt',await mide(pg)))
          await pg.focus('#pDate'); await esperar(pg,300); out.append((tag,'pay pDate',await mide(pg)))
          await pg.focus('#pTotal'); await esperar(pg,300); out.append((tag,'pay pTotal otra vez',await mide(pg)))
          # blur sin cerrar teclado
          await pg.evaluate("document.activeElement.blur()"); await esperar(pg,200); out.append((tag,'blur (teclado sigue)',await mide(pg)))
          # Esc con teclado abierto
          await pg.focus('#pTotal'); await esperar(pg,200); await pg.keyboard.press('Escape'); await esperar(pg,600)
          e=await pg.evaluate(LEE); out.append((tag,'Esc con teclado',{k:e[k] for k in ('open','kb','vars','act')}))
          # el teclado sigue (bajando); abrir otra hoja sin campo con foco todavía
          await pg.evaluate("shYearlyView('y1')"); await esperar(pg,700); out.append((tag,'otra hoja sin campos, teclado aún',await mide(pg)))
          await pg.evaluate("__kb(0)"); await esperar(pg,200)
          await abre(pg,"shBgGroup('casa')"); await esperar(pg,300); out.append((tag,'grupo sin teclado',await mide(pg)))
          # atrás del navegador con el teclado
          await pg.focus('#bgAmt'); await pg.evaluate("([k,t])=>__kb(k,t)",[KBH,top]); await esperar(pg,300); out.append((tag,'grupo con teclado',await mide(pg)))
          await pg.go_back(); await esperar(pg,700); e=await pg.evaluate(LEE); out.append((tag,'atrás con teclado',{k:e[k] for k in ('open','kb','vars','act')}))
          await pg.evaluate("__kb(0)"); await esperar(pg,200)
          # pago extra con select con foco y teclado
          await abre(pg,"shExtra()"); await pg.focus('#xAmt'); await pg.evaluate("([k,t])=>__kb(k,t)",[KBH,top]); await esperar(pg,300); out.append((tag,'extra xAmt',await mide(pg)))
          await pg.focus('#xDate'); await esperar(pg,300); out.append((tag,'extra xDate',await mide(pg)))
          # zoom con el teclado abierto, luego cerrar teclado durante el zoom
          await pg.focus('#xAmt'); await esperar(pg,200)
          await pg.evaluate("__vv._s=2;__vv.dispatchEvent(new Event('resize'))"); await esperar(pg,200)
          await pg.evaluate("__vv._h=null;__vv._t=0;document.activeElement.blur();__vv.dispatchEvent(new Event('resize'))"); await esperar(pg,300)
          z=await pg.evaluate(LEE); out.append((tag,'zoom, teclado se cierra y blur durante el zoom',{k:z[k] for k in ('open','kb','bottom','vars')}))
          await pg.evaluate("__vv._s=1;__vv.dispatchEvent(new Event('resize'))"); await esperar(pg,200)
          z=await pg.evaluate(LEE); out.append((tag,'zoom vuelve a 1',{k:z[k] for k in ('open','kb','bottom','vars')}))
          out.append((tag,'errs',errs[:3]))
          await ctx.close()
    for o in out: print(json.dumps(o,ensure_ascii=False)[:420])
if __name__=='__main__': run(main)
