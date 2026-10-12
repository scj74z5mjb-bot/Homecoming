#!/usr/bin/env python3
"""Mete datos.json dentro de plantilla.html y escribe index.html.

Uso:
    python3 armar.py                       # datos.json + plantilla.html -> index.html
    python3 armar.py --datos otro.json --salida /ruta/otro.html   # para pruebas

Para una tanda nueva solo se cambia datos.json y se vuelve a correr este archivo.
"""
import argparse
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MARCADOR = "__DATOS__"
# Lo mismo que acepta db: letras, números y  _ - . ~ : @ +   (nunca "." ni "..").
SEGMENTO = re.compile(r"^[A-Za-z0-9_\-.~:@+]{1,200}$")


def revisar(datos, base=None, avisar=False):
    """Falla fuerte si datos.json no sirve: una pregunta mal armada no debe llegar a la página."""
    errores = []
    for clave in ("actualizado", "estado", "preguntas"):
        if clave not in datos:
            errores.append(f"falta «{clave}»")
    est = datos.get("estado", {})
    if not isinstance(est.get("ahora"), str):
        errores.append("estado.ahora tiene que ser texto")
    for clave in ("sigue", "decidido"):
        if not isinstance(est.get(clave), list) or not all(isinstance(t, str) for t in est.get(clave, [])):
            errores.append(f"estado.{clave} tiene que ser una lista de textos")
    ids = set()
    for i, q in enumerate(datos.get("preguntas", [])):
        donde = f"preguntas[{i}]"
        qid = q.get("id")
        if not isinstance(qid, str) or not SEGMENTO.match(qid) or qid in (".", ".."):
            errores.append(f"{donde}.id «{qid}» no sirve como ruta de db (letras, números y _ - . ~ : @ +)")
        if qid in ids:
            errores.append(f"{donde}.id «{qid}» está repetido")
        ids.add(qid)
        for clave in ("titulo", "pregunta"):
            if not isinstance(q.get(clave), str) or not q.get(clave):
                errores.append(f"{donde}.{clave} falta")
        opciones = q.get("opciones")
        if not isinstance(opciones, list) or not opciones:
            errores.append(f"{donde}.opciones falta")
            continue
        letras = [o.get("letra") for o in opciones]
        if len(set(letras)) != len(letras):
            errores.append(f"{donde}: hay letras repetidas")
        for o in opciones:
            if not isinstance(o.get("letra"), str) or not isinstance(o.get("texto"), str):
                errores.append(f"{donde}: cada opción necesita letra y texto")
        for f in q.get("fotos", []):
            if not isinstance(f.get("src"), str) or not isinstance(f.get("pie"), str):
                errores.append(f"{donde}: cada foto necesita src y pie")
            elif avisar and not ((base or AQUI) / f["src"]).exists():
                print(f"aviso: falta el archivo {f['src']} (la página mostrará el pie y un aviso)", file=sys.stderr)
        for ej in q.get("ejemplos", []):
            if not all(isinstance(ej.get(k), str) for k in ("escribis", "queda", "nota")):
                errores.append(f"{donde}: cada ejemplo necesita escribis, queda y nota")
    if errores:
        raise SystemExit("datos.json no sirve:\n  - " + "\n  - ".join(errores))


def armar(datos_ruta, plantilla_ruta, salida_ruta, avisar=False):
    datos = json.loads(Path(datos_ruta).read_text(encoding="utf-8"))
    revisar(datos, Path(datos_ruta).resolve().parent, avisar)
    plantilla = Path(plantilla_ruta).read_text(encoding="utf-8")
    if plantilla.count(MARCADOR) != 1:
        raise SystemExit(f"la plantilla tiene que tener {MARCADOR} una sola vez (tiene {plantilla.count(MARCADOR)})")
    texto = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    # Dentro de <script> no puede aparecer "</script>" ni "<!--". Cada "<" va escapado;
    # JSON.parse lo devuelve igual. Así "</" nunca queda escrito dentro del bloque.
    texto = texto.replace("<", "\\u003c")
    assert "</" not in texto
    html = plantilla.replace(MARCADOR, texto)
    Path(salida_ruta).write_text(html, encoding="utf-8")
    return html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", default=str(AQUI / "datos.json"))
    ap.add_argument("--plantilla", default=str(AQUI / "plantilla.html"))
    ap.add_argument("--salida", default=str(AQUI / "index.html"))
    a = ap.parse_args()
    html = armar(a.datos, a.plantilla, a.salida, avisar=True)
    print(f"{a.salida}: {len(html.encode('utf-8')) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
