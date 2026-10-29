import sys, json, io, numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image
u='file://'+sys.argv[1]; out=sys.argv[2]; T=float(sys.argv[3]) if len(sys.argv)>3 else 1.56
C=json.load(open('/home/user/Homecoming/docs/investigacion/2026-10-17/bienvenida-app/piezas-app.json'))['carro']; ESP=C['espera_s']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for W,H in ((360,780),(440,956)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(u); pg.wait_for_timeout(2500)
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={(ESP+T)*1000}}})")
        r=pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');const r=l.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
        cp='polygon(61.2143% 88.8853%,76.2857% 87.5103%,76.2857% 93.8756%,61.2143% 93.8756%)' or pg.evaluate("getComputedStyle(document.querySelector('#view .onb-barrio .bz-labio')).clipPath")
        import re
        m=re.findall(r'(-?[0-9.]+)%\s+(-?[0-9.]+)%',cp or '')
        if m:
            xs=[r[0]+(r[2]-r[0])*float(a)/100 for a,_ in m]; ys=[r[1]+(r[3]-r[1])*float(b_)/100 for _,b_ in m]; r=[min(xs),min(ys),max(xs),max(ys)]
        clip={'x':r[0],'y':r[1]-2,'width':r[2]-r[0],'height':r[3]-r[1]+4}
        cap=lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
        def par(oc):
            pg.evaluate(f"document.querySelectorAll('#view .onb-barrio .bz-carro,#view .onb-barrio .bz-salpica').forEach(e=>e.style.visibility='{oc}')")
            con=cap(); pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'"); sin=cap()
            pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility=''")
            d=np.abs(con-sin).max(2); return con,sin,d
        print(W, pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio'),c=l.parentElement,a=l.getBoundingClientRect(),b=c.getBoundingClientRect(),p1=c.querySelector(':scope > img.bz-parche').getBoundingClientRect(),p2=l.querySelector('img.bz-parche').getBoundingClientRect();return [[a.x,a.y,a.width,a.height],[b.x,b.y,b.width,b.height],[p1.x,p1.y,p1.width,p1.height],[p2.x,p2.y,p2.width,p2.height]]})()"))
        V=sys.argv[4] if len(sys.argv)>4 else ''
        if V=='sinclip': pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.clipPath='none';l.style.webkitClipPath='none'})()")
        if V=='inset': pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.clipPath='inset(87.5% 23.7% 6.1% 61.2%)';l.style.webkitClipPath=l.style.clipPath})()")
        if V=='sinfondo': pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio .bz-fondo').style.visibility='hidden'")
        if V=='camara': pg.evaluate("(()=>{const c=document.querySelector('#view .onb-barrio .bz-camara');c.style.animation='none';c.style.transform='none'})()")
        if V=='xsinclip': pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.animation='none';l.style.opacity='1';l.style.clipPath='none';l.style.webkitClipPath='none'})()")
        if V=='nowill': pg.evaluate("document.querySelector('#view .onb-barrio .bz-camara').style.willChange='auto'")
        if V=='kb': print(pg.evaluate("(()=>{const c=document.querySelector('#view .onb-barrio .bz-camara');return [getComputedStyle(c).transform, c.getAnimations().map(a=>a.animationName+' '+a.currentTime)]})()"))
        if V=='x': pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.animation='none';l.style.opacity='1'})()")
        for oc in ('', 'hidden'):
            con,sin,d=par(oc)
            print(W, 'carro oculto' if oc else 'carro visible', 'media',round(float(d.mean()),2),'fila',round(float(d.mean(1).max()),2),'max',int(d.max()))
            if not oc:
                big=np.concatenate([con,sin,np.repeat(np.clip(d*4,0,255)[:,:,None],3,2)],0).astype('uint8')
                Image.fromarray(big).resize((big.shape[1]*2,big.shape[0]*2),Image.NEAREST).save(f'{out}-{W}.png')
        pg.close()
    b.close()
