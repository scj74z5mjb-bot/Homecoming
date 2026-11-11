"""q12 · 6m.4 b y 6m.6 a (LENGUAJE 17): «Debés en total» lleva el reloj de arena en franja y el texto se lee sobre el arte (4,5:1 o más).

Qué mide en Deudas (390, 320, 375 y 440×956; de día y de noche; español, y a 390 en inglés):
  - franja: en la tarjeta de «Debés en total» (eb_total) hay un dibujo (img, svg, picture, canvas o fondo con imagen) que mide el 80 % o más
    del ancho de la tarjeta, empieza a 25 px o menos de su borde de arriba y empieza antes que el primer texto (arte arriba, dentro de la tarjeta);
  - contraste: cada texto de la tarjeta (el rótulo, el monto, debts_hero y «Ver deuda por deuda») contra lo que tiene detrás, medido en la
    captura: se esconden las letras (color transparente), se fotografía la tarjeta y, en la caja de cada texto (1 px hacia adentro), se toma
    el píxel que da menos contraste con el color de la letra. Tiene que dar 4,5:1 o más.
  - el monto, debts_hero y tot_open siguen (6m.4 b: «como hoy»).
v7.114 · spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z: «si no definitivo m5 SIN imagenes»): se quita el dibujo de «Debés en total» en Deudas. La
franja de 6m.4 b ya no existe: se pide que la tarjeta NO tenga dibujo (con la v7.113 falla: el reloj de arena está en franja). El contraste y los
textos se siguen midiendo igual. Que el rótulo quede a 22 px del borde lo mide v7114/mtest.py (m51_hoy_deudas).
Control: la tarjeta se encuentra y tiene al menos tres textos medidos; el monto es el total del modelo (₡1,360,000).
Con la v7.63 falla la franja (el reloj va chico arriba a la derecha, 96 × 72); el contraste ya se cumple (el arte no está detrás del texto).

Supuestos (el spec no los fija): el arte es el dibujo más grande de la tarjeta; «4,5:1» se mide en el peor píxel (el velo tiene que ser lleno
donde hay texto). El «›» de la fila cuenta como texto de la fila.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image  # noqa: E402
from _v764 import EST, a_pestana, contraste, esperar, js, money, solo_este, t  # noqa: E402

FRANJA_JS = r"""
const [eb]=arg;const e=busca(view(),eb,'igual')[0];if(!e)return null;const c=tarjetaDe(e);if(!c)return {tarjeta:false};
c.scrollIntoView({block:'start'});window.scrollBy(0,-60);const cr=c.getBoundingClientRect();
const arts=[...c.querySelectorAll('img,svg,picture,canvas,*')].filter(x=>vis(x)&&(x.matches('img,svg,picture,canvas')||/url\(/.test(getComputedStyle(x).backgroundImage))&&!x.closest('button')).map(x=>({x,r:x.getBoundingClientRect()})).filter(o=>o.r.width>=30&&o.r.height>=20).sort((a,b)=>b.r.width*b.r.height-a.r.width*a.r.height);
const textos=[...c.querySelectorAll('*')].filter(x=>vis(x)&&[...x.childNodes].some(k=>k.nodeType===3&&n(k.textContent))).map(x=>{const rg=document.createRange();rg.selectNodeContents(x);const r=rg.getBoundingClientRect();return {t:n(x.textContent).slice(0,40),r:[r.left,r.top,r.right,r.bottom],color:getComputedStyle(x).color}});
const a0=arts[0];const corta=getComputedStyle(c).overflow!=='visible';const a=a0&&(corta?{x:a0.x,r:{left:Math.max(a0.r.left,cr.left),top:Math.max(a0.r.top,cr.top),right:Math.min(a0.r.right,cr.right),bottom:Math.min(a0.r.bottom,cr.bottom)}}:a0);if(a)a.r.width=a.r.right-a.r.left;const top0=Math.min(...textos.map(x=>x.r[1]));
return {tarjeta:true,rect:[cr.left,cr.top,cr.right,cr.bottom],arte:a?[a.r.left,a.r.top,a.r.right,a.r.bottom]:null,textos,
  franja:!!a&&a.r.width>=0.75*cr.width&&a.r.top-cr.top<=25&&a.r.top<top0&&a.r.left>=cr.left-1&&a.r.right<=cr.right+1}"""


async def medir_franja(pg, clave):
    return await pg.evaluate(js(FRANJA_JS), [await t(pg, clave)])


async def peor_contraste(pg, d):
    """Esconde las letras de la tarjeta, la fotografía y devuelve [(texto, peor contraste)]."""
    await pg.evaluate("""(r)=>{const c=document.elementFromPoint((r[0]+r[2])/2,r[1]+2);let x=c;while(x&&x!==document.body){const q=getComputedStyle(x);if(parseFloat(q.borderTopLeftRadius)>=6&&x.getBoundingClientRect().width>=0.6*innerWidth)break;x=x.parentElement}
      const st=document.createElement('style');st.id='q12';st.textContent='*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;caret-color:transparent!important}';document.head.appendChild(st)}""", d['rect'])
    await esperar(pg, 150)
    png = await pg.screenshot()
    await pg.evaluate("()=>{const s=document.getElementById('q12');if(s)s.remove()}")
    img = Image.open(io.BytesIO(png)).convert('RGB')
    esc = img.width / (await pg.evaluate("()=>innerWidth"))
    out = []
    for x in d['textos']:
        l, tp, r, b = [v * esc for v in x['r']]
        l, tp, r, b = int(l) + 1, int(tp) + 1, int(r) - 1, int(b) - 1
        if r <= l or b <= tp or tp < 0 or b > img.height:
            continue
        peor = None
        for (pr, pgv, pb) in set(img.crop((l, tp, r, b)).getdata()):
            c = contraste(x['color'], f'rgb({pr},{pgv},{pb})')
            if c is not None and (peor is None or c < peor):
                peor = c
        out.append([x['t'], peor])
    return out


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568), (375, 667), (440, 956)):
        for tema in ('light', 'dark'):
            for lang in (('es', 'en') if W == 390 else ('es',)):
                k = f'{W}_{lang}_{tema}'
                ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
                await a_pestana(pg, 'debts')
                d = await medir_franja(pg, 'eb_total')
                R[f'info_{k}'] = d and {x: d.get(x) for x in ('rect', 'arte', 'franja')}
                R[f'ok_control_{k}_tarjeta'] = bool(d and d.get('tarjeta'))
                if d and d.get('tarjeta'):
                    R[f'ok_{k}_sin_dibujo'] = d['arte'] is None and not d['franja']   # v7.114 · spec 6bq.5b 6 (antes: ok_*_reloj_en_franja)
                    txt = ' '.join(x['t'] for x in d['textos'])
                    R[f'ok_{k}_monto_hero_y_ver'] = money(1360000) in txt and (await t(pg, 'debts_hero', count=3)) in txt and (await t(pg, 'tot_open')) in txt
                    c = await peor_contraste(pg, d)
                    R[f'info_{k}_contraste'] = c
                    R[f'ok_control_{k}_tres_textos_medidos'] = len([x for x in c if x[1] is not None]) >= 3
                    R[f'ok_{k}_contraste_4_5'] = bool(c) and all(x[1] is not None and x[1] >= 4.5 for x in c)
                R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q12', caso)
