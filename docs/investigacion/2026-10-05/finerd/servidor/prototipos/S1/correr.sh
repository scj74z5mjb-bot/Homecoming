#!/bin/bash
# Corre todo el prototipo S1. Requiere Node 22 y Python con playwright; CHROME=ruta al chromium.
cd "$(dirname "$0")"
export CHROME=${CHROME:-/opt/pw-browsers/chromium-1194/chrome-linux/chrome}
node prueba-node.mjs && ./mutantes.sh && python3 prueba-chromium.py
