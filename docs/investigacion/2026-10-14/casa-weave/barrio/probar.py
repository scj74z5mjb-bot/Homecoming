import os,glob,json,sys
from playwright.sync_api import sync_playwright
exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux/chrome')[0]
URL='file://'+os.getcwd()+'/'+os.environ.get('HTML','bienvenida-barrio.html')
res=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe)
    for (w,h) in ((390,844),(360,740),(320,568),(430,932)):
        for tema in ('light','dark'):
            ctx=b.new_context(viewport={'width':w,'height':h},color_scheme='dark' if tema=='dark' else 'light',device_scale_factor=2)
            pg=ctx.new_page(); errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
            pg.goto(URL); pg.wait_for_timeout(1500)
            m=pg.evaluate("""()=>{const t=document.querySelector('.texto'),c=t.getBoundingClientRect();
              const kids=[...t.children].map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)]});
              const bt=document.querySelector('.boton').getBoundingClientRect().height;return {bt:Math.round(bt),sh:t.scrollHeight,ch:t.clientHeight,top:Math.round(c.top),kids,sw:document.documentElement.scrollWidth,vw:innerWidth,
                imgs:[...document.images].map(i=>[i.getAttribute('src'),i.complete&&i.naturalWidth>0]),
                alto:getComputedStyle(document.querySelector('.camara')).height,ancho:getComputedStyle(document.querySelector('.camara')).width,
                nochOp:getComputedStyle(document.querySelector('.noche')).opacity,diaOp:getComputedStyle(document.querySelector('.dia')).opacity}}""")
            pg.screenshot(path=f'sh-{w}-{tema}.png')
            ok_fit = m['sh']<=m['ch']+1
            malos=[k for k in m['kids'] if k[2]>h or k[3]<0 or k[4]>w]
            res.append((w,h,tema,f"boton {m['bt']}px",'texto cabe' if ok_fit else f"TEXTO NO CABE {m['sh']}>{m['ch']}",'sin scroll horiz' if m['sw']<=m['vw'] else 'SCROLL HORIZ','fuera:'+str(malos),'imgs ok' if all(i[1] for i in m['imgs']) else 'IMG ROTA '+str(m['imgs']),'noche op '+m['nochOp'],'errs '+str(errs)))
            ctx.close()
    # animación corriendo: la cámara se mueve entre dos instantes; el perro respira
    ctx=b.new_context(viewport={'width':390,'height':844}); pg=ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(500)
    t1=pg.evaluate("getComputedStyle(document.querySelector('.camara')).transform"); d1=pg.evaluate("getComputedStyle(document.querySelector('.perro')).transform")
    pg.wait_for_timeout(2500)
    t2=pg.evaluate("getComputedStyle(document.querySelector('.camara')).transform"); d2=pg.evaluate("getComputedStyle(document.querySelector('.perro')).transform")
    print('camara se mueve:',t1!=t2,t1,t2); print('perro respira:',d1!=d2,d1,d2)
    ctx.close()
    ctx=b.new_context(viewport={'width':390,'height':844},reduced_motion='reduce'); pg=ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(500)
    a=pg.evaluate("[getComputedStyle(document.querySelector('.camara')).animationName,getComputedStyle(document.querySelector('.perro')).animationName]"); print('reduced-motion animationName:',a)
    ctx.close(); b.close()
for r in res: print(*r,sep=' | ')
