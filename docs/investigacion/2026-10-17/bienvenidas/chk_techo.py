# Comprueba que los yigüirros de la versión sin cielo no queden cortados por el borde de la escena (con el zoom de la cámara). Sale con 1 si alguno queda cortado.
# Uso: python3 -I chk_techo.py /ruta/a/index.html  (vio fallar 3 cortados con 148d51f)
import sys, json
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; mal=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome',args=['--allow-file-access-from-files'])
    for tam,w,h in (('se',375,667),('14',390,844),('pm',440,956)):
        for paj in ('real','x2'):
            pg=b.new_page(viewport={'width':w,'height':h})
            pg.add_init_script('localStorage.setItem("bienvenidas-17oct", %r)'%json.dumps({'tam':tam,'ver':'q','paj':paj,'hora':'dia','mov':'no'}))
            pg.goto(url); pg.wait_for_timeout(700)
            r=pg.evaluate("""()=>{const e=document.querySelector('.escena').getBoundingClientRect();return [...document.querySelectorAll('.mundo img')].filter(i=>/posado/.test(i.src)).map(i=>{const r=i.getBoundingClientRect();return [i.src.split('/').pop(), +(r.top-e.top).toFixed(1), +(e.bottom-r.bottom).toFixed(1)]})}""")
            for n,a,c in r:
                ok = a>=0 and c>=0; mal+= not ok
                print(tam,paj,n,'arriba',a,'abajo',c,'OK' if ok else 'CORTADO')
            pg.close()
    b.close()
print('cortados',mal); sys.exit(1 if mal else 0)
