# Lo que dice la maqueta Q, comprobado fila por fila de lo que eligió Wilmer (brief Q §2, medidas de §5). Cada comprobación trae su sabotaje (--romper): rompe justo lo que mide y TIENE que fallar.
# Reloj fijo lunes 5 oct 2026, 15:00; «Ejemplo del PRO» (lo que te queda ₡41,292; 19 días al pago; gastos: ₡35,000 Comida el 1, ₡8,000 Gustitos el 3, ₡12,000 sin grupo hoy; quincena ₡700,000 del 1 al 15).
# Sabotajes en caliente (sab/pre: vuelven a definir una función global con un pedazo cambiado) o con una copia del código cambiada (src: archivo _sab.html al lado de la app; se borra al terminar).
# Uso: python3 q-func.py [--romper] [--solo=nombre]
import sys, os, asyncio, json, re, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
SOLO = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
CK = []
APP = f'{SP}/maq-Q/app'
def ck(nom, modo='pro', W=390, tema='light', lang='es', qs='', sab=None, pre=None, css=None, src=None, multi=False, demo='pro', var=None):
    # var: lista de sabotajes (dict k='css'|'sab'|'src', c=el código, e=la etiqueta que tiene que traer el mensaje de error). Con --romper la comprobación corre una vez por sabotaje y cada uno tiene que fallar CON SU etiqueta (si falla por otra cosa, no cuenta)
    def deco(f): CK.append(dict(nom=nom, modo=modo, W=W, tema=tema, lang=lang, qs=qs, sab=sab, pre=pre, css=css, src=src, multi=multi, demo=demo, var=var, f=f)); return f
    return deco
async def txt(pg, sel): return await pg.evaluate("(s)=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' ').trim():null}", sel)
async def ev(pg, js, arg=None): return await pg.evaluate(js, arg) if arg is not None else await pg.evaluate(js)
async def esp(pg, ms=500): await pg.wait_for_timeout(ms)
async def hoja(pg): return await ev(pg, "(()=>{const s=document.getElementById('sheet');return s.classList.contains('open')?s.innerText.replace(/\\s+/g,' ').trim():null})()")
async def ajustes(pg): await ev(pg, "closeSheet(true);shSettings()"); await esp(pg, 900)
BASE = open(f'{SP}/maq-Q/index.sinwebp.html', encoding='utf-8').read()
def con_src(nom, viejo, nuevo):
    """copia del código con un pedazo cambiado (exactamente una vez) y la línea WEBP puesta como siempre; devuelve el nombre del archivo dentro de la app"""
    assert BASE.count(viejo) == 1, (nom, BASE.count(viejo), viejo[:60])
    L = BASE.replace(viejo, nuevo).split('\n'); w = open(f'{SP}/webp.line.txt', encoding='utf-8').read()[:-1]
    ia = [k for k, l in enumerate(L) if l.startswith('const ART={')][0]; L.insert(ia + 1, w)
    fn = f'_sab_{nom}.html'; open(f'{APP}/{fn}', 'w', encoding='utf-8').write('\n'.join(L)); return fn
# ======================================================================= PF1 C · la fila solo en Tu plata
@ck('pf1c-fila-solo-en-tu-plata', 'sin', sab="PFV.e='b';render(true)")
async def _(pg):
    r = await ev(pg, "(()=>{const e=document.querySelector('#view .pf-entry'),b=e&&e.querySelector('.door');return e?{dl:b.querySelector('.dl').textContent,val:((b.querySelector('.val')||{}).textContent||''),pro:(b.textContent.split('PRO').length-1),antes:e.nextElementSibling&&e.nextElementSibling.className,n:document.querySelectorAll('#view [data-action=pf-pro]').length}:null})()")
    if not r or r['dl'] != 'Anotá lo que gastás' or r['val'] != '' or r['pro'] != 1: return f'la fila de Tu plata (sin el PRO: la etiqueta dice «PRO» una sola vez y no hay otro «PRO» a la derecha, Q4 A): {r}'
    if 'e1-endrow' not in (r['antes'] or '') or r['n'] != 1: return f'tiene que quedar justo antes de «¿Cómo funciona esta pantalla?» y una sola vez: {r}'
    t = await txt(pg, '#view .e1-endrow')
    if t != '¿Cómo funciona esta pantalla? ›': return f'lo que sigue: {t!r}'
@ck('q4-pro-una-sola-vez-en-la-fila', 'sin', sab="(()=>{const o=window.pfPlataEntry;window.pfPlataEntry=function(){return o().replace('</button>','<span class=\\\"val\\\">PRO</span></button>')};render(true)})()")
async def _(pg):
    r = await ev(pg, "(()=>{const b=document.querySelector('#view .pf-entry .door');return b?{v:!!b.querySelector('.val'),pro:(b.textContent.split('PRO').length-1),t:b.textContent}:null})()")
    if not r or r['v'] or r['pro'] != 1: return f'sin el PRO la fila tiene que decir «PRO» una sola vez (la etiqueta): {r}'
@ck('pf1c-ajustes-sin-fila', 'sin', sab="PFV.e='a';render(true)")
async def _(pg):
    malos = []
    for aj in ('aj-2', 'aj-1'):
        for modo in ('sin', 'pro'):
            await ev(pg, "ppMode('%s');document.body.classList.%s('aj-2');closeSheet(true);setScr=null;shSettings()" % (modo, 'add' if aj == 'aj-2' else 'remove')); await esp(pg, 900)
            n = await ev(pg, "document.querySelectorAll('#view [data-action=pf-pro]').length"); h = await ev(pg, "!!document.querySelector('#view .set-scr, #view .set-sec')")
            if n or not h: malos.append((aj, modo, n, h))
    if malos: return f'Ajustes tiene que abrir sin ninguna fila del PRO: {malos}'
@ck('pf1c-flechita-347-a-390', 'sin', css='#view .pf-entry .door{padding-right:0!important}', multi=True)
async def _(b, o):
    malos = []; ctx, pg = await o()
    for W in (320, 347, 360, 375, 390):
        await pg.set_viewport_size({'width': W, 'height': 844}); await ev(pg, "render(true);window.scrollTo(0,0)"); await esp(pg, 500)
        r = await ev(pg, "(()=>{const f=document.querySelector('#view .pf-entry .chev').getBoundingClientRect().right,m=Math.max(...[...document.querySelectorAll('#view .mini .chev')].map(x=>x.getBoundingClientRect().right));return [Math.round(f),Math.round(m),innerWidth]})()")
        if abs(r[0] - (W - 43)) > 1 or abs(r[0] - r[1]) > 1: malos.append((W, r))
    if malos: return f'la flechita de la fila no termina donde las de las cajitas (W−43; a 390, 347): {malos}'
# ======================================================================= pf1b A · la etiqueta «PRO» hecha en código, con CONTORNO (13 oct, Wilmer: «Si intenta la opción 1»; 14 oct, 08:02 UTC, «D contorno»)
# Cambio del 14 oct: SIN relleno (toma el fondo de la tarjeta o de la hoja), letra --accent, aro de 2 px --accent por dentro, mismo radio, mismo tamaño (44 × 44 en la fila, 72 × 72 en la hoja) y mismo peso de letra. Q8 A: con el PRO prendido la fila no lleva etiqueta.
# Mide lo que calcula el navegador, no lo que dice el CSS: transparente, letra y aro == --accent (resuelto por el navegador), contraste >= 4.5 de la letra y del aro contra el fondo REAL que hay detrás (se sube por los padres juntando capas hasta una opaca), letra >= 14 px (20 en la hoja), la palabra cabe, sin imagen, día y noche, es y en.
# Cada sabotaje (var=) rompe una sola cosa y el mensaje de error de la comprobación tiene que traer la etiqueta de lo que se rompió: [tamaño], [relleno], [color-letra], [color-aro], [contraste], [letra], [aro], etc. (ver «variantes» en la corrida).
JS_ETIQ = """(sel)=>{const s=document.querySelector(sel);if(!s)return null;const a=s.getBoundingClientRect(),c=getComputedStyle(s);
 const rgba=x=>{const m=(x||'').match(/[\\d.]+/g)||[0,0,0,0];return {r:+m[0],g:+m[1],b:+m[2],a:m.length>3?+m[3]:1}};
 const tok=n=>{const i=document.createElement('i');i.style.cssText='position:absolute;visibility:hidden;color:var('+n+')';document.body.appendChild(i);const v=getComputedStyle(i).color;i.remove();return v};
 const lum=q=>{const m=[q.r,q.g,q.b].map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
 const cr=(p,q)=>{const x=lum(p),y=lum(q);return Math.round((Math.max(x,y)+.05)/(Math.min(x,y)+.05)*100)/100};
 let capas=[],e=s.parentElement,conImg=false;while(e){const g=getComputedStyle(e);if(g.backgroundImage!=='none')conImg=true;const q=rgba(g.backgroundColor);if(q.a>0){capas.push(q);if(q.a>=1)break}e=e.parentElement}
 let bg={r:255,g:255,b:255};for(let i=capas.length-1;i>=0;i--){const q=capas[i];bg={r:q.r*q.a+bg.r*(1-q.a),g:q.g*q.a+bg.g*(1-q.a),b:q.b*q.a+bg.b*(1-q.a)}}
 const col=rgba(c.color),sh=c.boxShadow||'',cm=sh.match(/rgba?\\([^)]*\\)/),aro=cm?rgba(cm[0]):null,nums=(sh.replace(/rgba?\\([^)]*\\)/,'').match(/-?[\\d.]+px/g)||[]).map(parseFloat),own=rgba(c.backgroundColor);
 return {w:Math.round(a.width*10)/10,h:Math.round(a.height*10)/10,transp:own.a===0&&c.backgroundImage==='none',propio:c.backgroundColor+' '+c.backgroundImage.slice(0,40),col:c.color,accent:tok('--accent'),aroCol:cm?cm[0]:'',aroNums:nums,aroInset:/inset/.test(sh),sh:sh,
  bgReal:'rgb('+[bg.r,bg.g,bg.b].map(Math.round).join(', ')+')',conImg:conImg,crLetra:cr(col,bg),crAro:aro?cr(aro,bg):0,fs:parseFloat(c.fontSize),t:s.textContent,borde:c.borderTopStyle,img:s.querySelectorAll('img,svg').length,
  cabe:s.scrollWidth<=s.clientWidth&&s.scrollHeight<=s.clientHeight,ah:s.getAttribute('aria-hidden'),rads:[c.borderTopLeftRadius,c.borderTopRightRadius,c.borderBottomRightRadius,c.borderBottomLeftRadius].map(parseFloat),op:c.opacity,vis:c.visibility,disp:c.display,
  n:document.querySelectorAll(sel).length,a:{l:a.left,r:a.right,t:a.top,b:a.bottom}}}"""
