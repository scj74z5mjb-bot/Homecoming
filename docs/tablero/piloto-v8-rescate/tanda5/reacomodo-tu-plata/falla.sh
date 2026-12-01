#!/bin/bash
# Un sabotaje por regla (440, estados base y pro-gastos, las dos propuestas): cada uno tiene que hacer fallar SU regla.
cd "$(dirname "$0")"; export PATH=/usr/local/bin:/usr/bin:/bin:$PATH
for f in fuera encima toque contraste espacio perdido error; do
  [ -f datos/falla-$f.log ] && continue
  FALLA=$f ANCHO=440 ESTADOS=base,pro-gastos timeout 300 node medir.js > datos/falla-$f.log 2>&1; echo "salida $?" >> datos/falla-$f.log
done
echo "fallas terminado"
