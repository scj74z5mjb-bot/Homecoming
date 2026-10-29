import sys, os, json
from playwright.sync_api import sync_playwright
from PIL import Image
import io
url = 'file://' + os.path.abspath(sys.argv[1]); motor = sys.argv[2]; out = sys.argv[3]; ts = [float(x) for x in sys.argv[4].split(',')]
C = json.load(open('/home/user/Homecoming/docs/investigacion/2026-10-17/bienvenida-app/piezas-app.json'))['carro']; ESPERA = C['espera_s'] * 1000
with sync_playwright() as p:
    nav = p.webkit.launch() if motor == 'webkit' else p.chromium.launch(executable_path=os.environ.get('CHROME'), args=['--allow-file-access-from-files'])
    pg = nav.new_page(viewport={'width': 360, 'height': 780}, device_scale_factor=3); pg.goto(url); pg.wait_for_timeout(2500)
    ims = []
    for t in ts:
        pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={ESPERA + t * 1000}}})"); pg.wait_for_timeout(150)
        r = pg.evaluate("(()=>{const e=document.querySelector('#view .onb-barrio .bz-capa.bz-dia').getBoundingClientRect();return [e.left,e.top,e.width,e.height]})()")
        clip = {'x': r[0] + r[2] * .60, 'y': r[1] + r[3] * .84, 'width': r[2] * .18, 'height': r[3] * .11}
        ims.append(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB'))
    W = sum(i.width for i in ims) + 10 * (len(ims) - 1); H = max(i.height for i in ims); hoja = Image.new('RGB', (W, H), 'white'); x = 0
    for i in ims: hoja.paste(i, (x, 0)); x += i.width + 10
    hoja = hoja.resize((hoja.width * 2, hoja.height * 2), Image.NEAREST); hoja.save(out); print(out, hoja.size, r)
    nav.close()
