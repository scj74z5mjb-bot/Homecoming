# v7.72 · Pone la bienvenida viva (la calle de la Q con cielo, da45823b) en app/index.html. Spec 6p.
# Uso: python3 -I herramientas/v772/portar.py app/index.html     (cambia el archivo en su lugar)
# Son ediciones exactas (regla 4): si un texto no aparece las veces que espera, sale con error y no escribe nada.
# Si la bienvenida viva ya está puesta, sale con error. Sirve para volver a ponerla encima de otra versión (la unión de App).
# Toca solo: el CSS (un bloque nuevo), renderOnb (la clase onb-barrio y la rama del paso 0), las funciones bz* (un bloque nuevo),
# las dos líneas que quitan las clases de la bienvenida (render y renderWiz) y «Borrar todo». No toca textos, el ingreso ni onbFinish.
# Nunca imprime el archivo (lleva la línea const WEBP=).
import sys, os
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
aqui = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(aqui, 'bienvenida.css'), encoding='utf-8').read()
JS = open(os.path.join(aqui, 'bienvenida.js'), encoding='utf-8').read()
if 'v7.72 · BIENVENIDA VIVA' in s:
    sys.exit('ya tiene la bienvenida viva')

def R(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f'esperaba {n} y hay {c}: {a[:100]}')
    s = s.replace(a, b)

# 1 · CSS: un bloque propio, después de las reglas de .onb-art
a = '.onb-art img,.onb-art svg{width:100%;height:auto;display:block}\n'
R(a, a + CSS)
# 2 · renderOnb: la clase onb-barrio solo en el paso 0, y la escena que ya está en pantalla (para que tocar el tema o el idioma no la rearme)
R("document.body.classList.add('onb-mode','onb-first');{const lp=$('langPill')",
  "document.body.classList.add('onb-mode','onb-first');document.body.classList.toggle('onb-barrio',onbStep===0); /* v7.72 */{const lp=$('langPill')")
R("headLabels();const v=$('view');\n  /* spec 6l N",
  "headLabels();const v=$('view'),bzV=v.querySelector('.onb-barrio .bz-escena'); /* v7.72 */\n  /* spec 6l N")
# 3 · la rama del paso 0: la escena arriba y el texto de siempre debajo, sobre la calle (mismas claves, mismos botones)
R('if(onbStep===0){v.innerHTML=`<section class="onb" data-dir="${onbDir}"><div class="onb-art">${houseArt()}</div><div class="eyebrow">',
  'if(onbStep===0){bzPon(v,`<section class="onb onb-barrio" data-dir="${onbDir}">${bzEscena()}<div class="bz-calle"><div class="bz-texto"><div class="eyebrow">')  # v7.72
R("<p class=\"hint onb-priv\">${t('ob_privacy')}</p></section>`;}",
  "<p class=\"hint onb-priv\">${t('ob_privacy')}</p></div></div></section>`,bzV);} /* v7.72 */")
# 4 · las funciones bz*, justo después de renderOnb
R('function onbNext(){', JS + 'function onbNext(){')
# 5 · al salir de la bienvenida (Ajustes, las pestañas, Armá tu plan) se quita onb-barrio
R("document.body.classList.remove('onb-mode','onb-first');", "document.body.classList.remove('onb-mode','onb-first','onb-barrio'); /* v7.72 */", 2)
R("document.body.classList.remove('onb-first');headLabels();", "document.body.classList.remove('onb-first','onb-barrio'); /* v7.72 */headLabels();")
# 6 · «Borrar todo»: la entrada se vuelve a ver, como en la Q
R("/* cierre de v7.56 (D7) · «Borrar todo» deja la app como nueva */onbStep=0;",
  "/* cierre de v7.56 (D7) · «Borrar todo» deja la app como nueva */bzOlvida(); /* v7.72 */onbStep=0;")
assert s.count('(?' + '<') == 0, 'lookbehind (regla 5)'
open(p, 'w', encoding='utf-8').write(s)
print('listo', len(s), 'caracteres')
