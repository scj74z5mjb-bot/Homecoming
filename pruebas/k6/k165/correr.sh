#!/bin/bash
# Revisión, K165 (spec 6v8.98), 29 nov: cómo se corrió todo. Desde pruebas/k6/k165/. Necesita la galería de la v8 (pruebas/galeria-v8).
# Nada de esto cambia la app. La app de hoy es app/index.html de lni42k aa4b3ba8 (md5 eacd3a13, sin K165).
set -u
export REF_K165_QUIEN=Revisión CHROME=${CHROME:-/opt/pw-browsers/chromium-1243/chrome-linux64/chrome} NODE_PATH=${NODE_PATH:-/opt/node22/lib/node_modules}
HOY=${HOY:-../../../app/index.html}
HORA() { TZ=America/Costa_Rica date '+%Y-%m-%d %-H:%M'; }; M5() { md5sum "$1" | cut -c1-8; }
python3 -I -B ref_k165.py > corridas/autoprueba.txt                 # 139 de 139
python3 -I -B ref_k165.py --mutantes > corridas/mutantes.txt        # 17 de 17 mutantes la hacen fallar
python3 -I -B ref_k165.py --azar 165 300 > azar-165-300.json        # los 300 escenarios al azar
python3 -I -B ref_k165.py --fijos > fijos.json                      # los ejemplos del spec, unos bordes y tres de 6bu.7 (28)
# la app de hoy (unos 9 minutos los 300)
APP=$HOY ESCENARIOS=fijos.json MODO=hoy node comparar.cjs corridas/hoy-fijos 0 28
APP=$HOY ESCENARIOS=azar-165-300.json MODO=hoy node comparar.cjs corridas/hoy 0 300
APP=$HOY ESCENARIOS=azar-165-300.json MODO=hoy ABRIR=boton node comparar.cjs corridas/hoy-boton 0 60
APP=$HOY ESCENARIOS=azar-165-300.json MODO=hoy node comparar.cjs corridas/repetida 0 30   # la misma corrida otra vez
python3 -I -B cruzar.py corridas/hoy-fijos/medido-hoy-0-28.json > corridas/hoy-fijos/cruce.txt
python3 -I -B cruzar.py corridas/hoy/medido-hoy-0-300.json > corridas/hoy/cruce.txt
python3 -I -B cruzar.py corridas/hoy-boton/medido-hoy-boton-0-60.json --base corridas/hoy/medido-hoy-0-300.json > corridas/hoy-boton/cruce.txt   # el botón = la consola
python3 -I -B cruzar.py corridas/repetida/medido-hoy-0-30.json --base corridas/hoy/medido-hoy-0-300.json > corridas/repetida/cruce.txt   # 30 de 30 iguales
# controles: el cruce tiene que fallar
{ echo "Revisión, K165 · $(HORA) hora de Costa Rica · la app de hoy (md5 $(M5 $HOY), medido-hoy-0-300.json) cruzada con cada mutante de la referencia (ref_k165.py $(M5 ref_k165.py), cruzar.py $(M5 cruzar.py))"; for m in $(seq 1 17); do echo "mutante $m: $(CRUZAR_MUTANTE=$m python3 -I -B cruzar.py corridas/hoy/medido-hoy-0-300.json | tail -1)"; done; } > corridas/hoy/control-mutantes.txt
python3 -I -B -c "import json,sys;d=json.load(open(sys.argv[1]));d['modo']='k165';d['apagado']=False;json.dump(d,open(sys.argv[2],'w'))" corridas/hoy/medido-hoy-0-300.json corridas/hoy/como-k165.json
python3 -I -B cruzar.py corridas/hoy/como-k165.json --base corridas/hoy/medido-hoy-0-300.json > corridas/hoy/control-como-k165.txt
python3 -I -B cruzar.py corridas/hoy/como-k165.json > corridas/hoy/control-sin-base.txt      # tiene que salir con 2
{ echo "Revisión, K165 · $(HORA) hora de Costa Rica · la app de hoy (md5 $(M5 $HOY)) y la app de mentira «bueno» · cruzar.py (md5 $(M5 cruzar.py)) llamado mal a propósito: tiene que salir con 2"
  echo "1) la base es el mismo archivo:"; python3 -I -B cruzar.py corridas/hoy/medido-hoy-0-300.json --base corridas/hoy/medido-hoy-0-300.json | tail -2; echo "salió con ${PIPESTATUS[0]}"; } > corridas/hoy/control-mal-llamado.txt
