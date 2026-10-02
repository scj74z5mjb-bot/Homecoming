import threading,http.server,functools,os,json,sys
from playwright.sync_api import sync_playwright
D=os.getcwd()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
sk='<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{padding-top:env(safe-area-inset-top,0px)}body{margin:0}[hidden]{display:none!important}</style></head><body>'+open('index.html').read()+'</body></html>'
open('_wrapped.html','w').write(sk)
R={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
    for W,H in ((320,568),(390,844),(430,932)):
        open('_outer.html','w').write(f'<!doctype html><html><body style="margin:0"><iframe id=o sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-downloads" src="/_wrapped.html" style="width:{W}px;height:{H}px;border:0"></iframe></body></html>')
        pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR')
        errs=[];pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None);pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
        pg.goto(f'http://127.0.0.1:{port}/_outer.html');pg.wait_for_timeout(3000)
        wr=[f for f in pg.frames if f.url.endswith('_wrapped.html')][0]
        bar=wr.evaluate("(()=>{const b=document.getElementById('bar').getBoundingClientRect();return {h:Math.round(b.height),sw:document.documentElement.scrollWidth,cw:innerWidth}})()")
        pg.screenshot(path=f'_rs-{W}.png',clip={'x':0,'y':0,'width':W,'height':120})
        wr.select_option('#rs','D');pg.wait_for_timeout(2500)
        fr=[f for f in pg.frames if 'app.html' in f.url][0]
        v1=fr.evaluate("({ls:localStorage.getItem('homecoming.proto.resalte'),f:tourRs()})")
        wr.click('#reset');pg.wait_for_timeout(200);wr.click('#yes');pg.wait_for_timeout(2500)
        fr=[f for f in pg.frames if 'app.html' in f.url][0]
        v2=fr.evaluate("({ls:localStorage.getItem('homecoming.proto.resalte'),f:tourRs(),onb:onb(),keys:Object.keys(localStorage)})")
        sel=wr.evaluate("document.getElementById('rs').value")
        R[W]={'barra':bar,'tras_elegir_D':v1,'tras_borrar':v2,'select':sel,'errores':errs}
        pg.close()
    b.close()
srv.shutdown()
print(json.dumps(R,indent=1,ensure_ascii=False))
