"""v7701test.py · prueba independiente de la v7.70.1 (spec «6s, v7.70.1», 28 oct: el atajo de «Ya pagué» en los consejos de Deudas).
Un archivo por punto en pruebas/v7701/; el ayudante es v7701/_v7701.py; las lecturas de lo que 6s deja abierto, en v7701/LEEME.md.
La escribió alguien que no construye (regla 12, 6s.7), solo desde el texto de 6s, sin ver el prototipo ni la prueba de quien construye.
Con la v7.70 (0f8005f) fallan y01–y05 y y07–y10, y y06 en su parte e; y06 a–d pasan (son los «no sale»).

  y01-lugar        6s.1, 6s.3  «3 de 3» al final de Deudas por los tres caminos (primera vez, «¿Cómo funciona…?», «Ver el recorrido otra vez»; Hoy no cambia);
                               «2 de 2» con ₡0 de más; «3 de 3» después de «Probá sin miedo»; título, texto y «Listo» en español
  y02-ingles       6s.3        lo mismo en inglés («Shortcut for “I paid”», «3 of 3», «2 of 2», «Done»)
  y03-demo         6s.2, 6s.4–6s.6  la demo cuadro por cuadro: lista, quieta mientras aparece la tarjeta, ≥ 100 px con «Ya pagué» a la vista y en albaricoque,
                               el círculo (el mismo de Hoy) sobre la fila y sobre «Ya pagué», se achica, el botón se oscurece, vuelve deslizándose,
                               tiempos de la tabla con holgura, sin hoja, una sola vez, aria-hidden, sin pista vieja, la tarjeta no tapa, el marco
                               contiene la fila; «Listo»: vuelve el carrusel y la fila como estaba; los datos iguales
  y04-anchos       6s.7        320 × 568 en inglés y 440 × 956: la tarjeta no tapa la fila ni «Ya pagué», la fila en pantalla y en el marco
  y05-final        6s.2, 6s.4  «Saltar» a media demo y «Listo» al final, desde el carrusel y desde la lista: carrusel de vuelta (o se queda la lista), la fila
                               cerrada, sin círculo, sin la clase de la demo, sin aria-hidden; los datos iguales
  y06-no-sale      6s.1, 6s.7  no sale con todo pagado, con una deuda ni con solo cuotas agrupadas; una compra a cuotas sola: no sale, o sale con marco y
                               fila de la demo juntos; después de un mes sin pendientes sale con «¿Cómo funciona…?»
  y07-reducir      6s.5        «reducir movimiento»: abierta y quieta con «Ya pagué» y el círculo quieto encima; cerrada al terminar; aria-hidden
  y08-noche        6s.7        de noche, «Ya pagué» con contraste ≥ 4,5:1 (con movimiento y con «reducir movimiento»)
  y09-dedo         6s.2, 6s.4  un dedo de verdad corta la demo y el deslizar funciona; el «Ya pagué» de verdad abre su hoja y sin guardar no anota nada
  y10-pista-vieja  6s.6        la pista P2 (tarjeta, texto y meneo) no sale, tampoco después de «Ver el recorrido otra vez»

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7701test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=y03-demo                      uno o varios (coma)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7701test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7701'))
from _v7701 import correr_casos  # noqa: E402

NOMBRES = ['y01-lugar', 'y02-ingles', 'y03-demo', 'y04-anchos', 'y05-final', 'y06-no-sale', 'y07-reducir', 'y08-noche', 'y09-dedo', 'y10-pista-vieja']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v7701', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7701test'))
