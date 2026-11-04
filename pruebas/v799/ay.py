"""v799/ay.py · spec 6ay: el carro pasa también de noche, con los focos (P101).

Desde el texto de 6ay (sin leer el código nuevo; al día con e2f8e539: la luz en su propio espejo, .bz-espejo.bz-luz-e, con mix-blend-mode screen).
Página nueva, sin datos (la bienvenida), a 440 × 956, 390 × 844 y 320 × 568, de día y de noche (prefers-color-scheme), con y sin «reducir
movimiento». Las animaciones de la calle se congelan como lo hace Diseño (chk_carro.py): document.getAnimations() con animationName que
empieza con «bz», pause() y currentTime = 6000 y 7000 ms (6ay: «por ejemplo a los 6 y 7 s de abrir»; la pasada empieza a los 4 s, espera_s de
pruebas/v772/piezas-app.json, así que es el segundo 2 y 3 de la pasada).
«Se ve» = opacidad efectiva (el producto de la opacidad del elemento y de todo lo que lo contiene; display none = 0) de 0,99 o más, visibility
visible, y su caja cruza la pantalla y la escena en 20 px de ancho o más. «No se ve» = opacidad efectiva de 0,01 o menos, o sin caja en la
pantalla, o no está.
  · ok_*_noche_se_ve_el_de_noche   de noche, el carro de la capa de noche (.bz-capa.bz-noche .bz-espejo:not(.bz-luz-e) .bz-carro) se ve, y sus imágenes cargan
  · ok_*_noche_piezas_noche        cuerpo y ruedas del carro de noche son las «-noche»; las salpicadas de la capa de noche, también
  · ok_*_noche_luz_screen          .bz-espejo.bz-luz-e (en la capa de noche) trae barrio-carro-luz-noche.png, se ve, tiene mix-blend-mode screen,
                                   y su .bz-carro se ve y está donde está el carro de noche (± 2 px: «el mismo movimiento»; el espejo
                                   mide toda la escena, por eso lo que se ve o no se mide en su .bz-carro)
  · ok_*_noche_no_se_ve_el_de_dia  de noche, el carro de .bz-capa.bz-dia no se ve
  · ok_*_dia_*                     de día, al revés (ni el carro de noche ni la luz se ven)
  · ok_*_quieto_ninguno            con «reducir movimiento», ninguno se ve (ni la luz), de día ni de noche
  · ok_luz_mezcla_con_la_calle     LA FOTO (hallazgo del revisor: leer el estilo no falla si la mezcla queda aislada): de noche, a 440 × 956,
                                   congelado a 5300 ms (1,3 s de la pasada, el haz sobre el hueco), foto de la página tal cual y otra con
                                   mix-blend-mode normal en todo lo que en la capa de noche tiene screen. Tienen que diferir (más de 8 en algún
                                   canal) en 1800 píxeles de foto o más, que son los «unos 450 px de la calle» que dice 6ay (la foto va a 2 píxeles
                                   por px). Si nada tiene screen, falla. Medido el 4 nov: con la luz en su espejo (e2f8e539) 12,644; con la luz
                                   dentro del carro (ebe2e1a7) 739, todos en una franja de la parte de abajo del carro (no 0, como dice 6ay).
  · ok_piezas_iguales_a_diseno     las 8 piezas de app/stk son iguales byte por byte a las de Diseño
                                   (git show b95eba4a:docs/investigacion/2026-11-04/carro-noche/piezas/<nombre>)
  · ok_piezas_en_el_service_worker las 8 están nombradas en app/sw.js
  · ok_control_*                   es la bienvenida; el tema es el pedido; de día el carro de día se ve (como en la v7.98); el paquete de Diseño
                                   se lee; la foto ve un cambio cuando se esconde la capa de noche entera (la comparación puede ver diferencias)
Uso: python v799/ay.py ../app
"""
import io, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v799 import (esperar, ok, correr_uno, FUENTE)  # noqa: E402
from _v790 import base_de, vigilar  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
CARPETA = os.path.dirname(os.path.abspath(FUENTE)) if FUENTE.endswith('.html') else os.path.abspath(FUENTE)
PIEZAS = [f'barrio-carro-{n}-noche.png' for n in ('cuerpo', 'luz', 'rueda-del', 'rueda-tras', 'salpica-1', 'salpica-2', 'salpica-3', 'salpica-4')]
DISENO = 'b95eba4a'
RUTA_DISENO = 'docs/investigacion/2026-11-04/carro-noche/piezas/'
MOMENTOS_MS = [6000, 7000]
FOTO_MS = 5300
FOTO_MIN = 450 * 4   # 6ay: «con la luz aparte, «screen» y «normal» difieren en unos 450 px de la calle» (px de CSS); la foto va a 2 píxeles por px
TAMANOS = [(440, 956), (390, 844), (320, 568)]
NOCHE = '#view .bz-capa.bz-noche'

