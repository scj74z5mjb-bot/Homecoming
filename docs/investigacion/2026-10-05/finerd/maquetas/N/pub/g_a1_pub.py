# A1 y A3 en la maqueta navegable (maq-N-pub, envuelta como la sirve el visor): «Ya pagué» de Hoy abre yp-3 con «—» en las cajitas hasta enfocar intereses; el camino con caja-2 tiene columnas parejas y línea.
# Su control es g_a1.py / g_camino.py contra Nold (fallan); aquí solo se confirma que el armado de la maqueta navegable trae los arreglos.
import sys; sys.path.insert(0, '.')
from comun import *
import probar_N as P
srv, url = servir()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for W, tema in ((390, 'light'), (320, 'dark')):
        ctx, pg = pagina(b, url, W, 844, tema); P.cargar_demo(pg)
        pg.click('#view .e3-hero [data-action=pay]'); pg.wait_for_timeout(1000)
        a = pg.evaluate("[document.getElementById('ypB').textContent,document.getElementById('ypH').textContent]")
        pg.evaluate("document.querySelector('.yp-more summary').click()"); pg.focus('#pInt'); pg.wait_for_timeout(200)
        c = pg.evaluate("[document.getElementById('ypB').textContent,document.getElementById('ypH').textContent]")
        P.chk(f'{W} {tema} pub: «Ya pagué» abre con «—» y «—»; al enfocar intereses se ve el número', a == ['—', '—'] and c[0].startswith('₡') and c[1].endswith(' h'), (a, c))
        pg.evaluate("closeSheet(true)"); P.opcion(pg, 'caja', 2); P.cerrar_panel(pg); pg.evaluate("shWay()"); pg.wait_for_timeout(900)
        r = pg.evaluate("""()=>{const d=document.querySelector('#sheet .e1-duo'),cs=[...d.children].filter(c=>c.classList.contains('card')),dr=d.getBoundingClientRect();
          return cs.map(c=>{const s=getComputedStyle(c),e=c.querySelector('.eyebrow').getBoundingClientRect();return [Math.round(e.left-dr.left),s.borderRightWidth,Math.round(c.getBoundingClientRect().top)]})}""")
        if W >= 360: ok = r[1][0] == r[0][0] == 0 and r[1][1] == '1px' and r[2][1] == '0px' and r[1][2] == r[2][2]
        else: ok = all(x[0] == 0 and x[1] == '0px' for x in r)
        P.chk(f'{W} {tema} pub: camino con caja-2: columnas parejas y línea (o en columna a 320)', ok, r)
        P.chk(f'{W} {tema} pub: sin errores de consola', pg.errs == [], pg.errs)
        ctx.close()
    b.close()
srv.shutdown()
mal = [r for r in P.R if not r[1]]; print(f'{len(P.R)} comprobaciones, {len(P.R)-len(mal)} pasan, {len(mal)} fallan')
