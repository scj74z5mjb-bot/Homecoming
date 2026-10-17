# Capturas de Ajustes a 440 × 956 (iPhone 17 Pro Max), de día y de noche: la v7.63 de hoy y la maqueta aj-2.
# Uso: python3 -I capturas.py hoy/app/index.html fila/app/index.html pagina/app/index.html carpeta_salida
# (fila: aj2.py; pagina: MONEDA=pagina aj2.py). Las hojas nuevas se abren tocando su fila, como lo haría una persona.
# Mide también: ancho de la página igual a la ventana, errores de consola y botones fuera de pantalla (sale con 1 si hay alguno).
import sys, os, json
from playwright.sync_api import sync_playwright
HOY, FILA, PAG, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
INI = "S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.name='Ana';S.theme='%s';save(true);applyTheme();render()"
MIDE = """()=>{const W=innerWidth,root=sheetOpen()?document.getElementById('sheet'):document.body;
 const fuera=[...root.querySelectorAll('button,.door,.chip')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&(r.right>W+0.5||r.left<-0.5)}).map(b=>b.textContent.trim().slice(0,24));
 return {sw:document.documentElement.scrollWidth,W,fuera}}"""
CASOS = [('hoy', HOY, [('ajustes', 'shSettings()'), ('mas', 'shSettings();shMore()')]),
         ('aj2', FILA, [('ajustes', 'shSettings()'), ('moneda', 'shSettings();document.querySelector("#view [data-action=set-cur]").click()'),
                        ('ejemplos', 'shSettings();document.querySelector("#view [data-action=set-demo]").click()'),
                        ('archivos', 'shSettings();document.querySelector("#view [data-action=set-files]").click()')]),
         ('aj2pag', PAG, [('ajustes', 'shSettings()')])]
mal = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    for tema in ('light', 'dark'):
        for nom, url, vistas in CASOS:
            ctx = b.new_context(viewport={'width': 440, 'height': 956}, color_scheme=tema, device_scale_factor=2, locale='es-CR')
            pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.goto('file://' + os.path.abspath(url)); pg.wait_for_timeout(400)
            pg.add_style_tag(content='#toast,.toast{visibility:hidden!important}')  # el aviso de logro tapa las filas en la captura
            if os.environ.get('ROMPER'): pg.add_style_tag(content='.door,.chip,.btn,.row-btn{min-width:470px}')  # sabotaje: la prueba tiene que fallar
            pg.evaluate(INI % ('dark' if tema == 'dark' else 'light'))
            for v, js in vistas:
                pg.evaluate("closeSheet(true);setScr=null;render()"); pg.wait_for_timeout(200)
                pg.evaluate(js); pg.wait_for_timeout(700)
                m = pg.evaluate(MIDE)
                pg.screenshot(path=f'{OUT}/{nom}-{v}-{"dia" if tema=="light" else "noche"}.png', full_page=(v == 'ajustes'))
                if v != 'ajustes' and nom != 'hoy':
                    ok_sh = pg.evaluate("document.getElementById('sheet').classList.contains('set-sh')")  # spec 6l T4a: color de Ajustes
                    m['set_sh'] = ok_sh
                ok = m['sw'] == m['W'] and not m['fuera'] and m.get('set_sh', True)
                mal += not ok
                print(nom, v, tema, json.dumps(m, ensure_ascii=False), 'OK' if ok else 'FALLA')
            print(nom, tema, 'errores', errs); mal += bool(errs)
            ctx.close()
    b.close()
print('fallas', mal); sys.exit(1 if mal else 0)
