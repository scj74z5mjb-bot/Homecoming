"""v7100test.py · prueba independiente de la v7.100 (spec «## 6az»: el recorrido de Progreso y el del PRO): corre los casos de pruebas/v7100/,
uno por archivo.

Regla 12: la escribió un agente que no construye la v7.100, desde el texto de 6az (6az.7 dice qué probar) y sin leer el código nuevo. Cada caso
imprime un JSON con sus ok_* (tienen que ser verdaderos), info_* (lo que se vio cuando algo falla) y errores (consola y página: vacío). Los
ok_control_* pasan con la v7.99 y con la v7.100 (muestran que la prueba llega a donde dice); los demás son lo nuevo y fallan con la v7.99.

  prog-ejemplo     6az.3  datos de ejemplo (pagos y lo básico): 4 pasos; marcos #jarHero entero, #tuLista, la tarjeta del ahorro del rótulo a
                          «Agregué»/«Usé», #stkCard (6cb.3: el paso 4 es siempre «Tu álbum»); textos exactos; hueco ≤ 24 px
  prog-sin-basico  6az.3  sin lo básico: el paso 3 dice ct_prog_fdn_b
  prog-sin-pagos   6az.3  sin pagos: el paso 4 es #stkCard con ct_prog2b
  prog-sin-deudas  6az.3  sin deudas: 3 pasos, sin «Tu lista»
  pro-primera      6az.4  PRO, primera vez «Guardar» en «Cuánto va a cada grupo»: sin HC_PEGAR 3 pasos (pro_t1–t3, nada de pegar); con
                          HC_PEGAR=true 4 pasos; textos 3A, marcos (#bgCard, Comida, «Cambiar montos…», «Pegar lo del banco»), el paso 2
                          late (con el detector probado en «Ya pagué» de Hoy); la segunda vez y al recargar no sale
  pro-sin-pegar    6az.4  sin HC_PEGAR (la beta): sin botón de pegar, 3 pasos, ningún texto de pegar
  pro-comida0      6az.4  Comida sin monto: el paso 2 ilumina la primera cajita
  pro-de-nuevo     6az.4  «Ver el recorrido otra vez»: el del PRO (3 pasos) sale después del de Tu plata
  revista          6az.5  decisión «No» (4 nov 21:09Z): con la marca vieja de la v7.99 ni el de Progreso ni el del PRO salen solos; el botón
                          «¿Cómo funciona esta pantalla?» de Progreso abre el nuevo de 4 pasos
  v7.111 · spec 6cb.3 (7 nov): el paso 1 dice «Tus horas» / «Your hours» y el 4 es siempre «Tu álbum» (#stkCard, ct_prog2b), sin el paso de
                          Deshacer; los textos esperados (TX de v7100/_v7100.py) son los del spec. Falla con b672fa5b, pasa con d3a7d3a0.
  v7.111 · spec 6cb.4 (7 nov): paso 2 «Tus intereses» (#intCard, ct_prog_int): 5 pasos con deudas o pagos; sin deudas ni pagos no sale.
                          Falla con dc1176b7, pasa con 7800f7b4.
  prog-sin-ahorro  6cb.4  corrección (Wilmer, 7 nov 04:46:15Z): una deuda pagando solo el mínimo, la tarjeta sin «Con tu plan te ahorrás»: el
                          paso 2 dice ct_prog_int_b0 («… Tocá para ver más.»); con ahorro (los demás casos), ct_prog_int_b. Falla con
                          d4027621, pasa con 78ea61ed.
  pegar-oculto     P102   decisión del 4 nov 21:19Z: sin HC_PEGAR no hay «Pegar lo del banco» en Tu plata (sin PRO, PRO sin grupos, PRO con
                          grupos); con HC_PEGAR=true está y abre su hoja
  distancia        6az.3  todos los pasos de Hoy, Deudas, Tu plata, Progreso (con y sin pagos) y el PRO (sin HC_PEGAR: 3 pasos): tarjeta a
                          ≤ 24 px del marco y sin taparlo, a 320/390/440, día y noche (ES; y EN a 320)
  textos           6az.6  las 13 claves nuevas, ES y EN, con el texto del spec; las que se quedan, iguales
  cache            regla 3  sw.js con «homecoming-v7.100» y ninguna otra
«Lo iluminado entero» se exige cuando lo iluminado con su marco y la tarjeta caben entre el encabezado y las pestañas; si no, se acepta el
corte del motor de 6l G (se anota en info_*_modo). Contenido a 320, 390 y 440 de día, ES y EN, salvo donde el caso dice otra cosa.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7100test.py [carpeta-de-la-app | index.html]      (o APP_DIR=carpeta, INDEX=.../index.html, APP=carpeta; sin nada: ../app)
  SOLO=pro-primera python v7100test.py                      (uno; SOLO=revista,cache varios)
  V7100_COMBOS=390_light_es python v7100test.py             (solo esas combinaciones; para probar la prueba, no para dar por buena una versión)
  V7100_INIT=v7100/maqueta/pegar.js,v7100/maqueta/progreso.js,v7100/maqueta/pro.js   (la maqueta sobre la v7.99: muestra que los casos
                                                            pueden pasar; NO es la v7.100)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7100test.py   (la letra angosta: distancia y los marcos miden posiciones)
Sale con 1 si algún caso falla. No comprobado en iPhone ni en WebKit.
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CASOS = ['prog-ejemplo', 'prog-sin-basico', 'prog-sin-pagos', 'prog-sin-deudas', 'prog-sin-ahorro', 'pro-primera', 'pro-sin-pegar', 'pro-comida0', 'pro-de-nuevo',
         'revista', 'pegar-oculto', 'distancia', 'textos', 'cache']
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
APP = ((sys.argv[1] if len(sys.argv) > 1 else None) or os.environ.get('APP_DIR') or os.environ.get('INDEX') or os.environ.get('APP')
       or os.path.join(AQUI, '..', 'app'))


def main():
    resumen, fallan = {}, []
    for c in CASOS:
        if SOLO and c not in SOLO:
            continue
        r = subprocess.run([sys.executable, os.path.join(AQUI, 'v7100', c + '.py'), APP], capture_output=True, text=True,
                           env={**os.environ, 'SOLO': c}, cwd=AQUI)
        lineas = [l for l in r.stdout.splitlines() if l.startswith('{"caso"')]
        for l in lineas:
            print(l); sys.stdout.flush()
        if not lineas:
            print(json.dumps({'caso': c, 'excepcion': (r.stderr or r.stdout)[-1500:]}, ensure_ascii=False))
        resumen[c] = 'pasa' if r.returncode == 0 else 'falla'
        if r.returncode != 0:
            fallan.append(c)
    print(json.dumps({'resumen': 'v7100test', 'app': APP, 'letra': os.environ.get('FONTCONFIG_FILE', 'la del contenedor'),
                      'maqueta': os.environ.get('V7100_INIT') or None, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    sys.exit(1 if fallan or not resumen else 0)


if __name__ == '__main__':
    main()
