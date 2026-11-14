# v7.98 (spec 6av «Precarga del arte» + 6p «Sin internet»): el service worker guarda los 49 stk/barrio-* al instalarse y, sin internet,
# «Borrar todo» muestra la calle de la bienvenida con su arte. Se escribió desde el texto del spec, no desde el cambio de sw.js.
# c1 · después de instalar y activar el SW, la caché homecoming-v7.98 tiene cada archivo de app/stk/barrio-*.
# c2 · sin internet, borrados los datos, la bienvenida (#view .onb-barrio) muestra todo su arte stk/barrio-* cargado, sin errores de consola salvo los de red.
# c3 · control: index.html y los archivos de siempre (guía, manifiesto, íconos) siguen en la caché.
# falta_uno · si un dibujo de la calle da 404, el SW nuevo se instala y se activa igual y guarda los otros 48 (spec 6av). Que la app o el CORE caído sigan frenando la instalación no lo prueba este archivo (lo comprobó a mano la segunda revisión, revision/v798-revisor2-2026-11-04.md).
# Uso: python v798/precarga.py ../app  (usa assert, imprime JSON por caso; CHROME=/ruta/chrome)
import os,sys,json,asyncio,shutil,tempfile,threading,random,hashlib,http.server
from playwright.async_api import async_playwright
APP=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..','app'))
if APP.endswith('.html'):APP=os.path.dirname(APP)
CHROME=os.environ.get('CHROME') or None
SITE=tempfile.mkdtemp(prefix='pre798-'); shutil.copytree(APP,SITE,dirs_exist_ok=True,ignore=shutil.ignore_patterns('stk-*'))
BARRIOS=sorted(f for f in os.listdir(os.path.join(APP,'stk')) if f.startswith('barrio-'))
assert len(BARRIOS)==57,len(BARRIOS)  # v7.99 (spec 6ay): 49 + los 8 dibujos del carro de noche
class H(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k):super().__init__(*a,directory=SITE,**k)
  def log_message(s,*a):pass
  def do_GET(s):
    p=s.path.split('?')[0]; del s.headers['If-Modified-Since']
    f=s.translate_path(p); f=os.path.join(f,'index.html') if os.path.isdir(f) else f; s.etag=None
    if os.path.isfile(f):
      s.etag='"'+hashlib.md5(open(f,'rb').read()).hexdigest()+'"'
      if s.headers.get('If-None-Match')==s.etag:s.send_response(304);s.end_headers();return
    super().do_GET()
  def end_headers(s):
    s.send_header('Cache-Control','public, max-age=0, must-revalidate')
    if getattr(s,'etag',None):s.send_header('ETag',s.etag)
    super().end_headers()
PORT=random.randint(20000,59999); SRV=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),H)
threading.Thread(target=SRV.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{PORT}/'
SW=open(os.path.join(SITE,'sw.js'),encoding='utf-8').read()
import re
NOMBRE=re.search(r"CACHE\s*=\s*'([^']+)'",SW).group(1)

FALTA='barrio-perro-noche.png'
assert FALTA in BARRIOS
def servir(site,quitar=()):
  class HF(H):
    def __init__(s,*a,**k):http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory=site,**k)
  srv=http.server.ThreadingHTTPServer(('127.0.0.1',random.randint(20000,59999)),HF)
  threading.Thread(target=srv.serve_forever,daemon=True).start(); return srv,f'http://127.0.0.1:{srv.server_address[1]}/'
def sitio_sin(quitar):
  d=tempfile.mkdtemp(prefix='pre798f-'); shutil.copytree(APP,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('stk-*'))
  for f in quitar:os.remove(os.path.join(d,'stk',f))
  return d
async def espera(pg,js,ms=20000):
  try:await pg.wait_for_function(js,timeout=ms)
  except Exception:pass  # si no llega, la aserción del caso lo dice
