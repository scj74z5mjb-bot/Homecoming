"""v799/ay.py · spec 6ay: el carro pasa también de noche, con los focos (P101).

Desde el texto de 6ay (sin leer el código nuevo). Página nueva, sin datos (la bienvenida), a 440 × 956, 390 × 844 y 320 × 568, de día y de
noche (prefers-color-scheme), con y sin «reducir movimiento». Las animaciones de la calle se congelan como lo hace Diseño (chk_carro.py):
document.getAnimations() con animationName que empieza con «bz», pause() y currentTime = espera + t (espera_s de pruebas/v772/piezas-app.json,
los datos de Diseño: 4 s). t = 5,1 s (el del spec), y también 2,0 y 3,0 s (el carro más adentro de la pantalla).
«Se ve» = opacidad efectiva (el producto de la opacidad del carro y de todo lo que lo contiene; display none = 0) de 0,99 o más, visibility
visible, y su caja cruza la pantalla y la escena en 20 px de ancho o más. «No se ve» = opacidad efectiva de 0,01 o menos, o sin caja en la
pantalla, o no hay carro.
  · ok_*_noche_se_ve_el_de_noche   de noche, el carro de .bz-capa.bz-noche se ve, sus imágenes cargan
  · ok_*_noche_piezas_noche        cuerpo y ruedas del carro de noche son las «-noche»; las salpicadas de la capa de noche, también
  · ok_*_noche_luz_screen          dentro del carro de noche está barrio-carro-luz-noche.png con mix-blend-mode screen (en la imagen o en su caja)
  · ok_*_noche_no_se_ve_el_de_dia  de noche, el carro de .bz-capa.bz-dia no se ve
  · ok_*_dia_*                     de día, al revés
  · ok_*_quieto_ninguno            con «reducir movimiento», ninguno se ve, de día ni de noche (en los tres momentos)
  · ok_piezas_iguales_a_diseno     las 8 piezas de app/stk son iguales byte por byte a las de Diseño
                                   (git show b95eba4a:docs/investigacion/2026-11-04/carro-noche/piezas/<nombre>)
  · ok_piezas_en_el_service_worker las 8 están nombradas en app/sw.js
  · ok_control_*                   es la bienvenida; el tema es el pedido; de día el carro de día se ve (como en la v7.98); el paquete de Diseño se lee
Uso: python v799/ay.py ../app
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (esperar, ok, correr_uno, FUENTE)  # noqa: E402
from _v790 import base_de, vigilar  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
CARPETA = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
PIEZAS = [f'barrio-carro-{n}-noche.png' for n in ('cuerpo', 'luz', 'rueda-del', 'rueda-tras', 'salpica-1', 'salpica-2', 'salpica-3', 'salpica-4')]
DISENO = 'b95eba4a'
RUTA_DISENO = 'docs/investigacion/2026-11-04/carro-noche/piezas/'
ESPERA_MS = json.load(open(os.path.join(AQUI, '..', 'v772', 'piezas-app.json'), encoding='utf-8'))['carro']['espera_s'] * 1000
MOMENTOS = [5.1, 2.0, 3.0]
TAMANOS = [(440, 956), (390, 844), (320, 568)]

MIDE = """(ms)=>{document.getAnimations().filter(a=>String(a.animationName||'').startsWith('bz')).forEach(a=>{a.pause();a.currentTime=ms});
  const op=e=>{let o=1;while(e&&e.nodeType===1){const q=getComputedStyle(e);if(q.display==='none')return 0;o*=+q.opacity;e=e.parentElement}return o};
  const esc=document.querySelector('#view .bz-escena');const er=esc?esc.getBoundingClientRect():null;
  const cruza=r=>!!er&&Math.min(r.right,innerWidth,er.right)-Math.max(r.left,0,er.left)>=20&&Math.min(r.bottom,innerHeight,er.bottom)-Math.max(r.top,0,er.top)>=5;
  const carro=sel=>{const c=document.querySelector(sel);if(!c)return null;const r=c.getBoundingClientRect();
    const imgs=[...c.querySelectorAll('img')];
    return {op:Math.round(op(c)*1000)/1000,vis:getComputedStyle(c).visibility,cruza:cruza(r),rect:[r.left,r.top,r.right,r.bottom].map(Math.round),
      imgs:imgs.map(i=>(i.getAttribute('src')||'').split('/').pop()),cargan:imgs.every(i=>i.complete&&i.naturalWidth>0),
      luz:imgs.filter(i=>/barrio-carro-luz-noche\\.png$/.test(i.getAttribute('src')||'')).map(i=>[getComputedStyle(i).mixBlendMode,getComputedStyle(i.parentElement).mixBlendMode]),
      luz_primer_hijo:!!(c.firstElementChild&&c.firstElementChild.querySelector&&c.firstElementChild.querySelector('img[src$="barrio-carro-luz-noche.png"]'))}};
  const salp=sel=>[...document.querySelectorAll(sel)].map(i=>(i.getAttribute('src')||'').split('/').pop());
  return {onb:typeof onb==='function'?onb():null,paso:typeof onbStep!=='undefined'?onbStep:null,oscuro:typeof isDark==='function'?isDark():null,escena:!!esc,
    dia:carro('#view .bz-capa.bz-dia .bz-carro'),noche:carro('#view .bz-capa.bz-noche .bz-carro'),
    salpica_dia:salp('#view .bz-capa.bz-dia .bz-salpica img'),salpica_noche:salp('#view .bz-capa.bz-noche .bz-salpica img')}}"""


def se_ve(c):
    return bool(c) and c['op'] >= 0.99 and c['vis'] == 'visible' and c['cruza'] and c['cargan']


def no_se_ve(c):
    return (not c) or c['op'] <= 0.01 or not c['cruza'] or c['vis'] != 'visible'


def piezas_noche(c, salp):
    if not c:
        return False
    cuerpo = [i for i in c['imgs'] if 'cuerpo' in i or 'rueda' in i]
    return (len(cuerpo) >= 3 and all(i.endswith('-noche.png') for i in cuerpo) and bool(salp) and all(i.endswith('-noche.png') for i in salp))


async def caso(b):
    R = {'errores': []}
    base = base_de(None)
    for W, H in TAMANOS:
        for tema in ('dark', 'light'):
            for mov in ('no-preference', 'reduce'):
                k = f'{W}_{"noche" if tema == "dark" else "dia"}_{"quieto" if mov == "reduce" else "mueve"}'
                ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', service_workers='block',
                                          reduced_motion=mov, color_scheme=tema)
                pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                try:
                    await pg.goto(base + '/index.html'); await esperar(pg, 2500)
                    for t in MOMENTOS:
                        kt = f'{k}_{t}s'
                        m = await pg.evaluate(MIDE, ESPERA_MS + t * 1000); await esperar(pg, 120)
                        m = await pg.evaluate(MIDE, ESPERA_MS + t * 1000)
                        ok(R, f'control_{kt}_bienvenida', m['onb'] and m['paso'] == 0 and m['escena'] and m['oscuro'] == (tema == 'dark'), m)
                        info = {'dia': m['dia'], 'noche': m['noche']}
                        if mov == 'reduce':
                            ok(R, f'{kt}_quieto_ninguno', no_se_ve(m['dia']) and no_se_ve(m['noche']), info)
                        elif tema == 'dark':
                            ok(R, f'{kt}_noche_se_ve_el_de_noche', se_ve(m['noche']), info)
                            ok(R, f'{kt}_noche_piezas_noche', piezas_noche(m['noche'], m['salpica_noche']), {'carro': m['noche'] and m['noche']['imgs'], 'salpica': m['salpica_noche']})
                            ok(R, f'{kt}_noche_luz_screen', bool(m['noche']) and any('screen' in x for x in m['noche']['luz']), m['noche'] and m['noche']['luz'])
                            ok(R, f'{kt}_noche_no_se_ve_el_de_dia', no_se_ve(m['dia']), info)
                            if m['noche']:
                                R[f'info_{kt}_luz_primer_hijo'] = m['noche']['luz_primer_hijo']
                        else:
                            ok(R, f'control_{kt}_dia_se_ve_el_de_dia', se_ve(m['dia']) and not any(i.endswith('-noche.png') for i in m['dia']['imgs'] + m['salpica_dia']), info)
                            ok(R, f'{kt}_dia_no_se_ve_el_de_noche', no_se_ve(m['noche']), info)
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    # las 8 piezas: iguales a las de Diseño y en la lista del service worker
    distintas, leidas = [], 0
    for n in PIEZAS:
        r = subprocess.run(['git', '-C', REPO, 'show', f'{DISENO}:{RUTA_DISENO}{n}'], capture_output=True)
        if r.returncode == 0 and r.stdout:
            leidas += 1
        p = os.path.join(CARPETA, 'stk', n)
        if r.returncode != 0 or not os.path.isfile(p) or open(p, 'rb').read() != r.stdout:
            distintas.append(n)
    ok(R, 'control_paquete_de_diseno_se_lee', leidas == 8, leidas)
    ok(R, 'piezas_iguales_a_diseno', not distintas, distintas)
    sw = open(os.path.join(CARPETA, 'sw.js'), encoding='utf-8').read() if os.path.isfile(os.path.join(CARPETA, 'sw.js')) else ''
    ok(R, 'piezas_en_el_service_worker', all(n in sw for n in PIEZAS), [n for n in PIEZAS if n not in sw])
    return R


if __name__ == '__main__':
    correr_uno('ay', caso)
