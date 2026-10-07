# Controles: cada medida de probar_N tiene que poder fallar. Rompe la página a propósito y corre las mismas medidas.
import sys; sys.path.insert(0, '.')
from comun import *
import probar_N as P
srv, url = servir()
def altura(pg): return pg.evaluate("document.documentElement.scrollHeight")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    # 1. botones < 44, panel fuera de la pantalla, desborde
    ctx, pg = pagina(b, url, 320, 568, 'light')
    pg.add_style_tag(content='#mqPanel button{min-height:30px!important}#mqPanel{left:-20px!important;right:-40px!important;max-width:none!important}#mqBar .mq-t{white-space:nowrap}#mqPanel .mq-o{width:420px}')
    P.abrir_panel(pg)
    print('1a botones <44 detectados:', P.botones_ok(pg, '#mqPanel button')[:3])
    print('1b desborde:', pg.evaluate("[document.documentElement.scrollWidth,innerWidth]"), '| panel:', pg.evaluate("(()=>{const r=document.getElementById('mqPanel').getBoundingClientRect();return [r.left,r.right]})()"))
    ctx.close()
    # 2. letra < 14 px en el panel
    ctx, pg = pagina(b, url, 390, 844, 'light')
    pg.add_style_tag(content='#mqPanel .mq-n,#mqPanel .mq-l{font-size:11px!important}'); P.abrir_panel(pg)
    print('2 letra <14 detectada:', pg.evaluate("(()=>{const o=[];document.querySelectorAll('#mqPanel button, #mqPanel p, #mqPanel .mq-l, #mqBar span').forEach(e=>{const s=parseFloat(getComputedStyle(e).fontSize);if(s<14)o.push(e.textContent.slice(0,15)+' '+s)});return o.length})()"), 'elementos')
    ctx.close()
    # 3. un panel sin escuchas: la opción no pone su clase
    ctx, pg = pagina(b, url, 390, 844, 'light')
    P.abrir_panel(pg); pg.evaluate("var p=document.getElementById('mqPanel');p.replaceWith(p.cloneNode(true))"); pg.wait_for_timeout(100)
    pg.evaluate("document.getElementById('mqPanel').hidden=false"); pg.click('#mqPanel [data-g=caja][data-i="2"]'); pg.wait_for_timeout(200)
    cls = P.estado(pg)['cls'].split(); todas = ['caja-1', 'caja-2', 'caja-3']
    print('3 sin escuchas, la comprobación de clases da OK =', all((x in cls) == (x == 'caja-2') for x in todas), '(tiene que ser False)', cls)
    ctx.close()
    # 4. lo elegido no sobrevive si se borra lo guardado
    ctx, pg = pagina(b, url, 390, 844, 'light')
    P.opcion(pg, 'caja', 2); P.cerrar_panel(pg); pg.evaluate("localStorage.removeItem('maqM.variantes')"); pg.reload(); pg.wait_for_timeout(1500)
    print('4 variante borrada del almacenamiento, tras recargar tiene caja-2 =', 'caja-2' in P.estado(pg)['cls'].split(), '(tiene que ser False)')
    ctx.close()
    # 5. cajitas: si todas se ven igual, la prueba de «4 distintas» falla
    ctx, pg = pagina(b, url, 390, 844, 'light'); P.cargar_demo(pg)
    pg.add_style_tag(content='#sheet .e1-duo>.card{background:#abcdef!important;border:1px solid #123456!important;border-radius:20px!important}#sheet .e1-duo{border-top-width:0!important}')
    fs = []
    for i in range(4): P.elegir_y_abrir(pg, 'caja', i, P.PAGAR_JS); fs.append(P.firma_caja(pg))
    print('5 cajitas forzadas iguales: firmas distintas =', len(set(fs)), '(tiene que ser 1)')
    # 6. Ajustes: sin la clase aj-2 la página no es más corta
    pg.evaluate("closeSheet(true);setScr=null"); P.opcion(pg, 'aj', 0); P.cerrar_panel(pg); pg.evaluate("shSettings()"); pg.wait_for_timeout(900); a1 = altura(pg)
    pg.evaluate("closeSheet(true);setScr=null"); P.opcion(pg, 'aj', 1); P.cerrar_panel(pg); pg.evaluate("document.body.classList.remove('aj-2');shSettings()"); pg.wait_for_timeout(900); a2 = altura(pg)
    print(f'6 aj-2 con la clase quitada: alto {a2} contra aj-1 {a1}; la prueba pide aj-2 < aj-1 - 300 -> {a2 < a1 - 300} (tiene que ser False)')
    # 7. flechitas: con fl-2 pero forzando la flecha, la prueba de «sin flecha» falla
    pg.evaluate("closeSheet(true);setScr=null"); P.opcion(pg, 'fl', 2); P.cerrar_panel(pg)
    pg.add_style_tag(content='#payList .mrow>.name .chev{display:inline-block!important}'); pg.evaluate("shMonth()"); pg.wait_for_timeout(900)
    print('7 fl-2 con la flecha forzada: hay flecha visible =', pg.evaluate("(()=>{const c=document.querySelector('#payList .mrow .chev');return !!c&&getComputedStyle(c).display!=='none'&&c.getBoundingClientRect().width>0})()"), '(tiene que ser True: la prueba lo marcaría)')
    pg.evaluate("closeSheet(true);setScr=null")
    # 8. barras: forzadas a 12 px, la prueba de 18 falla
    pg.add_style_tag(content='.bar.thick,.ach .steps-count .bar{height:12px!important}'); pg.evaluate("shWay()"); pg.wait_for_timeout(800)
    print('8 barras forzadas a 12 px; el camino mide', pg.evaluate("[...document.querySelectorAll('#sheet .bar.thick')].map(e=>e.getBoundingClientRect().height)"), '(la prueba pide 18)')
    pg.evaluate("closeSheet(true)"); pg.wait_for_timeout(400)
    # 9. «Ya pagué» tapado: una barra fija encima
    pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(500)
    pg.add_style_tag(content='#mqBar{position:fixed;top:300px;left:0;right:0;height:300px;z-index:50}')
    r = pg.evaluate("""()=>{const bt=document.querySelector('#view .e3-hero [data-action=pay]');const q=bt.getBoundingClientRect();const e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return {tapado:!(e&&(e===bt||bt.contains(e)))}}""")
    print('9 Ya pagué tapado detectado:', r, '(tiene que ser True)')
    ctx.close()
    # 10. referencia: a 320 x 568, sin la barra de la maqueta, «Ya pagué» queda sobre las pestañas en la primera pantalla; con ella no
    for conbarra in (True, False):
        ctx, pg = pagina(b, url, 320, 568, 'light'); P.cargar_demo(pg)
        if not conbarra: pg.add_style_tag(content='#mqBar{display:none!important}')
        pg.evaluate("tab='today';render();window.scrollTo(0,0)"); pg.wait_for_timeout(600)
        r = pg.evaluate("""()=>{const q=document.querySelector('#view .e3-hero [data-action=pay]').getBoundingClientRect();return [Math.round(q.top),Math.round(q.bottom),Math.round(document.querySelector('nav.tabs').getBoundingClientRect().top)]}""")
        print(f'10 320x568 {"con" if conbarra else "sin"} la barra: «Ya pagué» {r[0]}-{r[1]}, pestañas desde {r[2]}')
        ctx.close()
    b.close()
srv.shutdown()
