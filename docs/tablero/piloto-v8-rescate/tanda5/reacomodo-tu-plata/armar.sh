#!/bin/bash
# Capturas por tandas (un ancho y una página por tanda), copiando a la carpeta de red después de cada una.
cd "$(dirname "$0")"; export PATH=/usr/local/bin:/usr/bin:/bin:$PATH
D=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-tu-plata
mkdir -p $D/capturas $D/cuadros
for w in 440 390 320; do for c in a114 v8 una-cuenta mes-en-barra; do
  timeout 400 node armar.js $w $c >> datos/armar.log 2>&1 || echo "tanda $w $c murió ($?)" >> datos/armar.log
  cp -n capturas/*.png $D/capturas/ 2>/dev/null
done; done
timeout 300 node armar.js cuadros >> datos/armar.log 2>&1 || echo "cuadros murió ($?)" >> datos/armar.log
cp cuadros/*.png $D/cuadros/ 2>/dev/null
echo "armar terminado" >> datos/armar.log