JS_CACHE="n=>caches.open(n).then(c=>c.keys()).then(ks=>ks.map(k=>new URL(k.url).pathname))"
async def falta_uno(b,chk):
  # 1 · primera visita con un dibujo que da 404
  d=sitio_sin([FALTA]); srv,url=servir(d)
  try:
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page()
    r404=await pg.request.get(url+'stk/'+FALTA)
    await pg.goto(url)
    await espera(pg,"navigator.serviceWorker.controller!==null")
    await espera(pg,"navigator.serviceWorker.ready.then(r=>r.active&&r.active.state==='activated')")
    await pg.wait_for_timeout(1500)
    claves=await pg.evaluate("caches.keys()"); g=await pg.evaluate(JS_CACHE,NOMBRE)
    ctl=await pg.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.state")
    chk('ok_falta_uno_404_real',r404.status==404,{'status':r404.status})
    chk('ok_falta_uno_activo_y_controla',ctl=='activated' and NOMBRE in claves,{'controller':ctl,'caches':claves})
    pres=[f for f in BARRIOS if f!=FALTA and '/stk/'+f in g]
    chk('ok_falta_uno_guarda_los_otros',len(pres)==len(BARRIOS)-1,{'guardados':len(pres)})
    chk('ok_falta_uno_el_que_falta_no_esta','/stk/'+FALTA not in g,{'en_cache':'/stk/'+FALTA in g})
    chk('ok_falta_uno_app_y_core',all(x in g for x in ['/index.html','/guia.html','/manifest.webmanifest','/icons/icon-192-v2.png']),{'total':len(g)})
    await ctx.close()
  finally:srv.shutdown();shutil.rmtree(d,ignore_errors=True)
  # 2 · actualización: versión vieja completa, luego versión nueva a la que le falta un dibujo
  d=sitio_sin([]); srv,url=servir(d)
  try:
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page()
    await pg.goto(url)
    await espera(pg,"navigator.serviceWorker.controller!==null")
    await espera(pg,"navigator.serviceWorker.ready.then(r=>r.active&&r.active.state==='activated')")
    await pg.wait_for_timeout(1500)
    antes=await pg.evaluate(JS_CACHE,NOMBRE)
    nuevo=NOMBRE+'-t2'; sp=os.path.join(d,'sw.js'); t=open(sp,encoding='utf-8').read()
    assert "'"+NOMBRE+"'" in t; open(sp,'w',encoding='utf-8').write(t.replace("'"+NOMBRE+"'","'"+nuevo+"'",1))
    os.remove(os.path.join(d,'stk',FALTA))
    await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update())")
    for _ in range(60):  # sondeo desde Python (cada 0,5 s): con wait_for_function el relevo no avanzaba en Chromium
      await pg.wait_for_timeout(500)
      if await pg.evaluate("caches.keys().then(k=>k.includes(%r)&&!k.includes(%r))"%(nuevo,NOMBRE)):break
    await pg.wait_for_timeout(500)
    claves=await pg.evaluate("caches.keys()"); g=await pg.evaluate(JS_CACHE,nuevo)
    est=await pg.evaluate("navigator.serviceWorker.getRegistration().then(r=>({a:r.active&&r.active.state,w:!!r.waiting,i:!!r.installing}))")
    chk('ok_falta_uno_update_activa',est['a']=='activated' and not est['w'] and nuevo in claves and NOMBRE not in claves,{'estado':est,'caches':claves,'antes':sum(1 for f in BARRIOS if '/stk/'+f in antes)})
    chk('ok_falta_uno_update_guarda_los_otros',sum(1 for f in BARRIOS if f!=FALTA and '/stk/'+f in g)==len(BARRIOS)-1 and '/stk/'+FALTA not in g and '/index.html' in g,{'total':len(g)})
    await ctx.close()
  finally:srv.shutdown();shutil.rmtree(d,ignore_errors=True)

