"""k3-dona · spec 6r.3: la dona de «Debés en total» más gruesa (Wilmer, 26 oct, 09:38:00Z: «quiero que el gráfico de dona sea mas grueso»).

Qué mide, con los datos de ejemplo «base» y «cards» (Ajustes › Datos de ejemplo), en la hoja «Debés en total», a 320×568, 340×640, 390×844 y
440×956 de día, a 440×956 de noche y a 320×568 y 390×844 en inglés:
  - el grosor que se ve: cada pedazo (.ring-seg) tiene el stroke-width de la regla del spec 6r.3 (grosor(): 36, salvo que el hueco del centro
    quede con menos de 72 px de radio; nunca menos que los 24 de antes: 36 a 360 px o más, 27 a 340, 24 a 320) y el dibujo va a escala 1
    (getScreenCTM), así que en la pantalla mide eso (±0,5); antes, 24 en todos los anchos;
  - el borde de afuera no cambia (radio + grosor/2 = D/2, el mismo que en la v7.66.1: el aro crece hacia adentro), y el aro entra entero en la
    pantalla (nada cortado a la izquierda ni a la derecha);
  - el número del centro no choca con el anillo: con el total y con cada pedazo tocado (ringPick), cada renglón del centro (#ringC text) queda
    entero dentro del hueco: la esquina más lejana de la caja del renglón (la caja de la letra, más grande que el dibujo de la letra) no pasa
    el radio de adentro (radio − grosor/2); a 360 px o más, con 4 px de aire o más;
  - los % de afuera no caen sobre el aro (el punto de cada .ring-lab más cercano al centro queda a 2 px o menos del radio de afuera, como en la v7.66.1:
    con «cards» el punto de color del tercer % ya tocaba el borde por 0,8 px; eso no cambia porque el borde de afuera no cambia);
  - control: si el mismo aro dejara solo 30 px de radio adentro, la medida del centro choca (así «no choca» mide algo).
Con la v7.66.1 (19f379c) falla: el grosor es 24 a 340, 390 y 440.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402



def grosor(D):
    """Spec 6r.3: 36, salvo que el hueco del centro quede con menos de 72 px de radio; nunca menos de 24."""
    return max(24, min(36, int(D / 2 - 72)))

MIDE_JS = r"""(extra)=>{const svg=document.querySelector('#sheet svg.ring');if(!svg)return null;const segs=[...svg.querySelectorAll('.ring-seg')];
 const c0=segs[0],m=svg.getScreenCTM(),sw=+c0.getAttribute('stroke-width')+(extra||0),R=+c0.getAttribute('r'),cx=+c0.getAttribute('cx'),cy=+c0.getAttribute('cy');
 const sr=svg.getBoundingClientRect(),X=sr.left+cx*m.a,Y=sr.top+cy*m.d,ri=(R-sw/2)*m.a,ro=(R+sw/2)*m.a;
 const textos=[...svg.querySelectorAll('#ringC text')].map(e=>{const q=e.getBoundingClientRect();const dx=Math.max(Math.abs(q.left-X),Math.abs(q.right-X)),dy=Math.max(Math.abs(q.top-Y),Math.abs(q.bottom-Y));
   return {t:e.textContent,lejos:Math.round(Math.hypot(dx,dy)*10)/10,ancho:Math.round(q.width)}});
 const labs=[...svg.querySelectorAll('.ring-lab')].map(g=>{const q=g.getBoundingClientRect();const nx=Math.max(q.left,Math.min(X,q.right)),ny=Math.max(q.top,Math.min(Y,q.bottom));return Math.round(Math.hypot(nx-X,ny-Y)*10)/10});
 return {sws:segs.map(s=>+s.getAttribute('stroke-width')),escala:[m.a,m.d],en_pantalla:Math.round(+c0.getAttribute('stroke-width')*m.a*10)/10,R,ri:Math.round(ri*10)/10,ro:Math.round(ro*10)/10,
   D:+svg.getAttribute('width')>0?Math.round((R+(+c0.getAttribute('stroke-width'))/2)*2):null,svg:[Math.round(sr.left),Math.round(sr.right)],
   aro:[Math.round((X-ro)*10)/10,Math.round((X+ro)*10)/10],vw:innerWidth,textos,labs,n:RING?RING.parts.length:0}}"""


def d_esperado(W):
    """El diámetro de afuera de la v7.66.1 (spec 6m.5 b): W = max(240, min(ancho, 560) − 46); D = round(min(W·0,72, W − 96))."""
    w = max(240, min(W, 560) - 46)
    return round(min(w * .72, w - 96))


async def caso(nueva):
    R = {}
    combos = [(320, 568, 'es', 'light'), (340, 640, 'es', 'light'), (390, 844, 'es', 'light'), (440, 956, 'es', 'light'), (440, 956, 'es', 'dark'),
              (320, 568, 'en', 'light'), (390, 844, 'en', 'light')]
    for W, H, lang, tema in combos:
        for demo in ('base', 'cards'):
            k = f'{demo}_{W}x{H}_{lang}_{tema}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
            await pg.evaluate("(d)=>{loadDemo(d);S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,progress2:1,money:1,pro:1};save(true);tab='debts';render()}", demo)
            await esperar(pg, 700)
            await pg.evaluate("()=>shTotal()"); await esperar(pg, 1700)
            m = await pg.evaluate(MIDE_JS, 0)
            if not m:
                R[f'ok_{k}_hay_dona'] = False; R[f'errores_{k}'] = errs; await ctx.close(); continue
            estados = {'total': m}
            for i in range(m['n']):
                await pg.evaluate("(i)=>ringPick(i)", i); await esperar(pg, 250)
                estados[f'pedazo{i}'] = await pg.evaluate(MIDE_JS, 0)
            await pg.evaluate("()=>ringPick(null)"); await esperar(pg, 200)
            peor = min(e['ri'] - max(x['lejos'] for x in e['textos']) for e in estados.values())
            R[f'info_{k}'] = {'grosor': m['sws'][0], 'en_pantalla': m['en_pantalla'], 'radio_adentro': m['ri'], 'radio_afuera': m['ro'], 'aro': m['aro'], 'vw': m['vw'],
                              'aire_minimo_centro': round(peor, 1), 'labs_distancia': m['labs'],
                              'centro': {s: [x['t'] for x in e['textos']] for s, e in estados.items()}}
            G = grosor(d_esperado(W))
            R[f'info_{k}']['grosor_esperado'] = G
            R[f'ok_{k}_grosor_{G}'] = all(s == G for s in m['sws'])
            R[f'ok_{k}_en_pantalla_{G}_px'] = abs(m['en_pantalla'] - G) <= .5 and abs(m['escala'][0] - 1) < .01
            R[f'ok_{k}_borde_de_afuera_igual'] = abs(m['ro'] * 2 - d_esperado(W)) <= 1
            R[f'ok_{k}_entra_en_la_pantalla'] = m['aro'][0] >= 0 and m['aro'][1] <= m['vw'] and m['svg'][0] >= 0 and m['svg'][1] <= m['vw']
            R[f'ok_{k}_el_centro_no_choca'] = peor >= (4 if W >= 360 else 0)
            R[f'ok_{k}_los_porcentajes_fuera_del_aro'] = all(x >= m['ro'] - 2 for x in m['labs'])
            c = await pg.evaluate(MIDE_JS, 2 * (m['R'] - 30) - m['sws'][0])
            R[f'ok_control_{k}_con_30_adentro_choca'] = c['ri'] - max(x['lejos'] for x in c['textos']) < 0
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k3-dona', caso)