#   el 2) se agrega con «bueno», abajo en los controles con las apps de mentira
# Con K165 construido (APP= la app del Constructor; ANTES= la app del commit de antes de K165, o la de hoy):
#   APP=$APP ESCENARIOS=azar-165-300.json MODO=k165 APAGADO=1 node comparar.cjs corridas/k165-apagado 0 300
#   APP=$APP ESCENARIOS=azar-165-300.json MODO=k165 node comparar.cjs corridas/k165 0 300
#   APP=$APP ESCENARIOS=fijos.json MODO=k165 APAGADO=1 node comparar.cjs corridas/k165-fijos-apagado 0 28
#   APP=$APP ESCENARIOS=fijos.json MODO=k165 node comparar.cjs corridas/k165-fijos 0 28
#   APP=$APP ESCENARIOS=azar-165-300.json MODO=k165 ABRIR=boton node comparar.cjs corridas/k165-boton 0 60
#   python3 -I -B cruzar.py corridas/k165-apagado/medido-k165-apagado-0-300.json --base <la app de ANTES con MODO=hoy>/medido-hoy-0-300.json
#   python3 -I -B cruzar.py corridas/k165/medido-k165-0-300.json --base corridas/k165-apagado/medido-k165-apagado-0-300.json
#   python3 -I -B cruzar.py corridas/k165-fijos/medido-k165-0-28.json --base corridas/k165-fijos-apagado/medido-k165-apagado-0-28.json
#   python3 -I -B cruzar.py corridas/k165-boton/medido-k165-boton-0-60.json --base corridas/k165/medido-k165-0-300.json
# Controles con las apps de mentira del revisor (K139): la app de hoy más controles/shim.js, con errores plantados.
#   python3 -I -B controles/hacer.py $HOY controles/shim.js /tmp/k165-mentira/bueno/index.html
#   python3 -I -B controles/hacer.py $HOY controles/shim.js /tmp/k165-mentira/escapan/index.html siempreEs rojo marca avisoD8 lineaNunca avisoRaro doble
#   python3 -I -B controles/hacer.py $HOY controles/shim.js /tmp/k165-mentira/nonoguarda/index.html noNoGuarda
#   python3 -I -B controles/hacer.py $HOY controles/shim.js /tmp/k165-mentira/avisodoble/index.html avisoDoble
#   python3 -I -B controles/hacer.py $HOY controles/shim.js /tmp/k165-mentira/escondido/index.html avisoEscondido
#   hacer.py escribe solo index.html: al lado van enlaces a los otros archivos de app/ (for f in ../../../app/*; do ln -sfn "$PWD/$f" <carpeta>/; done, sin index.html);
#   sin ellos cada página da «Failed to load resource» y cruzar.py falla en todo.
#   y con cada una, las corridas de arriba de «Con K165 construido» (las de errores, 0 a 110; nonoguarda, avisodoble y escondido contra bueno apagado). Los cruces están en controles/.
#   M=<carpeta de las corridas de las apps de mentira>
#   { echo "2) la base tiene K165 prendido (app «bueno», escenarios 0 a 300):"; python3 -I -B cruzar.py $M/bueno-apagado/medido-k165-apagado-0-300.json --base $M/bueno/medido-k165-0-300.json | tail -2; echo "salió con ${PIPESTATUS[0]}"; } >> corridas/hoy/control-mal-llamado.txt
#   controles/bueno-mutantes.txt: el cruce de «bueno» prendido contra apagado con cada mutante, y dos controles de datos:
#   for m in $(seq 0 17); do echo "mutante $m: $(CRUZAR_MUTANTE=$m python3 -I -B cruzar.py $M/bueno/medido-k165-0-300.json --base $M/bueno-apagado/medido-k165-apagado-0-300.json | tail -1)"; done
#   echo "mutante 14 en la corrida apagada (contra la app de hoy): $(CRUZAR_MUTANTE=14 python3 -I -B cruzar.py $M/bueno-apagado/medido-k165-apagado-0-300.json --base corridas/hoy/medido-hoy-0-300.json | tail -1)"
#   sin el espacio duro: el texto de la pregunta con U+00A0 cambiado por un espacio; apóstrofo curvo: «No, it's extra» con ’ en el botón «no»
#   python3 -I -B -c "import json,sys;d=json.load(open(sys.argv[1]));[q.update(texto=q['texto'].replace('\u00a0',' ')) for r in d['res'] for q in r['preguntas'] if q.get('texto')];json.dump(d,open(sys.argv[2],'w'))" $M/bueno/medido-k165-0-300.json $M/sin-nbsp.json
#   python3 -I -B -c "import json,sys;d=json.load(open(sys.argv[1]));[q.update(no=q['no'].replace(\"'\",'\u2019')) for r in d['res'] for q in r['preguntas'] if q.get('no')];json.dump(d,open(sys.argv[2],'w'))" $M/bueno/medido-k165-0-300.json $M/apostrofo.json
#   python3 -I -B cruzar.py $M/sin-nbsp.json --base $M/bueno-apagado/medido-k165-apagado-0-300.json | tail -1     # 161
#   python3 -I -B cruzar.py $M/apostrofo.json --base $M/bueno-apagado/medido-k165-apagado-0-300.json | tail -1    # 58
