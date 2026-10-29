# Muestra «chica o grande»: cada versión de hoja con foto, a dónde va con la regla de Wil (29 oct 17:50Z) y por qué.
import json, html as H, os, shutil, sys
S=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(S,'..','pagina')
inv={x['f']:x for x in json.load(open(f'{P}/inv.json'))}
# (versión, grupo, por qué en una línea)
PANT=[
 ('Listas que crecen','Cada mes o cada deuda nueva le suma filas.',[
  ('hoy-pagos-del-mes','Una fila por deuda, con botones. Con 3 deudas ya ocupa el 60 %.'),
  ('deudas-deuda-por-deuda','Crece con cada deuda.'),
  ('deudas-cuotas','Crece con cada compra a cuotas.'),
  ('progreso-pagos-anotados','Crece con cada pago que anotás.'),
  ('plata-ahorro-movimientos','Crece con cada entrada o salida del ahorro.'),
  ('pro-gastos-de-un-grupo','Crece con cada gasto del grupo. Hoy es corta (ver «Las que dudé»).'),
  ('pro-otros','Crece con cada gasto en «Otros». Hoy es corta (ver «Las que dudé»).'),
  ('progreso-album','Ya mide 3 pantallas.')]),
 ('Configurar varias cosas','Varios datos que se piensan con calma.',[
  ('pro-cuanto-a-cada-grupo','10 campos y colores. Es la que se te cerró.'),
  ('deudas-cambiar-deuda','5 campos.'),
  ('deudas-agregar-deuda','5 campos.'),
  ('plata-lo-que-te-llega-cambiar','3 campos. Con tu regla iría a hoja; queda acá solo por la decisión 2A (ver «Las que dudé»).'),
  ('ajustes-mas','Muchas opciones, 1,4 pantallas (decisión 2A).'),
  ('ajustes-hoja-en-arma-tu-plan','Es Ajustes; afuera ya es pantalla.')]),
 ('Lugares con varias funciones','Adentro hay varias cosas que hacer, y van a crecer.',[
  ('deudas-una-deuda','Datos, «Cambiar» e historial de la deuda: tres cosas en un lugar.'),
  ('plata-y-si','Adentro hay cuatro preguntas distintas para probar números. Con teclado cabe, pero es para quedarse un rato, no para anotar y salir.'),
  ('plata-y-si-aumento','La misma herramienta: «¿Y si me aumentan?».'),
  ('plata-y-si-sorpresa','La misma: «¿Y si me cae plata?».'),
  ('plata-y-si-sin-ingreso','La misma: «¿Y si me quedo sin ingreso?».'),
  ('pro-activar','Se cambia por «Lo que trae el PRO»: lo que se vende, y va a crecer.')]),
]
HOJA=[
 ('Anotar un dato','Abrís, escribís, «Guardar» y volvés.',[
  ('hoy-ya-pague','Lo que más se usa: tiene que ser rápido. A la vista hay 1 campo; los otros 2 están en «Cambiar intereses o fecha». Con eso abierto o en un préstamo no cabe con teclado (ver «Las que dudé»).'),
  ('hoy-plata-extra','Acción rápida de 3 campos. Con teclado no cabe: con B, la hoja sube hasta arriba y «Guardar» queda encima del teclado.'),
  ('plata-gasto-del-ano-cambiar','3 campos y «¿Cada cuánto?». Se usa pocas veces al año.'),
  ('plata-gasto-del-ano-agregar','3 campos, se usa pocas veces al año.'),
  ('pro-un-grupo','Un monto. Con teclado cabe justo en Chromium; en el iPhone, sin probar.'),
  ('pro-anotar-a-mano','Un monto y un grupo.'),
  ('pro-pegar-lo-del-banco','Un cuadro para pegar.'),
  ('deudas-cambiar-mi-pago','Un número.'),
  ('plata-lo-basico','Un número.'),
  ('plata-ahorro-agregue','Un número.'),
  ('plata-ahorro-use','Un número.'),
  ('ajustes-un-dato-nombre','Un solo campo.'),('ajustes-un-dato-horas','Un solo campo.'),('ajustes-un-dato-lo-basico','Un solo campo.'),
  ('ajustes-un-dato-dia-de-pago','Un solo campo.'),('ajustes-un-dato-ahorro','Un solo campo.')]),
 ('Elegir algo','Elegís y tocás «Listo» o «Guardar».',[
  ('ajustes-un-dato-idioma','Elegís uno.'),('ajustes-un-dato-tema','Elegís uno.'),('ajustes-moneda','Elegís una.'),
  ('pro-color-de-un-grupo','Elegís un color.'),
  ('hoy-pagaste-todo','Sí o no.'),
  ('plata-gasto-del-ano-cual','Elegís cuál pagaste.'),
  ('plata-gasto-del-ano-otra-vez','Sí o no.'),
  ('pro-un-gasto','Un gasto: le cambiás el grupo o lo quitás.')]),
 ('Leer y seguir','Se lee de un vistazo.',[
  ('plata-por-dia','Una cuenta corta.'),('pro-por-quincena','Siete filas fijas.'),('plata-que-podes-mover','Tres filas.'),
  ('plata-siguiente-paso-ahorro','Un dato y una meta.'),('progreso-camino','Una barra y dos cajitas para leer.'),('hoy-instalar','Pasos para instalar.'),
  ('deudas-por-que-este-orden','Explica bola de nieve y avalancha.'),('plata-gasto-del-ano','Para leer un solo gasto del año.'),
  ('plata-lo-que-te-llega','Lo que te llega, para leer; «Cambiar» abre la pantalla.'),
  ('progreso-un-sticker','Un sticker.'),('progreso-un-sticker-pendiente','Un sticker que falta.')]),
]
CAMBIA={'hoy-ya-pague':'Antes: pantalla','hoy-plata-extra':'Antes: pantalla','plata-gasto-del-ano-cambiar':'Antes: pantalla','plata-gasto-del-ano-agregar':'Antes: pantalla',
        'plata-y-si':'Antes: hoja','plata-y-si-aumento':'Antes: hoja','plata-y-si-sorpresa':'Antes: hoja','plata-y-si-sin-ingreso':'Antes: hoja'}
