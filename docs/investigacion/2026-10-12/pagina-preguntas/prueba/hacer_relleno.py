#!/usr/bin/env python3
"""Imágenes de relleno para las pruebas, en prueba/relleno/ (nunca en fotos/).

Crea un archivo por cada foto que nombre datos.json, con la forma de una captura de iPhone
(780x1688) y, para una de cada tres, una ancha (1600x500) para probar que nada se desborda.
Solo se usan si fotos/ no trae el archivo de verdad, o si la prueba corre con --relleno.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
SALIDA = AQUI / "relleno"


def dibujar(ruta, ancho, alto, texto):
    im = Image.new("RGB", (ancho, alto), (219, 229, 241))
    d = ImageDraw.Draw(im)
    for y in range(0, alto, 80):
        d.rectangle([0, y, ancho, y + 3], fill=(190, 205, 225))
    d.rectangle([0, 0, ancho, 60], fill=(48, 77, 181))
    d.text((20, 20), "RELLENO DE PRUEBA", fill=(255, 255, 255))
    d.text((20, 90), texto, fill=(37, 43, 58))
    d.rectangle([2, 2, ancho - 3, alto - 3], outline=(37, 43, 58), width=4)
    im.save(ruta, "PNG", optimize=True)


def main():
    SALIDA.mkdir(exist_ok=True)
    datos = json.loads((RAIZ / "datos.json").read_text(encoding="utf-8"))
    n = 0
    for q in datos["preguntas"]:
        for f in q.get("fotos", []):
            nombre = Path(f["src"]).name
            ancho, alto = (1600, 500) if n % 3 == 2 else (780, 1688)
            dibujar(SALIDA / nombre, ancho, alto, nombre)
            n += 1
    print(f"{n} imágenes de relleno en {SALIDA}")


if __name__ == "__main__":
    sys.exit(main())