CONGELA = """(ms)=>{document.getAnimations().filter(a=>String(a.animationName||'').startsWith('bz')).forEach(a=>{a.pause();a.currentTime=ms})}"""

MIDE = """(ms)=>{document.getAnimations().filter(a=>String(a.animationName||'').startsWith('bz')).forEach(a=>{a.pause();a.currentTime=ms});
  const op=e=>{let o=1;while(e&&e.nodeType===1){const q=getComputedStyle(e);if(q.display==='none')return 0;o*=+q.opacity;e=e.parentElement}return o};
  const esc=document.querySelector('#view .bz-escena');const er=esc?esc.getBoundingClientRect():null;
  const cruza=r=>!!er&&Math.min(r.right,innerWidth,er.right)-Math.max(r.left,0,er.left)>=20&&Math.min(r.bottom,innerHeight,er.bottom)-Math.max(r.top,0,er.top)>=5;
  const caja=c=>{if(!c)return null;const r=c.getBoundingClientRect();const imgs=[...c.querySelectorAll('img')];
    return {op:Math.round(op(c)*1000)/1000,vis:getComputedStyle(c).visibility,cruza:cruza(r),rect:[r.left,r.top,r.right,r.bottom].map(Math.round),
      imgs:imgs.map(i=>(i.getAttribute('src')||'').split('/').pop()),cargan:imgs.length>0&&imgs.every(i=>i.complete&&i.naturalWidth>0)}};
  const q=s=>document.querySelector(s);
  const le=q('%(N)s .bz-espejo.bz-luz-e');
  const luz=le?Object.assign(caja(le),{blend:getComputedStyle(le).mixBlendMode,carro:caja(le.querySelector('.bz-carro'))}):null;
  const salp=s=>[...document.querySelectorAll(s)].map(i=>(i.getAttribute('src')||'').split('/').pop());
  return {onb:typeof onb==='function'?onb():null,paso:typeof onbStep!=='undefined'?onbStep:null,oscuro:typeof isDark==='function'?isDark():null,escena:!!esc,
    dia:caja(q('#view .bz-capa.bz-dia .bz-carro')),noche:caja(q('%(N)s .bz-espejo:not(.bz-luz-e) .bz-carro')),luz,
    salpica_dia:salp('#view .bz-capa.bz-dia .bz-salpica img'),salpica_noche:salp('%(N)s .bz-espejo:not(.bz-luz-e) .bz-salpica img')}}""" % {'N': NOCHE}

# marca lo que en la capa de noche tiene «screen» y le pone «normal» (para la foto); sin argumento lo quita
SIN_SCREEN = """(poner)=>{let s=document.getElementById('__v799normal');if(!poner){if(s)s.remove();return 0}
  const m=[...document.querySelectorAll('%(N)s, %(N)s *')].filter(e=>getComputedStyle(e).mixBlendMode==='screen');
  m.forEach(e=>e.setAttribute('data-v799-screen',''));
  if(!s){s=document.createElement('style');s.id='__v799normal';document.head.appendChild(s)}
  s.textContent='[data-v799-screen]{mix-blend-mode:normal!important}';return m.length}""" % {'N': NOCHE}
SIN_NOCHE = """(poner)=>{let s=document.getElementById('__v799sinnoche');if(!poner){if(s)s.remove();return}
  if(!s){s=document.createElement('style');s.id='__v799sinnoche';document.head.appendChild(s)}s.textContent='%(N)s{visibility:hidden!important}'}""" % {'N': NOCHE}


def se_ve(c):
    return bool(c) and c['op'] >= 0.99 and c['vis'] == 'visible' and c['cruza'] and c['cargan']


def no_se_ve(c):
    return (not c) or c['op'] <= 0.01 or not c['cruza'] or c['vis'] != 'visible'


def piezas_noche(c, salp):
    if not c:
        return False
    cuerpo = [i for i in c['imgs'] if 'cuerpo' in i or 'rueda' in i]
    return len(cuerpo) >= 3 and all(i.endswith('-noche.png') for i in cuerpo) and bool(salp) and all(i.endswith('-noche.png') for i in salp)


def luz_bien(m):
    L, n = m['luz'], m['noche']
    if not L or not n or not L['carro']:
        return False
    junto = all(abs(a - b) <= 2 for a, b in zip(L['carro']['rect'], n['rect']))
    return L['blend'] == 'screen' and 'barrio-carro-luz-noche.png' in L['imgs'] and se_ve(L['carro']) and junto