usadas=[f for g in PANT+HOJA for f,_ in g[2]]
esperadas=[f for f,x in inv.items() if x['dest'] in('pantalla completa','hoja corta')]
assert sorted(usadas)==sorted(esperadas), (set(esperadas)-set(usadas), set(usadas)-set(esperadas))
assert len(usadas)==len(set(usadas))
assert all(inv[f]['img'] for f in usadas)
cuenta=lambda G: sum(len(g[2]) for g in G); fns=lambda G: len({inv[f]['fn'] for g in G for f,_ in g[2]})
nP,nH=cuenta(PANT),cuenta(HOJA); fP,fH=fns(PANT),fns(HOJA)
def fig(f,why):
  x=inv[f]; tag=f'<span class="cambia">{CAMBIA[f]}</span>' if f in CAMBIA else ''
  return f'<figure class="it"><img src="img/{x["img"]}" alt="{H.escape(x["t"])}" loading="lazy">{tag}<figcaption><b>{H.escape(x["t"])}</b><span class="d">{H.escape(x["donde"])}</span><span>{H.escape(why)}</span></figcaption></figure>'
def grupo(G):
  return ''.join(f'<h3>{H.escape(n)} <span class="cnt">{len(L)}</span></h3><p class="d">{H.escape(s)}</p><div class="inv">{"".join(fig(f,w) for f,w in L)}</div>' for n,s,L in G)
body=open(f'{S}/cuerpo.html').read()
for k,v in {'__NP__':nP,'__NH__':nH,'__FP__':fP,'__FH__':fH,'__PANT__':grupo(PANT),'__HOJA__':grupo(HOJA)}.items():
  assert k in body,k; body=body.replace(k,str(v))
head=open(f'{P}/armar_head.txt').read().replace('<title>Hojas y pantallas de Homecoming</title>','<title>Pequeña o grande</title>',1)
css='''<style>
.inv{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;align-items:start}
.it{margin:0;width:auto;min-width:0;background:var(--caja);border:1px solid var(--raya);border-radius:14px;padding:8px;display:grid;gap:6px;position:relative}
.it img{width:100%;border-radius:8px;border:1px solid var(--raya);display:block}
.it figcaption{display:grid;gap:2px;font-size:.85rem}.it .d,p.d{color:var(--suave);font-size:.82rem}
.cambia{position:absolute;top:12px;left:12px;background:var(--acento);color:var(--fondo);font-size:.72rem;font-weight:700;padding:2px 8px;border-radius:999px}
.cnt{font-family:var(--sans);font-size:.85rem;color:var(--suave);font-weight:600}
</style>'''
out=head+css+body
open(f'{S}/chica-o-grande.html','w').write(out)
os.makedirs(f'{S}/img',exist_ok=True)
for f in usadas: shutil.copy(f'{P}/img/{inv[f]["img"]}',f'{S}/img/')
for extra in ['m-1-nuevo-pantalla-grupos-light.jpg','m-1-ahora-hoja-grupos-light.jpg']: shutil.copy(f'{P}/img/{extra}',f'{S}/img/')
print(len(out),nP,fP,nH,fH)
