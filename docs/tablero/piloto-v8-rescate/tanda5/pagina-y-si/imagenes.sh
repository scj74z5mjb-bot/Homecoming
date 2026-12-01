#!/bin/bash
# Arma las imágenes de la página de «¿Y si…?» con herramientas/paneles.py, desde ../reacomodo-y-si/capturas/. Uso: bash imagenes.sh
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si
C=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-y-si/capturas
T=$P/herramientas/paneles.py
cd $P/ || exit 1
set -e
python3 $T $P/y-arriba.png "Antes|a|$C/v8-hoy-ysi-extra-440-dia.png" "Después: «Deslizar y ver»|d|$C/respuesta-arriba-ysi-extra-440-dia.png" | tail -c 40
python3 $T $P/y-grande.png "Antes|a|$C/v8-hoy-ysi-extra-440-dia.png" "Después: «Una respuesta grande»|d|$C/respuesta-grande-ysi-extra-440-dia.png" | tail -c 40
python3 $T $P/y-entra.png "Antes: «Me entra más»|a|$C/v8-hoy-ysi-raise-440-dia.png" "«Una respuesta grande»|d|$C/respuesta-grande-ysi-raise-440-dia.png" "«Deslizar y ver»|d|$C/respuesta-arriba-ysi-raise-440-dia.png" | tail -c 40
python3 $T $P/y-sorpresa.png "Antes: «Gasto sorpresa»|a|$C/v8-hoy-ysi-surprise-440-dia.png" "«Una respuesta grande»|d|$C/respuesta-grande-ysi-surprise-440-dia.png" "«Deslizar y ver»|d|$C/respuesta-arriba-ysi-surprise-440-dia.png" | tail -c 40
python3 $T $P/y-sin.png "Antes: «Sin ingreso»|a|$C/v8-hoy-ysi-job-440-dia.png" "«Una respuesta grande»|d|$C/respuesta-grande-ysi-job-440-dia.png" "«Deslizar y ver»|d|$C/respuesta-arriba-ysi-job-440-dia.png" | tail -c 40
python3 $T $P/y-casos.png "El ahorro no cubre el gasto|d|$C/nocubre-respuesta-arriba-ysi-surprise-440-dia.png" "Sin ahorro y sin ingreso|d|$C/fondo0-respuesta-arriba-ysi-job-440-dia.png" | tail -c 40
python3 $T $P/y-angosta.png "Antes, angosta (320)|a|$C/v8-hoy-ysi-raise-320-dia.png" "«Una respuesta grande»|d|$C/respuesta-grande-ysi-raise-320-dia.png" "«Deslizar y ver»|d|$C/respuesta-arriba-ysi-raise-320-dia.png" | tail -c 40
