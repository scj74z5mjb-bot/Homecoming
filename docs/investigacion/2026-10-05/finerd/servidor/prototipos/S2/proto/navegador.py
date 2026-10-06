import json, threading, http.server, socketserver, os, functools
from playwright.sync_api import sync_playwright
d=json.load(open('sobre.json'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
os.chdir(os.getcwd()); srv=socketserver.TCPServer(('127.0.0.1',0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
JS="""async ({d}) => {
  const m = await import('/buzon.mjs');
  const u = (h)=>Uint8Array.from(h.match(/../g).map(x=>parseInt(x,16)));
  const out = {};
  const par = await m.parDesdeSemilla(u(d.semilla));
  out.pubIgual = par.pubHex === d.pubHex;
  out.abre = await m.abrir(par.priv, par.pubHex, d.id, d.sobre);
  const otra = await m.parDesdeSemilla(u(d.otraSemilla));
  try { await m.abrir(otra.priv, otra.pubHex, d.id, d.sobre); out.otra = 'ABRIO (mal)'; } catch(e) { out.otra = 'no abre: ' + e.name; }
  out.ua = navigator.userAgent;
  return out;
}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME'])
    pg=b.new_page(); pg.goto(f'http://localhost:{port}/'); 
    r=pg.evaluate(JS,{'d':d}); print(json.dumps(r,ensure_ascii=False,indent=1)); b.close()
