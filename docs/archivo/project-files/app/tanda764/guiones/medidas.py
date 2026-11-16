# Medidas que citan los textos de la pagina: cuanto asoma el cuarto sticker (pregunta 9) y donde cae la tarjeta de U3 sin bajar (pregunta 5).
import sys, json
sys.path.insert(0, __import__('os').path.dirname(__file__))
from comun import *
import fotos as F

def asoma(pg):
    return pg.evaluate("""()=>{const t=document.querySelector('.stk-tira'),c=document.getElementById('stkCard').getBoundingClientRect(),f=[...t.querySelectorAll('figure')];
      const clip=t.getBoundingClientRect(),r=f[3].getBoundingClientRect();
      return {ancho:Math.round(f[0].getBoundingClientRect().width*10)/10,asoma:Math.round(Math.max(0,Math.min(clip.right,innerWidth)-r.left)),fuera_tarjeta:Math.round(Math.max(0,Math.min(clip.right,innerWidth)-c.right))}}""")

out = {}
f = Fotos()
for w in (440, 390):
    for cual in 'ABC':
        ctx = f.br.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1, service_workers='block')
        pg = ctx.new_page(); pg.clock.set_fixed_time(NOW); pg.goto(APP); pg.wait_for_timeout(300)
        F.tira(pg, cual); out[f'sticker {cual} a {w}'] = asoma(pg); ctx.close()
F.textos_v763(f)   # la tarjeta con los textos de verdad de la v7.62/v7.63
for (w, h) in ((440, 956), (390, 844), (320, 568)):
    for d in 'ABC':
        ctx = f.br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, service_workers='block')
        pg = ctx.new_page(); pg.clock.set_fixed_time(NOW); pg.goto(Q); pg.wait_for_timeout(300)
        F.u3(pg, d); pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(200)
        r = pg.evaluate("()=>{const a=document.getElementById('instCard').getBoundingClientRect(),n=document.querySelector('nav.tabs,nav').getBoundingClientRect(),y=[...document.querySelectorAll('#view [data-action=pay]')][0].getBoundingClientRect();return {tarjeta_arriba:Math.round(a.top),tarjeta_abajo:Math.round(a.bottom),pestanas:Math.round(n.top),ya_pague_abajo:Math.round(y.bottom)}}")
        out[f'U3 {d} a {w}x{h}'] = r; ctx.close()
print(json.dumps(out, ensure_ascii=False, indent=1)); print('errores', f.errores); f.cerrar()
