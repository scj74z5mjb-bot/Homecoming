import sys, json, io, numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image
u='file://'+sys.argv[1]; out=sys.argv[2]; W,H=int(sys.argv[4]),int(sys.argv[5]); MOT=sys.argv[3]
C=json.load(open('/home/user/Homecoming/docs/investigacion/2026-10-17/bienvenida-app/piezas-app.json'))['carro']; ESP=C['espera_s']; Q=C['labio']['clip']
with sync_playwright() as p:
    b=p.webkit.launch() if MOT=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(u); pg.wait_for_timeout(2500)
    for T in [1.6+k*.05 for k in range(17)]:
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={(ESP+T)*1000}}})")
        cq=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-capa.bz-dia').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
        P=[(cq[0]+(cq[2]-cq[0])*x/100, cq[1]+(cq[3]-cq[1])*y/100) for x,y in Q]
        x0,x1=P[0][0]-6,P[1][0]+6; y0=min(P[0][1],P[1][1])-14; y1=P[2][1]+2
        clip={'x':x0,'y':y0,'width':x1-x0,'height':y1-y0}
        cap=lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
        con=cap(); pg.evaluate("(()=>{const e=document.createElement('style');e.id='oc';e.textContent='#view .onb-barrio .bz-carro,#view .onb-barrio .bz-salpica{visibility:hidden!important}';document.head.appendChild(e)})()"); sin=cap(); pg.evaluate("document.getElementById('oc').textContent=''")
        d=np.abs(con-sin).max(2)
        hh,ww=d.shape; xs=x0+(np.arange(ww)+.5)/3; ys=y0+(np.arange(hh)+.5)/3
        borde=P[0][1]+(P[1][1]-P[0][1])*(xs-P[0][0])/(P[1][0]-P[0][0])
        m=(ys[:,None]>=borde[None,:]+1)&(xs[None,:]>=P[0][0]+1)&(xs[None,:]<=P[1][0]-1)
        filas=[d[k][m[k]].mean() for k in range(hh) if m[k].sum()>=10]; kk=int(np.argmax(filas))
        # lo más bajo donde se ve el carro, contra el borde
        vis=(d>40); low=[(ys[np.nonzero(vis[:,c])[0].max()]-borde[c]) for c in range(ww) if vis[:,c].any() and P[0][0]+1<=xs[c]<=P[1][0]-1]
        print(round(T,2),'media',round(float(d[m].mean()),2),'fila',round(max(filas),2),'carro_bajo_borde',round(max(low),2) if low else None)

    b.close()
