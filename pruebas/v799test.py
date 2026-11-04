"""v799test.py · prueba independiente de la v7.99 (spec «## 6aw», «## 6ax» y «## 6ay»): corre los casos de pruebas/v799/, uno por archivo.

Regla 12: la escribió un agente que no construye la v7.99, desde el texto del spec y sin leer el código nuevo. Cada caso imprime un JSON
con sus ok_* (tienen que ser verdaderos), info_* (lo que se vio cuando algo falla) y errores (consola y página: vacío). Los ok_control_*
pasan con la v7.98 y con la v7.99 (muestran que la prueba llega a donde dice); los demás son lo nuevo y fallan con la v7.98.

  aw-a  6aw.5 a  arrastrar 200 px: con algo escrito la hoja no se cierra y vuelve a su lugar; sin nada, se cierra; una pantalla nunca
  aw-b  6aw.5 b  teclado simulado (visualViewport falso): la hoja termina encima del teclado, el botón principal y el campo a la vista
  aw-c  6aw.5 c  «Cuánto va a cada grupo»: el total (#bgSum) pegado encima del teclado y al día al escribir
  aw-d  6aw.5 d  el nombre del grupo como texto: sin caja, raya de puntos, del ancho del nombre, 44 px para tocar, borde con el foco, guarda
  ax    6ax      la bienvenida sin «Tu compañero financiero»: sin .eyebrow, sin la clave ob_eyebrow, el título primero, «Empezar» entero
  ay    6ay      el carro de noche: se ve de noche con las piezas «-noche» y la luz con screen, el de día no; de día al revés; quieto con
                 «reducir movimiento»; las 8 piezas iguales a las de Diseño (b95eba4a) y en sw.js
Todos a 320, 390 y 440, de día y de noche (aw y ax también en español y en inglés; ay con y sin «reducir movimiento»).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v799test.py [carpeta-de-la-app | index.html]      (o INDEX=.../index.html, o APP=carpeta; sin nada: ../app)
  SOLO=aw-b python v799test.py                              (uno; SOLO=aw-a,ax varios)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v799test.py   (la letra angosta: aw-b, aw-c y aw-d miden posiciones)
Sale con 1 si algún caso falla. No comprobado en iPhone ni en WebKit.
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CASOS = ['aw-a', 'aw-b', 'aw-c', 'aw-d', 'ax', 'ay']
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
APP = (sys.argv[1] if len(sys.argv) > 1 else None) or os.environ.get('INDEX') or os.environ.get('APP') or os.path.join(AQUI, '..', 'app')


def main():
    resumen, fallan = {}, []
    for c in CASOS:
        if SOLO and c not in SOLO:
            continue
        r = subprocess.run([sys.executable, os.path.join(AQUI, 'v799', c + '.py'), APP], capture_output=True, text=True,
                           env={**os.environ, 'SOLO': c}, cwd=AQUI)
        lineas = [l for l in r.stdout.splitlines() if l.startswith('{')]
        for l in lineas:
            print(l); sys.stdout.flush()
        if not lineas:
            print(json.dumps({'caso': c, 'excepcion': (r.stderr or r.stdout)[-1500:]}, ensure_ascii=False))
        resumen[c] = 'pasa' if r.returncode == 0 else 'falla'
        if r.returncode != 0:
            fallan.append(c)
    print(json.dumps({'resumen': 'v799test', 'app': APP, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'), 'casos': resumen, 'fallan': fallan},
                     ensure_ascii=False))
    sys.exit(1 if fallan or not resumen else 0)


if __name__ == '__main__':
    main()
