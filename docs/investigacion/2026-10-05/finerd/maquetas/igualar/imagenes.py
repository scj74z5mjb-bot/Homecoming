# Imágenes para la página de Wilmer: comparativas (las tres en fila, con F1, F2 y F3 escritos arriba) y sueltas, en JPEG de 400 KB o menos.
# Usa las capturas de maq-F{n}/capturas y capturas-se (ya sacadas con ESPERA=7500, o sea, con «Más abajo» ya ida) y saca las extras de F2 y F3.
# python3 imagenes.py extras | componer
import sys, os, io, asyncio
from PIL import Image, ImageDraw, ImageFont
SP='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
OUT='/home/user/Homecoming/docs/investigacion/2026-10-05/finerd/imagenes'
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
EX=SP+'/igualar/extras'
NOMBRES={'F1':'F1 · Todo a la vista','F2':'F2 · Sobres','F3':'F3 · Arte que se encoge'}
FONT_B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def jpeg(img,path,max_kb=400):
    img=img.convert('RGB'); w0=img.width
    for ancho in (w0,int(w0*.9),int(w0*.8),int(w0*.7),int(w0*.6),int(w0*.5)):
        im=img if ancho==w0 else img.resize((ancho,round(img.height*ancho/w0)),Image.LANCZOS)
        for q in (88,84,80,76,72,68,64):
            b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True,progressive=True)
            if len(b.getvalue())<=max_kb*1000:
                open(path,'wb').write(b.getvalue()); return (ancho,q,len(b.getvalue())//1000)
    raise SystemExit('no entra: '+path)
def fila(rutas,rotulos,titulo=None,gap=36,margen=36,alto_rot=64):
    ims=[Image.open(r).convert('RGB') for r in rutas]; h=max(i.height for i in ims); w=sum(i.width for i in ims)+gap*(len(ims)-1)+2*margen
    top=alto_rot+(70 if titulo else 0); c=Image.new('RGB',(w,h+top+margen),(255,255,255)); d=ImageDraw.Draw(c); f=ImageFont.truetype(FONT_B,38)
    if titulo: d.text((margen,18),titulo,font=ImageFont.truetype(FONT_B,30),fill=(90,90,100))
    x=margen
    for im,rot in zip(ims,rotulos):
        tw=d.textlength(rot,font=f); d.text((x+(im.width-tw)/2,top-alto_rot+12+(0)),rot,font=f,fill=(37,43,58))
        c.paste(im,(x,top)); d.rectangle((x-1,top-1,x+im.width,top+im.height),outline=(200,200,208)); x+=im.width+gap
    return c
async def extras():
    from playwright.async_api import async_playwright
    os.makedirs(EX,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME)
        async def ctx(m,W,H,tema='light'):
            c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',color_scheme=tema); pg=await c.new_page()
            await pg.clock.set_fixed_time('2026-10-05T15:00:00'); await pg.goto('file://'+f'{SP}/maq-{m}/app/index.html'); await pg.wait_for_timeout(400)
            await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='%s';save();applyTheme();tab='today';render()"%tema); await pg.wait_for_timeout(600); return c,pg
        for W,H,suf in ((390,844,'390'),(375,667,'375x667')):
            # F2 y F3: segundo sobre y lista (F3 usa los mismos sobres)
            for m in ('F2','F3'):
                c,pg=await ctx(m,W,H); await pg.evaluate("tab='debts';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(1500)
                await pg.evaluate("document.getElementById('f2Car').scrollTo({left:document.getElementById('f2Car').children[1].offsetLeft-20,behavior:'instant'})"); await pg.wait_for_timeout(8000)
                await pg.screenshot(path=f'{EX}/{m}-deudas-segundo-sobre-{suf}-dia.png')
                await pg.evaluate("tab='debts';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(500); await pg.click('#f2Tog'); await pg.wait_for_timeout(8000)
                await pg.screenshot(path=f'{EX}/{m}-deudas-lista-{suf}-dia.png'); await c.close()
        # F3: la banda en reposo, a la mitad y pegada (Hoy con más contenido, para que la página baje), 375×667, día
        c,pg=await ctx('F3',375,667); await pg.evaluate("S.name='';S.nameAsked=false;justPaid=true;tab='today';render();window.scrollTo(0,0)"); await pg.wait_for_timeout(8000)
        await pg.add_style_tag(content='#toast{display:none!important}')
        y0=await pg.evaluate("Math.round(document.querySelector('#view .f3-band').getBoundingClientRect().top+scrollY)"); h=await pg.evaluate("document.querySelector('#view .f3-band').offsetHeight")
        for nm,y in (('reposo',0),('mitad',y0+(h-64)//2),('pegada',y0+h)):
            await pg.evaluate("window.scrollTo(0,%d)"%y); await pg.wait_for_timeout(700); await pg.screenshot(path=f'{EX}/F3-banda-{nm}-375x667-dia.png')
            print(nm,await pg.evaluate("[scrollY,document.querySelector('#view .f3-band').style.getPropertyValue('--p'),Math.round(document.querySelector('#view .f3-band').getBoundingClientRect().bottom)]"))
        await c.close(); await b.close()
def componer():
    os.makedirs(OUT,exist_ok=True); R=lambda m,k:f'{SP}/maq-{m}/capturas/{k}.png'; RS=lambda m,k:f'{SP}/maq-{m}/capturas-se/{k}.png'
    info={}
    for nombre,fn,tit in (('f-comparar-hoy-390-dia',lambda m:R(m,'hoy-390-dia'),'Hoy · 390 × 844 · día'),('f-comparar-hoy-390-noche',lambda m:R(m,'hoy-390-noche'),'Hoy · 390 × 844 · noche'),
                          ('f-comparar-hoy-375x667-dia',lambda m:RS(m,'hoy-375-dia'),'Hoy · 375 × 667 (iPhone SE) · día'),('f-comparar-deudas-390-dia',lambda m:R(m,'deudas-390-dia'),'Deudas · 390 × 844 · día'),
                          ('f-comparar-deudas-375x667-dia',lambda m:RS(m,'deudas-375-dia'),'Deudas · 375 × 667 (iPhone SE) · día')):
        c=fila([fn(m) for m in ('F1','F2','F3')],[NOMBRES[m] for m in ('F1','F2','F3')],tit); info[nombre]=jpeg(c,f'{OUT}/{nombre}.jpg')
    for nombre,ruta in (('f1-hoy-390-dia',R('F1','hoy-390-dia')),('f2-hoy-390-dia',R('F2','hoy-390-dia')),('f3-hoy-390-dia',R('F3','hoy-390-dia')),('f2-deudas-390-dia',R('F2','deudas-390-dia')),
                        ('f2-deudas-lista-390-dia',f'{EX}/F2-deudas-lista-390-dia.png'),('f2-deudas-segundo-sobre-390-dia',f'{EX}/F2-deudas-segundo-sobre-390-dia.png'),('f3-deudas-390-dia',R('F3','deudas-390-dia')),('f3-hoy-390-noche',R('F3','hoy-390-noche'))):
        info[nombre]=jpeg(Image.open(ruta),f'{OUT}/{nombre}.jpg')
    c=fila([f'{EX}/F3-banda-{e}-375x667-dia.png' for e in ('reposo','mitad','pegada')],['en reposo','a la mitad','pegada arriba'],'F3 · la banda se encoge al bajar · 375 × 667 · día')
    info['f3-banda-3-estados-375x667-dia']=jpeg(c,f'{OUT}/f3-banda-3-estados-375x667-dia.jpg')
    for k,v in info.items(): print(k,'ancho',v[0],'q',v[1],'KB',v[2])
if __name__=='__main__':
    if sys.argv[1]=='extras': asyncio.run(extras())
    else: componer()
