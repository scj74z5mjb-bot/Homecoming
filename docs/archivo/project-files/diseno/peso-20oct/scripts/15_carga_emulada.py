# Carga de la primera visita con la red EMULADA (no es 4G real): servidor local con gzip, CDP Network.emulateNetworkConditions.
# uso: python3 15_carga_emulada.py <app_antes> <app_despues> <salida.json>
import sys,json,gzip,threading,http.server,socketserver,os,asyncio,statistics,mimetypes
from playwright.async_api import async_playwright
CHROME='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
DIRS={'antes':sys.argv[1],'despues':sys.argv[2]};OUT=sys.argv[3]
CACHE={}
def get(lab,path):
    k=(lab,path)
    if k not in CACHE:
        f=os.path.join(DIRS[lab],path.lstrip('/') or 'index.html')
        if not os.path.isfile(f): CACHE[k]=None
        else:
            raw=open(f,'rb').read();ct=mimetypes.guess_type(f)[0] or 'application/octet-stream'
            CACHE[k]=(gzip.compress(raw,6),ct) if ct.startswith(('text/','application/json')) or f.endswith(('.webmanifest',)) else (raw,ct)
    return CACHE[k]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        lab,_,rest=self.path[1:].partition('/');p=rest.split('?')[0] or 'index.html'
        r=get(lab,p)
        if not r: self.send_response(404);self.end_headers();return
        b,ct=r;self.send_response(200);self.send_header('Content-Type',ct)
        if ct.startswith(('text/','application/json')) or p.endswith('.webmanifest'): self.send_header('Content-Encoding','gzip')
        self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
class S(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
srv=S(('127.0.0.1',0),H);port=srv.server_address[1];threading.Thread(target=srv.serve_forever,daemon=True).start()
PERFILES={'lenta (1,6 Mbps, 150 ms; como Lighthouse "Slow 4G")':(1.6e6/8,150),'buena (9 Mbps, 40 ms)':(9e6/8,40)}
async def una(pw,lab,down,lat):
    b=await pw.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':440,'height':956},device_scale_factor=3,service_workers='block')
    pg=await ctx.new_page();cdp=await ctx.new_cdp_session(pg)
    await cdp.send('Network.enable');await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':lat,'downloadThroughput':down,'uploadThroughput':down/4})
    await pg.goto(f'http://127.0.0.1:{port}/{lab}/index.html',wait_until='load',timeout=180000)
    await pg.wait_for_timeout(500)
    m=await pg.evaluate("""()=>{const n=performance.getEntriesByType('navigation')[0];const fcp=performance.getEntriesByType('paint').find(p=>p.name==='first-contentful-paint');return {respEnd:n.responseEnd,dcl:n.domContentLoadedEventEnd,load:n.loadEventEnd,fcp:fcp?fcp.startTime:null,transfer:n.transferSize,decoded:n.decodedBodySize}}""")
    await b.close();return m
async def main():
    R={}
    async with async_playwright() as pw:
        for pn,(down,lat) in PERFILES.items():
            for lab in ('antes','despues'):
                ms=[await una(pw,lab,down,lat) for _ in range(3)]
                R[f'{pn} | {lab}']={k:round(statistics.median([m[k] for m in ms if m[k] is not None]),0) for k in ms[0]}|{'corridas':3}
                print(pn,lab,R[f'{pn} | {lab}'],flush=True)
    json.dump(R,open(OUT,'w'),indent=1,ensure_ascii=False)
asyncio.run(main())
