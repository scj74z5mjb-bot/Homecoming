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
APP = QAPP or f'{SP}/maq-Q/app'   # QAPP: otra carpeta (la versión congelada) para ver fallar una medida nueva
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
# ======================================================================= la bienvenida con el BARRIO (14 oct, 15:45 UTC, Wilmer: «puedes hacer que la maqueta tenga el intro nuevo también?»; bloque 13 de ed_q.py)
# Reemplaza las medidas de la imagen fija de la mañana (bloque 12: ya no existe). Solo el paso 0 de la bienvenida. La noche del barrio NO está aprobada (prueba) y el brillo de estrellas y ventanas lo pinta el código (regla 8).
# Lo que se mide lo calcula el navegador: las siete capas cargadas de stk/barrio-* (alt vacío, aria-hidden), la escena de borde a borde debajo de la cabecera con el alto de la regla del barrio
# (max(min(480, alto − 330), ancho × 1045/1400)), la cámara de alto × 1400/1045, el perro en su sitio dentro de la cámara, día con la capa de día y noche con la de noche (y en píxeles: cielo celeste o cielo oscuro),
# la calle (#C7DFF7 / #323D5B) detrás del texto, el texto debajo de la escena (no pisa el arte), los textos de siempre y sin scroll de lado.
BZ_CAPAS = {'barrio-escena-dia.webp': 1400, 'barrio-perro-dia.png': 136, 'barrio-escena-noche.webp': 1400, 'barrio-perro-noche.png': 141, 'barrio-ventanas-brillo.png': 1400, 'barrio-estrellas-a.png': 1400, 'barrio-estrellas-b.png': 1400}
BZ_CALLE = {'light': 'rgb(199, 223, 247)', 'dark': 'rgb(50, 61, 91)'}
JS_BZ = """(()=>{const q=s=>document.querySelector(s),B=e=>{const a=e.getBoundingClientRect();return {l:a.left,t:a.top,r:a.right,b:a.bottom,w:a.width,h:a.height}},v=document.getElementById('view'),s=v.querySelector('.onb'),es=v.querySelectorAll('.bz-escena'),e=es[0],cam=e&&e.querySelector('.bz-camara'),
  im=e?[...e.querySelectorAll('img')].map(i=>({src:(i.getAttribute('src')||''),alt:i.getAttribute('alt'),nw:i.complete?i.naturalWidth:0})):[],op=c=>{const x=e&&e.querySelector(c);return x?+getComputedStyle(x).opacity:null},
  pd=e&&e.querySelector('.bz-dia .bz-perro'),pn=e&&e.querySelector('.bz-noche .bz-perro'),eb=s&&s.querySelector('.eyebrow'),h1=s&&s.querySelector('h1'),bt=s?[...s.querySelectorAll('button')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):[];
  return {kb:!!s&&s.classList.contains('bz-kb'),paso:onbStep,on:onb(),n:es.length,body:document.body.classList.contains('onb-barrio'),aria:e&&e.getAttribute('aria-hidden'),im:im,esc:e&&B(e),cam:cam&&B(cam),hdr:B(q('.brand-bar')).b,W:innerWidth,H:innerHeight,
    dia:op('.bz-dia'),noche:op('.bz-noche'),pd:pd&&B(pd),pn:pn&&B(pn),calle:getComputedStyle(q('main')).backgroundColor,eb:eb&&B(eb),sw:document.documentElement.scrollWidth,bsw:document.body.scrollWidth,
    casa:v.querySelectorAll('.house-r,.hp,.onb-art,.onb-escena,.onb svg').length,teb:eb&&eb.innerText.trim(),h1:h1&&h1.innerText.trim(),lead:(s&&s.querySelector('.lead')||{}).innerText,prom:(s&&s.querySelector('.onb-promise')||{}).innerText,priv:(s&&s.querySelector('.onb-priv')||{}).innerText,bt:bt,
    T:[t('ob_eyebrow'),t('ob_h1'),t('ob_lead'),t('ob_promise'),t('ob_privacy'),t('ob_start'),t('ob_demo')],
    disp:s?innerHeight-s.getBoundingClientRect().top-scrollY:null,need:(()=>{const c=s&&s.querySelector('.bz-calle'),x=s&&s.querySelector('.bz-texto');if(!c||!x)return null;const cs=getComputedStyle(c);return x.getBoundingClientRect().height+parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom)})()}})()"""
async def bz_abrir(o, W=390, H=844, tema='light', lang='es', **kw):
    ctx, pg = await o(W=W, H=H, tema=tema, lang=lang, **kw)
    await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await esp(pg, 2100)   # entrada completa (1,5 s) y decodificada
    return ctx, pg
def bz_mal(r, W, H, tema):
    m = []
    if r['casa']: m.append(('[casa] queda la casa animada o la escena fija de la mañana', r['casa']))
    if not r['on'] or r['paso'] != 0 or r['n'] != 1: return m + [('[capas] no está la escena del barrio (una sola) en el paso 0', r['on'], r['paso'], r['n'])]
    srcs = [i['src'] for i in r['im']]
    if sorted(srcs) != sorted('stk/' + k for k in BZ_CAPAS) or r['aria'] != 'true': m.append(('[capas] tienen que ser las siete capas stk/barrio-* y la escena aria-hidden', srcs, r['aria']))
    for i in r['im']:
        k = i['src'][4:]
        if i['nw'] == 0 or (k in BZ_CAPAS and i['nw'] != BZ_CAPAS[k]): m.append(('[carga] una capa no cargó', k, i['nw']))
        if i['alt'] != '': m.append(('[alt] las capas son decorativas: alt vacío', k, i['alt']))
    # regla nueva (arreglo del 14 oct, tarde): la escena toma el alto que sobra = alto visible − lo de arriba − el alto real del texto, entre 180 y 480; la cámara, con la proporción del arte, cubre el ancho y va pegada abajo
    e, c = r['esc'], r['cam']; alto = min(480, max(180, r['disp'] - r['need'])); cam = max(alto, W * 1045 / 1400)
    if abs(e['l']) > .5 or abs(e['r'] - W) > .5 or abs(e['t'] - r['hdr']) > 1: m.append(('[ancho] la escena va de borde a borde, justo debajo de la cabecera', e, r['hdr']))
    if abs(e['h'] - alto) > 1: m.append(('[alto] el alto no es el que sobra: min(480, max(180, visible − arriba − texto))', round(e['h'], 1), round(alto, 1), round(r['disp']), round(r['need'])))
    f = 1.1 if r.get('kb') else 1   # revisión 8 (3): con el Ken Burns la cámara va a escala 1,10 anclada abajo (su caja en pantalla crece 10 %, con la misma proporción)
    if abs(c['h'] - cam * f) > 1 or abs(c['w'] - cam * 1400 / 1045 * f) > 1.5 or c['l'] > .5 or c['r'] < W - .5 or abs(c['b'] - e['b']) > 1: m.append(('[camara-ancho] la cámara mide alto × 1400/1045, cubre la pantalla de lado a lado y va pegada abajo', c, round(cam, 1)))
    if tema == 'light' and not (r['dia'] == 1 and r['noche'] == 0) or tema == 'dark' and not (r['dia'] == 0 and r['noche'] == 1): m.append(('[noche] de día la capa de día, de noche la de noche', tema, r['dia'], r['noche']))
    for p, x0, y0, wp in ((r['pd'], .4436, .6124, .097), (r['pn'], .4407, .6143, .1004)):
        if not p or abs(p['l'] - (c['l'] + x0 * c['w'])) > 1.5 or abs(p['t'] - (c['t'] + y0 * c['h'])) > 2.5 or abs(p['w'] - wp * c['w']) > 2: m.append(('[perro] el perro no está en su sitio dentro de la cámara', p, c)); break
    if r['calle'] != BZ_CALLE[tema]: m.append(('[calle] detrás del texto tiene que ir la calle', r['calle'], BZ_CALLE[tema]))
    if not r['eb'] or r['eb']['t'] < e['b'] - .5: m.append(('[texto-sobre-arte] el texto empieza debajo de la escena (sobre la calle)', r['eb'], e['b']))
    if r['sw'] > W or r['bsw'] > W: m.append(('[scroll] scroll de lado', r['sw'], r['bsw']))
    T = r['T']
    if (r['teb'] or '').lower() != T[0].lower() or r['h1'] != T[1] or (r['lead'] or '').strip() != T[2] or (r['prom'] or '').strip() != T[3] or (r['priv'] or '').strip() != T[4] or not r['bt'] or r['bt'][0] != T[5] or r['bt'][1] != T[6]: m.append(('[textos] los textos de la bienvenida cambiaron', r['teb'], r['h1'], r['bt']))
    return m
