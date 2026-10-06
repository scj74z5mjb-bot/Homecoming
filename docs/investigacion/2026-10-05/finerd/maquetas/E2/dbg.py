import os, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        pg=await (await b.new_context(viewport={'width':320,'height':844})).new_page()
        await pg.goto('file://'+os.path.abspath('app/index.html')); await pg.wait_for_timeout(300)
        await pg.evaluate("loadDemo('base');S.toured=true;S.tips={debts:1,progress:1,money:1};save();tab='debts';render()")
        print(await pg.evaluate("""(()=>{let e=document.querySelector('#planCard [data-action=budget]'),o=[];while(e&&e.id!=='view'){const c=getComputedStyle(e);o.push(e.tagName+'.'+e.className+' w='+e.getBoundingClientRect().width+' bs='+c.boxSizing+' pad='+c.paddingLeft+'/'+c.paddingRight+' disp='+c.display);e=e.parentElement}return o.join('\\n')})()"""))
        await b.close()
asyncio.run(main())
