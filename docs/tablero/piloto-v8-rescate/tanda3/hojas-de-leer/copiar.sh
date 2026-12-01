#!/bin/bash
# Copia las capturas finales de $HC_SCRATCH/leer-tmp/capturas/ a capturas/ de esta carpeta (una vez, al final; la red es lenta).
S="${HC_SCRATCH:?poné HC_SCRATCH}"; D="$(dirname "$0")/capturas"; mkdir -p "$D"
cp -r "$S/leer-tmp/capturas/." "$D/" && find "$D" -name '*.png' | wc -l