async def main():
  R={}; fallos=[]
  def chk(k,cond,det):
    R[k]={'ok':bool(cond),**det}
    if not cond:fallos.append(k)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR'); pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append('pageerror: '+str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(B)
    await pg.wait_for_function("navigator.serviceWorker.controller!==null",timeout=20000)
    await pg.evaluate("navigator.serviceWorker.ready.then(r=>r.active&&r.active.state)")
    await pg.wait_for_function("navigator.serviceWorker.ready.then(r=>r.active&&r.active.state==='activated')",timeout=20000)
    await pg.wait_for_timeout(1500)
    claves=await pg.evaluate("caches.keys()")
    guardadas=await pg.evaluate("n=>caches.open(n).then(c=>c.keys()).then(ks=>ks.map(k=>new URL(k.url).pathname))",NOMBRE)
    # c1
    faltan=[f for f in BARRIOS if '/stk/'+f not in guardadas]
    # Puesta al día (12 nov): antes comparaba con 'homecoming-v7.107' fijo y fallaba con cada versión nueva. La regla que queda es la de siempre
    # (CLAUDE.md regla 3: cada versión sube el caché, `homecoming-v7.N`) más la del spec, U4 «Lo que U4 no decide» (v7.112): «`APP_V` es la versión
    # sin "v" ('7.112' con CACHE='homecoming-v7.112')». Se lee el nombre de sw.js y APP_V de index.html (dos archivos distintos: si uno sube y el
    # otro no, falla), y el navegador tiene que haber quedado con esa caché y ninguna otra de Homecoming.
    APP_V=(re.search(r"APP_V='([^']+)'",open(os.path.join(SITE,'index.html'),encoding='utf-8').read()) or [None,None])[1]
    chk('ok_nombre_cache',bool(re.fullmatch(r'homecoming-v7\.\d+(\.\d+)?',NOMBRE)) and APP_V is not None and NOMBRE=='homecoming-v'+APP_V
        and [c for c in claves if c.startswith('homecoming-')]==[NOMBRE],{'cache_en_sw':NOMBRE,'APP_V_en_index':APP_V,'caches':claves})
    chk('ok_c1_barrio_en_cache',not faltan and NOMBRE in claves,{'esperados':len(BARRIOS),'guardados':sum(1 for f in BARRIOS if '/stk/'+f in guardadas),'faltan':faltan[:5]})
    # c3 control
    rutas=['/index.html','/guia.html','/manifest.webmanifest','/icons/icon-192-v2.png','/icons/icon-512-v2.png']
    sin=[r for r in rutas if r not in guardadas]
    chk('ok_c3_core_en_cache',not sin,{'faltan':sin,'total_en_cache':len(guardadas)})
    # c2: sin internet, borrar datos y recargar
    await ctx.set_offline(True)
    await pg.evaluate("()=>{try{localStorage.clear();sessionStorage.clear()}catch(e){}}")
    n_err=len(errs)
    try:await pg.reload(wait_until='load')
    except Exception as e:R['reload_error']=str(e)[:200]
    await pg.wait_for_selector('#view .onb-barrio',timeout=15000); await pg.wait_for_timeout(2500)
    info=await pg.evaluate("""async()=>{
      const raiz=document.querySelector('#view .onb-barrio'); const urls=new Set();
      const todos=[raiz,...raiz.querySelectorAll('*')];
      const re=/url\\(["']?([^"')]+)["']?\\)/g;
      for(const el of todos){
        if(el.tagName==='IMG'&&el.currentSrc)urls.add(el.currentSrc);
        for(const pseudo of [null,'::before','::after']){const bg=getComputedStyle(el,pseudo).backgroundImage||'';let m;while((m=re.exec(bg)))urls.add(new URL(m[1],location.href).href);}
      }
      const barrio=[...urls].filter(u=>/\\/stk\\/barrio-/.test(u));
      const imgs=[...raiz.querySelectorAll('img')].map(i=>({u:i.currentSrc,w:i.naturalWidth}));
      const carga=await Promise.all(barrio.map(u=>new Promise(ok=>{const i=new Image();i.onload=()=>ok([u,i.naturalWidth]);i.onerror=()=>ok([u,0]);i.src=u;})));
      const fe=await Promise.all(barrio.map(u=>fetch(u).then(r=>[u,r.ok]).catch(()=>[u,false])));
      return {n:barrio.length,imgs:imgs.length,imgsRotas:imgs.filter(i=>/\\/stk\\/barrio-/.test(i.u)&&!i.w).length,malas:carga.filter(x=>!x[1]).map(x=>x[0].split('/').pop()),fetchMalos:fe.filter(x=>!x[1]).map(x=>x[0].split('/').pop())};
    }""")
    nuevos=errs[n_err:]
    extra=[e for e in nuevos if not any(t in e for t in ('ERR_INTERNET_DISCONNECTED','Failed to load resource','net::','Failed to fetch','NetworkError','Load failed'))]
    chk('ok_c2_bienvenida_con_arte',info['n']>0 and not info['malas'] and not info['fetchMalos'] and not info['imgsRotas'],{**info,'reload_error':R.get('reload_error')})
    chk('ok_c2_sin_errores_inesperados',not extra,{'inesperados':extra[:5],'de_red_esperados':len(nuevos)-len(extra)})
    previos=[e for e in errs[:n_err]]
    chk('ok_sin_errores_en_la_instalacion',not previos,{'errores':previos[:5]})
    await falta_uno(b,chk)
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
  assert not fallos,'FALLAN: '+', '.join(fallos)
try:asyncio.run(main())
finally:SRV.shutdown();shutil.rmtree(SITE,ignore_errors=True)
