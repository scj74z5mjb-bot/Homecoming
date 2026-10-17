# 10A (tanda única, 17 oct): las dos cajitas de la quincena del PRO, dentro de la tarjeta de «Tu mes», en color papel con borde, como en la Q.
# Mide la Q vigente (d2b07e0a, con el «Ejemplo del PRO») a 440 × 956 (iPhone 17 Pro Max) y a 390 × 844 y 320 × 568, de día y de noche.
# Uso: QAPP=<carpeta de la Q con index.html> python3 -I cajitas_10a.py <carpeta de los guiones de la Q> [carpeta-de-capturas]
#   (los guiones son docs/investigacion/2026-10-13/Q/guiones; pf_comun.py pone el reloj fijo y el ejemplo del PRO)
# Sale con 1 si algo falla. QUITAR=1 borra la regla de 10A antes de medir (para verla fallar).
# Comprueba: el fondo de cada cajita es el de la página (--ink: el papel de día, el fondo de noche), no el de la tarjeta (--card);
# el borde es de 1 px y del color --hair; las dos cajitas caben en la tarjeta, una al lado de la otra, sin texto que se salga; la página no se va de lado.
import sys, os, io, json, asyncio
sys.path.insert(0, sys.argv[1])
from pf_comun import abrir, ir, con_navegador
from PIL import Image
OUT = sys.argv[2] if len(sys.argv) > 2 else None
QUITAR = os.environ.get('QUITAR') == '1'
QUITA = """(()=>{let n=0;for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}
for(let i=rs.length-1;i>=0;i--){const t=rs[i].cssText||'';if(t.includes('.pf-qm .e1-duo > .card')&&/background/.test(t)){sh.deleteRule(i);n++}}}return n})()"""
MIDE = """(()=>{const v=document.querySelector('#view'),cs=getComputedStyle(document.documentElement),tok=k=>{const d=document.createElement('i');d.style.color=cs.getPropertyValue(k);document.body.appendChild(d);const c=getComputedStyle(d).color;d.remove();return c};
 const duo=v.querySelector('.pf-qm .e1-duo');if(!duo)return {err:'no está la quincena en Tu mes'};
 const tarjeta=duo.closest('.card'),cs2=[...duo.children],rt=tarjeta.getBoundingClientRect();
 return {ink:tok('--ink'),card:tok('--card'),hair:tok('--hair'),fondoTarjeta:getComputedStyle(tarjeta).backgroundColor,
  cajitas:cs2.map(c=>{const g=getComputedStyle(c),r=c.getBoundingClientRect();return {fondo:g.backgroundColor,borde:g.borderTopColor,bw:g.borderTopWidth,x:Math.round(r.left),w:Math.round(r.width),y:Math.round(r.top),h:Math.round(r.height),
   dentro:r.left>=rt.left-.5&&r.right<=rt.right+.5,sale:c.scrollWidth>c.clientWidth+1,texto:c.innerText.replace(/\\s+/g,' ').trim()}}),
  sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,y0:duo.getBoundingClientRect().top+scrollY,y1:duo.getBoundingClientRect().bottom+scrollY}})()"""
def lum(c):
    v = [int(x) / 255 for x in c[c.index('(') + 1:c.index(')')].split(',')[:3]]
    v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def contraste(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True); return round((a + .05) / (b + .05), 2)
fallas = []
async def una(b, W, H, tema):
    ctx, pg = await abrir(b, 'Q', W, H, tema, modo='pro')
    await pg.add_style_tag(content='nav.tabs{display:none!important}')
    await ir(pg, 'savings', 900)
    if QUITAR: await pg.evaluate(QUITA); await pg.wait_for_timeout(300)
    m = await pg.evaluate(MIDE)
    caso = f'{W}x{H} {"dia" if tema == "light" else "noche"}'
    mal = []
    if m.get('err'): mal.append(m['err'])
    else:
        if len(m['cajitas']) != 2: mal.append(f"{len(m['cajitas'])} cajitas")
        for c in m['cajitas']:
            if c['fondo'] != m['ink']: mal.append(f"fondo {c['fondo']} y no el papel {m['ink']}")
            if c['borde'] != m['hair'] or c['bw'] != '1px': mal.append(f"borde {c['bw']} {c['borde']} y no 1px {m['hair']}")
            if not c['dentro']: mal.append('cajita fuera de la tarjeta')
            if c['sale']: mal.append(f"texto que se sale: {c['texto'][:40]}")
        if len(m['cajitas']) == 2 and abs(m['cajitas'][0]['y'] - m['cajitas'][1]['y']) > 1 and W >= 360: mal.append('no van una al lado de la otra')
        if m['sw'] > m['cw']: mal.append(f"página de lado {m['sw']}>{m['cw']}")
        m['contraste_borde_papel'] = contraste(m['hair'], m['ink']); m['contraste_papel_tarjeta'] = contraste(m['ink'], m['card'])
    if pg.errs: mal.append(f'errores {pg.errs[:2]}')
    print(caso, 'BIEN' if not mal else 'FALLA', json.dumps({k: m.get(k) for k in ('ink', 'card', 'hair', 'contraste_borde_papel', 'contraste_papel_tarjeta')}),
          [(c['w'], c['h'], c['texto'][:60]) for c in m.get('cajitas', [])])
    for x in mal: print('   ', x)
    if mal: fallas.append(caso)
    if OUT and not mal and not QUITAR:
        os.makedirs(OUT, exist_ok=True)
        png = await pg.screenshot(full_page=True)
        im = Image.open(io.BytesIO(png)).convert('RGB'); k = im.width / W
        im.crop((0, int((m['y0'] - 70) * k), im.width, int((m['y1'] + 80) * k))).save(f'{OUT}/10a-{W}x{H}-{caso.split()[1]}.jpg', quality=84)
    await ctx.close()
async def main(b):
    for W, H in ((440, 956), (390, 844), (320, 568)):
        for tema in ('light', 'dark'):
            await una(b, W, H, tema)
asyncio.run(con_navegador(main))
print('fallas:', len(fallas))
sys.exit(1 if fallas else 0)