def mal_etiq(r, px, hid='true'):
    if not r: return ['[falta] no hay etiqueta']
    m = []
    if [r['w'], r['h']] != [px, px]: m.append(('[tamaño]', r['w'], r['h']))
    if not r['transp']: m.append(('[relleno] tiene que ir SIN relleno (transparente: toma el fondo de la tarjeta o de la hoja)', r['propio']))
    if r['col'] != r['accent']: m.append(('[color-letra] la letra tiene que ser --accent', r['col'], r['accent']))
    if r['aroCol'] != r['accent']: m.append(('[color-aro] el aro tiene que ser --accent', r['aroCol'], r['accent']))
    if r['conImg']: m.append(('[fondo] detrás hay una imagen o un degradado: el contraste no se puede medir', r['bgReal']))
    if r['crLetra'] < 4.5 or r['crAro'] < 4.5: m.append(('[contraste] letra y aro >= 4.5 contra el fondo real que hay detrás', r['crLetra'], r['crAro'], r['bgReal']))
    if r['fs'] < (14 if px == 44 else 20): m.append(('[letra]', r['fs']))
    if r['t'] != 'PRO': m.append(('[texto]', r['t']))
    if r['borde'] != 'none' or r['img']: m.append(('[punteada] punteada o con imagen', r['borde'], r['img']))
    if not r['cabe']: m.append('[cabe] la palabra no cabe (se corta)')
    if r['ah'] != (hid if hid == 'true' else None): m.append(('[aria-hidden] tiene que ser %s' % ('true (el título de al lado ya dice PRO)' if hid == 'true' else 'ninguno (la etiqueta es lo único que dice PRO)'), r['ah']))
    n = r['aroNums']
    if not r['aroInset'] or len(n) < 4 or n[:3] != [0, 0, 0] or not (1.5 <= n[3] <= 4): m.append(('[aro] falta el aro de 2 px por dentro (inset, sin desenfoque)', r['sh']))
    if min(r['rads']) < (8 if px == 44 else 14): m.append(('[esquinas rectas] las cuatro tienen que ser redondas', r['rads']))
    if max(r['rads']) > px * 0.4: m.append(('[esquinas de círculo] tiene que ser un rectángulo redondeado, no un círculo', r['rads']))
    if r['vis'] != 'visible' or r['disp'] == 'none': m.append(('[visible] no se ve', r['vis'], r['disp']))
    if r['op'] != '1': m.append(('[opacidad]', r['op']))
    return m
def V(c, e): return dict(k='css', c=c, e=e)
def VS(a, b, e): return dict(k='src', c=(a, b), e=e)
V44 = [V('.pf-seal-44{width:40px!important}', '[tamaño]'), V('.pf-seal-44{background:var(--apricot)!important}', '[relleno]'), V('.pf-seal-44{color:var(--text)!important}', '[color-letra]'),
       V('.pf-seal-44{box-shadow:inset 0 0 0 2px var(--text)!important}', '[color-aro]'), V('#view .pf-entry,#view .pf-entry .door{background:var(--accent)!important}', '[contraste]'), V('.pf-seal-44{font-size:12px!important}', '[letra]'),
       V('.pf-seal-44{box-shadow:none!important}', '[aro]'), V('.pf-seal-44{box-shadow:inset 0 0 0 1px var(--accent)!important}', '[aro]'), V('.pf-seal-44{border-radius:0!important}', '[esquinas rectas]'),
       V('.pf-seal-44{border-radius:22px!important}', '[esquinas de círculo]'), V('.pf-seal-44{opacity:.5!important}', '[opacidad]'), V('.pf-seal-44{border:2px dashed var(--accent)!important}', '[punteada]'),
       V('.pf-seal-44{letter-spacing:.6em!important}', '[cabe]'), V('.pf-seal-44{visibility:hidden!important}', '[visible]'), V('#view .pf-entry .pf-seal{order:5}', '[izquierda]'),
       VS('<span class="pf-seal pf-seal-44">', '<span class="pf-seal pf-seal-44" aria-hidden="true">', '[aria-hidden]')]
@ck('sello-etiqueta-en-la-fila-44', 'sin', var=V44)
async def _(pg):
    malos = []
    for W in (390, 360, 320):
        await pg.set_viewport_size({'width': W, 'height': 844})
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                await ev(pg, "S.theme='%s';S.lang='%s';save();applyTheme();render(true);window.scrollTo(0,0)" % (tema, lang)); await esp(pg, 600)
                r = await ev(pg, "(()=>{const f=%s;const x=f('#view .pf-entry .pf-seal'),l=document.querySelector('#view .pf-entry .dl').getBoundingClientRect();if(x)x.izq=x.a.r<=l.left;return x})()" % JS_ETIQ)
                m = mal_etiq(r, 44, 'ninguno')
                if r and not r.get('izq'): m = (m or []) + ['[izquierda] no está a la izquierda del texto']
                if r and r['n'] != 1: m = (m or []) + [('[cantidad] hay %d etiquetas en la pantalla' % r['n'])]
                if m: malos.append((W, tema, lang, m))
    await pg.set_viewport_size({'width': 390, 'height': 844})
    if malos: return f'la etiqueta de la fila (sin el PRO; a 390, 360 y 320; contorno --accent sin relleno, contra el fondo real): {malos}'
# Q8 A (Wilmer, 14 oct, 07:57 UTC, tarjeta dis-q-pro-repetido): con el PRO prendido la fila «Presupuesto PRO · Activo» NO lleva etiqueta; sin el PRO sí (es lo único que dice «PRO» en esa fila). 4 combinaciones día/noche × es/en, en las dos situaciones.
@ck('pro-prendido-la-fila-sin-etiqueta', 'sin', var=[
    dict(k='sab', c="(()=>{const o=window.pfPlataEntry;window.pfPlataEntry=function(){return o().replace('<span class=\"dl\">',pfSeal(44)+'<span class=\"dl\">')};render(true)})()", e='[pro-con-etiqueta]'),
    dict(k='sab', c="window.pfSeal=function(px){return px===44?'':'<div class=\"pf-seal pf-seal-72\" aria-hidden=\"true\">'+t('pf_tag')+'</div>'};render(true)", e='[sin-pro-sin-etiqueta]')])
async def _(pg):
    malos = []; n = 0
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            for modo in ('sin', 'pro'):
                await ev(pg, "S.theme='%s';S.lang='%s';save();applyTheme();ppMode('%s');closeSheet(true);setScr=null;tab='savings';render(true);window.scrollTo(0,0)" % (tema, lang, modo)); await esp(pg, 600)
                r = await ev(pg, "(()=>{const e=document.querySelector('#view .pf-entry'),d=e&&e.querySelector('.door');if(!d)return null;return {filas:document.querySelectorAll('#view .pf-entry').length,seal:e.querySelectorAll('.pf-seal').length,sealTodo:document.querySelectorAll('#view .pf-seal').length,img:e.querySelectorAll('img,svg').length,primero:d.firstElementChild.className,dl:d.querySelector('.dl').textContent,val:((d.querySelector('.val')||{}).textContent||''),pro:d.textContent.split('PRO').length-1,tt:t('pp_off_t'),ta:t('pf_active'),tr:t('pf_row'),body:document.body.className}})()")
                n += 1
                if not r: malos.append((tema, lang, modo, 'no hay fila')); continue
                if modo == 'pro':
                    if r['seal'] or r['sealTodo'] or r['img'] or 'dl' not in r['primero'] or r['dl'] != r['tt'] or r['val'] != r['ta'] or 'pp-on' not in r['body']:
                        malos.append((tema, lang, modo, '[pro-con-etiqueta] con el PRO prendido la fila no lleva etiqueta (ni imagen), el texto va primero', r))
                else:
                    if r['seal'] != 1 or 'pf-seal' not in r['primero'] or r['dl'] != r['tr'] or r['val'] != '' or 'pp-door' not in r['body']:
                        malos.append((tema, lang, modo, '[sin-pro-sin-etiqueta] sin el PRO la fila lleva la etiqueta primero y ningún valor a la derecha', r))
    if malos: return f'la fila de Tu plata con y sin el PRO ({n} combinaciones: día/noche × es/en × sin/con): {malos[:3]}'
V72 = [V('.pf-seal-72{margin:0!important}', '[centrada]'), V('.pf-seal-72{width:60px!important}', '[tamaño]'), V('.pf-seal-72{background:var(--apricot)!important}', '[relleno]'), V('.pf-seal-72{box-shadow:none!important}', '[aro]'),
       V('.pf-seal-72{font-size:1rem!important}', '[letra]'), V('#sheet{background:var(--accent)!important}', '[contraste]'), V('.pf-seal-72{border-radius:0!important}', '[esquinas rectas]'), V('.pf-seal-72{opacity:.15!important}', '[opacidad]'),
       VS('<div class="pf-seal pf-seal-72" aria-hidden="true">', '<div class="pf-seal pf-seal-72">', '[aria-hidden]')]
@ck('sello-etiqueta-en-la-hoja-72', 'sin', var=V72)
async def _(pg):
    malos = []
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            for modo in ('sin', 'pro'):
                await ev(pg, "S.theme='%s';S.lang='%s';save();applyTheme();ppMode('%s');closeSheet(true);tab='savings';render();shPro()" % (tema, lang, modo)); await esp(pg, 800)
                r = await ev(pg, "(()=>{const f=%s;const x=f('#sheet .pf-seal'),h=document.querySelector('#sheet h3').getBoundingClientRect(),sh=document.getElementById('sheet').getBoundingClientRect();if(x){x.c=Math.round((x.a.l+x.a.r)/2);x.sc=Math.round((sh.left+sh.right)/2);x.arriba=x.a.b<=h.top}return x})()" % JS_ETIQ)
                m = mal_etiq(r, 72)
                if r and (abs(r['c'] - r['sc']) > 1 or not r['arriba']): m = (m or []) + ['[centrada] no está centrada arriba del título']
                if r and r['n'] != 1: m = (m or []) + [('[cantidad] hay %d etiquetas' % r['n'])]
                if m: malos.append((tema, lang, modo, m))
    if malos: return f'la etiqueta de la hoja (contorno --accent sin relleno, contra el fondo real de la hoja): {malos}'
