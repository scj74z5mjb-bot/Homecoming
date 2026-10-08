#!/usr/bin/env python3
# Saca la captura de noche del PRO de hoy («El mes»), la única «Así está hoy» que no estaba en imagenes/.
# Misma receta que las demás f1: 390 px a 2x, reloj fijo 8 oct 2026 15:00, ejemplo «base», sin las barras del iPhone.
#
#   python capturar_antes.py --app presu-v760.html --pro presu-pro-v760.html --salida CARPETA
import argparse, datetime, os
from playwright.sync_api import sync_playwright
from PIL import Image
ap = argparse.ArgumentParser()
ap.add_argument('--app', required=True); ap.add_argument('--pro', required=True); ap.add_argument('--salida', required=True)
a = ap.parse_args()
CH = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
os.makedirs(a.salida, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CH)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, color_scheme='dark', reduced_motion='reduce', locale='es-CR')
    pg = ctx.new_page()
    pg.clock.install(time=datetime.datetime(2026, 10, 8, 15, 0, 0))
    pg.goto('file://' + os.path.abspath(a.app)); pg.wait_for_timeout(700)
    pg.evaluate("""()=>{loadDemo('base');S.lang='es';S.theme='dark';S.toured=true;S.tips={money:true,savings:true,progress:true,debts:true,today:true};S.nameAsked=true;save(true);}""")
    pg.goto('file://' + os.path.abspath(a.pro)); pg.wait_for_timeout(1000)
    pg.get_by_text('Empezar con mis números', exact=True).first.click(); pg.wait_for_timeout(700)
    pg.get_by_role('button', name='El mes', exact=True).first.click(); pg.wait_for_timeout(600)
    h = pg.evaluate("Math.max(document.documentElement.scrollHeight, document.body.scrollHeight)")
    pg.set_viewport_size({'width': 390, 'height': h}); pg.wait_for_timeout(600)
    png = os.path.join(a.salida, 'pro-mis-2-noche.png'); pg.screenshot(path=png)
    Image.open(png).convert('RGB').save(os.path.join(a.salida, 'f1-presupuesto-pro-mis-2-v760-noche.jpg'), 'JPEG', quality=80)
    os.remove(png)
    b.close()
print('listo')
