# Arma iconos-por-lugar.html con las imágenes de ../lado/*.jpg dentro (data:). Uso: python3 armar.py
import base64, os
B = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(B, '..', 'lado')
img = lambda n: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(L, n), 'rb').read()).decode()
LUG = [
 ('1', '1-banner.jpg', 'Tarjeta «Armá tu plan» en Deudas', 'Sale en Deudas mientras no tenés plan. Ahora: el dibujo de tinta de las tarjetas, 96 × 72.',
  [('1A', 'Mapa', True, 'Dice «plan» y «camino», igual que «El camino a casa» de Deudas y el sticker «Mi plan», que ya es un mapa. Se pinta a 82 px de ancho, nítido. Defecto: de día, el cuerpo celeste del mapa casi no se separa de la tarjeta celeste (1,2 a 1,3 a 1); se lee por las manchas albaricoque y los puntos índigo.'),
   ('1B', 'Tarjetas', False, 'Cambio directo del dibujo de hoy. Se lee como tarjeta de crédito: a quien solo tiene un préstamo no le dice nada. De noche, la tarjeta de atrás (índigo) se pierde: 1,7 a 1.'),
   ('1C', 'Sin dibujo', False, 'El texto usa todo el ancho y la tarjeta queda 27 px más corta.')]),
 ('2', '2-paso1.jpg', 'Armá tu plan, primer paso', 'La pantalla «Vamos paso a paso». Ahora: el mismo dibujo de tinta, grande, 340 × 255.',
  [('2A', 'Mapa', True, 'El mismo ícono que en la tarjeta de Deudas: tocás un mapa y entrás al mapa. Va a 119 px de ancho, el máximo que se ve nítido en un iPhone (un tercio de su ancho natural). Por eso es más chico que ahora, «Empezar» sube y queda espacio vacío abajo.'),
   ('2B', 'Tarjetas', False, 'Mismo tamaño máximo, 125 px. Mismos problemas que 1B, y también queda espacio vacío abajo.'),
   ('2C', 'Sin dibujo', False, 'La pantalla queda con el texto y los dos botones arriba, y más espacio vacío abajo que con 2A o 2B.')]),
 ('3', '3-consejo.jpg', 'Consejo después de «Ya pagué»', 'En la pestaña Hoy, al anotar un pago: «Un consejo, ya que hay espacio». Ahora: la taza de tinta, 96 × 72.',
  [('3A', 'Chorreador', True, 'Es el café de la casa tica y es el ícono que pediste agregar. 64 px de ancho. Defecto: la taza y el filtro son celestes y dan 1,46 a 1 sobre la tarjeta crema; lo que se lee de día son las patas albaricoque (2,6 a 1).'),
   ('3B', 'Taza', False, 'Cambio directo. La taza es celeste y casi toda del mismo tono: sobre la tarjeta crema de día da cerca de 1,5 a 1 y se ve pálida. No tiene una parte de color fuerte que la sostenga.'),
   ('3C', 'Sin dibujo', False, 'El consejo queda solo con texto, igual que los demás pasos de Hoy.')]),
 ('4', '4-aviso.jpg', 'Aviso «Logro nuevo»', 'El aviso que sale arriba al ganar un logro. Ahora: el tarrito de tinta con cara, 26 × 37.',
  [('4A', 'Tarrito del juego', True, 'El mismo estilo que el resto de la v8. Pierde una cosa: el tarrito de ahora se llena según cuántas horas llevás hacia la próxima meta (9 niveles). A 26 px ese nivel casi no se ve, y «Tu álbum» ya dice cuántos logros llevás. Defecto: de noche el aviso es crema y el tarrito celeste da 1,5 a 1.'),
   ('4B', 'Sin dibujo', False, 'El aviso queda solo con el texto.')]),
]
QUEDA = [('5', '5-album.jpg', 'Tu álbum', 'Los stickers de los logros. No son íconos: son stickers aprobados aparte (15 oct). Se quedan igual.'),
         ('6', '6-sticker.jpg', 'Un sticker de cerca', 'El sticker grande al tocarlo en el álbum. Se queda igual.')]
def opciones(ops):
    return ''.join(f'''<li class="op{' rec' if r else ''}"><span class="cod">{c}</span><div><span class="tit"><b>{n}</b>{'<span class="pill">Recomendada</span>' if r else ''}</span><p>{t}</p></div></li>''' for c, n, r, t in ops)
sec = ''.join(f'''<section class="lugar" id="lugar-{n}"><header><span class="num">{n}</span><div><h2>{h}</h2><p class="donde">{d}</p></div></header>
<button class="foto" type="button" aria-label="Ver la foto {n} en grande"><img src="{img(f)}" alt="Lugar {n}: {h}. Hoy y cada opción, de día arriba y de noche abajo." loading="eager"></button>
<ol class="ops">{opciones(o)}</ol></section>''' for n, f, h, d, o in LUG)
queda = ''.join(f'''<figure class="queda"><button class="foto" type="button" aria-label="Ver la foto {n} en grande"><img src="{img(f)}" alt="Lugar {n}: {h}, de día y de noche."></button><figcaption><span class="num chico">{n}</span><b>{h}</b><p>{t}</p></figcaption></figure>''' for n, f, h, t in QUEDA)
html = open(os.path.join(B, 'plantilla.html'), encoding='utf8').read().replace('<!--LUGARES-->', sec).replace('<!--QUEDA-->', queda)
open(os.path.join(B, 'iconos-por-lugar.html'), 'w', encoding='utf8').write(html); print(len(html) // 1024, 'KB')
