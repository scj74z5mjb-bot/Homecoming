import sys, json, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
C=json.load(open('/home/user/Homecoming/docs/investigacion/2026-10-17/bienvenida-app/piezas-app.json'))['carro']; ESP=C['espera_s']; Q=C['labio']['clip']
pags=sys.argv[1:3]; out=sys.argv[3]; T=float(sys.argv[4]) if len(sys.argv)>4 else 1.6
filas=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for W,H in ((360,780),(440,956)):
        fila=[]
        for u in pags:
            pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto('file://'+u); pg.wait_for_timeout(2500)
            pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={(ESP+T)*1000}}})")
            cq=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-capa.bz-dia').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
            P=[(cq[0]+(cq[2]-cq[0])*x/100, cq[1]+(cq[3]-cq[1])*y/100) for x,y in Q]
            w=P[1][0]-P[0][0]; clip={'x':P[0][0]-w*.3,'y':P[1][1]-w*.55,'width':w*1.6,'height':w*.85}
            fila.append(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')); pg.close()
        filas.append(fila)
    b.close()
cw=max(i.width for f in filas for i in f); ch=sum(max(i.height for i in f) for f in filas)
hoja=Image.new('RGB',(cw*2+30,ch+40*len(filas)),'white'); d=ImageDraw.Draw(hoja); y=0
for (W,H),f in zip(((360,780),(440,956)),filas):
    d.text((10,y+10),f'{W} x {H}: antes (labio PNG) | despues (recorte)',fill='black'); y+=40
    for k,i in enumerate(f): hoja.paste(i,(k*(cw+30),y))
    y+=max(i.height for i in f)
hoja.save(out); print(out, hoja.size)
