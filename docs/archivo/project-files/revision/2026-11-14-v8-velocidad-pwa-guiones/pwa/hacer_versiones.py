# Arma copias de app/ para las pruebas de actualización. No toca el repo.
import shutil, os, sys
W=os.path.dirname(os.path.abspath(__file__)); SRC='/home/user/Homecoming/app'
def copia(nombre, cache=None, appv=None, marca=None):
    d=os.path.join(W,'v',nombre)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(SRC,d)
    ip=os.path.join(d,'index.html'); sp=os.path.join(d,'sw.js')
    h=open(ip,encoding='utf-8').read(); s=open(sp,encoding='utf-8').read()
    if appv:
        o="const APP_V='8.0-vista2';"; assert h.count(o)==1; h=h.replace(o,f"const APP_V='{appv}';")
    if marca:
        o='<title>Homecoming</title>'; assert h.count(o)==1; h=h.replace(o,f'<title>Homecoming</title><script>window.MARCA={marca!r};</script>')
    if cache:
        o="const CACHE='homecoming-v8.0-vista2';"; assert s.count(o)==1; s=s.replace(o,f"const CACHE='{cache}';")
    open(ip,'w',encoding='utf-8').write(h); open(sp,'w',encoding='utf-8').write(s)
    print(nombre, 'ok')
copia('A', marca='A')                                              # la versión de hoy (con marca visible A)
copia('B', cache='homecoming-v8.0-pruebaB', appv='8.0-pruebaB', marca='B')   # versión nueva bien hecha
copia('C', marca='C')                                              # solo cambió index.html (se olvidó subir CACHE)
copia('D', cache='homecoming-v8.0-pruebaD', marca='D')             # sw.js cambió pero APP_V no
copia('E', appv='8.0-pruebaE', marca='E')                          # APP_V cambió pero sw.js no

# la guía de B y C lleva una marca, para ver si una página de CORE se actualiza
for v in ('B','C'):
    gp=os.path.join(W,'v',v,'guia.html'); g=open(gp,encoding='utf-8').read(); o='<h1>Gracias por probar Homecoming</h1>'
    assert g.count(o)==1; open(gp,'w',encoding='utf-8').write(g.replace(o,o+f'<p id="marca-guia">guia-{v}</p>'))
