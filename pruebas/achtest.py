import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME); R={}; lay=[]
    for W in [390,360,320]:
      ctx=await b.new_context(viewport={'width':W,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(300)
      await pg.evaluate("S=sample();save();tab='progress';render()"); await pg.wait_for_timeout(2200)
      m=await pg.evaluate('''(W)=>{const out=[];document.querySelectorAll('.ach-row,.ach-slot,.ach-t,.reel').forEach(e=>{const q=e.getBoundingClientRect();if(q.right>W-1||q.left<-1)out.push(e.className+' '+Math.round(q.left)+'-'+Math.round(q.right));});return {out,docW:document.documentElement.scrollWidth};}''',W)
      if m['out'] or m['docW']>W: lay.append((W,m))
      if W==390:
        R['sample_earned']=await pg.evaluate("achievements().filter(a=>a.ok).map(a=>a.id)")
        R['count_text']=await pg.evaluate("document.querySelector('.ach .steps-count span').textContent")
        R['streak_sample']=await pg.evaluate("onTimeStreak()")
        R['secret_hidden']=await pg.evaluate("[...document.querySelectorAll('.ach-row')].filter(r=>r.textContent.includes('Sorpresa')).length")
        R['reel_back_to_text']=await pg.evaluate("[...document.querySelectorAll('.jar-hero [data-roll]')].every(e=>!e.querySelector('.reel')&&e.textContent===hrs(+e.dataset.roll))")  # v7.24: al terminar vuelve a ser texto
        R['reel_present']=await pg.evaluate("(()=>{for(const k in rolled)delete rolled[k];render();return document.querySelectorAll('.jar-hero .reel').length})()")
        await pg.screenshot(path='a1.png'); await pg.evaluate("document.querySelector('.ach').scrollIntoView();document.querySelector('.ach-list').scrollTop=0"); await pg.wait_for_timeout(300); await pg.screenshot(path='a2.png')
        # fresh user: nothing earned; then one payment -> toast + drop
        await pg.evaluate("S.onboarded=false;onbStep=5;onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;render()"); await pg.wait_for_timeout(300)
        R['reveal_reels']=await pg.evaluate("document.querySelectorAll('#revealNum .reel').length")
        await pg.click('[data-action=onb-finish]'); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
        R['fresh_earned']=await pg.evaluate("achievements().filter(a=>a.ok).map(a=>a.id)")
        await pg.click('.focus-card [data-action=pay]'); await pg.wait_for_timeout(400); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
        R['after_pay_earned']=await pg.evaluate("(S.earned||[]).slice()")
        R['toast_after_pay']=await pg.evaluate("document.getElementById('toast').textContent")
        await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(100)
        R['drop_anim']=await pg.evaluate("document.querySelectorAll('.ach-stk.drop').length")
        await pg.wait_for_timeout(500); await pg.screenshot(path='a3.png')
        await pg.evaluate("S.lang='en';render()"); await pg.wait_for_timeout(200); R['en_ok']=await pg.evaluate("document.querySelector('.ach-g').textContent")
        # reduced motion path
        ctx2=await b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); pg2=await ctx2.new_page(); e2=[]; pg2.on('pageerror',lambda e:e2.append(str(e)))
        await pg2.goto(APP); await pg2.evaluate("S=sample();save();render()"); await pg2.wait_for_timeout(300)
        R['reduced_motion_plain']=await pg2.evaluate("document.querySelector('#hoursCard .dato').textContent.trim()")  # v7.52 · Hoy A: las horas van en el dato de la tarjeta chica (.dato), ya no en .big
        R['reduced_motion_no_reels']=await pg2.evaluate("!document.querySelector('#hoursCard .reel')"); R['errors_rm']=e2; await ctx2.close()
      R[f'errors_{W}']=errs; await ctx.close()
    await b.close(); R['layout']=lay; print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
