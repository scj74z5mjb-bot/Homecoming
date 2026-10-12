# Sonda del revisor: casos que el falso del autor no modela (get que rechaza, get/set que no contestan).
import json, sys
from playwright.sync_api import sync_playwright
PAG = sys.argv[1]
html = open(PAG, encoding="utf-8").read()
SK = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1"></head><body>' + html + '</body></html>'
FAKE = r"""
(function(){
  var M = window.__M;
  window.__log = {sets: []};
  function snap(id){ return {id:id, exists:false, data:function(){return undefined;}, metadata:{fromCache:false,hasPendingWrites:false}}; }
  function ref(p){ return Object.freeze({ id:p.split('/')[1], path:p,
    get:function(){ if (M==='getrechaza') return Promise.reject({code:'unavailable',message:'x'});
                    if (M==='getcuelga') return new Promise(function(){});
                    return Promise.resolve(snap(p.split('/')[1])); },
    set:function(d){ window.__log.sets.push(p); if (M==='setcuelga') return new Promise(function(){}); return Promise.resolve(); } }); }
  var db = Object.freeze({doc: ref});
  var user = Object.freeze({can: function(){ return Promise.resolve(true); }});
  window.claude = Object.freeze({use: function(n){ return Promise.resolve(n==='db'?db:(n==='user'?user:null)); }});
})();
"""
def correr(modo, sembrar):
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium-1194/chrome-linux/chrome")
        pg = b.new_page(viewport={"width":390,"height":844})
        pg.route("http://sonda.local/**", lambda r: r.fulfill(status=200, content_type="text/html", body=SK) if r.request.url.endswith("/") else r.fulfill(status=404, body=""))
        ini = "window.__M=%s;" % json.dumps(modo)
        if sembrar:
            ini += "try{localStorage.setItem('tth.respuestas.v1', JSON.stringify({'p2-reglas-montos':{letra:'A',nota:'',fecha:'2026-10-12T10:00:00.000Z',subido:false}}));}catch(e){}"
        pg.add_init_script(ini + FAKE)
        pg.goto("http://sonda.local/")
        pg.wait_for_timeout(int(__import__("os").environ.get("ESPERA","1500")))
        if modo == 'setcuelga':
            pg.click('article[data-id="p0-prueba"] .opcion-btn[data-letra="A"]')
            pg.wait_for_timeout(int(__import__("os").environ.get("ESPERA2","3000")))
        r = pg.evaluate("""() => ({arriba: document.getElementById('estado-guardado').textContent,
            p2: document.querySelector('article[data-id="p2-reglas-montos"] .guardado').textContent,
            p2A: document.querySelector('article[data-id="p2-reglas-montos"] .opcion-btn[data-letra="A"]').getAttribute('aria-pressed'),
            p0: document.querySelector('article[data-id="p0-prueba"] .guardado').textContent,
            resaltado: document.getElementById('copiar').className, sets: window.__log.sets})""")
        print(modo, json.dumps(r, ensure_ascii=False))
        b.close()
correr('getrechaza', True)
correr('getcuelga', True)
correr('setcuelga', False)