def distintos(a, b, umbral=8, fuera=None, escala=2):
    """Píxeles que difieren en más de `umbral` en algún canal. fuera=[l,t,r,b] (px de CSS): no cuenta los de adentro de esa caja."""
    d = ImageChops.difference(Image.open(io.BytesIO(a)).convert('RGB'), Image.open(io.BytesIO(b)).convert('RGB'))
    W = d.size[0]; n = 0
    for i, p in enumerate(d.getdata()):
        if max(p) > umbral:
            if fuera:
                x, y = (i % W) / escala, (i // W) / escala
                if fuera[0] <= x <= fuera[2] and fuera[1] <= y <= fuera[3]:
                    continue
            n += 1
    return n


async def foto(b, R, base):
    """La mezcla se ve en la foto: con screen y con normal, la página tiene que cambiar."""
    ctx = await b.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=2, locale='es-CR', service_workers='block',
                              reduced_motion='no-preference', color_scheme='dark')
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    try:
        await pg.goto(base + '/index.html'); await esperar(pg, 2500)
        m = await pg.evaluate(MIDE, FOTO_MS); await esperar(pg, 300)
        caja = (m['noche'] or {}).get('rect')
        fuera = [caja[0] - 4, caja[1] - 4, caja[2] + 4, caja[3] + 4] if caja else None
        tal_cual = await pg.screenshot()
        n = await pg.evaluate(SIN_SCREEN, True); await esperar(pg, 300)
        normal = await pg.screenshot()
        await pg.evaluate(SIN_SCREEN, False); await esperar(pg, 300)
        otra = await pg.screenshot()
        await pg.evaluate(SIN_NOCHE, True); await esperar(pg, 300)
        sin_noche = await pg.screenshot()
        await pg.evaluate(SIN_NOCHE, False)
        d = distintos(tal_cual, normal, fuera=fuera); d_todo = distintos(tal_cual, normal)
        d_mismo = distintos(tal_cual, otra); d_noche = distintos(tal_cual, sin_noche, fuera=fuera)
        R['info_foto'] = {'con_screen': n, 'pixeles_distintos': d_todo, 'minimo': FOTO_MIN, 'afuera_de_la_caja_del_carro': d, 'caja_del_carro': caja,
                          'misma_foto_dos_veces': d_mismo, 'sin_la_capa_de_noche': d_noche, 'ms': FOTO_MS, 'umbral_canal': 8}
        ok(R, 'control_foto_estable', d_mismo == 0, d_mismo)
        ok(R, 'control_foto_ve_cambios', d_noche >= 1000, d_noche)
        ok(R, 'luz_mezcla_con_la_calle', n >= 1 and d_todo >= FOTO_MIN, R['info_foto'])
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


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
                    for ms in MOMENTOS_MS:
                        kt = f'{k}_{ms}ms'
                        m = await pg.evaluate(MIDE, ms); await esperar(pg, 120)
                        m = await pg.evaluate(MIDE, ms)
                        ok(R, f'control_{kt}_bienvenida', m['onb'] and m['paso'] == 0 and m['escena'] and m['oscuro'] == (tema == 'dark'), m)
                        info = {'dia': m['dia'], 'noche': m['noche'], 'luz': m['luz']}
                        if mov == 'reduce':
                            ok(R, f'{kt}_quieto_ninguno', no_se_ve(m['dia']) and no_se_ve(m['noche']) and no_se_ve(m['luz'] and m['luz']['carro']), info)
                        elif tema == 'dark':
                            ok(R, f'{kt}_noche_se_ve_el_de_noche', se_ve(m['noche']), info)
                            ok(R, f'{kt}_noche_piezas_noche', piezas_noche(m['noche'], m['salpica_noche']), {'carro': m['noche'] and m['noche']['imgs'], 'salpica': m['salpica_noche']})
                            ok(R, f'{kt}_noche_luz_screen', luz_bien(m), {'luz': m['luz'], 'carro_noche': m['noche'] and m['noche']['rect']})
                            ok(R, f'{kt}_noche_no_se_ve_el_de_dia', no_se_ve(m['dia']), info)
                        else:
                            ok(R, f'control_{kt}_dia_se_ve_el_de_dia', se_ve(m['dia']) and not any(i.endswith('-noche.png') for i in m['dia']['imgs'] + m['salpica_dia']), info)
                            ok(R, f'{kt}_dia_no_se_ve_el_de_noche', no_se_ve(m['noche']) and no_se_ve(m['luz'] and m['luz']['carro']), info)
                finally:
                    R['errores'] += errs[:3]
                    await ctx.close()
    await foto(b, R, base)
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