async def bz_pix(pg, tema, kb=False):
    import io
    from PIL import Image
    el = await pg.query_selector('#view .bz-escena')
    im = Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); w_, h_ = im.size
    if kb:   # revisión 8 (3): con el Ken Burns (escala 1,10 anclada abajo) se recorta cielo y arriba al centro hay techo (320×568: 12 % de cielo en la franja de arriba). Lo que se mide: que arriba esté
        # pintada la escena y no el color plano de la calle (medido el 14 oct: ≤ 5,5 % de píxeles color calle con la escena, ≥ 91,6 % sin ella) y que sea la de su tema por el brillo (día ≥ 135, noche ≤ 112; corte en 125)
        px = [im.getpixel((x, y)) for x in range(0, w_, 3) for y in range(h_ // 40, h_ // 40 + 10)]
        c = (199, 223, 247) if tema == 'light' else (50, 61, 91)
        cal = sum(1 for p in px if all(abs(p[k] - c[k]) <= 12 for k in range(3))) / len(px); lum = sum(.2126 * p[0] + .7152 * p[1] + .0722 * p[2] for p in px) / len(px)
        if cal > .5 or (lum < 125 if tema == 'light' else lum > 125): return [('[pix] arriba tiene que verse la escena de su tema, no la calle', tema, round(cal, 3), round(lum))]
        return []
    px = [im.getpixel((x, y)) for x in range(w_ // 2 - 30, w_ // 2 + 30, 3) for y in range(h_ // 40, h_ // 40 + 10)]
    r_, g_, b_ = [sum(p[k] for p in px) / len(px) for k in range(3)]
    if tema == 'light' and not (b_ > 220 and r_ < 190 and g_ > 180): return [('[pix] de día arriba tiene que verse el cielo celeste', round(r_), round(g_), round(b_))]
    if tema == 'dark' and not (r_ + g_ + b_ < 200 and b_ > r_): return [('[pix] de noche arriba tiene que verse el cielo oscuro de la escena de noche', round(r_), round(g_), round(b_))]
    return []
BZ_HTML_12 = "<div class=\"onb-art onb-escena\"><img src=\"stk/escena-bienvenida-780.webp\" alt=\"\" width=\"780\" height=\"582\" decoding=\"async\"></div><div class=\"eyebrow\">"
VBZ = [VS("<div class=\"bz-escena\" aria-hidden=\"true\">", "<div class=\"bz-escena-no\" aria-hidden=\"true\">", '[capas]'),   # el defecto que se reemplaza: la escena del barrio no está
       VS("src=\"stk/barrio-escena-noche.webp\"", "src=\"stk/barrio-escena-noche.png\"", '[carga]'), VS("src=\"stk/barrio-perro-dia.png\" alt=\"\"", "src=\"stk/barrio-perro-dia.png\" alt=\"perro\"", '[alt]'),
       V('.bz-escena{height:200px!important}', '[alto]'), V('.onb.onb-barrio{--bz-alto:480px!important}', '[alto]'), V('.bz-camara{width:100%!important}', '[camara-ancho]'),
       V('body.onb-barrio main{padding:22px 20px 112px!important}', '[ancho]'), V('.bz-noche{opacity:0!important}', '[noche]'), V(':root.light .bz-noche{opacity:1!important}', '[noche]'),
       V('.bz-perro{left:10%!important}', '[perro]'), V('.bz-perro.bz-n{top:40%!important}', '[perro]'), V('body.onb-barrio main{background:var(--ink)!important}', '[calle]'),
       V('.bz-calle{margin-top:-120px!important}', '[texto-sobre-arte]'), V('.bz-escena{margin-right:-60px!important}', '[scroll]'), V('.bz-fondo{opacity:0!important}', '[pix]'),
       VS("onbStep===0&&!bvOpt());", "false);", '[calle]')]
@ck('bienvenida-barrio-capas-y-composicion', 'pro', multi=True, var=VBZ)
async def _(b, o):
    malos = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, H in ((390, 844), (360, 740), (320, 568)):
                ctx, pg = await bz_abrir(o, W, H, tema, lang)
                r = await ev(pg, JS_BZ); n += 1
                m = bz_mal(r, W, H, tema)
                if not m and lang == 'es': m = await bz_pix(pg, tema, r.get('kb'))
                if m: malos.append((lang, tema, W, H, m))
    if malos: return f'la bienvenida con el barrio ({n} combinaciones: idioma × día/noche × 390×844/360×740/320×568): {malos[:2]}'
# La cámara se desliza (donde la escena es más ancha que la pantalla), el perro respira y, de noche, las estrellas titilan; con «reducir movimiento» nada se mueve y la cámara queda centrada.
JS_MOV = """(()=>{const c=document.querySelector('.bz-camara'),p=document.querySelector('.bz-dia .bz-perro'),pn=document.querySelector('.bz-noche .bz-perro'),ea=document.querySelector('.bz-estrellas.bz-a'),vn=document.querySelector('.bz-ventanas'),m=s=>{const x=new DOMMatrix(getComputedStyle(s).transform);return [x.m41,x.m22]};
  return {cx:m(c)[0],py:m(p)[1],pny:m(pn)[1],ea:+getComputedStyle(ea).opacity,vn:+getComputedStyle(vn).opacity,cw:c.getBoundingClientRect().width,vis:Math.min(innerWidth,560),anim:[c,p,ea].map(x=>getComputedStyle(x).animationName)}})()"""
VMOV = [V('.bz-camara{animation:none!important}', '[camara-quieta]'), V('.bz-perro{animation:none!important}', '[perro-quieto]'), V('.bz-estrellas{animation:none!important}', '[estrellas-quietas]'),
        V('.bz-camara{animation:bzDeriva 70s ease-in-out -35s infinite alternate!important}.bz-perro{animation:bzRespira 4.2s ease-in-out infinite!important}', '[reducir-mueve]'),
        VS(".bz-camara{transform:translateX(calc((var(--bz-vis) - var(--bz-ancho))/2))}", "", '[reducir-centro]')]
BZ_DERIVA = {}
@ck('bienvenida-barrio-camara-perro-estrellas-y-reducir-movimiento', 'pro', multi=True, var=VMOV)
async def _(b, o):
    malos = []
    for tema in ('light', 'dark'):
        for W, H in ((390, 844), (375, 667)):
            ctx, pg = await bz_abrir(o, W, H, tema)
            a = await ev(pg, JS_MOV); await esp(pg, 1100); b1 = await ev(pg, JS_MOV); await esp(pg, 1100); c1 = await ev(pg, JS_MOV); await esp(pg, 2800); d1 = await ev(pg, JS_MOV)
            BZ_DERIVA[(tema, W, H)] = round(a['cw'] - a['vis'])
            # arreglo del 14 oct (tarde): con la escena de 180 px la cámara mide justo el ancho de la pantalla y no tiene para dónde deslizarse; ahí no se le pide que se mueva (se dice en NOTAS con el número)
            if a['cw'] > a['vis'] + 1 and abs(a['cx'] - d1['cx']) < .3: malos.append((tema, W, H, '[camara-quieta] la cámara no se movió en 5 s (arranca quieta al terminar la entrada)', a['cx'], d1['cx'], a['cw'], a['vis']))
            if max(abs(a['py'] - b1['py']), abs(b1['py'] - c1['py']), abs(a['pny'] - b1['pny']), abs(b1['pny'] - c1['pny'])) < .001: malos.append((tema, W, H, '[perro-quieto] el perro no respira', a['py'], b1['py'], c1['py']))
            if tema == 'dark' and abs(a['ea'] - c1['ea']) < .01: malos.append((tema, W, H, '[estrellas-quietas] de noche las estrellas no titilan', a['ea'], c1['ea']))
    for tema in ('light', 'dark'):
        for W, H in ((390, 844), (320, 568)):
            ctx, pg = await bz_abrir(o, W, H, tema, reducir=True)
            a = await ev(pg, JS_MOV); await esp(pg, 2000); c1 = await ev(pg, JS_MOV)
            if abs(a['cx'] - c1['cx']) > .01 or abs(a['py'] - c1['py']) > .0001 or abs(a['ea'] - c1['ea']) > .001 or any(x != 'none' for x in c1['anim']): malos.append((tema, W, '[reducir-mueve] con «reducir movimiento» algo se mueve', a, c1))
            if abs(c1['cx'] - (c1['vis'] - c1['cw']) / 2) > 1: malos.append((tema, W, '[reducir-centro] con «reducir movimiento» la cámara tiene que quedar centrada', c1['cx'], (c1['vis'] - c1['cw']) / 2))
    if not ROMPER: print('      cámara: cuánto se puede deslizar (px; 0 = mide el ancho de la pantalla y queda quieta): ' + ' · '.join(f'{k[0]} {k[1]}×{k[2]}: {v}' for k, v in BZ_DERIVA.items()))
    if malos: return f'el movimiento del barrio: {malos[:2]}'
# Revisión 8 (3) · donde la cámara casi no tiene para dónde deslizarse (menos de 40 px), movimiento lento tipo «Ken Burns»: escala 1,10 anclada abajo, de borde a borde y de vuelta, 40–60 s por vuelta.
# En 390×844 con la barra de la publicable y en 375×667 (más 320×568 y 360×740 para ver): la cámara se mueve 20 px o más en 10 s; tapa la pantalla de borde a borde todo el tiempo; el borde de abajo
# del arte queda abajo de la escena (se recorta cielo, no la calle); solo transform. En 390×844 sin barra (66 px para deslizarse) sigue la deriva de siempre. Con «reducir movimiento», 0 px.
# Se anota cada 0,5 s, durante 15 s desde que arranca la cámara (bz-fin), dónde está la cámara (su caja en pantalla, con el transform). Desde el reposo la curva arranca despacio: los primeros
# 10 s se dicen aparte; lo que se pide es el mayor recorrido en una ventana de 10 s dentro de esos 15 s.
JS_KB = """()=>new Promise(res=>{const s=document.querySelector('#view .onb-barrio'),c=s.querySelector('.bz-camara'),e=s.querySelector('.bz-escena'),M=[];let t0=null;
 const iv=setInterval(()=>{if(!s.classList.contains('bz-fin'))return;if(t0===null)t0=performance.now();const r=c.getBoundingClientRect(),q=e.getBoundingClientRect(),cs=getComputedStyle(c);
  M.push({t:Math.round(performance.now()-t0),l:r.left,r:r.right,b:r.bottom,eb:q.bottom,et:q.top,an:cs.animationName,du:cs.animationDuration,tr:cs.transform,kb:s.classList.contains('bz-kb'),vis:s.clientWidth});
  if(performance.now()-t0>15200){clearInterval(iv);res(M)}},500)})"""
VKB = [V('.bz-kb.bz-fin .bz-camara{animation:none!important}', '[quieta]'), V('.bz-kb .bz-camara{transform-origin:0 0!important}', '[abajo]'),
       VS("const kb=C*1400/1045-vis<40;", "const kb=false;", '[quieta]'), VS("animation:bzKB 20s cubic-bezier", "animation:bzKB 45s cubic-bezier", '[vuelta]'),
       V('.bz-kb.bz-fin .bz-camara{animation:bzKB 20s linear infinite alternate!important}@keyframes bzKB{from{transform:translateX(0) scale(1.1)}to{transform:translateX(var(--bz-kbx)) scale(1.1)}}.bz-kb .bz-camara{left:-30px!important}', '[borde]'),
       V('@media (prefers-reduced-motion:reduce){.bz-camara{animation:bzKB 20s linear infinite alternate!important}}', '[reducir]')]
BZ_KB = {}
@ck('bienvenida-barrio-camara-ken-burns-en-pantallas-chicas', 'pro', multi=True, var=VKB)
async def _(b, o):
    malos = []
    for W, H, barra, pide in ((390, 844, True, True), (375, 667, False, True), (320, 568, False, False), (360, 740, False, False), (390, 844, False, False)):
        ctx, pg = await o(W=W, H=H, tema='light')
        if barra: await ev(pg, "(()=>{const d=document.createElement('div');d.style.height='52px';document.body.prepend(d)})()")
        await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)")
        M = await ev(pg, JS_KB); k = (W, H, 'barra' if barra else '-')
        xs = [m['l'] for m in M]; vis = M[0]['vis']
        prim = max(xs[:21]) - min(xs[:21]); vent = max(max(xs[i:i + 21]) - min(xs[i:i + 21]) for i in range(0, max(1, len(xs) - 20)))
        du = M[0]['du']; ida = float(du[:-1]) if du.endswith('s') and du != '0s' else 0
        BZ_KB[k] = dict(modo=M[0]['an'], kb=M[0]['kb'], vuelta_s=2 * ida, primeros_10s=round(prim, 1), ventana_10s=round(vent, 1), ancho=round(M[0]['r'] - M[0]['l']), pantalla=vis)
        if pide:
            if vent < 20: malos.append((k, '[quieta] la cámara tiene que moverse 20 px o más en 10 s', BZ_KB[k]))
            if not (40 <= 2 * ida <= 60) or M[0]['an'] != 'bzKB': malos.append((k, '[vuelta] el Ken Burns va de 40 a 60 s por vuelta', M[0]['an'], du))
        mal_b = [m for m in M if m['l'] > .5 or m['r'] < vis - .5]
        if mal_b: malos.append((k, '[borde] la cámara deja ver un borde vacío', mal_b[:1]))
        mal_a = [m for m in M if abs(m['b'] - m['eb']) > 1]
        if mal_a: malos.append((k, '[abajo] el borde de abajo del arte tiene que quedar abajo de la escena (se recorta cielo)', mal_a[:1]))
        bad = [m['tr'] for m in M if m['kb'] and 'matrix(1.1' not in m['tr']]
        if bad: malos.append((k, '[abajo] a escala 1,10', bad[:1]))
    for W, H in ((375, 667), (390, 844)):
        ctx, pg = await o(W=W, H=H, tema='light', reducir=True)
        await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await esp(pg, 600)
        a = await ev(pg, "document.querySelector('#view .bz-camara').getBoundingClientRect().left"); await esp(pg, 3000); z = await ev(pg, "document.querySelector('#view .bz-camara').getBoundingClientRect().left")
        BZ_KB[(W, H, 'reducir')] = round(abs(z - a), 2)
        if abs(z - a) > .01: malos.append(((W, H), '[reducir] con «reducir movimiento» la cámara se mueve', a, z))
    if not ROMPER: print('      cámara en pantallas chicas (ancho, alto, barra: modo, Ken Burns, s por vuelta, px en los primeros 10 s, px en la mejor ventana de 10 s, ancho de la cámara, pantalla; reducir: px en 3 s): ' + ' · '.join(f'{k}: {v}' for k, v in BZ_KB.items()))
    if malos: return f'la cámara en pantallas chicas: {malos[:3]}'
# Revisión 8 (6) · en WebKit la bienvenida se caía (1 de cada 3 aperturas) por el filter:blur() animado del título. Ninguna animación ni transición de la bienvenida anima filter
# (se miran los fotogramas clave de todo lo que se anima durante la entrada, a 0,1 s, 0,5 s y 1 s, y la regla de la entrada del título). Las aperturas en WebKit están en salidas/revision-8/wk/.
JS_FILTRO = """()=>new Promise(res=>{const out=[];const mira=()=>{document.getAnimations().forEach(a=>{const e=a.effect,t=e&&e.target;if(!t||!t.closest||!t.closest('#view .onb-barrio'))return;
 (e.getKeyframes?e.getKeyframes():[]).forEach(k=>{if('filter' in k||'backdropFilter' in k)out.push((a.animationName||a.transitionProperty||'?')+' en '+(t.className||t.tagName))})})};
 bzOlvida();document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();document.getElementById('view').innerHTML='';render(true);
 setTimeout(mira,100);setTimeout(mira,500);setTimeout(()=>{mira();const h=document.querySelector('#view .bz-texto h1');res({filtros:[...new Set(out)],h1:h?getComputedStyle(h).filter:null})},1000)})"""
VFIL = [V('@keyframes bzEntraTit{from{opacity:0;transform:translateY(10px);filter:blur(6px)}to{opacity:1;transform:none;filter:none}}', '[filtro]'),
        V('.bz-entra .bz-texto .lead{animation:bzBorroso .6s ease .5s both}@keyframes bzBorroso{from{filter:blur(4px)}to{filter:none}}', '[filtro]')]
BZ_FIL = {}
@ck('bienvenida-barrio-sin-filtro-animado', 'pro', multi=True, var=VFIL)
async def _(b, o):
    malos = []
    for tema, W, H in (('light', 390, 844), ('dark', 320, 568)):
        ctx, pg = await o(W=W, H=H, tema=tema)
        r = await ev(pg, JS_FILTRO); BZ_FIL[(tema, W, H)] = r
        if r['filtros']: malos.append(((tema, W, H), '[filtro] se anima filter en la bienvenida (tumba WebKit)', r['filtros']))
    if not ROMPER: print('      filtros animados en la bienvenida: ' + json.dumps({str(k): v for k, v in BZ_FIL.items()}, ensure_ascii=False))
    if malos: return f'filtros animados: {malos[:2]}'
# Los botones y enlaces de la bienvenida (y los de la cabecera: tema e idioma) dentro de la pantalla (se baja hasta cada uno, pero sin correr nada de lado: scrollIntoView también corre de lado una caja con overflow cerrado y metía adentro un botón corrido), de 44 px o más, que nada los tape (el punto del centro es el botón), y el último renglón se alcanza bajando.
# Alturas: 390×844, 360×740, 375×667, 390×664 (Safari con barras) y 320×568; es y en; día y noche. Dice dónde queda «Empezar» al abrir (visible o bajando).
JS_BOT = """(()=>{const out=[],W=innerWidth;document.querySelectorAll('#view .onb button, .brand-bar .icons button').forEach(b=>{if(b.offsetParent===null&&getComputedStyle(b).position!=='fixed')return;b.scrollIntoView({block:'center'});for(let q=b.parentElement;q;q=q.parentElement)q.scrollLeft=0;document.scrollingElement.scrollLeft=0;const a=b.getBoundingClientRect(),cs=getComputedStyle(b);if(cs.display==='none'||cs.visibility==='hidden'||!a.width)return;
  const x=a.left+a.width/2,y=a.top+a.height/2,el=document.elementFromPoint(x,y);out.push({t:(b.innerText||b.getAttribute('aria-label')||'').trim().slice(0,30),w:a.width,h:a.height,l:a.left,r:a.right,mio:!!el&&(el===b||b.contains(el))})});
  const pe=document.querySelector('#view .onb-priv');pe.scrollIntoView({block:'end'});window.scrollTo(0,1e6);const cl=document.querySelector('#view .bz-calle').getBoundingClientRect(),p=pe.getBoundingClientRect();const ce=document.querySelector('#view .bz-calle'),fin={b:p.bottom,H:Math.min(innerHeight,cl.bottom+.5),cerrada:ce.scrollHeight>ce.clientHeight+1&&/hidden|clip/.test(getComputedStyle(ce).overflowY)};window.scrollTo(0,0);document.querySelector('#view .bz-calle').scrollTop=0;const st=document.querySelector('#view [data-action=onb-next]').getBoundingClientRect();return {bs:out,fin:fin,start:st.bottom,H:innerHeight,W:W}})()"""
VBOT = [V('#view .onb-barrio .btn.wide{min-height:0!important;height:36px!important;padding:0!important}', '[tocable-44]'), V('#view .onb-barrio [data-action=onb-demo]{position:relative!important;left:200px!important}', '[fuera]'),
        V('.bz-escena{position:fixed!important;left:0!important;right:0!important;top:0!important;height:100vh!important;z-index:30}', '[tapado]'), V('.bz-apretado .bz-calle{overflow:hidden!important}', '[alcanza]')]   # cuando no cabe, el último renglón se alcanza con el scroll de la calle
BZ_EMPEZAR = {}
@ck('bienvenida-barrio-botones-dentro-y-tocables', 'pro', multi=True, var=VBOT)
async def _(b, o):
    malos = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, H in ((390, 844), (360, 740), (375, 667), (390, 664), (320, 568)):
                ctx, pg = await bz_abrir(o, W, H, tema, lang)
                r = await ev(pg, JS_BOT); n += 1
                BZ_EMPEZAR[(lang, tema, W, H)] = round(r['start'])
                for x in r['bs']:
                    if x['w'] < 44 or x['h'] < 44: malos.append((lang, tema, W, H, '[tocable-44]', x)); break
                    if x['l'] < -.5 or x['r'] > W + .5: malos.append((lang, tema, W, H, '[fuera]', x)); break
                    if not x['mio']: malos.append((lang, tema, W, H, '[tapado] algo tapa el botón', x)); break
                if len(r['bs']) < 4: malos.append((lang, tema, W, H, '[fuera] faltan botones', r['bs']))
                if r['fin']['b'] > r['fin']['H'] + .5 or r['fin']['cerrada']: malos.append((lang, tema, W, H, '[alcanza] el último renglón no se alcanza bajando (o la calle no deja bajar con el dedo)', r['fin']))
    if not ROMPER: print('      «Empezar» (borde de abajo al abrir, sin bajar; pantalla): ' + ' · '.join(f'{k[0]} {k[1]} {k[2]}×{k[3]}: {v}' + ('' if v <= k[3] else ' (bajando)') for k, v in BZ_EMPEZAR.items() if k[1] == 'light'))
    if malos: return f'botones de la bienvenida del barrio ({n} combinaciones): {malos[:2]}'
# Arreglo del 14 oct (tarde, pedido del coordinador): la bienvenida no esconde «Empezar». En 390×844, 375×667, 390×664, 360×740 y 320×568, es y en, con y sin la barra de la publicable (52 px arriba):
# «Empezar» entero a la vista al abrir, sin hacer scroll (dentro de la pantalla, debajo de la escena, nada encima), la página no baja, la escena entre 180 y 480 px con el alto que sobra, la cámara con la proporción del arte.
JS_EMP = """(()=>{const s=document.querySelector('#view .onb-barrio'),e=s.querySelector('.bz-escena'),c=s.querySelector('.bz-camara'),b=s.querySelector('[data-action=onb-next]'),x=s.querySelector('.bz-texto'),ca=s.querySelector('.bz-calle'),cs=getComputedStyle(ca),
  B=el=>{const a=el.getBoundingClientRect();return {t:a.top,b:a.bottom,l:a.left,r:a.right,w:a.width,h:a.height}},bb=B(b),el=document.elementFromPoint((bb.l+bb.r)/2,(bb.t+bb.b)/2);
  return {kb:s.classList.contains('bz-kb'),H:innerHeight,W:innerWidth,sh:document.scrollingElement.scrollHeight,sb:s.getBoundingClientRect().bottom,esc:B(e),cam:B(c),emp:bb,mio:!!el&&(el===b||b.contains(el)),apr:s.classList.contains('bz-apretado'),
    disp:innerHeight-s.getBoundingClientRect().top,need:x.getBoundingClientRect().height+parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom)}})()"""
VEMP = [V('.bz-apretado .bz-texto [data-action=onb-next]{position:static!important}', '[empezar]'),
        VS("Math.min(480,Math.max(180,disp-texto))", "Math.min(480,Math.max(100,disp-texto))", '[minimo]'),
        VS("Math.min(480,Math.max(180,disp-texto))", "Math.min(480,Math.max(180,disp-texto+60))", '[sobra]'),
        VS("arriba=s.getBoundingClientRect().top+(window.scrollY||0)", "arriba=69", '[barra]'),
        V('.bz-camara{width:100%!important}', '[proporcion]')]
BZ_EMP = {}
@ck('bienvenida-barrio-empezar-a-la-vista-sin-scroll', 'pro', multi=True, var=VEMP)
async def _(b, o):
    malos = []
    for lang in ('es', 'en'):
        for barra in (False, True):
            for W, H in ((390, 844), (375, 667), (390, 664), (360, 740), (320, 568)):
                ctx, pg = await o(W=W, H=H, lang=lang)
                if barra: await ev(pg, "(()=>{const d=document.createElement('div');d.style.height='52px';document.body.prepend(d)})()")   # como la barra de la publicable (52 px, en el flujo, arriba)
                await ev(pg, "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();bzOlvida();document.getElementById('view').innerHTML='';render(true);window.scrollTo(0,0)"); await esp(pg, 2100)
                r = await ev(pg, JS_EMP); k = (lang, 'barra' if barra else '-', W, H); tb = ' [barra]' if barra else ''
                e, c, p = r['esc'], r['cam'], r['emp']; alto = min(480, max(180, r['disp'] - r['need'])); cam = max(alto, W * 1045 / 1400)
                BZ_EMP[k] = (round(e['h']), r['apr'], round(p['b']))
                if p['b'] > H + .5 or p['t'] < e['b'] - .5 or not r['mio']: malos.append((k, '[empezar] «Empezar» no está entero a la vista al abrir' + tb, p, e['b'], r['mio']))
                if r['sb'] > H + .5: malos.append((k, '[empezar] la bienvenida se pasa del borde de abajo: hay que hacer scroll' + tb, r['sb'], H))
                if e['h'] < 180 - .5: malos.append((k, '[minimo] la escena mide menos de 180 px' + tb, e['h']))
                if abs(e['h'] - alto) > 1: malos.append((k, '[sobra] la escena no toma el alto que sobra' + tb, round(e['h'], 1), round(alto, 1)))
                f = 1.1 if r.get('kb') else 1   # con el Ken Burns, escala 1,10 anclada abajo
                if abs(c['h'] - cam * f) > 1 or abs(c['w'] - cam * 1400 / 1045 * f) > 1.5 or c['l'] > .5 or c['r'] < W - .5: malos.append((k, '[proporcion] la cámara no tiene la proporción del arte o no cubre el ancho' + tb, c, round(cam, 1)))
                await ctx.close()
    if not ROMPER: print('      «Empezar» a la vista (escena px, ¿la calle hace scroll?, borde de abajo de «Empezar»): ' + ' · '.join(f'{k[0]} {k[1]} {k[2]}×{k[3]}: {v}' for k, v in BZ_EMP.items()))
    if malos: return f'«Empezar» a la vista: {malos[:3]}'
# Tocar el tema y recargar no sacan de la bienvenida (y de noche salen las capas de noche); «Borrar todo» vuelve a ella; al seguir (paso del nombre) o entrar a la app, la calle y <main> sin relleno se van.
VEST = [VS("S.theme=isDark()?'light':'dark';save();applyTheme();render(true);", "S.theme=isDark()?'light':'dark';save();applyTheme();onbStep=1;render(true);", '[tema-saca]'),
        V('.bz-noche{opacity:0!important}', '[tema-noche]'),
        VS("if(!entra&&ims.every(i=>i.complete&&i.naturalWidth)){listo();return;}", "if(!entra){return;}", '[recargar]'),   # el defecto: al recargar (sin entrada) la escena no aparece nunca
        VS("onbStep=0;onbWarned=false;onbData.debt=", "onbStep=1;onbWarned=false;onbData.debt=", '[borrar]'),
        VS("document.body.classList.toggle('onb-barrio',onbStep===0&&!bvOpt());", "document.body.classList.toggle('onb-barrio',onbStep<=1&&!bvOpt());", '[queda-clase]')]
@ck('bienvenida-barrio-tema-recargar-borrar-y-salir', 'pro', multi=True, var=VEST)
async def _(b, o):
    m = []
    est = "(()=>({paso:onbStep,on:onb(),bz:!!document.querySelector('#view .bz-escena'),vis:(()=>{const x=document.querySelector('#view .bz-cuadro');return x?+getComputedStyle(x).opacity:null})(),body:document.body.classList.contains('onb-barrio'),noche:(()=>{const x=document.querySelector('.bz-noche');return x?+getComputedStyle(x).opacity:null})(),pad:getComputedStyle(document.querySelector('main')).paddingTop,bg:getComputedStyle(document.querySelector('main')).backgroundColor}))()"
    ctx, pg = await bz_abrir(o, 390, 844, 'light')
    await pg.click('.brand-bar [data-action=theme]'); await esp(pg, 1200); r = await ev(pg, est)
    if not (r['on'] and r['paso'] == 0 and r['bz'] and r['body']): m.append(('[tema-saca] tocar el tema sacó de la bienvenida del barrio', r))
    elif r['noche'] != 1: m.append(('[tema-noche] después de tocar el tema (noche) tiene que verse la capa de noche', r))
    await pg.reload(); await esp(pg, 1500); r = await ev(pg, est)
    if not (r['on'] and r['paso'] == 0 and r['bz'] and r['body'] and r['vis'] == 1): m.append(('[recargar] recargar sacó de la bienvenida del barrio (o la escena no apareció)', r))
    await pg.click('#view [data-action=onb-next]'); await esp(pg, 900); r = await ev(pg, est)
    if r['paso'] != 1 or r['bz'] or r['body'] or r['pad'] != '22px' or r['bg'] == 'rgb(50, 61, 91)': m.append(('[queda-clase] en el paso del nombre la calle y el relleno de <main> tienen que volver a ser los de siempre', r))
    ctx2, pg2 = await o(W=390, H=844, tema='light')   # con datos (ejemplo del PRO), en la app: Ajustes › Borrar todo › sí
    r = await ev(pg2, est)
    if r['body'] or r['pad'] != '22px': m.append(('[queda-clase] en la app no tiene que quedar la clase del barrio', r))
    await ajustes(pg2)
    await pg2.click('#view [data-action=reset]'); await esp(pg2, 700); await pg2.click('#confirmYes'); await esp(pg2, 1200); r = await ev(pg2, est)
    if not (r['on'] and r['paso'] == 0 and r['bz'] and r['body']): m.append(('[borrar] «Borrar todo» tiene que volver a la bienvenida del barrio', r))
    if m: return f'tema, recargar, borrar y salir: {m}'
# ----------------------------------------------------------------------- 13b · la entrada (14 oct, 16:06 y 16:09 UTC, Wilmer: «fluido, sin stutter, textos claros»)
# Se instala un observador ANTES de dibujar: anota cuándo la sección pasa a bz-listo (y si en ese momento todas las capas estaban cargadas: decodificar antes de arrancar), cuándo a bz-fin (arranca la cámara),
# el estado a los 0,15 s (algo está entrando), a 1 s (la cámara y el perro todavía quietos) y a 1,6 s (todo en su estado final: opacidad 1, transform none, filter none), y los cuadros (requestAnimationFrame) de la entrada.
JS_ENTRADA = """(()=>{window.__bz={fr:[],t0:performance.now()};
 const E=()=>{const s=document.querySelector('#view .onb-barrio');return s?[s.querySelector('.bz-cuadro'),...s.querySelectorAll('.bz-texto>*')]:[]};
 const st=()=>E().filter(e=>getComputedStyle(e).display!=='none').map(e=>{const c=getComputedStyle(e);return {k:e.className||e.tagName,o:c.opacity,t:c.transform,f:c.filter}});
 const cam=()=>{const c=document.querySelector('#view .bz-camara'),p=document.querySelector('#view .bz-perro');return {c:getComputedStyle(c).animationName,x:new DOMMatrix(getComputedStyle(c).transform).m41,p:getComputedStyle(p).animationName}};
 const mo=new MutationObserver(()=>{const s=document.querySelector('#view .onb-barrio');if(!s)return;
  if(!__bz.ta)__bz.ta=performance.now(); /* revisión 8 (2): el texto entra desde que se arma la bienvenida y la escena desde que sus capas están: lo «casi quieto» se mira justo antes de que se quiten las animaciones (máx(llegada + 1,38 s, escena + 0,58 s)) y lo final después (máx(llegada + 1,6 s, escena + 0,8 s)) */
  if(s.classList.contains('bz-listo')&&!__bz.t){const n=performance.now();__bz.t=n;__bz.dec=[...s.querySelectorAll('.bz-escena img')].map(i=>i.complete&&i.naturalWidth>0);__bz.entra=s.classList.contains('bz-entra');
   const casi=Math.max(__bz.ta+1380,n+580)-n,fin=Math.max(__bz.ta+1600,n+800)-n;__bz.casi=casi;__bz.fin=fin;
   setTimeout(()=>{__bz.s150=st()},150);setTimeout(()=>{__bz.c1000=cam()},500);setTimeout(()=>{__bz.s1380=st()},casi);setTimeout(()=>{__bz.s1600=st();__bz.c1600=cam()},fin);}
  if(s.classList.contains('bz-fin')&&!__bz.tf)__bz.tf=performance.now();});
 mo.observe(document,{subtree:true,attributes:true,attributeFilter:['class'],childList:true});
 let last=performance.now();const f=n=>{__bz.fr.push([n,n-last]);last=n;if(n-__bz.t0<6000)requestAnimationFrame(f)};requestAnimationFrame(f);})();"""
import threading as _th, http.server as _hs, functools as _ft, time as _time
class _Lento(_hs.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(s):
        if 'barrio-escena-dia.webp' in s.path: _time.sleep(.8)   # una capa que tarda: la escena no puede arrancar antes de que llegue
        return super().do_GET()
_SRV = None
def servidor_lento():
    global _SRV
    if _SRV is None:
        _SRV = _hs.ThreadingHTTPServer(('127.0.0.1', 0), _ft.partial(_Lento, directory=APP)); _th.Thread(target=_SRV.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{_SRV.server_address[1]}/'
VACT = {}
VENT = [VS("Promise.all(ims.map(i=>i.decode?i.decode().catch(()=>{}):Promise.resolve())).then(listo);", "listo();", '[sin-decodificar]'),
        V('.bz-entra .bz-texto button{animation-duration:2.4s!important}', '[estado-final]'), V('.bz-entra .bz-texto h1{animation-name:bzQueda!important}@keyframes bzQueda{from{opacity:0}to{opacity:.6}}', '[estado-final]'),
        VS("entra?Math.max(650,1450-(performance.now()-t0))", "entra?Math.max(1800,1450-(performance.now()-t0))", '[tarda]'), VS(".bz-fin .bz-camara{animation:", ".bz-camara{animation:", '[camara-antes]'),
        V('.bz-entra .bz-texto>*,.bz-entra .bz-cuadro{animation:none!important}', '[sin-entrada]')]
BZ_CUADROS = {}
@ck('bienvenida-barrio-entrada', 'pro', multi=True, var=VENT)
async def _(b, o):
    malos = []
    for tema, W, H in (('light', 390, 844), ('dark', 390, 844), ('light', 320, 568), ('dark', 360, 740)):
        ctx0, pg0 = await o(W=W, H=H, tema=tema); arch = pg0.url.split('/')[-1].split('?')[0]   # el archivo de esta corrida (la copia con el sabotaje, si hay)
        ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', color_scheme=tema, has_touch=True, service_workers='block')
        await ctx.add_init_script(JS_ENTRADA); pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda x: errs.append(x.text) if x.type == 'error' and '/api/sync' not in x.text and '404' not in x.text else None)
        if ROMPER and VACT.get('css'): await ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const st=document.createElement('style');st.textContent=%s;document.head.appendChild(st)})" % json.dumps(VACT['css']))
        await pg.goto(servidor_lento() + arch); await esp(pg, 5200)
        r = await ev(pg, "(()=>({fin:__bz.fin||0,t:__bz.t-__bz.t0,tf:__bz.tf?__bz.tf-__bz.t:null,dec:__bz.dec,entra:__bz.entra,s150:__bz.s150,s1380:__bz.s1380,s1600:__bz.s1600,c1000:__bz.c1000,c1600:__bz.c1600,fr:__bz.fr.filter(x=>x[0]>=__bz.t&&x[0]<=__bz.t+1600).map(x=>x[1])}))()")
        m = []; k = (tema, W, H)
        if not r['dec'] or not all(r['dec']): m.append(('[sin-decodificar] la escena arrancó antes de que las capas estuvieran cargadas', r['dec']))
        if not r['entra'] or not r['s150'] or all(x['o'] == '1' for x in r['s150']): m.append(('[sin-entrada] no hubo entrada (a los 0,15 s todo estaba ya visible)', r['entra'], r['s150']))
        if r['tf'] is None or r['tf'] > max(1600, r['fin']): m.append(('[tarda] la entrada tiene que terminar en 1,6 s o menos (cuando arranca la cámara)', r['tf']))
        if not r['c1000'] or r['c1000']['c'] != 'none' or r['c1000']['p'] != 'none' or abs(r['c1000']['x']) > .01: m.append(('[camara-antes] la cámara y el perro arrancan cuando termina la entrada (a los 0,5 s de que llega la escena todavía quietos), no antes', r['c1000']))
        if not r['c1600'] or r['c1600']['c'] not in ('bzDeriva', 'bzKB') or r['c1600']['p'] != 'bzRespira': m.append(('[camara-antes] a los 1,6 s la cámara y el perro tienen que estar andando', r['c1600']))
        mal = [x for x in (r['s1600'] or []) if x['o'] != '1' or x['t'] not in ('none', 'matrix(1, 0, 0, 1, 0, 0)') or x['f'] != 'none']   # la animación que termina en transform:none deja la identidad (el navegador la escribe como matriz): es lo mismo
        # a 1,38 s (antes de que se quiten las animaciones a 1,45 s) todo tiene que estar ya casi quieto: si algo tarda más, al quitar la entrada saltaría
        casi = [x for x in (r['s1380'] or []) if float(x['o']) < .95 or (x['t'] != 'none' and abs(float(x['t'].split(',')[5].strip(' )'))) > 1.5) or (x['f'] not in ('none',) and float(x['f'][5:].split('px')[0]) > .3)]
        if not r['s1380'] or casi: m.append(('[estado-final] a 1,38 s algo todavía está entrando (saltaría al terminar)', casi or r['s1380']))
        if not r['s1600'] or len(r['s1600']) < 7 or mal: m.append(('[estado-final] a los 1,6 s todo tiene que quedar en su estado final (opacidad 1, transform none o la identidad, filter none)', mal or r['s1600']))
        lentos = [round(x) for x in r['fr'] if x > 50]; BZ_CUADROS[('entrada',) + k] = (len(r['fr']), len(lentos), round(max(r['fr'] or [0])), round(r['t']))
        if len(lentos) > 2: m.append(('[tirones-entrada] cuadros de más de 50 ms durante la entrada', lentos))
        if errs: m.append(('[consola] errores de consola', errs[:2]))
        await ctx.close()
        if m: malos.append((k, m))
    if not ROMPER: print('      cuadros de la entrada (cuántos, de más de 50 ms, el más largo en ms, cuándo arrancó desde que se abrió la página en ms; la escena de día llega a los 0,8 s): ' + ' · '.join(f'{k[1:]}: {v}' for k, v in BZ_CUADROS.items() if k[0] == 'entrada'))
    if malos: return f'la entrada: {malos[:2]}'
# Revisión 8 (2) · el texto de la bienvenida no espera a la escena: con las 7 capas atrasadas 1,5 s y 3 s CADA UNA (servidor que tarda en cada pedido barrio-*), desde que se arma la bienvenida
# (la sección entra al DOM): el título entero a la vista (opacidad ≥ 0,95) en 1 s o menos y «Empezar» en 1,5 s o menos; la escena no se ve hasta que sus capas están (opacidad 0 sin bz-listo) y después sí;
# la cámara no anda mientras la escena todavía no está entera. Cada 50 ms se anota la opacidad del título, de «Empezar» y de la escena, y la animación de la cámara.
JS_TXT = """(()=>{window.__tx={m:[]};const iv=setInterval(()=>{const s=document.querySelector('#view .onb-barrio');if(!s)return;if(!__tx.t0){__tx.t0=performance.now();__tx.nav=Math.round(__tx.t0)}
 const o=e=>e?+(+getComputedStyle(e).opacity).toFixed(3):null,c=s.querySelector('.bz-camara');__tx.m.push([Math.round(performance.now()-__tx.t0),o(s.querySelector('.bz-texto h1')),o(s.querySelector('[data-action=onb-next]')),o(s.querySelector('.bz-cuadro')),s.classList.contains('bz-listo')?1:0,c?getComputedStyle(c).animationName:'']);
 if(performance.now()-__tx.t0>6500)clearInterval(iv)},50)})()"""
class _Atrasa(_hs.SimpleHTTPRequestHandler):
    DEL = 0
    def log_message(s, *a): pass
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(s):
        if 'barrio-' in s.path: _time.sleep(s.DEL)
        return super().do_GET()
_SRV_AT = {}
def servidor_atrasa(d):
    if d not in _SRV_AT:
        h = type('_At', (_Atrasa,), {'DEL': d}); sv = _hs.ThreadingHTTPServer(('127.0.0.1', 0), _ft.partial(h, directory=APP)); _th.Thread(target=sv.serve_forever, daemon=True).start(); _SRV_AT[d] = sv
    return f'http://127.0.0.1:{_SRV_AT[d].server_address[1]}/'
VTXT = [V('.onb.onb-barrio:not(.bz-listo) .bz-texto>*{opacity:0!important}', '[espera]'), V('.bz-camara{animation:bzDeriva 70s ease-in-out infinite alternate!important}', '[camara]'),
        V('.onb.onb-barrio:not(.bz-listo) .bz-cuadro{opacity:1!important}', '[escena-antes]')]
BZ_TXT = {}
@ck('bienvenida-barrio-texto-no-espera-a-la-escena', 'pro', multi=True, var=VTXT)
async def _(b, o):
    malos = []
    for d in (1.5, 3.0):
        for tema, W, H in (('light', 390, 844), ('dark', 375, 667)):
            ctx0, pg0 = await o(W=W, H=H, tema=tema); arch = pg0.url.split('/')[-1].split('?')[0]
            ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, locale='es-CR', color_scheme=tema, has_touch=True, service_workers='block')
            await ctx.add_init_script(JS_TXT); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            if ROMPER and VACT.get('css'): await ctx.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const st=document.createElement('style');st.textContent=%s;document.head.appendChild(st)})" % json.dumps(VACT['css']))
            await pg.goto(servidor_atrasa(d) + arch, wait_until='commit'); await esp(pg, int(d * 1000) + 4500)
            r = await ev(pg, "(()=>({nav:__tx.nav,m:__tx.m}))()"); await ctx.close()
            mm = r['m']; k = (d, tema, W, H); m = []
            tit = next((x[0] for x in mm if x[1] is not None and x[1] >= .95), None); emp = next((x[0] for x in mm if x[2] is not None and x[2] >= .95), None)
            lis = next((x[0] for x in mm if x[4]), None); esc = next((x[0] for x in mm if x[3] is not None and x[3] >= .99), None)
            antes = [x for x in mm if not x[4] and x[3] and x[3] > 0]; cam = [x for x in mm if x[5] not in ('', 'none') and (x[3] or 0) < .99]
            BZ_TXT[k] = dict(nav=r['nav'], titulo=tit, empezar=emp, escena_lista=lis, escena_entera=esc)
            if tit is None or tit > 1000: m.append(('[espera] el título tiene que estar a la vista en 1 s o menos', tit))
            if emp is None or emp > 1500: m.append(('[espera] «Empezar» tiene que estar a la vista en 1,5 s o menos', emp))
            if antes: m.append(('[escena-antes] la escena se ve antes de que lleguen sus capas', antes[:2]))
            if lis is None or esc is None: m.append(('[escena] la escena no llegó', lis, esc))
            if cam: m.append(('[camara] la cámara anda con la escena sin terminar de entrar', cam[:2]))
            if errs: m.append(('[consola]', errs[:2]))
            if m: malos.append((k, m))
    if not ROMPER: print('      con las capas atrasadas (s, tema, tamaño: ms desde que se arma la bienvenida hasta el título entero, «Empezar» entero, la escena lista y entera; nav = ms desde que abrió la página): ' + ' · '.join(f'{k}: {v}' for k, v in BZ_TXT.items()))
    if malos: return f'el texto y la escena con la red lenta: {malos[:2]}'
