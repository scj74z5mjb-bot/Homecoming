"""Mete la copia de docs/tablero/filas.json dentro de index.html.

La copia va en <script type="application/json" id="copia">…</script>. La página
la muestra cuando la base no responde o está vacía, con su fecha.

Uso:  python docs/tablero/pagina/armar.py
"""
import json
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
HTML = AQUI / "index.html"
FILAS = AQUI.parent / "filas.json"
INICIO = '<script type="application/json" id="copia">'
FIN = "</script>"


def copia_compacta(datos):
    texto = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    # Que ningún texto cierre el <script> antes de tiempo.
    return texto.replace("</", "<\\/")


def armar(html, datos):
    if html.count(INICIO) != 1:
        sys.exit("armar.py: el marcador de la copia tiene que aparecer una sola vez en index.html")
    antes, resto = html.split(INICIO)
    fin = resto.index(FIN)
    return antes + INICIO + copia_compacta(datos) + resto[fin:]


if __name__ == "__main__":
    datos = json.loads(FILAS.read_text(encoding="utf-8"))
    nuevo = armar(HTML.read_text(encoding="utf-8"), datos)
    HTML.write_text(nuevo, encoding="utf-8")
    print(f"index.html armado con {len(datos['filas'])} filas del {datos['fecha']} {datos['hora']}: {len(nuevo.encode('utf-8'))} bytes")
