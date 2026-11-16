"""s6: «Cuánto va a cada grupo»: nombre de 30 letras a 320, foco y blur, letra que llega tarde, noche, teclado con el total pegado"""
from _r2 import *
from s2_arrastre import abre
from s4_teclado import mide
LN = """()=>{const out=[];document.querySelectorAll('#sheetBody .bg-name').forEach(el=>{const r=el.getBoundingClientRect(),q=getComputedStyle(el);
  const c=document.createElement('canvas').getContext('2d');c.font=`${q.fontStyle} ${q.fontWeight} ${q.fontSize} ${q.fontFamily}`;const tw=c.measureText(el.value||el.placeholder).width;
  const pr=el.parentElement.getBoundingClientRect();
  out.push({id:el.id,v:(el.value||el.placeholder).length,w:Math.round(r.width),texto:Math.round(tw),cabe:el.scrollWidth<=el.clientWidth+1,sw:el.scrollWidth,cw:el.clientWidth,padre:Math.round(pr.width),
   borde:q.borderTopWidth+' '+q.boxShadow.slice(0,30),bg:q.backgroundColor,h:Math.round(r.height),top:Math.round(r.top),foco:document.activeElement===el,color:q.color,ml:q.maxLength===undefined?el.maxLength:el.maxLength})});return out}"""
async def main(b):
    out=[]
    N30='Pagos de la casa y de la finca'  # 30
    NW='MMMMMMMMMMMMMMMMMMMMMMMMMMMMMM'
    for W,H in [(320,568),(390,844)]:
      for tema in ('light','dark'):
        for lang in ('es','en'):
          ctx,pg,errs=await pagina(b,W,H,tema=tema,lang=lang,kb=True)
          tag=f'{W} {tema} {lang}'
          await abre(pg,"shBgSplit()")
          # escribir el nombre largo como persona
          await pg.click('#bgN_casa'); await pg.fill('#bgN_casa',''); await pg.keyboard.type(NW,delay=2); await esperar(pg,100)
          await pg.fill('#bgN_comida',''); await pg.click('#bgN_comida'); await pg.keyboard.type(N30,delay=2)
          f=await pg.evaluate(LN); out.append((tag,'foco en comida',[x for x in f if x['id'] in('bgN_casa','bgN_comida')]))
          await pg.evaluate("document.activeElement.blur()"); await esperar(pg,200)
          f=await pg.evaluate(LN); out.append((tag,'blur',[x for x in f if x['id'] in('bgN_casa','bgN_comida')]))
          # la letra llega tarde: cambiar la familia después de medir
          await pg.add_style_tag(content="#sheetBody .bg-name{font-family:'DejaVu Sans',sans-serif!important}"); await esperar(pg,200)
          f=await pg.evaluate(LN); out.append((tag,'letra tarde',[x for x in f if x['id'] in('bgN_casa','bgN_comida','bgN_pasajes')]))
          # el foco con el nombre: ¿tapa la línea de arriba? ¿se ve el borde?
          await pg.focus('#bgN_pasajes'); await esperar(pg,150)
          r=await pg.evaluate("""()=>{const el=$('bgN_pasajes'),r=el.getBoundingClientRect();const prev=el.closest('.bg-sp').previousElementSibling;const pr=prev&&prev.getBoundingClientRect();
               const at=document.elementFromPoint(r.left+r.width/2,r.top+2);return {top:Math.round(r.top),prevBottom:pr&&Math.round(pr.bottom),encima:at&&(at.id||at.className)}}""")
          out.append((tag,'foco pasajes vs fila de arriba',r))
          # teclado con foco en el primer monto: total pegado encima
          await pg.focus('#bgA_casa'); await pg.evaluate("__kb(arguments[0])".replace('arguments[0]',str({320:260,390:336}[W]))); await esperar(pg,400)
          s=await pg.evaluate("""()=>{const v=visualViewport,s=$('bgSum').closest('.bg-sum').getBoundingClientRect(),a=document.activeElement.getBoundingClientRect(),sh=$('sheet').getBoundingClientRect();
            const at=document.elementFromPoint(a.left+10,a.top+a.height/2);return {V:v.height,sum:[Math.round(s.top),Math.round(s.bottom)],foco:[Math.round(a.top),Math.round(a.bottom),at&&(at.id||at.className)],hoja:[Math.round(sh.top),Math.round(sh.bottom)],kb:$('sheet').classList.contains('kb'),hs:$('sheet').scrollWidth>$('sheet').clientWidth}}""")
          out.append((tag,'teclado bgsplit',s))
          # foco en el nombre con teclado: ¿lo tapa el total?
          await pg.focus('#bgN_gustos'); await esperar(pg,400)
          s=await pg.evaluate("""()=>{const a=document.activeElement.getBoundingClientRect(),s=$('bgSum').closest('.bg-sum').getBoundingClientRect();const at=document.elementFromPoint(a.left+10,a.top+a.height/2);return {foco:[Math.round(a.top),Math.round(a.bottom),at&&(at.id||at.className)],sum:[Math.round(s.top),Math.round(s.bottom)]}}""")
          out.append((tag,'teclado foco gustos',s))
          await pg.screenshot(path=f'shots/bgsplit_{W}_{tema}_{lang}.png')
          out.append((tag,'errs',errs[:3])); await ctx.close()
    for o in out: print(json.dumps(o,ensure_ascii=False)[:700])
if __name__=='__main__': run(main)