VREDU = [VS("if(matchMedia('(prefers-reduced-motion:reduce)').matches){bzYa=true;s.classList.add('bz-listo','bz-fin');return;}", "", '[reducir-primer-cuadro]')]
@ck('bienvenida-barrio-reducir-movimiento-todo-visible-en-el-primer-cuadro', 'pro', multi=True, var=VREDU)
async def _(b, o):
    malos = []
    for tema in ('light', 'dark'):
        ctx, pg = await o(W=390, H=844, tema=tema, reducir=True)
        r = await ev(pg, """()=>new Promise(res=>{bzOlvida();document.body.classList.add('menos-texto');document.getElementById('view').innerHTML='';S.onboarded=false;onbStep=0;save();render(true);
          const s=document.querySelector('#view .onb-barrio'),E=[s.querySelector('.bz-cuadro'),...s.querySelectorAll('.bz-texto>*')],o=()=>E.map(e=>getComputedStyle(e).opacity+'|'+getComputedStyle(e).transform);
          const a=o();requestAnimationFrame(()=>res({sinc:a,cuadro1:o()}))})""")
        for fase in ('sinc', 'cuadro1'):
            mal = [x for x in r[fase] if x != '1|none']
            if mal: malos.append((tema, fase, '[reducir-primer-cuadro] con «reducir movimiento» todo tiene que verse desde el primer cuadro', mal)); break
    if malos: return f'reducir movimiento: {malos[:2]}'
