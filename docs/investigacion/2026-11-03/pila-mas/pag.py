import base64,io,json
from PIL import Image
S='/tmp/claude-0/-home-user-Homecoming/fc7b2c2b-ed2b-518a-a9f8-0a0442eba799/scratchpad/weave3'
P={'c5_caja':.66,'c6_plan':.88,'c7_bolsas':.62,'c8_envuelto':.72,'c9_carrito':.55,'t10_farmacia':.68,'t11_facturas':.50,'t12_entrada':.55,'p7_ampliacion':.30,'p8_negocio':.60,'p9_techo':.38}
def b64(im,q=80):
    b=io.BytesIO();im.save(b,'WEBP',quality=q);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def band(k):
    im=Image.open(f'{S}/out/{k}.png').convert('RGB');W,Hb=816,236;h=round(im.height*W/im.width);im=im.resize((W,h),Image.LANCZOS)
    y=round(P[k]*(h-Hb));return b64(im.crop((0,y,W,y+Hb)))
def full(k):
    return b64(Image.open(f'{S}/out/{k}.png').convert('RGB').resize((640,478),Image.LANCZOS),72)
G=[('Cuotas','Elegí 4 de 5. Ninguno tiene un electrodoméstico, así sirven para cualquier cosa a cuotas.',[
 ('c6_plan','El plan de pagos','Una hoja larga con casillas, unas ya marcadas. Es el que mejor dice «pagos a plazos». Se parece en la forma al estado de cuenta que ya está (papel sobre una mesa).',True,''),
 ('c7_bolsas','Las bolsas en la silla','Compras recién llegadas, con el recibo prendido en la bolsa.',True,''),
 ('c8_envuelto','El paquete envuelto','Algo grande envuelto en papel, con la tijera al lado. No se sabe qué es, y eso es lo que queremos.',True,''),
 ('c9_carrito','La caja entrando por la puerta','La traen en una carretilla de carga: puerta abierta, rejas y azulejo. Es el único de cuotas que pasa afuera, pero es otra caja, como el paquete envuelto.',True,'Arriba del todo el dibujo trae una franja borrosa. Queda fuera del recorte, pero el archivo la tiene.'),
 ('c5_caja','La caja abierta','Una caja recién abierta junto a la puerta. Sería la tercera caja: el paquete envuelto y la de la puerta también lo son.',False,''),
]),('Tarjeta','Elegí 2 de 3. La tarjeta tiene que verse.',[
 ('t10_farmacia','La farmacia','Mostrador de farmacia con la tarjeta y el tiquete. Algo de todos los meses.',True,'La tarjeta sale más chica que en los dibujos de tarjeta que ya están: unos 37 px de ancho en el teléfono.'),
 ('t12_entrada','La mesita de la entrada','El plato donde caen las llaves, la tarjeta y un sobre.',True,'El cuadrito de la pared trae un cerro verde; en una pantalla de 320 px asoma un poquito. Si lo elegís, lo corrijo antes de la versión de noche. La tarjeta mide unos 32 px de ancho y la composición (papeles sobre una mesa) se parece al estado de cuenta.'),
 ('t11_facturas','La pizarra de corcho','Papeles prensados en un corcho junto a la puerta. La tarjeta es el cuadrito celeste con prensa y casi no se reconoce.',False,''),
]),('Préstamo','Elegí 2 de 3. Casas de barrio josefino como las que aprobaste el 2 de noviembre: block pintado, pegadas, techo de lámina y rejas.',[
 ('p7_ampliacion','El segundo piso','Le están levantando un segundo piso: varillas, block y la escalera. Préstamo para ampliar.',True,''),
 ('p8_negocio','El negocito','La ventana de la casa hecha pulpería, con estantes. Préstamo para el negocio.',True,'Las casas de los lados son las mismas del techo nuevo y de la casa K que ya está en la app, y en el recorte se ven en las dos orillas.'),
 ('p9_techo','El techo nuevo','Cambiando las láminas de zinc, con la escalera y las láminas nuevas en el suelo.',False,'Se parece al segundo piso (los dos son obra) y tiene los mismos vecinos que el negocito y la casa K.'),
])]
cards=''
for title,sub,items in G:
    cards+=f'<section class="grupo"><h2>{title}</h2><p class="sub">{sub}</p><div class="lista">'
    for k,n,d,rec,ojo in items:
        cards+=f'''<article class="op{' rec' if rec else ''}"><div class="banda"><img src="{band(k)}" alt="{n}, recortado como en la app"></div><div class="txt"><div class="cab"><label class="pick" for="ck_{k}"><input type="checkbox" id="ck_{k}" data-g="{title}" data-n="{n}" data-k="{k}"{' checked' if rec else ''}><h3>{n}</h3></label>{'<span class="chip">Te recomiendo</span>' if rec else '<span class="chip alt">Reserva</span>'}</div><p>{d}</p>{f'<p class="ojo">{ojo}</p>' if ojo else ''}<details><summary>Ver el dibujo completo</summary><img src="{full(k)}" alt="{n}, dibujo completo"></details></div></article>'''
    cards+='</div></section>'
html=open(f'{S}/plantilla.html').read().replace('%%CARDS%%',cards)
open(f'{S}/pag/index.html','w').write(html)
print(len(html))
