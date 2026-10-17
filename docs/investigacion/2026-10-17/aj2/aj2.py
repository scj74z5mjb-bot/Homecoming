# Maqueta aj-2 de Ajustes sobre la v7.63 (17 oct): lo de la hoja «Más» pasa a filas de Ajustes.
# Uso: python3 -I aj2.py ruta/a/app/index.html   (cambia el archivo en su lugar; sale con error si un texto no aparece exactamente las veces esperadas)
# Base: origin/proto/v763:app/index.html (md5 97bba657). No toca la matemática ni el respaldo.
# Orden de Ajustes: los datos de hoy (nombre, ingreso, horas, lo básico, día de pago, ahorro), Idioma, Tema,
# Moneda › (con el símbolo a la derecha), Datos de ejemplo ›, Archivos ›, Ver el recorrido otra vez ›, Contanos › (U4, solo beta),
# y aparte, en rojo, «Borrar todo y empezar de cero». «Tu respaldo ›» sigue escondida en la beta (U1, SW_RESPALDO=false).
# Moneda, Datos de ejemplo y Archivos abren una hoja con «‹ Atrás» arriba y «Atrás» abajo, como «Tu respaldo» (v7.63, spec 6m.13).
# «Contanos» no hace nada en la maqueta (en la app abre su hoja de U4).
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

def R(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f'esperaba {n} y hay {c}: {a[:80]}')
    s = s.replace(a, b)

# 1 · las filas (en la pantalla de Ajustes y en su versión de hoja)
R("${door('more',`${t('set_more')}<small>${t('set_more_sub')}</small>`)}</div>",
  "${door('set-cur',t('set_currency'),'','',esc(S.cur))}${door('set-demo',t('set_demo_h'))}${door('set-files',t('px_set_files'))}"
  "${door('tour',t('tour_btn'))}${door('fb-maq',`${t('fb_door')}<small>${t('fb_door_sub')}</small>`)}</div>"
  "<div class=\"doors set-danger\"><button class=\"door danger\" data-action=\"reset\">${t('set_reset')}</button></div>", 2)

# 2 · textos: «Archivos» es nuevo; «Contanos» y su bajada son los de U4 (spec, Wilmer 6 oct)
R('set_more_sub:"Moneda, ejemplos, archivos y recorrido"',
  'set_more_sub:"Moneda, ejemplos, archivos y recorrido", px_set_files:"Archivos", fb_door:"Contanos", fb_door_sub:"¿Algo no se entiende? Escribinos."')
R('set_more_sub:"Currency, samples, files and tour"',
  'set_more_sub:"Currency, samples, files and tour", px_set_files:"Files", fb_door:"Tell us", fb_door_sub:"Something unclear? Write to us."')

# 3 · las tres hojas nuevas, con los mismos pedazos de «Más»
i = s.index('function shMore(){')
j = s.index('{k:\'more\',f:shMore});}', i)
mas = s[i:j]
def entre(a, b):
    x = mas.index(a); y = mas.index(b, x)
    return mas[x:y]
chips = entre('<div class="chips">', '<h3 style="margin-top:22px">${t(\'set_demo_h\')}')
chips = chips.rstrip()
if chips.endswith('</div>'):
    chips = chips[:-6]  # quita el </div> que cerraba el bloque de «Moneda» en «Más»
demo = entre('<p class="hint">${t(S.demo?', '<h3 style="margin-top:22px">${t(\'set_data\')}').rstrip()
datos = entre('<p class="hint">${t(SY?', '<div class="btnrow"><button class="btn soft wide" data-action="tour">').rstrip()
nuevas = (
  "/* maqueta aj-2 (17 oct) · Moneda, Datos de ejemplo y Archivos: hojas con «‹ Atrás» arriba, como «Tu respaldo» */\n"
  "const ajTop=h=>`<button class=\"onb-back sy-back\" data-action=\"sheet-back\">‹ ${t('ob_back')}</button><h3>${h}</h3>`,"
  "ajBot=()=>`<div class=\"btnrow set-back\"><button class=\"btn soft wide\" data-action=\"sheet-back\">${t('ob_back')}</button></div>`;\n"
  "function shCur(){openSheet(ajTop(t('set_currency'))+`" + chips + "`+ajBot(),{k:'cur',f:shCur});}\n"
  "function shDemo(){openSheet(ajTop(t('set_demo_h'))+`" + demo + "`+ajBot(),{k:'demo',f:shDemo});}\n"
  "function shFiles(){openSheet(ajTop(t('px_set_files'))+`" + datos + "`+ajBot(),{k:'files',f:shFiles});}\n")
R('function shMore(){', nuevas + 'function shMore(){')

# 4 · acciones
R("case 'currency':S.cur=b.dataset.c;save();shMore();render(true);break;",
  "case 'currency':S.cur=b.dataset.c;save();shCur();render(true);break;")
R("case 'more':shMore();break;",
  "case 'more':shMore();break;\n    case 'set-cur':shCur();break; case 'set-demo':shDemo();break; case 'set-files':shFiles();break; case 'fb-maq':break; /* maqueta aj-2 */")

# 5 · el bloque rojo va separado de la lista
R('</style>', '.set-danger{margin-top:18px}\n</style>', 1) if s.count('</style>') == 1 else None
open(p, 'w', encoding='utf-8').write(s)
print('listo', len(s))