# Recargar o tocar el tema no repiten la entrada; al tocar el tema la escena es la misma (la cámara no salta) y las capas de día y noche se funden; «Borrar todo» sí la repite.
JS_ESTADO = "(()=>{const h=document.querySelector('#view .bz-texto h1'),c=document.querySelector('#view .bz-camara'),n=document.querySelector('#view .bz-noche');return {h1:h?+getComputedStyle(h).opacity:null,x:c?new DOMMatrix(getComputedStyle(c).transform).m41:null,noche:n?+getComputedStyle(n).opacity:null,entrando:document.getAnimations().filter(a=>/^bzEntra/.test(a.animationName||'')&&a.playState==='running').length,paso:onbStep,on:onb()}})()"
VREP = [VS("if(s0&&s0.isConnected){", "if(false){", '[salto-tema]'), VS("if(s0&&s0.isConnected){", "if(s0&&s0.isConnected&&bzOlvida()){", '[repite-tema]'),
        VS("const entra=!bzVisto()", "const entra=!bzYa", '[repite-recargar]'), VS("bzOlvida();onbStep=0;onbWarned=false;", "onbStep=0;onbWarned=false;", '[borrar-sin-entrada]')]
@ck('bienvenida-barrio-entrada-no-se-repite-y-borrar-todo-la-repite', 'pro', multi=True, var=VREP)
async def _(b, o):
    m = []
    ctx, pg = await bz_abrir(o, 390, 844, 'light'); await esp(pg, 2000)
    a = await ev(pg, JS_ESTADO)
    await pg.click('.brand-bar [data-action=theme]'); await esp(pg, 120); r1 = await ev(pg, JS_ESTADO); await esp(pg, 150); r2 = await ev(pg, JS_ESTADO)
    if r1['entrando'] or r1['h1'] != 1: m.append(('[repite-tema] tocar el tema repitió la entrada', r1))
    if r1['x'] is None or abs(r1['x'] - a['x']) > 3: m.append(('[salto-tema] al tocar el tema la cámara saltó (la escena se rearmó)', a['x'], r1['x']))
    if r2['noche'] is None or not (0 < r2['noche'] < 1): m.append(('[salto-tema] [sin-fundido] las capas de día y noche no se fundieron (a los 0,27 s la de noche tiene que ir a medias)', r2['noche']))
    await pg.reload(); await esp(pg, 250); r3 = await ev(pg, JS_ESTADO)
    if not r3['on'] or r3['paso'] != 0 or r3['entrando'] or r3['h1'] != 1: m.append(('[repite-recargar] recargar repitió la entrada (o sacó de la bienvenida)', r3))
    ctx2, pg2 = await o(W=390, H=844, tema='light'); await ajustes(pg2)
    await pg2.click('#view [data-action=reset]'); await esp(pg2, 700); await pg2.click('#confirmYes'); await esp(pg2, 500); r4 = await ev(pg2, JS_ESTADO)
    if not r4['on'] or r4['paso'] != 0 or not r4['entrando']: m.append(('[borrar-sin-entrada] después de «Borrar todo» la entrada tiene que volver a pasar', r4))
    if m: return f'repetir la entrada: {m}'
