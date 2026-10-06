import sys, json, os, urllib.request
from playwright.sync_api import sync_playwright
port=sys.argv[1]; base=f"http://127.0.0.1:{port}/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ['CHROME'])
    ctx=b.new_context()
    pg=ctx.new_page()
    pg.goto(base); pg.wait_for_function("navigator.serviceWorker && navigator.serviceWorker.controller!==null || true")
    pg.evaluate("navigator.serviceWorker.ready.then(()=>1)"); pg.wait_for_timeout(3000)
    for i in range(3):
        pg.goto(base); pg.wait_for_timeout(1500)
    b.close()
log=json.loads(urllib.request.urlopen(base+"__log").read())
idx=[x for x in log if x[0] in ('/','/index.html')]
print(json.dumps({"peticiones_app":len(idx),"completas_200":sum(1 for x in idx if x[1]==200),"304":sum(1 for x in idx if x[1]==304),"MB_app":round(sum(x[2] for x in idx)/1e6,2)}))
