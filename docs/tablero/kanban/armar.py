#!/usr/bin/env python3
"""Mete tarjetas.json dentro de plantilla.html (como copia) y escribe index.html.

Uso:
    python3 armar.py                                   # tarjetas.json + plantilla.html -> index.html (para las pruebas)
    python3 armar.py --datos otro.json --salida /ruta/otro.html   # para pruebas
    python3 armar.py --real                            # tarjetas-real.json + plantilla.html -> publicar.html (lo que se publica)

Se puede correr las veces que haga falta: con los mismos archivos da el mismo index.html.
La copia es lo que la página muestra hasta que llega la base y cuando la base no está.
Con --real, armar se detiene si en la copia queda algo de ejemplo (la palabra «Ejemplo» en el título o el
contexto de una tarjeta, o una foto /_blob/ejemplo…): lo de ejemplo es para probar, no para publicar.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MARCADOR = "__COPIA__"
TOPE_KB = 60
ID = re.compile(r"^[A-Za-z0-9_-]{1,120}$")
CHATS = {"App": "app-", "Diseño": "dis-", "Tablero": "tab-"}
COLUMNAS = ("te-toca", "construccion", "iphone", "hecho")
ESTADOS = ("hecha", "en-curso", "falta", "flexible")
LETRAS = "ABCDEF"


def es_fecha(v):
    if not isinstance(v, str):
        return False
    try:
        datetime.fromisoformat(v.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def texto(v):
    return isinstance(v, str) and v.strip() != ""


def revisar(datos):
    """Falla fuerte si tarjetas.json no sirve: lo que la página ignoraría en silencio, aquí se dice."""
    errores = []
    meta = datos.get("meta")
    tarjetas = datos.get("tarjetas")
    if not isinstance(meta, dict):
        errores.append("falta «meta»")
        meta = {}
    if not isinstance(tarjetas, list):
        errores.append("falta «tarjetas» (una lista)")
        tarjetas = []
    tab = meta.get("tablero", {})
    if not es_fecha(tab.get("fecha")):
        errores.append("meta.tablero.fecha tiene que ser una fecha ISO")
    if not isinstance(tab.get("choque", ""), str):
        errores.append("meta.tablero.choque tiene que ser texto")
    for i, v in enumerate(meta.get("camino", {}).get("versiones", [])):
        if not texto(v.get("v")) or v.get("estado") not in ESTADOS:
            errores.append(f"meta.camino.versiones[{i}]: necesita «v» y un estado de {ESTADOS}")
    for i, c in enumerate(meta.get("chats", {}).get("chats", [])):
        if not texto(c.get("titulo")):
            errores.append(f"meta.chats.chats[{i}]: falta el título")
    ids = set()
    for i, t in enumerate(tarjetas):
        donde = f"tarjetas[{i}]"
        tid = t.get("id")
        if not isinstance(tid, str) or not ID.match(tid):
            errores.append(f"{donde}.id «{tid}» no sirve (letras, números, - y _)")
        elif tid in ids:
            errores.append(f"{donde}.id «{tid}» está repetido")
        ids.add(tid)
        chat = t.get("chat")
        if chat not in CHATS:
            errores.append(f"{donde}.chat «{chat}» tiene que ser App, Diseño o Tablero")
        elif isinstance(tid, str) and not tid.startswith(CHATS[chat]):
            errores.append(f"{donde}.id «{tid}» tiene que empezar con «{CHATS[chat]}» (es de {chat})")
        if t.get("columna") not in COLUMNAS:
            errores.append(f"{donde}.columna «{t.get('columna')}» tiene que ser una de {COLUMNAS}")
        if not texto(t.get("titulo")):
            errores.append(f"{donde}.titulo falta")
        if "orden" in t and (not isinstance(t["orden"], (int, float)) or isinstance(t["orden"], bool)):
            errores.append(f"{donde}.orden tiene que ser un número")
        if "fecha" in t and not es_fecha(t["fecha"]):
            errores.append(f"{donde}.fecha tiene que ser una fecha ISO")
        opciones = t.get("opciones", [])
        if opciones and not texto(t.get("pregunta")):
            errores.append(f"{donde}: tiene opciones pero no pregunta (sin pregunta no hay botones)")
        letras = [o.get("letra") for o in opciones]
        if len(set(letras)) != len(letras):
            errores.append(f"{donde}: hay letras repetidas")
        for o in opciones:
            if o.get("letra") not in list(LETRAS) or not texto(o.get("texto")):
                errores.append(f"{donde}: cada opción necesita una letra de A a F y un texto")
        if sum(1 for o in opciones if o.get("recomendada")) > 1:
            errores.append(f"{donde}: más de una opción recomendada")
        for f in t.get("fotos", []):
            src = f.get("src")
            if not isinstance(src, str) or not (src.startswith("/_blob/") or src.startswith("https://")):
                errores.append(f"{donde}: cada foto necesita «src» que empiece con /_blob/ o https://")
            if not isinstance(f.get("pie"), str):
                errores.append(f"{donde}: cada foto necesita «pie»")
        for ej in t.get("ejemplos", []):
            if not all(isinstance(ej.get(k), str) for k in ("escribis", "queda")):
                errores.append(f"{donde}: cada ejemplo necesita escribis y queda")
        enlace = t.get("enlace")
        if enlace is not None and not (isinstance(enlace, dict) and isinstance(enlace.get("url"), str) and enlace["url"].startswith("https://")):
            errores.append(f"{donde}.enlace.url tiene que empezar con https://")
    if errores:
        raise SystemExit("tarjetas.json no sirve:\n  - " + "\n  - ".join(errores))


PALABRA_EJEMPLO = re.compile(r"\bejemplo\b", re.I)
POR_EJEMPLO = re.compile(r"\bpor\s+ejemplo\b", re.I)


def dice_ejemplo(v):
    """«Ejemplo ·», «Tarjeta de ejemplo». La frase «por ejemplo» es castellano normal y no cuenta."""
    return isinstance(v, str) and PALABRA_EJEMPLO.search(POR_EJEMPLO.sub("", v)) is not None


def revisar_real(datos):
    """Para --real: la copia que se publica no puede traer tarjetas de ejemplo."""
    errores = []
    for i, t in enumerate(datos.get("tarjetas", [])):
        donde = f"tarjetas[{i}] «{t.get('id')}»"
        for campo in ("titulo", "contexto"):
            if dice_ejemplo(t.get(campo)):
                errores.append(f"{donde}.{campo} dice «Ejemplo»")
        for f in t.get("fotos", []):
            src = f.get("src")
            if isinstance(src, str) and src.startswith("/_blob/ejemplo"):
                errores.append(f"{donde}: la foto {src} es de ejemplo (no existe en el Artifact)")
    if errores:
        raise SystemExit("--real: la copia que se publica trae datos de ejemplo:\n  - " + "\n  - ".join(errores))


def compactar(html):
    """Quita sangrías, líneas vacías y comentarios. Solo cosas seguras:
    - comentarios /* ... */ (en el CSS y en el JS de la plantilla ninguno está dentro de un texto);
    - líneas que empiezan con //;
    - un // al final de una línea, solo si va después de ; { } o ) y un espacio
      (así «https://» dentro de un texto nunca se toca)."""
    html = re.sub(r"/\*.*?\*/", "", html, flags=re.S)
    lineas = []
    for linea in html.split("\n"):
        s = linea.strip()
        if not s or s.startswith("//"):
            continue
        lineas.append(re.sub(r"([;{})])\s+//\s.*$", r"\1", s))
    return "\n".join(lineas) + "\n"


def armar(datos_ruta, plantilla_ruta, salida_ruta, real=False):
    datos = json.loads(Path(datos_ruta).read_text(encoding="utf-8"))
    revisar(datos)
    if real:
        revisar_real(datos)
    plantilla = Path(plantilla_ruta).read_text(encoding="utf-8")
    if compactar(plantilla).count(MARCADOR) != 1:
        raise SystemExit(f"la plantilla tiene que tener {MARCADOR} una sola vez (tiene {plantilla.count(MARCADOR)})")
    copia = {"meta": datos["meta"], "tarjetas": datos["tarjetas"]}
    texto_json = json.dumps(copia, ensure_ascii=False, separators=(",", ":"))
    # Dentro de <script> no puede aparecer "</script>" ni "<!--". Cada "<" va escapado;
    # JSON.parse lo devuelve igual. Así "</" nunca queda escrito dentro del bloque.
    texto_json = texto_json.replace("<", "\\u003c")
    assert "</" not in texto_json and "<!--" not in texto_json
    html = compactar(plantilla).replace(MARCADOR, texto_json)
    kb = len(html.encode("utf-8")) / 1024
    if kb >= TOPE_KB:
        raise SystemExit(f"la página pesa {kb:.1f} KB: el tope es {TOPE_KB} KB. Sacá tarjetas viejas de la copia.")
    Path(salida_ruta).write_text(html, encoding="utf-8")
    return html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", default=None, help="por omisión tarjetas.json (con --real, tarjetas-real.json)")
    ap.add_argument("--plantilla", default=str(AQUI / "plantilla.html"))
    ap.add_argument("--salida", default=None, help="por omisión index.html (con --real, publicar.html)")
    ap.add_argument("--real", action="store_true", help="la página que se publica: se detiene si la copia trae algo de ejemplo")
    a = ap.parse_args()
    datos = a.datos or str(AQUI / ("tarjetas-real.json" if a.real else "tarjetas.json"))
    salida = a.salida or str(AQUI / ("publicar.html" if a.real else "index.html"))
    html = armar(datos, a.plantilla, salida, real=a.real)
    print(f"{salida}: {len(html.encode('utf-8')) / 1024:.1f} KB")


if __name__ == "__main__":
    sys.exit(main())
