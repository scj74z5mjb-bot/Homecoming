import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
APP=_os.environ.get('APP') or APP
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R9-02 (docs/investigacion/2026-09-30/revision-codigo/R9.md): con señal mala (la red conecta pero no baja)
# el service worker esperaba a la red aunque tuviera una copia buena; ahora la copia sale a los 3 s y la red sigue
# por detrás. Levanta un servidor estático de la carpeta de APP que puede tardar, cambiar la app o apagarse.
# Cada caso con navegador y puerto (origen) nuevos. Falla con v7.50. SOLO=c1 corre uno.
import asyncio,json,random,threading,time,http.server,socketserver
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')
CARPETA=_os.path.dirname(APP[len('file://'):]) if APP.startswith('file://') else _os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app'))
ESPERA=3.0   # segundos que espera el service worker antes de sacar la copia
LENTO=12     # segundos que tarda la red «mala» en contestar la app

class St: tarda=0; titulo=None; log=[]
class H(http.server.BaseHTTPRequestHandler):
  protocol_version='HTTP/1.1'
  def log_message(s,*a): pass
  def do_GET(s):
    ruta=s.path.split('?')[0]; modo=s.headers.get('Sec-Fetch-Mode','')
    es_app=ruta in ('/','/index.html')
    if es_app and St.tarda: time.sleep(St.tarda)
    f=_os.path.join(CARPETA,(ruta+('index.html' if ruta.endswith('/') else '')).lstrip('/'))
    if not _os.path.isfile(f):
      s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); St.log.append((ruta,404,modo,time.time())); return
    c=open(f,'rb').read(); ext=_os.path.splitext(f)[1]
    if es_app and St.titulo: c=c.replace(b'<title>Homecoming</title>',('<title>%s</title>'%St.titulo).encode(),1)
    s.send_response(200); s.send_header('Content-Type',{'.html':'text/html; charset=utf-8','.js':'text/javascript','.png':'image/png','.webmanifest':'application/manifest+json'}.get(ext,'application/octet-stream'))
    s.send_header('Cache-Control','public, max-age=0, must-revalidate'); s.send_header('Content-Length',str(len(c))); s.end_headers()
    try: s.wfile.write(c)
    except Exception: pass
    St.log.append((ruta,200,modo,time.time()))
class TS(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True; allow_reuse_address=True

def servidor():
  for _ in range(20):
    puerto=random.randint(20000,59999)
    try: srv=TS(('127.0.0.1',puerto),H); break
    except OSError: continue
  threading.Thread(target=srv.serve_forever,daemon=True).start()
  St.tarda=0; St.titulo=None; St.log=[]
  return srv,f'http://127.0.0.1:{puerto}/'

ESTADO="(()=>({app:!!document.getElementById('view'),ctrl:!!(navigator.serviceWorker&&navigator.serviceWorker.controller),titulo:document.title}))()"
COPIA="""caches.keys().then(async ks=>{for(const k of ks){if(!k.startsWith('homecoming-'))continue;const r=await (await caches.open(k)).match('./index.html');if(r){const t=await r.text();const m=t.match(/<title>([^<]*)<\\/title>/);return {cache:k,titulo:m&&m[1]};}}return null;})"""

async def main():
  R={}; allerr=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(U,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      return ctx,pg,errs
    async def instalar(pg,U):
      await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>true)",timeout=60000)
      await pg.wait_for_function(COPIA+".then(c=>!!c)",timeout=60000)
      await pg.reload(); await pg.wait_for_timeout(1500)
      assert (await pg.evaluate(ESTADO))['ctrl'],'el service worker no controla la página'
    async def abrir(pg,U):
      t0=time.perf_counter(); await pg.goto(U,timeout=(LENTO+15)*1000,wait_until='domcontentloaded'); return round(time.perf_counter()-t0,2)
    def quiero(k): return not SOLO or SOLO==k

    # c1 · con copia buena y red que tarda 12 s: la app abre en pocos segundos desde la copia; la red sigue y guarda la versión nueva
    if quiero('c1'):
      srv,U=servidor(); ctx,pg,errs=await nueva(U)
      try:
        await instalar(pg,U)
        St.tarda=LENTO; St.titulo='Homecoming V2'; St.log=[]
        seg=await abrir(pg,U); est=await pg.evaluate(ESTADO)
        R['c1']={'segundos':seg,'app':est['app'],'titulo':est['titulo']}
        assert est['app'] and est['titulo']=='Homecoming' and seg<ESPERA+3,R['c1']
        # la red siguió por detrás y guardó lo nuevo
        for _ in range((LENTO+10)*4):
          cop=await pg.evaluate(COPIA)
          if cop and cop['titulo']=='Homecoming V2': break
          await asyncio.sleep(0.25)
        llegadas=[x for x in St.log if x[0]=='/']
        R['c1_despues']={'copia':cop,'pedidos_app':len(llegadas)}
        assert cop['titulo']=='Homecoming V2' and len(llegadas)==1,R['c1_despues']
        St.tarda=0; St.titulo=None
        seg2=await abrir(pg,U); est2=await pg.evaluate(ESTADO)
        R['c1_rapida']={'segundos':seg2,'titulo':est2['titulo']}
        assert est2['app'] and est2['titulo']=='Homecoming',R['c1_rapida']   # con red buena sigue siendo red primero
      finally:
        allerr+=errs; await ctx.close(); srv.shutdown(); srv.server_close()

    # c2 · sin copia guardada y red que tarda 4 s: se espera a la red (no hay nada mejor) y la app sale bien
    if quiero('c2'):
      srv,U=servidor(); ctx,pg,errs=await nueva(U)
      try:
        await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>true)",timeout=60000)
        await pg.wait_for_function(COPIA+".then(c=>!!c)",timeout=60000)
        await pg.evaluate("caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k))))")   # el SW queda, la copia no
        St.tarda=4; St.log=[]
        seg=await abrir(pg,U); est=await pg.evaluate(ESTADO)
        R['c2']={'segundos':seg,'app':est['app'],'titulo':est['titulo'],'ctrl':est['ctrl']}
        assert est['app'] and est['ctrl'] and est['titulo']=='Homecoming' and seg>=4,R['c2']
      finally:
        allerr+=errs; await ctx.close(); srv.shutdown(); srv.server_close()

    # c3 · control: sin internet del todo (servidor apagado) la copia abre al instante, como en v7.42
    if quiero('c3'):
      srv,U=servidor(); ctx,pg,errs=await nueva(U)
      try:
        await instalar(pg,U)
        srv.shutdown(); srv.server_close()
        seg=await abrir(pg,U); est=await pg.evaluate(ESTADO)
        R['c3']={'segundos':seg,'app':est['app'],'titulo':est['titulo']}
        assert est['app'] and est['titulo']=='Homecoming' and seg<ESPERA,R['c3']
      finally:
        allerr+=errs; await ctx.close()
        try: srv.shutdown(); srv.server_close()
        except Exception: pass
    await b.close()
  R['errores']=[e for e in allerr if 'Failed to load resource' not in e and 'ERR_CONNECTION_REFUSED' not in e]
  assert R['errores']==[],R['errores']
  print(json.dumps(R,ensure_ascii=False,indent=1))

asyncio.run(main())