# Solo transform y opacity (desde la revisión 8, también el título: el blur animado tumbaba WebKit); will-change solo en la cámara; y los cuadros de más de 50 ms durante 3 s de cámara (390 × 844 y 320 × 568, día y noche).
JS_ANIMS = """()=>{const v=document.getElementById('view'),P=new Set(['offset','easing','composite','computedOffset']),mal=[];
 for(const a of document.getAnimations()){const t=a.effect&&a.effect.target;if(!t||!v.contains(t))continue;const ps=new Set();for(const k of a.effect.getKeyframes())for(const p in k)if(!P.has(p))ps.add(p);
  for(const p of ps){if(p==='transform'||p==='opacity')continue; /* revisión 8 (6): ya no se perdona el filter del título */mal.push((a.animationName||a.transitionProperty)+':'+p+' en '+(t.className||t.tagName))}}
 const wc=[...v.querySelectorAll('*')].filter(e=>getComputedStyle(e).willChange!=='auto').map(e=>e.className);
 return {mal:mal,wc:wc,n:document.getAnimations().length}}"""
JS_CUADROS = "()=>new Promise(res=>{const fr=[];let last=performance.now(),t0=last;const f=n=>{fr.push(n-last);last=n;if(n-t0<3000)requestAnimationFrame(f);else res(fr)};requestAnimationFrame(f)})"
VANIM = [V('.bz-fin .bz-camara{animation:bzIzq 9s linear infinite alternate!important}@keyframes bzIzq{from{left:0}to{left:-250px}}', '[solo-transform]'), V('.bz-perro{will-change:transform}', '[will-change]'),
         V('.bz-fin .bz-perro{animation-name:bzRespiraAlto!important}@keyframes bzRespiraAlto{from{margin-top:0}to{margin-top:3px}}', '[solo-transform]'),
         dict(k='sab', c="setInterval(()=>{const t=performance.now();while(performance.now()-t<70){}},120)", e='[tirones]')]   # el último prueba el contador (hilo ocupado), no la página
@ck('bienvenida-barrio-solo-transform-y-cuadros', 'pro', multi=True, var=VANIM)
async def _(b, o):
    malos = []
    for tema in ('light', 'dark'):
        for W, H in ((390, 844), (320, 568)):
            ctx, pg = await bz_abrir(o, W, H, tema); mon = f'{W}x{H}'
            r = await ev(pg, JS_ANIMS); fr = await ev(pg, JS_CUADROS)
            lentos = [round(x) for x in fr if x > 50]; BZ_CUADROS[('camara', tema, mon)] = (len(fr), len(lentos), round(max(fr)))
            if r['mal']: malos.append((tema, mon, '[solo-transform] se anima algo que no es transform ni opacity', r['mal'][:3]))
            if r['wc'] != ['bz-camara']: malos.append((tema, mon, '[will-change] will-change tiene que estar solo en la cámara', r['wc']))
            if len(lentos) > 2: malos.append((tema, mon, '[tirones] cuadros de más de 50 ms en 3 s de cámara', len(fr), lentos[:8]))
    print('      cuadros en 3 s de cámara (tema, pantalla: cuántos, de más de 50 ms, el más largo en ms): ' + ' · '.join(f'{k[1:]}: {v}' for k, v in BZ_CUADROS.items() if k[0] == 'camara'))
    if malos: return f'animaciones y cuadros: {malos[:2]}'
# Textos claros: en píxeles, el fondo que hay detrás de cada texto es la calle lisa (no el dibujo) y el contraste de la letra contra ese fondo es 4,5 o más; en los botones, contra su propio relleno. 320/360/390, día y noche.
def moda(im):
    from collections import Counter
    c = Counter(im.getdata()); return c.most_common(1)[0][0]
def lum(c):
    v = [x / 255 for x in c[:3]]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def crt(a, b):
    x, y = lum(a), lum(b); return round((max(x, y) + .05) / (min(x, y) + .05), 2)
CALLE_RGB = {'light': (199, 223, 247), 'dark': (50, 61, 91)}
VCON = [V('.bz-texto .lead{color:var(--accent-soft)!important}', '[contraste]'), V('.bz-texto .eyebrow{color:var(--hair)!important}', '[contraste]'),
        V('.bz-calle{margin-top:-300px!important}', '[sobre-dibujo]'), V('.bz-texto .onb-promise{background:var(--accent-soft)}', '[sobre-dibujo]')]
BZ_CONTRASTE = {}
@ck('bienvenida-barrio-textos-claros-en-pixeles', 'pro', multi=True, var=VCON)
async def _(b, o):
    import io, re as _re
    from PIL import Image
    malos = []
    for tema in ('light', 'dark'):
        for W, H in ((390, 844), (360, 740), (320, 568)):
            ctx, pg = await bz_abrir(o, W, H, tema)
            for sel in ('.bz-texto .eyebrow', '.bz-texto h1', '.bz-texto .lead', '.bz-texto .onb-promise', '.bz-texto .onb-priv', '.bz-texto [data-action=onb-next]', '.bz-texto [data-action=onb-demo]'):
                el = await pg.query_selector('#view ' + sel)
                await el.evaluate("e=>{const c=e.closest('.bz-calle');if(c&&c.scrollHeight>c.clientHeight+1){c.scrollTop=0;c.scrollTop=e.getBoundingClientRect().top-c.getBoundingClientRect().top-8;}}"); await esp(pg, 80)   # cuando la calle hace scroll (320×568), cada texto arriba de la caja: «Empezar» pegado abajo no lo tapa
                col = await el.evaluate("e=>getComputedStyle(e).color"); fg = tuple(int(x) for x in _re.findall(r'\d+', col)[:3])
                im = Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); bg = moda(im); r_ = crt(fg, bg)
                boton = 'data-action' in sel
                BZ_CONTRASTE[(tema, W, sel.split()[-1])] = r_
                if not boton and max(abs(bg[k] - CALLE_RGB[tema][k]) for k in range(3)) > 8: malos.append((tema, W, sel, '[sobre-dibujo] detrás del texto no está la calle lisa', bg, CALLE_RGB[tema]))
                if r_ < 4.5: malos.append((tema, W, sel, '[contraste] contraste menor que 4,5', fg, bg, r_))
    if not ROMPER: print('      contraste en píxeles (letra contra el fondo real): ' + ' · '.join(f'{k[0]} {k[1]} {k[2]}: {v}' for k, v in BZ_CONTRASTE.items() if k[1] in (390, 320)))
    if malos: return f'textos claros: {malos[:2]}'
# Arreglo del 14 oct (tarde): «Ver con datos de ejemplo» se distingue como tocable sobre la calle (subrayado, como el enlace de la maqueta del barrio) y su letra pasa 4,5 contra lo que tiene detrás, en píxeles (390 y 320, día y noche).
VDEMO = [V('.onb.onb-barrio [data-action=onb-demo]{text-decoration:none!important}', '[subrayado]'), V('#view .onb-barrio [data-action=onb-demo]{color:var(--hair)!important}', '[contraste]')]
BZ_DEMO = {}
@ck('bienvenida-barrio-ver-con-datos-de-ejemplo-se-ve-tocable', 'pro', multi=True, var=VDEMO)
async def _(b, o):
    import io, re as _re
    from PIL import Image
    malos = []
    for tema in ('light', 'dark'):
        for W, H in ((390, 844), (320, 568)):
            ctx, pg = await bz_abrir(o, W, H, tema)
            el = await pg.query_selector('#view .onb-barrio [data-action=onb-demo]')
            await el.evaluate("e=>e.scrollIntoView({block:'center'})"); await esp(pg, 80)
            d = await el.evaluate("e=>{const c=getComputedStyle(e);return {deco:c.textDecorationLine,col:c.color,bg:c.backgroundColor}}")
            fg = tuple(int(x) for x in _re.findall(r'\d+', d['col'])[:3])
            im = Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); bg = moda(im); r_ = crt(fg, bg)
            fill = tuple(int(x) for x in _re.findall(r'\d+', d['bg'])[:3]); rf = crt(fill, CALLE_RGB[tema])
            BZ_DEMO[(tema, W)] = (r_, rf, d['deco'])
            if 'underline' not in d['deco']: malos.append((tema, W, '[subrayado] no se distingue como tocable (sin subrayado)', d['deco']))
            if r_ < 4.5: malos.append((tema, W, '[contraste] la letra contra lo que tiene detrás da menos de 4,5', fg, bg, r_))
    if not ROMPER: print('      «Ver con datos de ejemplo» (letra contra lo de atrás en píxeles, relleno contra la calle, subrayado): ' + ' · '.join(f'{k[0]} {k[1]}: {v}' for k, v in BZ_DEMO.items()))
    if malos: return f'«Ver con datos de ejemplo»: {malos[:2]}'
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
BZ_INI, BZ_FIN = '/* Q · BARRIO (inicio)', '/* Q · BARRIO (fin) */'
def codigo(src):
    if '(?' + '<' in src: return 'trae un lookbehind'
    # 14 oct (tarde): el CSS de la bienvenida del barrio (bloque 13) trae el ÚNICO color nuevo, --calle (#323D5B de noche, #C7DFF7 de día), en dos líneas con :root.light; se mide aparte y se quita antes de comparar los :root con la O
    if src.count(BZ_INI) != 1 or src.count(BZ_FIN) != 1: return 'falta el bloque del barrio en el CSS'
    i, j = src.index(BZ_INI), src.index(BZ_FIN); bz = src[i:j]
    cols = re.findall(r'#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(', re.sub(r'(-webkit-)?mask-image:[^;}]*', '', re.sub(r'/\*.*?\*/', '', bz, flags=re.S)))   # la máscara (#000 = opaco) es transparencia, no un color que se vea
    if sorted(cols) != ['#323D5B', '#C7DFF7'] or re.findall(r'--calle:(#[0-9A-F]{6})', bz) != ['#323D5B', '#C7DFF7']: return f'el bloque del barrio trae colores fuera de --calle: {cols}'
    src = src[:i] + src[j:]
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
# ======================================================================= 14 · la franja del pago, arriba (14 oct, 18:42 UTC, Wilmer: «Me gusta la B, solo no quiero que sea siempre un festejo GIGANTE…»)
# Solo los pagos: «Ya pagué» de la tarjeta de Hoy, la fila deslizable de Deudas y «Me cayó plata extra». Se mide lo que pinta el navegador (cajas, clases, estilos calculados, cuadro por cuadro).
# Cada sabotaje (var=) rompe una sola cosa y el mensaje tiene que traer su etiqueta.
JS_PB = """()=>{const e=document.getElementById('paybar'),r=e.getBoundingClientRect(),cs=getComputedStyle(e),q=id=>{const x=document.getElementById(id),b=x.getBoundingClientRect();return {l:b.left,r:b.right,t:b.top,b:b.bottom,w:b.width,h:b.height,sw:x.scrollWidth,cw:x.clientWidth,sh:x.scrollHeight,ch:x.clientHeight,tx:x.textContent}};
 const p=S.payments[S.payments.length-1],d=p&&S.debts.find(x=>x.id===p.debt),fc=document.querySelector('#view .focus-card');
 return {on:e.classList.contains('on'),vis:cs.visibility,op:+cs.opacity,l:r.left,r:r.right,t:r.top,b:r.bottom,h:r.height,W:innerWidth,H:innerHeight,A:q('pbA'),B:q('pbB'),U:q('pbUndo'),role:e.getAttribute('role'),live:e.getAttribute('aria-live'),
  toast:document.getElementById('toast').classList.contains('on'),toastx:document.getElementById('toast').textContent,card:fc?fc.innerText.replace(/\\s+/g,' ').trim():null,name:d?d.name:null,horas:hrs(hoursFloor()-window.__h0),qb:t('pay_toast',{hours:hrs(hoursFloor()-window.__h0)}),monto:p?money(p.total):null,undo:t('undo'),lang:S.lang}}"""
