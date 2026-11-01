import asyncio,json
exec(open('maq_pila.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); out={}
    for W in (440,320):
      c=await b.new_context(viewport={'width':W,'height':800}); pg=await c.new_page(); await pg.goto(APP); await pg.wait_for_timeout(500)
      await pg.evaluate("()=>{localStorage.setItem(KEY,JSON.stringify(sample()))}")
      await pg.reload(); await pg.wait_for_timeout(1200)
      out[f'orig-{W}']=await pg.evaluate("()=>{const f=document.querySelector('#view .focus-card');const n=document.querySelector('#extraCard');return {card:f.getBoundingClientRect().height,next:n.getBoundingClientRect().top}}")
      for k in ('A','B','C'):
        await pg.reload(); await pg.wait_for_timeout(1200)
        out[f'{k}-{W}']=await pg.evaluate("""([css,html])=>{let st=document.createElement('style');st.textContent=css;document.head.appendChild(st);const f=document.querySelector('#view .focus-card');const w=document.createElement('div');w.innerHTML=html;f.replaceWith(w.firstElementChild);
          const n=document.querySelector('#extraCard');let minL=1e9,maxR=-1e9;document.querySelectorAll('.mk-wrap,.mk-wrap *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width){minL=Math.min(minL,r.left);maxR=Math.max(maxR,r.right)}});
          return {next:n.getBoundingClientRect().top,minL,maxR,sw:document.documentElement.scrollWidth}}""",[CSS,SC[k](False)])
      await c.close()
    print(json.dumps(out)); await b.close()
asyncio.run(main())
