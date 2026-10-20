# El labio puesto a la fuerza (opacity 1) con el carro fuera: cuánto se aparta del fondo que tapa, a 3 píxeles por px. Solo informa (no sale con 1).
# Uso: python3 -I labio_residuo.py <copia>/index.html   (MOTOR=webkit para WebKit). Es lo que se vería sobre el charco mientras pasa el carro.
# 20 oct: desde que no hay labio (el carro va recortado, chk_carro.py), solo sirve para copias con el labio PNG (LABIO=png); sin labio se cae (no hay .bz-labio).
import sys, io, os, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; motor=os.environ.get('MOTOR','chromium')
with sync_playwright() as p:
    b=p.webkit.launch() if motor=='webkit' else p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for W,H in ((440,956),(390,844),(375,667),(360,780),(320,568)):
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
        pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=4000})")
        pg.evaluate("(()=>{const l=document.querySelector('#view .onb-barrio .bz-labio');l.style.animation='none';l.style.opacity='1'})()")
        L=pg.evaluate("(()=>{const r=document.querySelector('#view .onb-barrio .bz-labio').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
        clip={'x':max(0,L[0]),'y':L[1]-2,'width':min(W,L[2])-max(0,L[0]),'height':L[3]-L[1]+4}
        cap=lambda: np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')).astype(int)
        a=cap(); pg.evaluate("document.querySelector('#view .onb-barrio .bz-labio').style.visibility='hidden'"); c=cap()
        d=np.abs(a-c).max(2); print(motor,W,H,'media',round(float(d.mean()),2),'fila peor',round(float(d.mean(1).max()),2),'px >40:',int((d>40).sum()),'de',d.size)
        pg.close()