def caja(pg, sel): return ev(pg, "(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom}}", sel)
async def pb_pagar(pg, via):
    """paga como la persona: toca el botón y confirma. Devuelve la caja del botón tocado (en pantalla, al tocarlo) y el texto de la tarjeta de Hoy antes."""
    await ev(pg, "payBarOff();window.__h0=hoursFloor()"); await esp(pg, 350)
    antes = None
    if via == 'hoy':
        await ir(pg, 'today', 900); antes = await ev(pg, "(()=>{const f=document.querySelector('#view .focus-card');return f?f.innerText.replace(/\\s+/g,' ').trim():null})()")
        sel = '#view .focus-card [data-action=pay]'
        if not await ev(pg, "!!document.querySelector('#view .focus-card [data-action=pay]')"): sel = '#view [data-action=pay]'
        bt = await caja(pg, sel); await pg.click(sel); await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]')
    elif via == 'lista':
        await ir(pg, 'debts', 900)
        if not await ev(pg, "!!document.querySelector('#view .lsw .lsw-pay')"): await ev(pg, "dList=!dList;render(true)"); await esp(pg, 600)
        await ev(pg, "(()=>{const w=document.querySelector('#view .lsw-pay').closest('.lsw');w.scrollIntoView({block:'center'});w.classList.add('open')})()"); await esp(pg, 450)
        bt = await caja(pg, '#view .lsw.open .lsw-pay'); await pg.click('#view .lsw.open .lsw-pay'); await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]')
    else:
        await ir(pg, 'today', 900); await ev(pg, "document.querySelector('#view [data-action=extra]').scrollIntoView({block:'center'})"); await esp(pg, 300)
        bt = await caja(pg, '#view [data-action=extra]'); await pg.click('#view [data-action=extra]'); await esp(pg, 700)
        await pg.fill('#xAmt', '10000'); await pg.click('#sheet [data-action=extra-confirm]')
    await esp(pg, 800)
    return bt, antes
PB_ALTOS = {}
def pb_mal(r, bt, antes, via, k):
    m = []; es = r['lang'] == 'es'
    if not r['on'] or r['vis'] != 'visible' or r['op'] < .99: m.append((k, via, '[franja] no está a la vista después del pago', r['on'], r['vis'], r['op']))
    if r['toast'] and r['toastx'] == r['B']['tx']: m.append((k, via, '[franja] el pago salió en el aviso de abajo', r['toastx']))   # los logros nuevos («Logro nuevo: …») siguen abajo, como siempre
    if r['b'] > r['H'] / 2: m.append((k, via, '[mitad] la franja baja de la mitad de la pantalla', round(r['b']), r['H']))
    if bt and not (r['b'] <= bt['t'] or r['t'] >= bt['b'] or r['r'] <= bt['l'] or r['l'] >= bt['r']): m.append((k, via, '[cruza] la franja tapa el botón tocado', [round(r['t']), round(r['b'])], bt))
    if abs(r['l'] - 16) > .5 or abs(r['W'] - 16 - r['r']) > .5: m.append((k, via, '[margen] 16 px a cada lado', r['l'], r['W'] - r['r']))
    if not (72 <= r['h'] <= 120): m.append((k, via, '[alto] fuera de 72–120 px (84 con una línea fuerte; con un nombre largo a 320 la línea fuerte va en dos y crece: el texto no se corta; revisión 8 (5): con el «·» pegado al nombre, «Préstamo Popular» a 320 en español va en tres renglones abajo y llega a 114 px; el tope era 110)', round(r['h'], 1)))
    for n in ('A', 'B', 'U'):
        x = r[n]
        if x['sw'] > x['cw'] + 1 or x['sh'] > x['ch'] + 1 or x['l'] < r['l'] or x['r'] > r['r'] or x['t'] < r['t'] or x['b'] > r['b']: m.append((k, via, f'[corta] el texto {n} se corta o se sale', x)); break
    # arreglo del 14 oct (tarde): línea fuerte = pay_toast (el texto de siempre; t() pone «1 hora» en singular); línea chica = el nombre de la deuda · el monto pagado (S.payments, money()); sin ✓ en el texto
    qa = r['qb']; qb = f"{r['name']}\u00a0· {r['monto']}"   # revisión 8 (5): el espacio de antes del «·» no se corta (U+00A0)
    if not qa.startswith('Pago anotado. ' if es else 'Payment saved. ') or r['horas'] not in qa: m.append((k, via, '[texto] pay_toast cambió', qa))
    if '✓' in r['A']['tx'] + r['B']['tx']: m.append((k, via, '[texto] el ✓ quedó también en el texto', r['A']['tx'], r['B']['tx']))
    if r['A']['tx'] != qa or r['B']['tx'] != qb or r['U']['tx'] != ('Deshacer' if es else 'Undo'): m.append((k, via, '[texto]', r['A']['tx'], r['B']['tx'], r['U']['tx'], qa, qb))
    if r['role'] != 'status' or r['live'] != 'polite': m.append((k, via, '[aria]', r['role'], r['live']))
    if via == 'hoy' and (not antes or antes == r['card']): m.append((k, via, '[siguiente] la tarjeta de Hoy no pasó al pago siguiente', antes, r['card']))
    PB_ALTOS[(k, via)] = (round(r['t']), round(r['b']), round(r['h']), bt and round(bt['t']))
    return m
VPB = [V('.paybar{top:auto!important;bottom:150px!important}', '[mitad]'),
       V('.paybar{top:auto!important;bottom:calc(100vh - 470px)!important}', '[cruza]'),
       V('.paybar{left:4px!important;right:4px!important}', '[margen]'),
       V('#pbB{white-space:nowrap!important;overflow:hidden!important}', '[corta]'),
       V('#pbB{padding-bottom:40px!important}', '[alto]'),
       dict(k='sab', c="(()=>{window.payBar=function(o){toast(t('pay_toast',{hours:o.hours}))}})()", e='[franja]'),
       VS("t('pay_toast',{hours:o.hours})", "t('pay_toast',{hours:o.hours+'0'})", '[texto]'),
       VS("money(o.amount)", "money(o.amount*2)", '[texto]'),
       dict(k='sab', c="document.getElementById('paybar').removeAttribute('aria-live')", e='[aria]'),
       dict(k='sab', c="(()=>{window.transition=function(fn){}})()", e='[siguiente]')]
@ck('franja-del-pago-arriba-sin-tapar-el-boton-y-sin-cortes', 'pro', multi=True, var=VPB)
async def _(b, o):
    malos = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, H in ((390, 844), (360, 740), (320, 568)):
                ctx, pg = await o(W=W, H=H, tema=tema, lang=lang)
                for via in ('hoy', 'lista', 'extra'):
                    bt, antes = await pb_pagar(pg, via); r = await ev(pg, JS_PB); n += 1
                    malos += pb_mal(r, bt, antes, via, (lang, tema, W, H))
    if not ROMPER: print('      franja (arriba, abajo, alto; arriba del botón tocado): ' + ' · '.join(f'{k[0][0]} {k[0][1]} {k[0][2]} {k[1]}: {v[0]}–{v[1]} ({v[2]} px; botón {v[3]})' for k, v in PB_ALTOS.items() if k[0][0] == 'es' and k[0][1] == 'light') + ' · alto por ancho (mín–máx, todas las combinaciones): ' + ' · '.join(f'{W}: {min(v[2] for k, v in PB_ALTOS.items() if k[0][2] == W)}–{max(v[2] for k, v in PB_ALTOS.items() if k[0][2] == W)} px' for W in (390, 360, 320)))
    if malos: return f'la franja del pago ({n} pagos): {malos[:3]}' + ('' if ROMPER else ' ' + ' | '.join(str(m) for m in malos[3:12]))
# «Deshacer» de la franja hace lo mismo que «Deshacer el último pago» de Progreso: los dos dejan los saldos, los pagos y los stickers como antes de pagar. Con teclado: se alcanza (tabIndex 0), mide 44 × 44, con el foco adentro no se va sola, Enter pregunta.
JS_FOTO = "JSON.stringify({d:S.debts.map(d=>[d.id,d.balance]),p:S.payments.map(p=>p.id),e:(S.earned||[]).slice().sort()})"
VUN = [dict(k='sab', c="document.getElementById('pbUndo').removeAttribute('data-action')", e='[deshacer]'),
       VS("e.addEventListener('click',ev=>{if(mov){mov=false;ev.stopPropagation();ev.preventDefault();return;}payBarOff();},true);", "e.addEventListener('click',ev=>{if(mov){mov=false;ev.stopPropagation();ev.preventDefault();return;}},true);", '[cierra]'),
       dict(k='sab', c="document.getElementById('pbUndo').tabIndex=-1", e='[teclado]'),
       V('.pb-undo{min-height:0!important;height:32px!important}', '[44]'),
       VS("e.addEventListener('focusin',()=>clearTimeout(pbT));", "e.addEventListener('focusin',()=>{});", '[foco]')]
@ck('franja-del-pago-deshacer-igual-que-el-de-progreso', 'pro', multi=True, var=VUN)
async def _(b, o):
    malos = []
    for lang in ('es', 'en'):
        # 1 · Deshacer de la franja
        ctx, pg = await o(lang=lang); antes = await ev(pg, JS_FOTO)
        await pb_pagar(pg, 'hoy'); pago = await ev(pg, JS_FOTO)
        if pago == antes: malos.append((lang, '[deshacer] el pago no se anotó', pago))
        await pg.click('#pbUndo'); await esp(pg, 400)
        r = await ev(pg, "({ask:document.getElementById('confirm').classList.contains('open'),on:document.getElementById('paybar').classList.contains('on')})")
        if r['on']: malos.append((lang, '[cierra] tocar «Deshacer» deja la franja', r))
        if not r['ask']: malos.append((lang, '[deshacer] «Deshacer» no pregunta como el de Progreso', r))
        else: await pg.click('#confirmYes'); await esp(pg, 700)
        f1 = await ev(pg, JS_FOTO)
        # 2 · Deshacer de Progreso (el de hoy), mismo pago
        ctx2, pg2 = await o(lang=lang); await pb_pagar(pg2, 'hoy'); await ir(pg2, 'progress', 900)
        await ev(pg2, "payBarOff();document.querySelector('#view [data-action=undo-pay]').scrollIntoView({block:'center'})"); await esp(pg2, 300)
        await pg2.click('#view [data-action=undo-pay]'); await esp(pg2, 400); await pg2.click('#confirmYes'); await esp(pg2, 700)
        f2 = await ev(pg2, JS_FOTO)
        if f1 != antes or f1 != f2: malos.append((lang, '[deshacer] no deja todo como antes o no es igual que el de Progreso', f1 == antes, f1 == f2))
        # 3 · teclado
        ctx3, pg3 = await o(lang=lang); await pb_pagar(pg3, 'extra')
        k = await ev(pg3, "(()=>{const u=document.getElementById('pbUndo'),r=u.getBoundingClientRect();return {ti:u.tabIndex,dis:u.disabled,w:r.width,h:r.height,tag:u.tagName}})()")
        if k['ti'] < 0 or k['dis'] or k['tag'] != 'BUTTON': malos.append((lang, '[teclado] «Deshacer» no se alcanza con Tab', k))
        if k['w'] < 44 or k['h'] < 44: malos.append((lang, '[44] «Deshacer» más chico que 44 × 44', k))
        await pg3.focus('#pbUndo'); await esp(pg3, 4600)
        on = await ev(pg3, "document.getElementById('paybar').classList.contains('on')")
        if not on: malos.append((lang, '[foco] con el foco en «Deshacer» la franja se fue sola'))
        await pg3.keyboard.press('Enter'); await esp(pg3, 400)
        if not await ev(pg3, "document.getElementById('confirm').classList.contains('open')"): malos.append((lang, '[teclado] Enter en «Deshacer» no pregunta'))
    if malos: return f'«Deshacer» de la franja: {malos[:3]}'