def pix_etiq(png, bg, ac, minW):
    """foto de la etiqueta a 2x, ahora «aro + letra sobre el fondo»: el aro (las filas 1 y 2 de los 4 px del borde, en el medio de cada lado), la letra (adentro, sin el aro) y el fondo de atrás (el real, el que midió el navegador); devuelve (tamaño, letra, aro, fondo, fallas)"""
    import io
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert('RGB'); W, H = im.size
    px = list(im.get_flattened_data()) if hasattr(im, 'get_flattened_data') else list(im.getdata()); at = lambda x, y: px[y * W + x]
    d = lambda p, q: sum(abs(p[k] - q[k]) for k in range(3))
    fondo = sum(1 for p in px if d(p, bg) < 40) / len(px)
    a = W // 11; dentro = [at(x, y) for y in range(a, H - a) for x in range(a, W - a)]; letra = sum(1 for p in dentro if d(p, ac) < 60) / len(dentro)
    # el aro mide 4 px a 2x; la foto sale redondeada hacia afuera (a veces una fila de más): en cada lado se cuentan, de las 6 primeras filas desde el borde, las que son casi todas del color del aro (en el medio del lado) y tienen que ser 3 o más
    def filas(f): return sum(1 for k in range(6) if sum(1 for p in f(k) if d(p, ac) < 60) >= 0.9 * len(f(k)))
    lados = [filas(lambda k: [at(x, k) for x in range(W // 3, 2 * W // 3)]), filas(lambda k: [at(x, H - 1 - k) for x in range(W // 3, 2 * W // 3)]),
             filas(lambda k: [at(k, y) for y in range(H // 3, 2 * H // 3)]), filas(lambda k: [at(W - 1 - k, y) for y in range(H // 3, 2 * H // 3)])]
    aro = min(lados)
    mal = []
    if W < minW: mal.append('[pix-tamaño]')
    if letra < 0.08: mal.append('[pix-letra]')
    if aro < 3: mal.append('[pix-aro]')
    if fondo < 0.45: mal.append('[pix-fondo]')
    return (W, H), round(letra, 3), aro, round(fondo, 3), mal
def rgbtxt(s):
    import re as _re
    return tuple(int(float(v)) for v in _re.findall(r'[\d.]+', s)[:3])
VP44 = [V('.pf-seal-44{color:var(--accent-soft)!important}', '[pix-letra]'), V('.pf-seal-44{box-shadow:none!important}', '[pix-aro]'), V('.pf-seal-44{background:var(--accent)!important}', '[pix-fondo]')]
@ck('sello-etiqueta-se-lee-en-pixeles', 'sin', multi=True, var=VP44)
async def _(b, o):
    # lo que se ve de verdad: foto de la etiqueta a 2x (la de la prueba; el iPhone es 3x y no se probó): el aro de --accent en los cuatro lados, la letra «PRO» de --accent adentro y el resto del color del fondo de atrás (sin relleno propio). Solo Chromium: no comprobado en iPhone
    malos = []
    for W in (390, 360):
        for tema in ('light', 'dark'):
            ctx, pg = await o(); await pg.set_viewport_size({'width': W, 'height': 844}); await ev(pg, "S.theme='%s';save();applyTheme();render(true);window.scrollTo(0,0)" % tema); await esp(pg, 700)
            q = await ev(pg, "(()=>{const f=%s;return f('#view .pf-entry .pf-seal')})()" % JS_ETIQ)
            el = await pg.query_selector('#view .pf-entry .pf-seal'); sz, l, a, f, mal = pix_etiq(await el.screenshot(), rgbtxt(q['bgReal']), rgbtxt(q['accent']), 80)
            if mal: malos.append((W, tema, sz, mal, 'letra %.2f' % l, 'filas de aro %d de 4 (mínimo 3)' % a, 'fondo %.2f' % f))
    if malos: return f'la etiqueta a 2x no se ve como «PRO» en contorno --accent sobre el fondo de atrás: {malos}'
VP72 = [V('.pf-seal-72{opacity:.15!important}', '[pix-letra]'), V('.pf-seal-72{box-shadow:none!important}', '[pix-aro]'), V('.pf-seal-72{background:var(--accent)!important}', '[pix-fondo]')]
@ck('sello-etiqueta-de-la-hoja-se-lee-en-pixeles', 'sin', multi=True, var=VP72)
async def _(b, o):
    malos = []
    for tema in ('light', 'dark'):
        ctx, pg = await o(); await ev(pg, "S.theme='%s';save();applyTheme();tab='savings';render();shPro()" % tema); await esp(pg, 900)
        q = await ev(pg, "(()=>{const f=%s;return f('#sheet .pf-seal')})()" % JS_ETIQ)
        el = await pg.query_selector('#sheet .pf-seal'); sz, l, a, f, mal = pix_etiq(await el.screenshot(), rgbtxt(q['bgReal']), rgbtxt(q['accent']), 130)
        if mal: malos.append((tema, sz, mal, 'letra %.2f' % l, 'filas de aro %d de 4 (mínimo 3)' % a, 'fondo %.2f' % f))
    if malos: return f'la etiqueta de la hoja a 2x no se ve como «PRO» en contorno --accent sobre el fondo de la hoja: {malos}'
@ck('q4-pro-de-la-derecha-tampoco-por-css', 'sin', css='#view .pf-entry .chev::before{content:"PRO "!important}')
async def _(pg):
    malos = []
    for modo in ('sin', 'pro'):
        await ev(pg, "ppMode('%s');closeSheet(true);render(true);window.scrollTo(0,0)" % modo); await esp(pg, 500)
        r = await ev(pg, "(()=>{const e=document.querySelector('#view .pf-entry');return [...e.querySelectorAll('*'),e].map(x=>['::before','::after'].map(p=>getComputedStyle(x,p).content).join('|')).filter(c=>c.toUpperCase().indexOf('PRO')>=0)})()")
        if r: malos.append((modo, r))
    if malos: return f'ningún «PRO» (en mayúscula o minúscula) puesto con CSS (::before o ::after) en la fila, con y sin el PRO: {malos}'
@ck('sello-solo-dos-lugares-y-un-solo-codigo', 'pro', sab="(()=>{const o=window.vToday;window.vToday=function(){return o()+pfSeal(44)};render(true)})()")
async def _(pg):
    malos = []
    for modo in ('pro', 'sin'):
        await ev(pg, "ppMode('%s')" % modo)
        for tb in ('today', 'debts', 'progress'):
            await ir(pg, tb, 700); n = await ev(pg, "document.querySelectorAll('#view .pf-seal').length")
            if n: malos.append((tb, modo, n))
    for modo in ('pro', 'sin'):
        await ev(pg, "ppMode('%s')" % modo); await ajustes(pg); n = await ev(pg, "document.querySelectorAll('#view .pf-seal').length")
        if n: malos.append(('ajustes', modo, n))
    src = await ev(pg, "[...document.scripts].map(s=>s.textContent).join('\\n')")
    k = src.count('class="pf-seal pf-seal-'); f = await ev(pg, "pfSeal.toString().split('class=\"pf-seal pf-seal-').length-1")
    if malos or k != 2 or f != 2: return f'el sello sale donde no toca {malos}; en el código {k} cajas, {f} dentro de pfSeal (tienen que ser 2 y 2: un solo lugar)'
# ======================================================================= PF1 C · la hoja y la puerta de «Lo básico»
# hallazgo 8 del revisor: con el PRO encendido a 320, «Apagar el PRO» pasa a dos renglones; los dos botones tienen que medir lo mismo (también de noche y en inglés)
@ck('pf1c-hoja-botones-misma-altura-320', 'pro', W=320, css='#sheet .pp-pair{align-items:end!important}')
async def _(pg):
    malos = []
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            await ev(pg, "S.theme='%s';S.lang='%s';save();applyTheme();closeSheet(true);shPro()" % (tema, lang)); await esp(pg, 700)
            h = await ev(pg, "[...document.querySelectorAll('#sheet .pp-pair .btn')].map(b=>Math.round(b.getBoundingClientRect().height))")
            if len(h) != 2 or h[0] != h[1]: malos.append((tema, lang, h))
    if malos: return f'los dos botones de la hoja del PRO miden distinto a 320: {malos}'
@ck('pf1c-hoja-dos-botones-iguales', 'sin', css='#sheet .pp-pair .btn:first-child{font-weight:800!important}')
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 700)
    r = await ev(pg, """()=>{const S=document.getElementById('sheet'),b=[...S.querySelectorAll('.pp-pair .btn')],cs=e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),c.fontWeight,c.fontSize,c.color,c.backgroundColor,c.borderTopColor,e.className,e.getAttribute('aria-pressed')]};
      const pr=S.querySelector('.pp-price');return {h:S.querySelector('h3').textContent,l:S.querySelectorAll('.pp-3l .body').length,p:pr&&pr.textContent,dash:pr&&getComputedStyle(pr).borderTopStyle,b:b.map(x=>x.textContent),cs:b.map(cs),foc:b.includes(document.activeElement)}}""")
    if r['h'] != 'Presupuesto PRO' or r['l'] != 3 or r['p'] != 'Precio en colones: por definir' or r['dash'] != 'dashed': return f'la hoja: {r}'
    if r['b'] != ['Activar el PRO', 'Ahora no']: return f'botones: {r["b"]}'
    if r['cs'][0] != r['cs'][1] or r['foc']: return f'los dos botones no son iguales o uno viene marcado: {r["cs"]} foco {r["foc"]}'
@ck('pf1c-activar-lo-prende-sin-cobrar-y-apagar', 'sin', sab="ppMode=function(){}")
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 600); await pg.click('#sheet [data-action=pp-see]'); await esp(pg, 900)
    on = await ev(pg, "document.body.classList.contains('pp-on')&&tab==='savings'")
    r = await ev(pg, "(()=>{const b=document.querySelector('#view .pf-entry .door');return [b.querySelector('.dl').textContent,((b.querySelector('.val')||{}).textContent||'')]})()")
    if not on or r != ['Presupuesto PRO', 'Activo']: return f'después de «Activar el PRO»: pp-on {on}, fila {r}'
    await ajustes(pg); a = await ev(pg, "document.querySelectorAll('#view [data-action=pf-pro]').length")
    if a: return f'Ajustes con el PRO tiene fila: {a}'
    await ir(pg, 'savings', 900); await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 600); h = await hoja(pg)
    if 'Apagar el PRO' not in (h or '') or 'Activar el PRO' in (h or ''): return f'la hoja con el PRO: {h!r}'
    await pg.click('#sheet [data-action=pf-off]'); await esp(pg, 600)
    d = await ev(pg, "document.body.classList.contains('pp-door')&&!document.body.classList.contains('pp-on')")
    if not d: return 'después de «Apagar el PRO» sigue encendido'
@ck('pf1c-ahora-no', 'sin', sab="closeSheet=function(){}")
async def _(pg):
    await pg.click('#view .pf-entry [data-action=pf-pro]'); await esp(pg, 600); await pg.click('#sheet [data-action=pp-no]'); await esp(pg, 600)
    r = await ev(pg, "({o:document.getElementById('sheet').classList.contains('open'),on:document.body.classList.contains('pp-on')})")
    if r['o'] or r['on']: return f'«Ahora no»: {r}'
@ck('pf1c-puerta-11b-abre-la-misma-hoja', 'sin', sab="PFV.e='p'")
async def _(pg):
    await ev(pg, "shEss()"); await esp(pg, 600); await pg.click('#sheet [data-action=pp-offer]'); await esp(pg, 600); h = await hoja(pg)
    if not h or 'Activar el PRO' not in h or not h.startswith('PRO Presupuesto PRO'): return f'la puerta de «Lo básico» no abre la misma hoja: {h!r}'
@ck('pf1c-la-o-sin-nada', 'o', sab="pfShown=()=>true;render(true)")
async def _(pg):
    p = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')"); await ajustes(pg); a = await ev(pg, "!!document.querySelector('#view [data-action=pf-pro]')")
    if p or a: return f'sin clase en <body> sale la entrada: Tu plata {p}, Ajustes {a}'
# ======================================================================= PF2 c A · pegar; cada gasto guarda de dónde vino
@ck('pf2-sin-gasto-de-hoy', 'pro', sab="PFV.w='p';PFV.t='p';render(true)")
async def _(pg):
    r = await ev(pg, "({amt:!!document.getElementById('ppAmt'),txt:/Gasto de hoy/.test(document.getElementById('view').innerText),paste:!!document.querySelector('#view [data-action=pf-paste]')})")
    if r['amt'] or r['txt'] or not r['paste']: return f'sigue «Gasto de hoy» o falta «Pegar lo del banco»: {r}'
@ck('src-pegado', 'pro', sab=sab('pfTake', ",src:'pegado'", ''))
async def _(pg):
    await ev(pg, "maqPegar(0)"); await esp(pg, 500); a = await ev(pg, "ppS().g.slice(-1)[0]")
    await ev(pg, "closeSheet(true);maqPegar(1)"); await esp(pg, 500); await pg.click("#sheet .pf-chips [data-v=com]"); await esp(pg, 400); b = await ev(pg, "ppS().g.slice(-1)[0]")
    if a.get('src') != 'pegado' or b.get('src') != 'pegado' or b.get('k') != 'com': return f'lo pegado no guarda de dónde vino (o lo pierde al cambiarle el grupo): {a} · {b}'
    t = await hoja(pg)
    if 'pegado' in (t or '').lower(): return f'«pegado» se ve en pantalla: {t!r}'
@ck('src-ejemplo', 'pro', pre=sab('maqProDemo', "src:'ejemplo'", ''))
async def _(pg):
    g = await ev(pg, "ppS().g.map(x=>[x.m,x.src])")
    if g != [['SUPER EL EJEMPLO', 'ejemplo'], ['SODA LA PRUEBA', 'ejemplo'], ['TIENDA INVENTADA', 'ejemplo']]: return f'el ejemplo del PRO: {g}'
    v = (await txt(pg, '#view') or '').lower().replace('super el ejemplo', '')
    if 'ejemplo' in v: return f'«ejemplo» (el src de los gastos) se ve en Tu plata: {v[:200]!r}'
@ck('src-ejemplo-no-se-ve', 'pro', sab="document.getElementById('view').insertAdjacentHTML('beforeend','<p>ejemplo</p>')")
async def _(pg):
    v = (await txt(pg, '#view') or '').lower().replace('super el ejemplo', '')
    if 'ejemplo' in v: return f'«ejemplo» (el src de los gastos) se ve en Tu plata: {v[-200:]!r}'
@ck('src-sobrevive-al-respaldo', 'pro', src=("restore", "S=restIn(normPlan(Object.assign(sample(),d)));", "S=restIn(normPlan(Object.assign(sample(),d)));if(S.pro&&S.pro.g)S.pro.g.forEach(x=>{delete x.src});"))
async def _(pg):
    await ev(pg, "maqPegar(0);closeSheet(true)"); await esp(pg, 500)
    antes = await ev(pg, "JSON.stringify(ppS().g)")
    await ev(pg, "window.__bk=null;const d0=downloadFile;downloadFile=function(n,t){window.__bk=t};const b=document.createElement('button');b.dataset.action='backup';document.body.appendChild(b);b.click();b.remove();downloadFile=d0;")
    bk = await ev(pg, "window.__bk")
    if not bk or '"src": "pegado"' not in bk or '"src": "ejemplo"' not in bk: return f'el respaldo no trae src: {str(bk)[:80]}'
    await ev(pg, "loadDemo('cards');save();render()"); await esp(pg, 300)
    if await ev(pg, "(ppS().g||[]).length"): return 'cargar otro ejemplo dejó gastos del PRO'
    await ev(pg, "restoreFromFile(new File([window.__bk],'r.json'))"); await esp(pg, 500); await pg.click('#confirmYes'); await esp(pg, 900)
    despues = await ev(pg, "JSON.stringify(ppS().g)")
    if despues != antes: return f'después de restaurar el respaldo los gastos no son los mismos:\n{antes}\n{despues}'
@ck('src-no-sale-en-el-respaldo-cifrado', 'pro', sab="SH_KEYS.push('pro')")
async def _(pg):
    r = await ev(pg, "({k:SH_KEYS.includes('pro'),s:Object.keys(shared()).includes('pro'),j:JSON.stringify(shared()).includes('SUPER EL EJEMPLO')})")
    if r['k'] or r['s'] or r['j']: return f'lo gastado viajaría en el respaldo cifrado: {r}'
@ck('src-no-sobrevive-a-borrar-todo-ni-a-otro-ejemplo', 'pro', src=("reset", "syncSave();clearTimeout(syncT);S=sample();S.lang=l;", "syncSave();clearTimeout(syncT);const _p=S.pro;S=sample();S.pro=_p;S.lang=l;"))
async def _(pg):
    await ev(pg, "loadDemo('small');save();render()"); await esp(pg, 300)
    if await ev(pg, "(ppS().g||[]).length"): return 'cargar un ejemplo dejó gastos del PRO'
    await ev(pg, "maqProDemo&&0;S.pro={g:[{id:'a',d:localISO(),a:5000,g:'q',k:'',m:'X',src:'pegado'}]};save();render()")
    await ev(pg, "const b=document.createElement('button');b.dataset.action='reset';document.body.appendChild(b);b.click();b.remove();"); await esp(pg, 400)
    await pg.click('#confirmYes'); await esp(pg, 1200)
    n = await ev(pg, "(ppS().g||[]).length")
    if n: return f'«Borrar todo» dejó {n} gastos del PRO'
# ======================================================================= PF2 a A · cuenta de una; PF2 b A · una línea
@ck('pf2a-cuenta-de-una', 'pro', sab="pfLast=()=>''")
async def _(pg):
    g0 = await ev(pg, "ppSums()"); await pg.click('#view [data-action=pf-paste]'); await esp(pg, 700)
    r = await ev(pg, """()=>{const S=document.getElementById('sheet');return {h:S.querySelector('h3').textContent,a:S.querySelector('.pf-amt').textContent,ch:[...S.querySelectorAll('.pf-chips .chip')].map(c=>c.textContent+(c.classList.contains('on')?'*':'')),
       hint:[...S.querySelectorAll('.hint')].map(x=>x.textContent).pop(),b:[...S.querySelectorAll('.pf-btns .btn')].map(x=>x.textContent),it:ppS().g.slice(-1)[0],p:(ppS().p||[]).length}}""")
    g1 = await ev(pg, "ppSums()")
    if r['h'] != 'SUPER EL EJEMPLO' or r['a'] != '₡6,450': return f'la hoja: {r["h"]} {r["a"]}'
    if r['ch'] != ['Comida*', 'Pasajes o gasolina', 'Recibos', 'Gustitos']: return f'grupos (el último de ese comercio, marcado): {r["ch"]}'
    if r['hint'] != 'Ya cuenta. Si no elegís un grupo, queda sin grupo.' or r['b'] != ['Quitar', 'Listo']: return f'texto o botones: {r["hint"]} {r["b"]}'
    if r['it'].get('k') != 'com' or r['it'].get('a') != 6450 or r['p']: return f'lo guardado: {r["it"]}'
    if g1['b'] != g0['b'] + 6450 or g1['n'] != g0['n'] + 1: return f'no cuenta de una: antes {g0}, después {g1}'
@ck('pf2a-comercio-nuevo-sin-grupo-cuenta', 'pro', sab="pfGB=()=>'b'")
async def _(pg):
    g0 = await ev(pg, "ppSums().G"); await ev(pg, "pfTake('Compra aprobada por ₡2,000.00 en COMERCIO NUEVO el 05/10/2026.')"); await esp(pg, 600)
    ch = await ev(pg, "[...document.querySelectorAll('#sheet .pf-chips .chip.on')].length"); it = await ev(pg, "ppS().g.slice(-1)[0]")
    await ev(pg, "closeSheet(true)"); await esp(pg, 300); g1 = await ev(pg, "ppSums().G"); t = await txt(pg, '#payOrder .pf-mes [data-action=pf-list]')
    if ch or it.get('k') != '': return f'un comercio nuevo no tiene que venir con grupo: {ch} {it}'
    if g1 != g0 + 2000: return f'«Sin grupo» tiene que contar en lo que te queda: G {g0} → {g1}'
    if t != 'Esta semana anotaste ₡14,000 2 sin grupo ›': return f'la línea: {t!r}'
@ck('pf2a-tocar-grupo-y-volver-a-tocar', 'pro', sab="pfSetK=function(){}")
async def _(pg):
    await ev(pg, "maqPegar(0)"); await esp(pg, 500); await pg.click("#sheet .pf-chips [data-v=gus]"); await esp(pg, 400)
    a = await ev(pg, "(()=>{const x=ppS().g.slice(-1)[0];return [x.k,x.g,x.src,[...document.querySelectorAll('#sheet .chip.on')].map(c=>c.textContent)]})()")
    await pg.click("#sheet .pf-chips [data-v=gus]"); await esp(pg, 400)
    b = await ev(pg, "(()=>{const x=ppS().g.slice(-1)[0];return [x.k,x.g,x.src,[...document.querySelectorAll('#sheet .chip.on')].map(c=>c.textContent)]})()")
    if a != ['gus', 'q', 'pegado', ['Gustitos']] or b != ['', 'q', 'pegado', []]: return f'tocar el grupo: {a} y otra vez {b}'
@ck('pf2a-quitar-pregunta', 'pro', sab="pfRm=function(id){const P=ppS();S.pro=Object.assign({},P,{g:P.g.filter(z=>z.id!==id)});save();render(true);closeSheet();}")
async def _(pg):
    await ev(pg, "maqPegar(0)"); await esp(pg, 500); n0 = await ev(pg, "ppS().g.length"); await pg.click('#sheet [data-action=pf-rm]'); await esp(pg, 400)
    q = await ev(pg, "(()=>{const c=document.getElementById('confirm');return !!c&&getComputedStyle(c).display!=='none'&&c.classList.contains('open')})()")
    if not q: return 'Quitar no pregunta antes'
    await pg.click('#confirmYes'); await esp(pg, 500); n1 = await ev(pg, "ppS().g.length")
    if n1 != n0 - 1: return f'no se quitó: {n0} → {n1}'
@ck('pf2a-escapa-el-comercio', 'pro', sab="window.esc=s=>String(s)")
async def _(pg):
    await ev(pg, "window.__x=0;pfTake('Compra por ₡1,000.00 en <img src=x onerror=&#119;&#105;&#110;&#100;&#111;&#119;.&#95;&#95;&#120;=1> el 05/10/2026')"); await esp(pg, 600)
    await ev(pg, "closeSheet(true);shPfList()"); await esp(pg, 600)
    r = await ev(pg, "({x:window.__x,h:document.querySelector('#sheet').innerText.includes('<IMG SRC=X ONERROR=&#119;')})")
    if r['x'] or not r['h']: return f'el comercio pegado no pasa por esc(): {r}'
# S2 del revisor: el comercio también se escapa en la hoja de un solo gasto (antes solo se medía la lista); lo que se mide es el texto literal, no que el código corra
@ck('pf2a-escapa-el-comercio-en-la-hoja-del-gasto', 'pro', src=("escgasto", "<h3>${x.m?esc(x.m):pfGLab(x)}</h3><div class=\"pf-amt\">", "<h3>${x.m?x.m:pfGLab(x)}</h3><div class=\"pf-amt\">"))
async def _(pg):
    await ev(pg, "pfTake('Compra por ₡1,000.00 en <img src=x onerror=&#119;&#105;&#110;&#100;&#111;&#119;.&#95;&#95;&#120;=1> el 05/10/2026')"); await esp(pg, 600)
    await ev(pg, "closeSheet(true);shPfItem(ppS().g.concat(ppS().p||[]).slice(-1)[0].id)"); await esp(pg, 600)
    h = await ev(pg, "document.querySelector('#sheet h3').innerText")
    if '<IMG SRC=X ONERROR=' not in h: return f'el título de la hoja del gasto no muestra el comercio como texto: {h!r}'
@ck('pf2b-una-linea-dentro-de-tu-mes', 'pro', sab="pfMon=()=>'2026-01-01'")
async def _(pg):
    t = await txt(pg, '#payOrder .pf-mes [data-action=pf-list]')
    if t != 'Esta semana anotaste ₡12,000 1 sin grupo ›': return f'la línea: {t!r}'
    await pg.click('#payOrder .pf-mes [data-action=pf-list]'); await esp(pg, 700)
    r = await ev(pg, "[...document.querySelectorAll('#sheet .pf-it')].map(i=>[i.innerText.replace(/\\s+/g,' ').trim(),[...i.querySelectorAll('.btn')].map(b=>[b.textContent,Math.round(b.getBoundingClientRect().height)])])")
    if r != [['TIENDA INVENTADA Sin grupo · 5 de octubre ₡12,000 Cambiar Quitar', [['Cambiar', 44], ['Quitar', 44]]]]: return f'la lista: {r}'
# ======================================================================= PF3 A dentro de «Tu mes» (PF4 B) y la fila con ?q=fila
@ck('quincena-dos-cajitas-dentro-de-tu-mes', 'pro', sab="PFQF=true;render(true)")
async def _(pg):
    r = await ev(pg, """()=>{const c=document.getElementById('mnTot'),card=c&&c.closest('section.card'),q=document.getElementById('pfQuin'),a=document.getElementById('pfQ1'),b=document.getElementById('pfQ2');if(!q||!a||!b)return {falta:[!!q,!!a,!!b],fila:!!document.querySelector('#view .pf-row[data-action=pf-q]')};
      const ra=a.getBoundingClientRect(),rb=b.getBoundingClientRect();return {dentro:card.contains(q),fuera:[...document.querySelectorAll('#view > section.card')].some(s=>s!==card&&s.querySelector('#pfQuin')),lado:Math.abs(ra.top-rb.top)<2&&ra.right<=rb.left,mismoAlto:Math.round(ra.height)===Math.round(rb.height),
        txt:[a.innerText.replace(/\\s+/g,' ').trim(),b.innerText.replace(/\\s+/g,' ').trim(),(q.querySelector('.pf-mv')||{}).innerText],fila:!!document.querySelector('#view .pf-row[data-action=pf-q]'),botones:[a.tagName,b.tagName]}}""")
    if r.get('falta') or not r['dentro'] or r['fuera'] or not r['lado'] or r['fila']: return f'las cajitas en «Tu mes»: {r}'
    if r['txt'] != ['Del 1 al 15 −₡19,354 queda ›', 'Del 16 al fin de mes ₡60,646 queda ›', 'Pasá ₡19,354 de la otra quincena.']: return f'lo que dicen: {r["txt"]}'
@ck('quincena-tocar-cualquiera-abre-el-mismo-detalle', 'pro', sab="shPfQuin=function(){openSheet('<h3>otro</h3>')}")
async def _(pg):
    hs = []
    for sel in ('#pfQ1', '#pfQ2'):
        await ev(pg, "closeSheet(true)"); await esp(pg, 300); await pg.click(sel); await esp(pg, 600); hs.append(await hoja(pg))
    await pg.evaluate("closeSheet(true)"); await esp(pg, 300)
    if hs[0] != hs[1] or hs[0] != 'Por quincena Del 1 al 15 Entra ₡700,000 Sale −₡719,354 Queda −₡19,354 Pasá ₡19,354 de la otra quincena. Del 16 al fin de mes Entra ₡750,000 Sale −₡689,354 Queda ₡60,646': return f'el detalle: {hs}'
@ck('quincena-variante-fila-con-q-fila', 'pro', qs='?q=fila', sab="PFQF=false;render(true)")
async def _(pg):
    r = await ev(pg, """()=>{const c=document.getElementById('mnTot').closest('section.card'),f=c.querySelector('.pf-mes .pf-row[data-action=pf-q]');return {fila:f&&f.innerText.replace(/\\s+/g,' ').trim(),cajitas:document.querySelectorAll('#pfQuin,#pfQ1,#pfQ2').length,dentro:!!f}}""")
    if r['fila'] != 'Por quincena −₡19,354 y ₡60,646 ›' or r['cajitas']: return f'con ?q=fila: {r}'
    await pg.click('#payOrder .pf-mes [data-action=pf-q]'); await esp(pg, 600); h = await hoja(pg)
    if not h or not h.startswith('Por quincena Del 1 al 15 Entra ₡700,000'): return f'la fila no abre el detalle: {h!r}'
    await ev(pg, "closeSheet(true);maqQuinFila(false)"); await esp(pg, 500)
    n = await ev(pg, "document.querySelectorAll('#pfQuin').length")
    if n != 1: return f'maqQuinFila(false) (el botón del panel) no vuelve a las cajitas: {n}'
    await ev(pg, "maqQuinFila(true)"); await esp(pg, 500)
    if await ev(pg, "document.querySelectorAll('#pfQuin').length"): return 'maqQuinFila(true) no muestra la fila'
@ck('quincena-sin-rojo', 'pro', css='#pfQuin .num{color:var(--red)!important}')
async def _(pg):
    malos = []
    for f in (False, True):
        await ev(pg, f"maqQuinFila({'true' if f else 'false'});closeSheet(true)"); await esp(pg, 300)
        red = await ev(pg, "getComputedStyle(document.body).getPropertyValue('--red').trim()")
        cs = await ev(pg, "[...document.querySelectorAll('#pfQuin *, #payOrder .pf-mes *')].map(e=>getComputedStyle(e).color)")
        rgb = await ev(pg, "(c)=>{const d=document.createElement('i');d.style.color=c;document.body.appendChild(d);const r=getComputedStyle(d).color;d.remove();return r}", red)
        if rgb in cs: malos.append(f)
    if malos: return f'hay rojo en la quincena: {malos}'
@ck('pf4b-tu-mes-lleva-lo-del-pro', 'pro', sab="PFV.t='a';render(true)")
async def _(pg):
    r = await ev(pg, "({rows:[...document.querySelectorAll('#payOrder .pf-mes > .row-btn')].map(x=>x.dataset.action),cajitas:document.querySelectorAll('#payOrder .pf-mes #pfQ1, #payOrder .pf-mes #pfQ2').length,card:!!document.getElementById('pfSpent'),paste:!!document.querySelector('#view .pf-solo [data-action=pf-paste]'),fund:!!document.getElementById('fundCard'),yr:!!document.getElementById('yearlyCard')})")
    if r != {'rows': ['pf-list'], 'cajitas': 2, 'card': False, 'paste': True, 'fund': True, 'yr': True}: return f'«Tu mes» con el PRO: {r}'
# ======================================================================= pf4b B · el consejo, siempre al final de Hoy, arriba de «¿Cómo funciona…?»
@ck('consejo-sale-de-tu-plata-con-el-pro', 'pro', sab="pfNoTip=()=>false;render(true)")
async def _(pg):
    n = await ev(pg, "document.querySelectorAll('#view #moneyTip').length")
    if n: return f'«¿Sabías que…?» sigue en Tu plata con el PRO: {n}'
@ck('consejo-tu-plata-sin-pro-sin-consejo', 'sin', sab="pfNoTip=()=>false;render(true)")   # dis-q-consejo A (13 oct): también sin el PRO
async def _(pg):
    n = await ev(pg, "document.querySelectorAll('#view #moneyTip').length")
    if n != 0: return f'sin el PRO Tu plata ya no lleva el consejo (dis-q-consejo A): {n}'
    await ev(pg, "document.body.classList.remove('pp-door');render(true)"); await esp(pg, 400)
    n = await ev(pg, "document.querySelectorAll('#view #moneyTip').length")
    if n != 1: return f'sin ninguna clase («La O, tal cual») Tu plata conserva su consejo: {n}'
@ck('por-dia-hoja-sin-la-frase-de-arriba', 'sin', sab="(()=>{const o=window.shWeek;window.shWeek=function(){o.apply(this,arguments);const d=document.querySelector('#sheet .e1-duo');if(d)d.insertAdjacentHTML('afterend','<p class=body>Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.</p>')}})()")   # dis-o10-menos-texto A (13 oct)
async def _(pg):
    malos = []
    for lang, clave in (('es', 'repartido parejo'), ('en', 'split evenly')):
        await ev(pg, "closeSheet(true);S.lang='%s';save();render(true)" % lang); await esp(pg, 500)
        await ev(pg, "shWeek()"); await esp(pg, 900)
        r = await ev(pg, "(()=>{const s=document.getElementById('sheet');return {abierta:s.classList.contains('open'),txt:s.innerText.replace(/\\s+/g,' ').trim(),p:s.querySelectorAll('p.body').length,filas:s.querySelectorAll('.px-calc .row, .px-calc > *').length,duo:!!s.querySelector('.e1-duo')}})()")
        if not r['abierta'] or not r['duo'] or r['filas'] < 3: malos.append((lang, 'la hoja no es la de «Por día»', r))
        elif clave in r['txt']: malos.append((lang, 'la frase de arriba sigue', r['txt'][:120]))
        elif r['p'] != 1: malos.append((lang, 'tiene que quedar solo el cierre', r['p']))
    await ev(pg, "closeSheet(true);S.lang='es';save();render(true)")
    if malos: return f'hoja «Por día»: {malos}'
@ck('consejo-al-final-de-hoy', 'pro', sab="(()=>{const o=window.moneyTip;window.moneyTip=function(){return ''};render(true)})()")
async def _(pg):
    malos = []
    for modo in ('pro', 'sin', 'o'):
        await ev(pg, "ppMode('%s');closeSheet(true)" % modo); await ir(pg, 'today', 900)
        r = await ev(pg, "(()=>{const t=document.querySelectorAll('#view #moneyTip'),e=t[0]&&t[0].nextElementSibling;return {n:t.length,sig:e&&e.className,txt:t[0]&&t[0].innerText.replace(/\\s+/g,' ').trim().slice(0,40),eb:t[0]&&t[0].querySelector('.eyebrow').textContent,igual:t[0]&&t[0].querySelector('.body').innerText===tipOfDay().txt}})()")
        if r['n'] != 1 or 'e1-endrow' not in (r['sig'] or '') or not r['igual']: malos.append((modo, r))
    if malos: return f'el consejo al final de Hoy: {malos}'
@ck('consejo-despues-de-pagar-uno-solo', 'pro', sab="(()=>{const o=window.vToday;window.vToday=function(){return o()+moneyTip()};render(true)})()")
async def _(pg):
    await ir(pg, 'today', 700); await pg.click('#view [data-action=pay]'); await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]'); await esp(pg, 1500)
    await ev(pg, "closeSheet(true)"); await ir(pg, 'today', 900)
    r = await ev(pg, "({jp:justPaid,card:document.querySelectorAll('#tipCard').length,mt:document.querySelectorAll('#moneyTip').length,txt:[...document.querySelectorAll('#tipCard .body, #moneyTip .body')].map(x=>x.innerText)})")
    if r['card'] + r['mt'] != 1 or len(set(r['txt'])) != 1: return f'después de pagar tiene que haber un solo consejo: {r}'
@ck('consejo-no-empuja-el-pago-ni-ya-pague', 'o', sab="(()=>{const o=window.vToday;window.vToday=function(){return moneyTip()+o()};render(true)})()", multi=True, demo='base')
async def _(b, o):
    malos = []
    for W in (320, 360, 390):
        pos = {}
        for app in ('Q', 'OA'):
            ctx, pg = await o(app=app, W=W); await ir(pg, 'today', 900)
            pos[app] = await ev(pg, "(()=>{const q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top+scrollY),Math.round(r.height)]};return {pago:q('#view .focus-card .big'),ya:q('#view [data-action=pay]'),lista:q('#view .focus-card .door'),extra:q('#extraCard'),cajitas:q('#view .e1-duo'),tip:q('#moneyTip'),fin:q('#view .e1-endrow')}})()")
        q, a = pos['Q'], pos['OA']
        if q['pago'] != a['pago'] or q['ya'] != a['ya'] or q['extra'] != a['extra'] or q['cajitas'] != a['cajitas']: malos.append((W, 'se movió', q, a))
        if not q['tip'] or q['tip'][0] < q['ya'][0] + q['ya'][1] or not q['fin'] or q['tip'][0] + q['tip'][1] > q['fin'][0]: malos.append((W, 'el consejo no va al final', q))
    if malos: return f'el consejo empuja lo de arriba o no está al final: {malos[:2]}'
# ======================================================================= PF6 · cajitas solas, frase a la vista, comas
YP = "shPay(S.debts[0].id,%d)"
@ck('pf6-las-cajitas-se-llenan-solas', 'pro', sab="PFV.y='p'")
async def _(pg):
    await ev(pg, YP % 140000); await esp(pg, 700)
    a = [await txt(pg, '#ypB'), await txt(pg, '#ypH')]
    await pg.fill('#pTotal', '100000'); await esp(pg, 300); b = [await txt(pg, '#ypB'), await txt(pg, '#ypH'), await ev(pg, "numS(document.getElementById('pInt').value)")]
    h = await ev(pg, "[hrs(hoursAdd(121400))+' h',hrs(hoursAdd(81400))+' h']")   # Tarjeta BAC ₡620,000 al 36 %: interés ₡18,600; con ₡140,000 baja ₡121,400; con ₡100,000, ₡81,400
    if a != ['₡121,400', h[0]] or b != ['₡81,400', h[1], 18600]: return f'las cajitas: al abrir {a}, con ₡100,000 {b} (horas esperadas {h})'
@ck('pf6-frase-a-la-vista-solo-si-no-alcanza', 'pro', pre=sab('shPay', "ov=!bad&&!!R6&&R6.key==='pay_int_over'", "ov=false"))
async def _(pg):
    malos = []
    for monto, debe in ((10000, True), (140000, False), (18600, False)):
        await ev(pg, "closeSheet(true)"); await ev(pg, YP % monto); await esp(pg, 700)
        r = await ev(pg, """()=>{const p=document.getElementById('pOver'),d=document.querySelector('details.yp-more'),h=document.getElementById('pHint'),vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.height>0&&c.display!=='none'&&c.visibility!=='hidden'};
          return {txt:p?p.innerText.replace(/\\s+/g,' ').trim():null,vista:p?vis(p):false,fuera:p?!d.contains(p):false,abierto:d.open,debajo:p&&document.getElementById('ypH').closest('.e1-duo').getBoundingClientRect().bottom<=p.getBoundingClientRect().top,dentro:h.innerText.trim()}}""")
        if debe and not (r['txt'] or '').startswith('Este pago no alcanza para los intereses del mes (unos ₡18,600).') or (debe and (not r['vista'] or not r['fuera'] or r['abierto'] or not r['debajo'] or 'no alcanza' in r['dentro'])): malos.append((monto, 'tiene que verse a la vista', r))
        if not debe and (r['vista'] or 'no alcanza' in (r['txt'] or '') or 'no alcanza' in r['dentro']): malos.append((monto, 'no tiene que salir', r))
    # escribiendo: de alcanza a no alcanza y de vuelta
    await ev(pg, "closeSheet(true)"); await ev(pg, YP % 140000); await esp(pg, 500); await pg.fill('#pTotal', '5000'); await esp(pg, 300); a = await txt(pg, '#pOver')
    await pg.fill('#pTotal', '140000'); await esp(pg, 300); b = await txt(pg, '#pOver')
    if not (a or '').startswith('Este pago no alcanza') or b: malos.append(('escribiendo', a, b))
    if malos: return f'la frase «Este pago no alcanza…»: {malos}'
@ck('pf6-frase-en-ingles', 'pro', lang='en', pre=sab('shPay', "ov=!bad&&!!R6&&R6.key==='pay_int_over'", "ov=false"))
async def _(pg):
    await ev(pg, YP % 10000); await esp(pg, 700); t = await txt(pg, '#pOver')
    if not (t or '').startswith("This payment doesn't cover this month's interest (about ₡18,600)."): return f'en inglés: {t!r}'
# todo monto con coma de miles: texto visible y valor de los campos. Un número de 4 cifras o más sin coma (salvo un año) es una falla
SINCOMA = """()=>{const out=[],mira=(s,d)=>{(s.match(/[0-9][0-9,.]*/g)||[]).forEach(x=>{const y=x.replace(/[.,]+$/,''),e=y.split('.')[0];if(/^[0-9]{4,}$/.test(e)&&!/^(19|20)[0-9]{2}$/.test(e)&&!(y.includes('.')&&/^[0-9]+\\.[0-9]{1,2}$/.test(y)&&e.length<4))out.push(d+': '+x)})};
  const R=document.getElementById('sheet').classList.contains('open')?document.getElementById('sheet'):document.getElementById('view');mira(R.innerText,'texto');R.querySelectorAll('input').forEach(i=>{if(i.type!=='date'&&i.type!=='hidden')mira(i.value,'campo '+i.id)});return out}"""
@ck('comas-yp3-y-pro', 'pro', src=("comas", "const pfG=x=>x==null||x===''||!isFinite(+x)?'':Number(x).toLocaleString('en-US',{useGrouping:true,maximumFractionDigits:2});", "const pfG=x=>x==null||x===''||!isFinite(+x)?'':Number(x).toLocaleString('en-US',{useGrouping:false,maximumFractionDigits:2});"))
async def _(pg):
    malos = []
    for nom, js in (('yp-3 tarjeta', YP % 140000), ('yp-3 monto grande', YP % 1234567), ('yp-3 no alcanza', YP % 10000)):
        await ev(pg, "closeSheet(true)"); await ev(pg, js); await esp(pg, 700); await pg.evaluate("document.querySelector('details.yp-more').open=true"); await esp(pg, 200)
        r = await ev(pg, SINCOMA); campos = await ev(pg, "[...document.querySelectorAll('#sheet input')].map(i=>i.id+'='+i.value)")
        if r: malos.append((nom, r, campos))
    # el pago que se anota con los campos con comas es el mismo
    await ev(pg, "closeSheet(true)"); await ev(pg, YP % 140000); await esp(pg, 600); await pg.click('#sheet [data-action=pay-confirm]'); await esp(pg, 800)
    p = await ev(pg, "(()=>{const x=S.payments.slice(-1)[0];return [x.total,x.interest,x.principal===undefined?null:x.principal]})()")
    if p[0] != 140000 or p[1] != 18600: malos.append(('el pago anotado con campos con coma', p))
    # el PRO: Tu plata, la hoja del PRO, la quincena, la lista de la semana, un gasto pegado y la hoja del ingreso con la quincena
    for nom, js in (('Tu plata', "closeSheet(true);tab='savings';render()"), ('hoja del PRO', "closeSheet(true);shPro()"), ('detalle quincena', "closeSheet(true);shPfQuin()"), ('lista de la semana', "closeSheet(true);shPfList()"),
                    ('gasto pegado', "closeSheet(true);pfTake('Compra aprobada por ₡1,234,567.00 en GRANDE el 05/10/2026')"), ('ingreso: Cambiar', "closeSheet(true);shSettings('sSal');document.getElementById('ingChg').click()"), ('ahorro', "closeSheet(true);shPfFund()"), ('gastos del año', "closeSheet(true);shPfYear()")):
        await ev(pg, js); await esp(pg, 700); r = await ev(pg, SINCOMA)
        if nom == 'ingreso: Cambiar':
            campos = await ev(pg, "[...document.querySelectorAll('#sheet input')].map(i=>i.id+'='+i.value)")
            if 'pQa=700,000' not in campos: malos.append((nom, 'la quincena del PRO no sale con coma', campos))
            r = [x for x in r if x != 'campo sSal: 1450000']   # duda 6 de NOTAS: el sueldo sin coma al abrir la hoja A es de la O (v7.57); espera portar las reglas M de la v7.60
        if r: malos.append((nom, r))
    if malos: return f'montos sin coma de miles: {malos}'
# S3 del revisor: la póliza de «Ya pagué» (un préstamo con póliza) también con coma al abrir; el sabotaje le quita la coma solo a la póliza
@ck('comas-poliza-yp3', 'pro', src=("poliza", "field('pIns',t('f_ins'),y6?pfG(d.ins||0):d.ins||0)", "field('pIns',t('f_ins'),d.ins||0)"))
async def _(pg):
    await ev(pg, "closeSheet(true);S.debts.push({id:'xl1',name:'Hipoteca prueba',type:'loan',balance:64000000,apr:18,min:140000,ins:42000,due:15});save();shPay('xl1',140000)"); await esp(pg, 700)
    await pg.evaluate("document.querySelector('details.yp-more').open=true"); await esp(pg, 200)
    r = await ev(pg, SINCOMA); campos = await ev(pg, "[...document.querySelectorAll('#sheet input')].map(i=>i.id+'='+i.value)")
    if r or not any(c == 'pIns=42,000' for c in campos): return f'la póliza de «Ya pagué» no sale con coma: {r} {campos}'
# ======================================================================= H1 · la hoja del ingreso A, con la quincena del PRO
@ck('h1-ingles-px_ob_h3note', 'pro', lang='en', sab="I18N.en.px_ob_h3note='Paid every two weeks: add both. If it changes, use a slow month.'")
async def _(pg):
    r = await ev(pg, "({d:I18N.en.px_ob_h3note,v:pt('ob_h3note'),q:I18N.en.ing_quin})")
    if r['d'] != 'Paid twice a month: add both. If it changes, use a slow month.' or r['v'] != r['d'] or r['q'] != 'If you are paid twice a month, add both.': return f'inglés: {r}'
    await ev(pg, "S.onboarded=false;onbStep=4;save();render()"); await esp(pg, 500)
    h = await ev(pg, "(()=>{const n=document.querySelector('.onb-note3');return n?n.innerText:null})()")
    if h != r['d']: return f'la bienvenida en inglés dice {h!r} (tiene que dibujarse y decir {r["d"]!r})'
@ck('h1-hoja-a-y-quincena-del-pro', 'pro', sab="ppQField=function(){return ''}")
async def _(pg):
    await ev(pg, "shSettings('sSal')"); await esp(pg, 800)
    a = await ev(pg, "[...document.querySelectorAll('#sheet .ing-duo .mini')].map(x=>x.innerText.replace(/\\s+/g,' ').trim())")
    if a != ['Cada mes ₡1,450,000', 'Día de pago 24', 'Aguinaldo — llega en diciembre', 'Salario escolar — llega en enero']: return f'la hoja A: {a}'
    await pg.click('#ingChg'); await esp(pg, 600)
    r = await ev(pg, "({sal:!!document.getElementById('sSal'),pay:!!document.getElementById('sPay'),agui:!!document.getElementById('sAgui'),esc:!!document.getElementById('sEsc'),q:!!document.getElementById('pQon'),qa:(document.getElementById('pQa')||{}).value})")
    if not all([r['sal'], r['pay'], r['agui'], r['esc'], r['q']]) or r['qa'] != '700,000': return f'«Cambiar» con el PRO: {r}'
    await pg.click('#pQon [data-v="0"]'); await esp(pg, 300); await pg.click('#sheet [data-action=ing-save]'); await esp(pg, 700)
    q = await ev(pg, "(ppS().q||{}).on")
    if q is not False: return f'guardar con «Una vez al mes» no apagó la quincena: {q}'
    await ev(pg, "closeSheet(true);shSettings('sSal')"); await esp(pg, 500); await pg.click('#ingChg'); await esp(pg, 500)
    await pg.click('#pQon [data-v="1"]'); await esp(pg, 300); await pg.fill('#pQa', '900,000'); await pg.click('#sheet [data-action=ing-save]'); await esp(pg, 700)
    q = await ev(pg, "ppS().q")
    if not q or q.get('on') is not True or q.get('a') != 900000: return f'la quincena guardada desde la hoja A: {q}'
    await ev(pg, "closeSheet(true);shSettings('sSal')"); await esp(pg, 500); await pg.click('#ingChg'); await esp(pg, 500); await pg.click('#pQon [data-v="0"]'); await esp(pg, 200)
    await pg.click('#sheet [data-action=ing-back]'); await esp(pg, 500)
    ask = await ev(pg, "document.getElementById('confirm').classList.contains('open')")
    if not ask: return 'cambiar la quincena y tocar Atrás no pregunta «¿Salir sin guardar?»'
@ck('h1-sin-pro-la-hoja-no-trae-la-quincena', 'sin', sab="PFV.e='c';ppOn=()=>true")
async def _(pg):
    await ev(pg, "shSettings('sSal')"); await esp(pg, 700); await pg.click('#ingChg'); await esp(pg, 500)
    n = await ev(pg, "document.querySelectorAll('#pQon,#pQa').length")
    if n: return f'sin el PRO la hoja del ingreso trae la quincena del PRO: {n}'
# ======================================================================= 13 oct, 11:27 p. m. CR (14 oct, 05:27 UTC), Wilmer: el nombre en la bienvenida con el texto original, y NO la tarjeta del nombre en Hoy
NOMBRE_Q = {'es': '¿Cómo te gustaría que te llame?', 'en': 'What would you like me to call you?'}
NOMBRE_AYUDA = {'es': 'Tu nombre o un apodo, para saludarte. Es opcional.', 'en': "Your name or a nickname, so we can say hi. It's optional."}
@ck('nombre-no-sale-en-hoy', 'pro', multi=True, src=('nombre-hoy', "  ${focus}\n  ${live?", "  <section class=\"card\" id=\"nameCard\"><label for=\"hName\">${t('ob_name_q')}</label><input id=\"hName\"></section>${focus}\n  ${live?"))
async def _(b, o):
    malos = []; n = 0
    for modo in ('pro', 'sin'):
        for lang in ('es', 'en'):
            for tema in ('light', 'dark'):
                for W in (390, 320):
                    ctx, pg = await o(W=W, tema=tema, lang=lang, modo=modo)
                    await ev(pg, "S.name='';S.nameAsked=false;S.onboarded=true;save();closeSheet(true);setScr=null;tab='today';render(true);window.scrollTo(0,0)"); await esp(pg, 700)
                    r = await ev(pg, """(()=>{const v=document.getElementById('view'),tx=v.innerText,p=v.querySelector('p.lead'),sig=p&&p.nextElementSibling;
                      return {tarjeta:!!document.getElementById('nameCard'),campo:!!document.getElementById('hName'),btn:!!v.querySelector('[data-action=name-save],[data-action=name-later]'),es:tx.includes('¿Cómo te gustaría que te llame?'),en:tx.includes('What would you like me to call you?'),
                      h1:v.querySelector('h1').innerText.trim(),sin:S.name==='',pedido:S.nameAsked,sig:sig?sig.className:null,sigtop:sig?Math.round(sig.getBoundingClientRect().top-p.getBoundingClientRect().bottom):null}})()""")
                    n += 1
                    if r['tarjeta'] or r['campo'] or r['btn'] or r['es'] or r['en'] or not r['sin'] or r['pedido']: malos.append((modo, lang, tema, W, 'Hoy trae la pregunta del nombre', r))
                    elif 'focus-card' not in (r['sig'] or '') or r['sigtop'] is None or r['sigtop'] > 40: malos.append((modo, lang, tema, W, 'queda un hueco o algo distinto de la tarjeta de siempre debajo del saludo', r['sig'], r['sigtop']))
                    elif r['h1'] != ('Hola' if lang == 'es' else 'Hello') and not r['h1'].startswith(('Hola', 'Hello', 'Hi')): malos.append((modo, lang, tema, W, 'título', r['h1']))
    if malos: return f'Hoy sin nombre ({n} combinaciones: modo × idioma × día/noche × 390/320): {malos[:2]}'
@ck('nombre-en-la-bienvenida-con-el-texto-original', 'pro', multi=True, src=('nombre-bienv', "<h1 class=\"onb-q\">${t('ob_name_q')}</h1><p class=\"lead\">${t('ob_name_hint')}</p>", "<h1 class=\"onb-q\">${pt('ob_name_q')}</h1><p class=\"lead\">${pt('ob_name_hint')}</p>"))
async def _(b, o):
    malos = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W in (390, 320):
                ctx, pg = await o(W=W, tema=tema, lang=lang)
                await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=1;save();render(true);window.scrollTo(0,0)"); await esp(pg, 900)   # con «menos texto» prendido, que es lo que usa la navegable: ahí pt() daba «¿Cómo te llamo?» y una ayuda vacía
                r = await ev(pg, """(()=>{const s=document.querySelector('#view .onb'),h=s&&s.querySelector('h1.onb-q'),l=s&&s.querySelector('p.lead'),bt=s?[...s.querySelectorAll('button')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):null,lab=s&&s.querySelector('label[for=onbName]'),
                  a=h&&h.getBoundingClientRect();
                  return {paso:onbStep,h1:h&&h.innerText.trim(),ayuda:l&&l.innerText.trim(),tq:t('ob_name_q'),th:t('ob_name_hint'),btn:bt,tn:[t('ob_back'),t('ob_next'),t('ob_skip')],lab:lab&&lab.innerText.trim(),tl:t('ob_name_label'),campo:!!document.getElementById('onbName'),
                  der:a?Math.round(a.right):null,anch:document.documentElement.scrollWidth,tarjeta:!!document.getElementById('nameCard'),mt:document.body.classList.contains('menos-texto')}})()""")
                n += 1
                bt = r['btn'] or []; tn = r['tn']
                if (r['paso'] != 1 or r['h1'] != NOMBRE_Q[lang] or r['tq'] != NOMBRE_Q[lang] or r['ayuda'] != NOMBRE_AYUDA[lang] or r['th'] != NOMBRE_AYUDA[lang] or not r['mt'] or
                        r['lab'] != r['tl'] or not r['campo'] or not bt or bt[-2:] != [tn[1], tn[2]] or not bt[0].endswith(tn[0]) or r['der'] is None or r['der'] > W or r['anch'] > W):
                    malos.append((lang, tema, W, r))
    if malos: return f'el paso 1 de la bienvenida ({n} combinaciones: idioma × día/noche × 390/320): {malos[:1]}'
# ======================================================================= la bienvenida con la ESCENA a todo el ancho (14 oct, 08:03 UTC, Wilmer: «probemos con escena nueva, 390 a ver que tal»)
# Solo la Q y solo el paso 0: la imagen stk/escena-bienvenida-780.webp de borde a borde (ancho = el de la pantalla, pegada a izquierda y derecha, alto = ancho × 582/780), alt vacío, cargada de verdad (780 px y con cielo celeste arriba, no un hueco), sin scroll de lado a 390, 360 y 320, día y noche, es y en, y sin la casa animada (ni svg ni piezas .hp ni .house-r). El resto de la bienvenida (eyebrow, título, frase, botones) igual, con el margen de abajo parecido al de la casa.
ESC_ART = "<div class=\"onb-art onb-escena\"><img src=\"stk/escena-bienvenida-780.webp\" alt=\"\" width=\"780\" height=\"582\" decoding=\"async\"></div>"
ESC_CASA = "<div class=\"onb-art\">${houseArt()}</div>"
VESC = [VS(ESC_ART, ESC_CASA, '[casa-animada]'), VS('decoding=\"async\"></div>', 'decoding=\"async\">${houseArt()}</div>', '[casa-animada]'),
        VS('alt=\"\" width=\"780\"', 'alt=\"una casa\" width=\"780\"', '[alt]'), VS('stk/escena-bienvenida-780.webp', 'stk/no-existe.webp', '[carga]'),
        V('.onb-escena{margin:0 auto!important;max-width:340px!important}', '[ancho]'), V('.onb-escena{margin:0 0 14px!important}', '[ancho]'), V('.onb-escena{margin:0 -40px 14px!important}', '[scroll]'),
        V('.onb-escena img{opacity:0!important}', '[pix]'), V('.onb-escena{margin-bottom:60px!important}', '[margen]')]
@ck('bienvenida-con-la-escena-a-todo-el-ancho', 'pro', multi=True, var=VESC)
async def _(b, o):
    malos = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W in (390, 360, 320):
                ctx, pg = await o(W=W, tema=tema, lang=lang)
                await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();render(true);window.scrollTo(0,0)"); await esp(pg, 900)
                r = await ev(pg, """(()=>{const v=document.getElementById('view'),s=v.querySelector('.onb'),im=document.querySelectorAll('#view .onb-escena img'),i=im[0],a=i&&i.getBoundingClientRect(),e=s&&s.querySelector('.eyebrow'),h=s&&s.querySelector('h1'),bt=s?[...s.querySelectorAll('button')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):[];
                  return {paso:onbStep,on:onb(),n:im.length,src:i&&i.getAttribute('src'),alt:i&&i.getAttribute('alt'),cargada:!!i&&i.complete&&i.naturalWidth===780&&i.naturalHeight===582,l:a&&a.left,r:a&&a.right,w:a&&a.width,h:a&&a.height,sw:document.documentElement.scrollWidth,bsw:document.body.scrollWidth,iw:innerWidth,
                    casa:document.querySelectorAll('#view .house-r,#view .hp,#view .onb-art svg,#view .onb svg').length,imgsArt:document.querySelectorAll('#view .onb-art img').length,gap:a&&e?Math.round(e.getBoundingClientRect().top-a.bottom):null,
                    eb:e&&e.innerText.trim(),teb:t('ob_eyebrow'),h1:h&&h.innerText.trim(),th:t('ob_h1'),bt:bt,tb:[t('ob_start'),t('ob_demo')]}})()""")
                n += 1; m = []
                if not r['on'] or r['paso'] != 0 or r['n'] != 1: m.append(('[escena] no está la escena (una sola) en el paso 0 de la bienvenida', r['on'], r['paso'], r['n']))
                else:
                    if r['casa'] or r['imgsArt'] != 1: m.append(('[casa-animada] queda la casa animada (svg, piezas o más de una imagen)', r['casa'], r['imgsArt']))
                    if r['alt'] != '': m.append(('[alt] el alt tiene que ser vacío (decorativa)', r['alt']))
                    if not r['cargada'] or not (r['src'] or '').endswith('stk/escena-bienvenida-780.webp'): m.append(('[carga] la imagen no cargó (780 × 582)', r['src'], r['cargada']))
                    if abs(r['l']) > 0.5 or abs(r['r'] - W) > 0.5 or abs(r['w'] - W) > 0.5 or abs(r['h'] - W * 582 / 780) > 1.5: m.append(('[ancho] tiene que medir el ancho de la pantalla, pegada a los dos bordes, con la proporción 780 × 582', W, r['l'], r['r'], r['w'], r['h']))
                    if r['sw'] > W or r['bsw'] > W or r['iw'] != W: m.append(('[scroll] scroll de lado', W, r['sw'], r['bsw']))
                    if r['gap'] is None or not (12 <= r['gap'] <= 16): m.append(('[margen] el margen entre la escena y «TU COMPAÑERO FINANCIERO» tiene que ser parecido al de la casa (14 px, como el de la casa)', r['gap']))
                    if (r['eb'] or '').lower() != r['teb'].lower() or r['h1'] != r['th'] or not r['bt'] or r['bt'][0] != r['tb'][0] or r['tb'][1] not in r['bt']: m.append(('[textos] el resto de la bienvenida cambió', r['eb'], r['h1'], r['bt']))
                    el = await pg.query_selector('#view .onb-escena img')
                    if el and r['cargada']:
                        import io
                        from PIL import Image
                        im = Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); w_, h_ = im.size
                        cielo = [im.getpixel((x, y)) for x in range(w_ // 3, w_ // 3 + 12) for y in range(4, 16)]
                        cr_, cg_, cb_ = [sum(p[k] for p in cielo) / len(cielo) for k in range(3)]
                        if not (cb_ > 220 and cr_ < 190 and cg_ > 180): m.append(('[pix] arriba tiene que verse el cielo celeste de la escena (no un hueco ni el fondo de la pantalla)', round(cr_), round(cg_), round(cb_)))
                if m: malos.append((lang, tema, W, m))
    if malos: return f'la bienvenida con la escena ({n} combinaciones: idioma × día/noche × 390/360/320): {malos[:2]}'
# ======================================================================= el recorrido de cada pestaña sigue andando con lo nuevo (tarjeta del consejo en Hoy, cajitas en Tu mes, fila en Tu plata)
@ck('recorrido-de-hoy-y-de-tu-plata-siguen-andando', 'pro', sab="document.addEventListener('click',e=>{if(e.target.closest('[data-action=tour-next]'))e.stopImmediatePropagation()},true)", multi=True)
async def _(b, o):
    malos = []
    for tb in ('today', 'savings'):   # cada recorrido en una página nueva (después de un recorrido, la puerta del siguiente queda fuera de pantalla: pasa igual en la O con la hoja A)
        ctx, pg = await o(); await ir(pg, tb, 900)
        await pg.click(f'#view [data-action=tour][data-tt={tb}]', timeout=8000); await esp(pg, 900); pasos = 0
        while await ev(pg, "tourI>=0") and pasos < 12:
            await pg.click('[data-action=tour-next]', timeout=4000); await esp(pg, 500); pasos += 1
        fin = await ev(pg, "tourI")
        if pasos < 2 or fin >= 0: malos.append((tb, 'pasos', pasos, 'tourI', fin))
    if malos: return f'el recorrido: {malos}'
# ======================================================================= diccionario y código
@ck('diccionario-paridad-es-en', 'pro', sab="delete I18N.en.pf_tag")
async def _(pg):
    r = await ev(pg, """()=>{const E=I18N.es,N=I18N.en,ke=Object.keys(E),kn=Object.keys(N),ph=s=>(String(s).match(/\\{\\w+\\}/g)||[]).sort().join();
      return {ne:ke.length,nn:kn.length,solo:ke.filter(k=>!(k in N)).concat(kn.filter(k=>!(k in E))),mal:ke.filter(k=>k in N&&ph(E[k])!==ph(N[k])),vacias:ke.filter(k=>/^(pf_|ing_|pay_int_)/.test(k)&&(!String(E[k]).trim()||!String(N[k]||'').trim())),pf:ke.filter(k=>/^pf_/.test(k)).length,ing:ke.filter(k=>/^ing_/.test(k)).length}}""")
    if r['solo'] or r['mal'] or r['ne'] != r['nn'] or r['vacias'] or r['pf'] != 32 or r['ing'] != 10: return f'diccionario: {r}'
SRC_OA = open(f'{SP}/maq-OA/index.sinwebp.html', encoding='utf-8').read(); SRC_PF = open(f'{SP}/maq-PF/index.sinwebp.html', encoding='utf-8').read()
def codigo(src):
    if '(?' + '<' in src: return 'trae un lookbehind'
    if any(l.startswith('const WEBP=') for l in src.split('\n')): return 'trae la línea WEBP'
    css = lambda s: s[s.index('<style>'):s.index('</style>')]
    root = lambda s: re.findall(r'(:root[^{}*/]*)\{([^}]*)\}', css(s))
    if root(src) != root(SRC_OA): return 'los bloques :root cambiaron (ni un token nuevo, ni dorado)'
    pf = css(src)[css(src).find('/* ===== PF'):]
    if re.search(r'#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(', pf): return 'hay colores escritos a mano en el CSS de PF/Q'
    if re.search(r'gold|dorad|#d4af37|#ffd700', pf, re.I): return 'hay dorado en el CSS'
    defin = set(re.findall(r'(--[\w-]+)\s*:', css(src))); usa = set(re.findall(r'var\((--[\w-]+)', pf))
    if usa - defin: return f'tokens que no existen: {sorted(usa - defin)}'
    nom = re.compile('|'.join(bytes.fromhex(h).decode() for h in ['4661626c65', '4f707573', '536f6e6e6574', '4861696b75', '436c61756465', '43686174475054']))
    if len(nom.findall(src)) > len(nom.findall(SRC_OA)): return 'nombre de modelo o de producto de IA nuevo en el código (los que ya traía la base no cuentan)'   # en hex para que no queden escritos
    for k in re.findall(r'\b(pf_\w+):"', src):
        if k.startswith('pf_g_'): continue
        if f"'{k}'" not in src and f'"{k}"' not in src and k + "'" not in src: return f'clave sin uso: {k}'
@ck('codigo-sin-lookbehind-webp-colores-ni-tokens-nuevos', 'pro')
async def _(pg):
    return codigo(BASE_ROTO if ROMPER else BASE)
BASE_ROTO = BASE.replace('.pf-pb{width:100%}', '.pf-pb{width:100%;color:#c00}', 1)
# ======================================================================= corrida
async def main(b):
    res = {}; errs = []; borrar = []; roto = []
    async def correr(c, vr=None, idx=0):
        """corre una comprobación una vez; con --romper, con su sabotaje: el de siempre (sab, css, src, pre) o, si vr, el de la variante vr (k='css'|'sab'|'src')"""
        nom = c['nom']; rom = ROMPER; ctxs = []; fn = None
        if rom and vr is not None and vr['k'] == 'src':
            fn = con_src(f'{nom}-{idx}', vr['c'][0], vr['c'][1]); borrar.append(fn)
        elif rom and vr is None and c['src']:
            fn = con_src(c['src'][0], c['src'][1], c['src'][2]); borrar.append(fn)
        async def o(app='Q', W=None, **kw):
            k = dict(m=app, W=W or c['W'], H=844, tema=c['tema'], lang=c['lang'], modo=c['modo'], demo=c['demo'] if app == 'Q' or c['demo'] != 'pro' else 'base', qs=c['qs'] if app == 'Q' else '')
            k.update(kw)
            if app == 'Q' and rom and c['pre']: k['pre'] = c['pre']
            if app == 'Q' and rom and fn: k['arch'] = fn
            ctx, pg = await abrir(b, **k); ctxs.append(pg)
            if app == 'Q' and rom:
                if c['css']: await pg.add_style_tag(content=c['css'])
                if c['sab']: await ev(pg, c['sab'])
                if vr is not None and vr['k'] == 'css': await pg.add_style_tag(content=vr['c'])
                if vr is not None and vr['k'] == 'sab': await ev(pg, vr['c'])
                await esp(pg, 300)
            return ctx, pg
        try:
            if c['multi']: r = await c['f'](b, o)
            else:
                ctx, pg = await o(); r = await c['f'](pg)
        except Exception as e: r = 'reventó: ' + str(e).split('\n')[0][:200]
        for pg in ctxs: errs.extend(pg.errs)
        for pg in ctxs:
            try: await pg.context.close()
            except Exception: pass
        return r
    for c in CK:
        nom = c['nom']
        if SOLO and not any(nom.startswith(s) for s in SOLO): continue
        if ROMPER and c['var']:
            det = []
            for i, vr in enumerate(c['var']):
                r = await correr(c, vr, i)
                ok = isinstance(r, str) and not r.startswith('reventó') and vr['e'] in r
                det.append((vr['e'], ok, r))
                print('      ' + ('falló con su error ' if ok else 'NO FALLÓ COMO SE ESPERABA ') + vr['e'] + ' · ' + (vr['c'] if vr['k'] != 'src' else 'copia del código: ' + vr['c'][0][:60]).replace('\n', ' ')[:110] + ('' if ok else ' → ' + str(r)[:160]))
            mal_v = [d for d in det if not d[1]]
            r = None if mal_v else f'{len(det)} de {len(det)} sabotajes fallaron, cada uno con su error: ' + ' '.join(d[0] for d in det)
            if mal_v: roto.extend(f'{nom} {d[0]}' for d in mal_v if isinstance(d[2], str) and d[2].startswith('reventó'))
        else:
            r = await correr(c)
            if ROMPER and isinstance(r, str) and r.startswith('reventó'): r = None; roto.append(nom)   # un sabotaje que revienta no prueba nada: cuenta como «no falló»
        res[nom] = r
        print(('OK    ' if r is None else ('VISTA FALLAR ' if ROMPER else 'FALLA ')) + nom + ('' if r is None else ': ' + str(r)[:260]))
    for fn in borrar:
        try: os.remove(f'{APP}/{fn}')
        except Exception: pass
    malas = [k for k, v in res.items() if v is not None]
    print('romper:', ROMPER, '| comprobaciones:', len(res), '| con falla:', len(malas), '| errores de consola:', sorted(set(errs))[:3] or 'ninguno')
    ok = (not malas and not errs) if not ROMPER else len(malas) == len(res)
    if roto: print('SABOTAJES QUE REVENTARON (no cuentan):', roto)
    if ROMPER and len(malas) != len(res): print('NO FALLARON con su sabotaje:', [k for k, v in res.items() if v is None])
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
