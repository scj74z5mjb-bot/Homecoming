#!/bin/bash
# Arma las imágenes de la página con herramientas/paneles.py, desde ../reacomodo-tu-plata/capturas/. Uso: bash imagenes.sh
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-tu-plata
C=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-tu-plata/capturas
T=$P/herramientas/paneles.py
cd $P/ || exit 1
set -e
python3 $T $P/t-escalones.png "Antes|a|$C/v8-hoy-tuplata-base-440-dia.png" "Después: «El mes en escalones»|d|$C/escalones-tuplata-base-440-dia.png" | tail -c 40
python3 $T $P/t-barra.png "Antes|a|$C/v8-hoy-tuplata-base-440-dia.png" "Después: «El mes en una barra»|d|$C/mes-en-barra-tuplata-base-440-dia.png" | tail -c 40
python3 $T $P/t-cuenta.png "Antes|a|$C/v8-hoy-tuplata-base-440-dia.png" "Después: «Una sola cuenta»|d|$C/una-cuenta-tuplata-base-440-dia.png" | tail -c 40
python3 $T $P/t-pro.png "Antes, con el PRO|a|$C/v8-hoy-tuplata-pro-gastos-440-dia.png" "Después, con el PRO|d|$C/escalones-tuplata-pro-gastos-440-dia.png" "Los grupos, en una hoja|d|$C/escalones-hoja-basico-pro-gastos-440-dia.png" | tail -c 40
python3 $T $P/t-anual.png "Antes: gastos del año|a|$C/v8-hoy-hoja-anual-440-dia.png|0,640" "Después: gastos del año|d|$C/escalones-hoja-anual-440-dia.png|0,640" | tail -c 40
python3 $T $P/t-casos.png "Con una deuda ya pagada|d|$C/escalones-tuplata-una-pagada-440-dia.png" "Cuando no alcanza|d|$C/escalones-tuplata-negativo-440-dia.png" "De noche, con un gasto anotado|d|$C/escalones-tuplata-gastos-440-noche.png" "Pantalla angosta (320)|d|$C/escalones-tuplata-base-320-dia.png" | tail -c 40