# Dura ~4 s y se va sola subiendo; tocarla o deslizarla hacia arriba la cierra (sin deshacer); un roce chico no; Escape la cierra; en el recorrido espera; entra moviéndose (250 ms) y el ✓ hace pop; con «reducir movimiento», ningún transform se anima.
JS_PB_CUADROS = """(ms)=>new Promise(res=>{const e=document.getElementById('paybar'),k=e.querySelector('.pb-ok'),o=[];const t0=performance.now();
 const sc=x=>{const m=(x||'').match(/matrix\\(([^)]+)\\)/);if(!m)return x==='none'?{a:1,ty:0}:null;const v=m[1].split(',').map(Number);return {a:v[0],ty:v[5]}};
 (function f(){const a=sc(getComputedStyle(e).transform),b=sc(getComputedStyle(k).transform);o.push({t:Math.round(performance.now()-t0),ty:a?a.ty:null,s:b?b.a:null,raw:getComputedStyle(e).transform,op:+getComputedStyle(e).opacity});if(performance.now()-t0<ms)requestAnimationFrame(f);else res(o)})();})"""
VDU = [VS("pbT=setTimeout(payBarOff,4000)", "pbT=setTimeout(payBarOff,7000)", '[dura]'),
       VS("e.addEventListener('click',ev=>{if(mov){mov=false;ev.stopPropagation();ev.preventDefault();return;}payBarOff();},true);", "e.addEventListener('click',ev=>{if(mov){mov=false;ev.stopPropagation();ev.preventDefault();return;}},true);", '[toca]'),
       VS("if(mov&&dy<-28)payBarOff();", "if(false)payBarOff();", '[desliza]'),
       VS("if(Math.abs(ev.clientY-y0)>6)mov=true;", "if(Math.abs(ev.clientY-y0)>1)mov=true;", '[roce]'),
       VS("if(ev.key==='Escape'){ev.stopPropagation();payBarOff();}", "if(false){}", '[escape]'),
       VS("if(tourI>=0){toastLater.push(m);return;}if(m&&typeof m==='object'){payBar(m);return;}", "if(m&&typeof m==='object'){payBar(m);return;}if(tourI>=0){toastLater.push(m);return;}", '[recorrido]'),
       V('.paybar,.paybar.on{transition:opacity .25s,visibility 0s!important}', '[entrada]'),
       V('.paybar.on .pb-ok{animation:none!important}', '[pop]'),
       V('@media (prefers-reduced-motion:reduce){.paybar{transform:translateY(-200px)!important;transition:transform .25s,opacity .25s!important}.paybar.on{transform:none!important}.paybar.on .pb-ok{animation:pbPop .3s both!important}}', '[reducir]')]
PB_MOV = {}
@ck('franja-del-pago-dura-4-s-se-cierra-y-reducir-movimiento', 'pro', multi=True, var=VDU)
async def _(b, o):
    malos = []
    ctx, pg = await o()
    # dura: de que aparece a que se quita la clase on (el pago real, desde Hoy)
    await ev(pg, "window.__pbT=[];new MutationObserver(()=>window.__pbT.push([performance.now(),document.getElementById('paybar').classList.contains('on')])).observe(document.getElementById('paybar'),{attributes:true,attributeFilter:['class']})")
    await pb_pagar(pg, 'hoy'); await esp(pg, 4600)
    tt = await ev(pg, "window.__pbT")
    ons = [x[0] for x in tt if x[1]]; offs = [x[0] for x in tt if not x[1] and ons and x[0] > ons[-1]]
    dur = round(offs[0] - ons[-1]) if ons and offs else None; PB_MOV['dura'] = dur
    if dur is None or not (3800 <= dur <= 4400): malos.append(('[dura] no se fue sola a los ~4 s', dur, tt[-4:]))
    # tocarla: se cierra y no deshace
    n0 = await ev(pg, "S.payments.length"); await ev(pg, "toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'})"); await esp(pg, 400)
    await pg.click('#pbA'); await esp(pg, 450)
    r = await ev(pg, "({on:document.getElementById('paybar').classList.contains('on'),n:S.payments.length,ask:document.getElementById('confirm').classList.contains('open')})")
    if r['on'] or r['n'] != n0 or r['ask']: malos.append(('[toca] tocarla no la cierra o hace otra cosa', r))
    # deslizar hacia arriba la cierra; un roce de 4 px no
    async def arrastre(dy):
        await ev(pg, "toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'})"); await esp(pg, 400)
        c = await caja(pg, '#pbA'); x, y = c['l'] + 10, (c['t'] + c['b']) / 2
        await pg.mouse.move(x, y); await pg.mouse.down()
        for i in range(1, 7): await pg.mouse.move(x, y + dy * i / 6); await esp(pg, 16)
        await pg.mouse.up(); await esp(pg, 450)
        return await ev(pg, "({on:document.getElementById('paybar').classList.contains('on'),n:S.payments.length,ask:document.getElementById('confirm').classList.contains('open')})")
    r = await arrastre(-60)
    if r['on'] or r['ask']: malos.append(('[desliza] deslizar 60 px hacia arriba no la cierra', r))
    # un roce de 4 px al tocar «Deshacer» sigue siendo un toque: pregunta (no se lo come el deslizar)
    await ev(pg, "payBarOff()"); await esp(pg, 350); await ev(pg, "toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'})"); await esp(pg, 400)
    c = await caja(pg, '#pbUndo'); x, y = (c['l'] + c['r']) / 2, (c['t'] + c['b']) / 2
    await pg.mouse.move(x, y); await pg.mouse.down()
    for i in range(1, 5): await pg.mouse.move(x, y - i); await esp(pg, 16)
    await pg.mouse.up(); await esp(pg, 400)
    r = await ev(pg, "({ask:document.getElementById('confirm').classList.contains('open')})")
    if not r['ask']: malos.append(('[roce] tocar «Deshacer» con un roce de 4 px no pregunta', r))
    await ev(pg, "if(document.getElementById('confirm').classList.contains('open'))document.getElementById('confirmNo').click()"); await esp(pg, 400)
    # Escape
    await ev(pg, "payBarOff()"); await esp(pg, 350); await ev(pg, "toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'})"); await esp(pg, 300)
    await pg.focus('#pbUndo'); await pg.keyboard.press('Escape'); await esp(pg, 350)
    if await ev(pg, "document.getElementById('paybar').classList.contains('on')"): malos.append(('[escape] Escape no la cierra',))
    # recorrido: espera en la cola, como los avisos
    r = await ev(pg, "(()=>{payBarOff();const t0=tourI;tourI=0;toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'});const on=document.getElementById('paybar').classList.contains('on'),q=toastLater.some(m=>m&&m.pago);tourI=t0;toastLater=[];return {on,q}})()")
    if r['on'] or not r['q']: malos.append(('[recorrido] durante el recorrido no espera', r))
    # entrada y pop (movimiento normal), y la salida sube
    await esp(pg, 400)
    fr = await ev(pg, "(ms)=>{toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'});return (" + JS_PB_CUADROS + ")(ms)}", 450)
    ys = [f['ty'] for f in fr if f['ty'] is not None]; ss = [f['s'] for f in fr if f['s'] is not None]
    quieto = next((f['t'] for f in fr if f['ty'] == 0 and f['t'] > 0), None); PB_MOV['entrada'] = (round(min(ys)) if ys else None, quieto, round(min(ss), 2) if ss else None, round(max(ss), 3) if ss else None, len(fr))
    if not ys or min(ys) > -20 or quieto is None or quieto > 400: malos.append(('[entrada] no baja desde arriba en ~250 ms', PB_MOV['entrada']))
    if not ss or min(ss) > .75 or max(ss) < 1.04: malos.append(('[pop] el ✓ no hace pop (0,6 → 1,08 → 1)', PB_MOV['entrada']))
    fr = await ev(pg, "(ms)=>{payBarOff();return (" + JS_PB_CUADROS + ")(ms)}", 350)
    ys = [f['ty'] for f in fr if f['ty'] is not None]; PB_MOV['salida'] = round(min(ys)) if ys else None
    if not ys or min(ys) > -20: malos.append(('[entrada] al irse no sube', PB_MOV['salida']))
    # reducir movimiento: ningún transform animado, ni de la franja ni del ✓
    ctx2, pg2 = await o(reducir=True)
    fr = await ev(pg2, "(ms)=>{toast({pago:1,name:'Prueba',hours:'3',amount:1000,pid:'x'});return (" + JS_PB_CUADROS + ")(ms)}", 450)
    fr2 = await ev(pg2, "(ms)=>{payBarOff();return (" + JS_PB_CUADROS + ")(ms)}", 350)
    mov = [f for f in fr + fr2 if f['raw'] != 'none' or (f['s'] is not None and abs(f['s'] - 1) > .001)]; PB_MOV['reducir'] = (len(fr) + len(fr2), len(mov))
    if mov: malos.append(('[reducir] con «reducir movimiento» algo se mueve', mov[:2]))
    if not ROMPER: print(f"      franja: se fue sola a los {PB_MOV.get('dura')} ms · entrada (ty mínimo, quieta a los ms, pop mín, pop máx, cuadros) {PB_MOV.get('entrada')} · al irse sube hasta {PB_MOV.get('salida')} px · reducir movimiento: {PB_MOV.get('reducir')} (cuadros, con transform)")
    if malos: return f'la franja (tiempo, cierre, movimiento): {malos[:3]}'
# 14b · con la franja a la vista no salen dos avisos a la vez: el «Logro nuevo» del pago espera a que la franja se vaya y después sale abajo, como siempre.
# Se anota cada 50 ms qué hay a la vista (la franja, el aviso de abajo y su texto) desde que se confirma el pago hasta 6 s después.
JS_GRABA = "(()=>{window.__av=[];const t0=performance.now();window.__avI=setInterval(()=>{const e=document.getElementById('toast'),r=e.getBoundingClientRect();window.__av.push({t:Math.round(performance.now()-t0),pb:pbOn(),to:e.classList.contains('on'),tx:e.textContent,top:r.top,H:innerHeight})},50)})()"
VLO = [VS("function achFlush(){if(!achLater.length||sheetOpen()||askOpen()||pbOn())return;const L=achLater;achLater=[];L.forEach((m,i)=>setTimeout(function f(){if(sheetOpen()||askOpen()||pbOn()){achLater.push(m);return;}",
          "function achFlush(){if(!achLater.length||sheetOpen()||askOpen())return;const L=achLater;achLater=[];L.forEach((m,i)=>setTimeout(function f(){if(sheetOpen()||askOpen()){achLater.push(m);return;}", '[a-la-vez]'),
       VS("e._o=null;achFlush();}", "e._o=null;}", '[no-sale]')]
