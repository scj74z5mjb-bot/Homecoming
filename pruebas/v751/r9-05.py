import os as _os
APP=_os.environ.get('APP') or 'file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R9-05 (docs/investigacion/2026-09-30/revision-codigo/R9.md): cada apertura con internet volvía a escribir
# la app entera (5,3 MB) en la caché del service worker aunque nada hubiera cambiado. Con el arreglo, si el ETag es el
# mismo que el de la copia guardada no se escribe; si el servidor manda otra versión, sí se guarda (y sirve sin internet).
# Falla con v7.50 (la copia guardada cambia de «vez» en cada recarga) y pasa con el parche. SOLO=200 o SOLO=304 corre un modo.
import asyncio,json,random,threading,hashlib,http.server,socketserver
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')
CARPETA=_os.path.dirname(APP[len('file://'):]) if APP.startswith('file://') else _os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app'))

class St: modo='200'; vez=0; version=1; log=[]
def cuerpo(f):
  c=open(f,'rb').read()
  if f.endswith('index.html') and St.version>1: c=c.replace(b'</body>',('<!-- version %d --></body>'%St.version).encode(),1)
  return c
class H(http.server.BaseHTTPRequestHandler):
  protocol_version='HTTP/1.1'
  def log_message(s,*a): pass
  def do_GET(s):
    ruta=s.path.split('?')[0]; modo=s.headers.get('Sec-Fetch-Mode','')
    f=_os.path.join(CARPETA,(ruta+('index.html' if ruta.endswith('/') else '')).lstrip('/'))
    if not _os.path.isfile(f):
      s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); St.log.append((ruta,404,modo)); return
    c=cuerpo(f); et='"'+hashlib.sha1(c).hexdigest()[:16]+'"'; St.vez+=1
    if St.modo=='304' and s.headers.get('If-None-Match')==et:
      s.send_response(304); s.send_header('ETag',et); s.send_header('X-Vez',str(St.vez)); s.send_header('Cache-Control','public, max-age=0, must-revalidate'); s.end_headers(); St.log.append((ruta,304,modo)); return
    ext=_os.path.splitext(f)[1]
    s.send_response(200); s.send_header('Content-Type',{'.html':'text/html; charset=utf-8','.js':'text/javascript','.png':'image/png','.webmanifest':'application/manifest+json'}.get(ext,'application/octet-stream'))
    s.send_header('ETag',et); s.send_header('X-Vez',str(St.vez)); s.send_header('Cache-Control','public, max-age=0, must-revalidate'); s.send_header('Content-Length',str(len(c))); s.end_headers(); s.wfile.write(c)
    St.log.append((ruta,200,modo))
class TS(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True; allow_reuse_address=True

GUARDADA="""caches.keys().then(async ks=>{for(const k of ks){if(!k.startsWith('homecoming-'))continue;const r=await (await caches.open(k)).match('./index.html');if(!r)return null;const t=await r.text();return {cache:k,vez:r.headers.get('x-vez'),etag:r.headers.get('etag'),version:(t.match(/<!-- version (\\d+) -->/)||[])[1]||'1',bytes:t.length};}return null;})"""
ESTADO="(()=>({app:!!document.getElementById('view'),version:(document.documentElement.outerHTML.match(/<!-- version (\\d+) -->/)||[])[1]||'1'}))()"

async def caso(b,modo):
  St.modo=modo; St.vez=0; St.version=1; St.log=[]
  puerto=random.randint(20000,59999); srv=TS(('127.0.0.1',puerto),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
  U=f'http://127.0.0.1:{puerto}/'; R={}
  try:
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(U); await pg.wait_for_function("navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>true)",timeout=60000)
    await pg.wait_for_timeout(2500)
    g0=await pg.evaluate(GUARDADA); assert g0 and g0['etag'],('sin copia guardada',g0)
    # tres aperturas más con internet: el servidor contesta cada vez (la red sí se consulta) pero nada cambió
    antes=len([x for x in St.log if x[0]=='/' and x[2]=='navigate'])
    for _ in range(3): await pg.reload(); await pg.wait_for_timeout(1500)
    navs=[x for x in St.log if x[0]=='/' and x[2]=='navigate'][antes:]
    g1=await pg.evaluate(GUARDADA)
    R['guardada_al_instalar']=g0; R['guardada_tras_3_recargas']=g1; R['respuestas_del_servidor']=[x[1] for x in navs]
    assert len(navs)==3,('la app no consultó la red al recargar',navs)
    R['se_volvio_a_escribir']=g1['vez']!=g0['vez']
    assert g1['vez']==g0['vez'] and g1['etag']==g0['etag'],('la caché se reescribió sin cambios',g0,g1)
    # control: cuando sí hay versión nueva, la caché la guarda y sirve sin internet
    St.version=2
    await pg.reload(); await pg.wait_for_timeout(2000)
    g2=await pg.evaluate(GUARDADA); e2=await pg.evaluate(ESTADO)
    R['con_version_nueva']={'pantalla':e2,'guardada':g2}
    assert e2['app'] and e2['version']=='2' and g2['version']=='2' and g2['etag']!=g0['etag'],R['con_version_nueva']
    srv.shutdown(); srv.server_close()
    try: await pg.goto(U)
    except Exception: pass
    await pg.wait_for_timeout(1500)
    e3=await pg.evaluate(ESTADO); R['sin_internet']=e3
    assert e3['app'] and e3['version']=='2',e3
    R['errores']=errs; assert not errs,errs
    await ctx.close()
  finally:
    try: srv.shutdown(); srv.server_close()
    except Exception: pass
  return R

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for modo in ('200','304'):
      if SOLO and SOLO!=modo: continue
      R['servidor_'+modo]=await asyncio.wait_for(caso(b,modo),150)
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