PB_LOGRO = {}
@ck('franja-del-pago-logro-espera-y-sale-abajo', 'pro', multi=True, var=VLO)
async def _(b, o):
    malos = []
    for lang in ('es', 'en'):
        for via, prev, nombre in (('extra', None, ('Primer pago extra', 'First extra payment')), ('lista', 'hoy', ('Dos de un solo', 'Two in one go'))):
            ctx, pg = await o(lang=lang); await pg.add_style_tag(content='.toast{display:block!important}')
            if prev: await pb_pagar(pg, prev); await esp(pg, 4800); await ev(pg, "payBarOff()"); await esp(pg, 3500)
            await ev(pg, "achLater=[];const e=document.getElementById('toast');e.classList.remove('on')")
            # paga como pb_pagar, pero empieza a anotar justo antes de confirmar
            if via == 'extra':
                await ir(pg, 'today', 900); await pg.click('#view [data-action=extra]'); await esp(pg, 700); await pg.fill('#xAmt', '10000')
                await ev(pg, JS_GRABA); await pg.click('#sheet [data-action=extra-confirm]')
            else:
                await ir(pg, 'debts', 900)
                if not await ev(pg, "!!document.querySelector('#view .lsw .lsw-pay')"): await ev(pg, "dList=!dList;render(true)"); await esp(pg, 600)
                await ev(pg, "(()=>{const w=document.querySelector('#view .lsw-pay').closest('.lsw');w.scrollIntoView({block:'center'});w.classList.add('open')})()"); await esp(pg, 450)
                await pg.click('#view .lsw.open .lsw-pay'); await esp(pg, 700); await ev(pg, JS_GRABA); await pg.click('#sheet [data-action=pay-confirm]')
            await esp(pg, 6500); av = await ev(pg, "(()=>{clearInterval(window.__avI);return window.__av})()")
            lg = [x for x in av if x['to'] and (x['tx'].startswith('Logro nuevo:') or x['tx'].startswith('New achievement:'))]
            junto = [x for x in lg if x['pb']]
            fin = max((x['t'] for x in av if x['pb']), default=None)
            k = (lang, via)
            PB_LOGRO[k] = (lg[0]['tx'] if lg else None, fin, lg[0]['t'] if lg else None)
            if junto: malos.append((k, '[a-la-vez] el logro salió con la franja a la vista', junto[0]))
            if not lg: malos.append((k, '[no-sale] el logro no salió después de la franja', fin, [x for x in av if x['to']][:1]))
            else:
                if lg[0]['tx'] != ('Logro nuevo: ' if lang == 'es' else 'New achievement: ') + nombre[0 if lang == 'es' else 1]: malos.append((k, '[logro] no es el logro esperado', lg[0]['tx']))
                if lg[0]['top'] < lg[0]['H'] / 2: malos.append((k, '[abajo] el logro no salió abajo', lg[0]))
                if fin is not None and lg[0]['t'] - fin > 1200: malos.append((k, '[no-sale] el logro tardó más de 1,2 s después de la franja', fin, lg[0]['t']))
    if not ROMPER: print('      logro con la franja (logro, la franja se fue a los ms, el logro salió a los ms): ' + ' · '.join(f'{k[0]} {k[1]}: {v}' for k, v in PB_LOGRO.items()))
    if malos: return f'el logro y la franja: {malos[:3]}'
# Revisión 8 (1, grave) · «Deshacer» desde la franja con un logro esperando en la cola: después de «Último pago deshecho.» NO puede salir «Logro nuevo: …» de ese pago.
# Paga (extra: «Primer pago extra»; lista de Deudas: «Dos de un solo»), toca «Deshacer» en la franja y «Sí» rápido (150 ms: el logro todavía está en camino) o lento (900 ms: ya volvió a la cola); anota 7 s.
VDES = [VS("function achVale(m){", "function achVale(m){return true;", '[deshecho]')]
PB_DES = {}
@ck('franja-deshacer-no-trae-el-logro-del-pago-deshecho', 'pro', multi=True, var=VDES)
async def _(b, o):
    malos = []
    for lang in ('es', 'en'):
        for via, prev, idl in (('extra', None, 'extra1'), ('lista', 'hoy', 'two')):
            for vel in (150, 900):
                ctx, pg = await o(lang=lang); await pg.add_style_tag(content='.toast{display:block!important}')
                if prev: await pb_pagar(pg, prev); await esp(pg, 4800); await ev(pg, "payBarOff()"); await esp(pg, 3500)
                await ev(pg, "achLater=[];const e=document.getElementById('toast');e.classList.remove('on')")
                if via == 'extra':
                    await ir(pg, 'today', 900); await pg.click('#view [data-action=extra]'); await esp(pg, 700); await pg.fill('#xAmt', '10000'); await pg.click('#sheet [data-action=extra-confirm]')
                else:
                    await ir(pg, 'debts', 900)
                    if not await ev(pg, "!!document.querySelector('#view .lsw .lsw-pay')"): await ev(pg, "dList=!dList;render(true)"); await esp(pg, 600)
                    await ev(pg, "(()=>{const w=document.querySelector('#view .lsw-pay').closest('.lsw');w.scrollIntoView({block:'center'});w.classList.add('open')})()"); await esp(pg, 450)
                    await pg.click('#view .lsw.open .lsw-pay'); await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]')
                await esp(pg, 1200)
                antes = await ev(pg, "({pb:pbOn(),cola:achLater.slice(),earned:(S.earned||[]).slice()})")
                await ev(pg, JS_GRABA); await pg.click('#pbUndo'); await esp(pg, vel); await pg.click('#confirmYes'); await esp(pg, 7000)
                av = await ev(pg, "(()=>{clearInterval(window.__avI);return window.__av})()"); fin = await ev(pg, "({earned:(S.earned||[]).slice(),cola:achLater.slice()})")
                txs = []
                for x in av:
                    if x['to'] and (not txs or txs[-1] != x['tx']): txs.append(x['tx'])
                k = (lang, via, vel); PB_DES[k] = txs
                if not antes['pb'] or not antes['cola']: malos.append((k, '[prueba] antes de Deshacer tiene que estar la franja y el logro en la cola', antes)); continue
                if not any(x in ('Último pago deshecho.', 'Last payment undone.') for x in txs): malos.append((k, '[prueba] no salió «Último pago deshecho.»', txs))
                lg = [x for x in txs if x.startswith('Logro nuevo:') or x.startswith('New achievement:')]
                if lg: malos.append((k, '[deshecho] salió el logro de un pago deshecho', txs, fin))
                if fin['cola']: malos.append((k, '[deshecho] el logro sigue en la cola', fin['cola']))
    if not ROMPER: print('      Deshacer desde la franja (idioma, pago, ms hasta «Sí»: avisos de abajo después): ' + ' · '.join(f'{k}: {v}' for k, v in PB_DES.items()))
    if malos: return f'Deshacer con un logro en la cola: {malos[:3]}'
# Revisión 8 (4) · al abrirse una hoja la franja del pago se cierra (sin deshacer). A 320×568 y 390×844: paga en Hoy, y antes de 4 s abre «Ya pagué» otra vez o «Me cayó plata extra».
# Con la hoja abierta: la franja no está (ni a la vista ni encima: en su lugar se toca la hoja o el velo), el pago sigue anotado y no salió «Último pago deshecho.».
JS_HF = """(()=>{const p=document.getElementById('paybar'),r=p.getBoundingClientRect(),cs=getComputedStyle(p),el=document.elementFromPoint(innerWidth/2,Math.max(20,(r.top+r.bottom)/2));
 return {pb:pbOn(),vis:cs.visibility,op:+cs.opacity,hoja:sheetOpen(),encima:el?(el.closest('#paybar')?'franja':el.closest('#sheet')?'hoja':(el.id||el.className||el.tagName)):null,pagos:S.payments.length}})()"""
VHF = [VS("function openSheet(html,re,fo){if(pbOn())payBarOff();", "function openSheet(html,re,fo){", '[tapa]')]
PB_HF = {}
@ck('franja-se-cierra-al-abrir-una-hoja', 'pro', multi=True, var=VHF)
async def _(b, o):
    malos = []
    for W, H in ((320, 568), (390, 844)):
        for otra in ('pay', 'extra'):
            ctx, pg = await o(W=W, H=H); await pg.add_style_tag(content='.toast{display:block!important}'); await ir(pg, 'today', 900)
            await pg.click('#view .focus-card [data-action=pay]'); await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]'); await esp(pg, 1300)
            a = await ev(pg, "({pb:pbOn(),pagos:S.payments.length})")
            await ev(pg, JS_GRABA)
            await pg.click('#view .focus-card [data-action=pay]' if otra == 'pay' else '#view [data-action=extra]'); await esp(pg, 700)
            r = await ev(pg, JS_HF); av = await ev(pg, "(()=>{clearInterval(window.__avI);return window.__av.filter(x=>x.to).map(x=>x.tx)})()")
            k = (W, H, otra); PB_HF[k] = (a['pb'], r['pb'], r['encima'], r['hoja'])
            if not a['pb'] or not r['hoja']: malos.append((k, '[prueba] tiene que estar la franja antes y la hoja abierta después', a, r)); continue
            if r['pb'] or r['vis'] != 'hidden' or r['encima'] == 'franja': malos.append((k, '[tapa] con la hoja abierta la franja sigue ahí', r))
            if r['pagos'] != a['pagos'] or any(x in ('Último pago deshecho.', 'Last payment undone.') for x in av): malos.append((k, '[deshace] cerrar la franja no puede deshacer el pago', a, r, av))
            await ctx.close()
    if not ROMPER: print('      franja y hoja (ancho, alto, hoja: franja antes, franja con la hoja, qué hay donde estaba la franja, hoja abierta): ' + ' · '.join(f'{k}: {v}' for k, v in PB_HF.items()))
    if malos: return f'la franja y la hoja: {malos[:3]}'
# Revisión 8 (5) · el « · » de la línea chica nunca empieza renglón: el espacio de antes es U+00A0. A 320, 360 y 390, con «Préstamo Popular» (pago desde Deudas) y con «Tarjeta BAC» (Hoy):
# el «·» va en el mismo renglón que la letra de antes (se mide con Range carácter por carácter). Se dice cuántos renglones tiene la línea chica y el alto de la franja.
JS_PUNTO = """(()=>{const e=document.getElementById('pbB'),n=e.firstChild,t=n?n.textContent:'',i=t.indexOf('·');if(i<1)return {t:t,i:i};const R=k=>{const r=document.createRange();r.setStart(n,k);r.setEnd(n,k+1);const q=r.getClientRects();return q.length?q[q.length-1]:null};
 const a=R(i-2),c=R(i),lh=parseFloat(getComputedStyle(e).lineHeight),eb=e.getBoundingClientRect();return {t:t,i:i,antes:t.charCodeAt(i-1),ya:a&&a.top,yp:c&&c.top,lineas:Math.round(eb.height/lh),alto:Math.round(document.getElementById('paybar').getBoundingClientRect().height)}})()"""
VPUNTO = [VS("String(o.name)+'\\u00a0· '+money(o.amount)", "String(o.name)+' · '+money(o.amount)", '[punto]')]
PB_PUNTO = {}
@ck('franja-el-punto-no-empieza-renglon', 'pro', multi=True, var=VPUNTO)
async def _(b, o):
    malos = []
    for W in (320, 360, 390):
        for lang in ('es', 'en'):
            for cual in ('Pr', 'hoy'):
                ctx, pg = await o(W=W, H=844 if W > 320 else 568, lang=lang)
                if cual == 'Pr':
                    await ir(pg, 'debts', 900); await ev(pg, "(()=>{const d=S.debts.find(d=>/^Pr/.test(d.name));shPay(d.id,Math.round(d.min))})()")
                else:
                    await ir(pg, 'today', 900); await pg.click('#view .focus-card [data-action=pay]')
                await esp(pg, 700); await pg.click('#sheet [data-action=pay-confirm]'); await esp(pg, 900)
                r = await ev(pg, JS_PUNTO); k = (W, lang, cual); PB_PUNTO[k] = (r.get('t'), r.get('lineas'), r.get('alto'))
                if r.get('i', -1) < 1: malos.append((k, '[prueba] no está el «·»', r)); continue
                if r['antes'] != 160: malos.append((k, '[punto] antes del «·» tiene que ir U+00A0', r['antes']))
                if r['ya'] is None or r['yp'] is None or abs(r['ya'] - r['yp']) > 1: malos.append((k, '[punto] el «·» empieza renglón', r))
                await ctx.close()
    if not ROMPER: print('      la línea chica (ancho, idioma, deuda: texto, renglones, alto de la franja en px): ' + ' · '.join(f'{k}: {v}' for k, v in PB_PUNTO.items()))
    if malos: return f'el punto de la línea chica: {malos[:3]}'
# Los otros avisos siguen abajo, como siempre (aquí se deja ver .toast, que las medidas esconden).
VOT = [V('.toast{top:20px!important;bottom:auto!important}', '[abajo]'),
       VS("if(m&&typeof m==='object'){payBar(m);return;}", "if(m){payBar(typeof m==='object'?m:{name:m,hours:0});return;}", '[otros]')]
@ck('otros-avisos-siguen-abajo', 'pro', multi=True, var=VOT)
async def _(b, o):
    malos = []
    for W, H in ((390, 844), (320, 568)):
        ctx, pg = await o(W=W, H=H); await pg.add_style_tag(content='.toast{display:block!important}')
        for m in ("t('undo_done')", "t('yv_paid_toast',{name:'Marchamo'})"):
            await ev(pg, "payBarOff();toast(%s)" % m); await esp(pg, 450)
            r = await ev(pg, "(()=>{const e=document.getElementById('toast'),r=e.getBoundingClientRect();return {on:e.classList.contains('on'),t:r.top,b:r.bottom,H:innerHeight,tx:e.textContent,pb:document.getElementById('paybar').classList.contains('on')}})()")
            if r['pb']: malos.append((W, m, '[otros] el aviso salió en la franja de arriba', r))
            if not r['on'] or r['t'] < r['H'] / 2: malos.append((W, m, '[abajo] el aviso no sale abajo', r))
    if malos: return f'los otros avisos: {malos[:2]}'
# ======================================================================= corrida
async def main(b):
    res = {}; errs = []; borrar = []; roto = []
    async def correr(c, vr=None, idx=0):
        """corre una comprobación una vez; con --romper, con su sabotaje: el de siempre (sab, css, src, pre) o, si vr, el de la variante vr (k='css'|'sab'|'src')"""
        nom = c['nom']; rom = ROMPER; ctxs = []; fn = None
        VACT.clear()
        if rom and vr is not None and vr['k'] == 'css': VACT['css'] = vr['c']   # para las comprobaciones que abren su propia página (la entrada, por http)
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
