#!/usr/bin/env python3
"""Prueba del mapa: cada cosa abierta del libro tiene un paso, y los pasos tienen buen formato.

Uso: python3 .scratch/rediseno-a-beta/cobertura.py   (desde la raíz del repo)
Lee el libro de la rama de Diseño (git fetch antes). Sale con 1 si algo falla.

Es un piso mecánico: dice si el código aparece en un paso, no si está en el paso correcto.
"""
import os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
LIBRO_REF = os.environ.get("LIBRO_REF", "origin/claude/investigacion-finerd:docs/DECISIONES.md")

# PM es una fila con muchas preguntas: se pide cada una. PM1 y PM14 ya están contestadas.
PM = ["PM2", "PM3", "PM4", "PM5", "PM6", "PM7", "PM9", "PM10", "PM11", "PM12", "PM13", "PM15"]

# Filas «contestadas» o «construidas» que todavía le piden algo a Wilmer (columna «Qué sigue» del libro).
PENDIENTES = {
    "W34": "Mostrarle lo que falta",
    "W37": "Preguntar solo la palabra",
    "W39": "Confirmar que 6l G la reemplazó y cerrarla",
    "W40": "Preguntar si el sobre sigue",
    "W41": "Preguntar (la dona)",
    "W43b": "Preguntar las cuatro que quedan",
    "W51": "Preguntar; E1 recomendada",
    "W53": "Preguntar",
    "N57-5": "Preguntar o dejar lo recomendado y decirlo",
    "N57-6": "Confirmar o pedir cambio",
    "N57-iPhone": "Tarea de Wilmer",
    "N58-1": "Leerlos antes de beta",
    "N60-9": "Cambiar el texto del consejo (pide su visto bueno)",
    "T2": "Tarea de Wilmer (arte)",
    "T3": "Tarea de Wilmer (arte)",
    "T8": "Tarea de Wilmer (consejos)",
    "X1": "X1-a, X1-b y X1-c",
    "W2": "dale para publicar la O en su enlace",
    "W4": "dale para publicar la O en su enlace",
    "W6": "dale para publicar la O en su enlace",
    "W7": "dale para publicar la O en su enlace",
    "W8": "dale para publicar la O en su enlace",
    "W11": "dale para publicar la O en su enlace",
    "W19": "dale para publicar la O en su enlace",
    "N58-5": "dale para publicar la O en su enlace",
}
# Pedidos que no tienen código propio en el libro: el texto tiene que aparecer en algún paso.
TEXTOS = {
    "5508": "la tasa máxima del BCCR (fila X1 del libro: «Preguntarle si ya lo mandó»)",
    "7XPmSz1Tq3Vy8ocBWuza6k": "el enlace de siempre de la O, que espera el «dale»",
}
# Filas abiertas que no son de este mapa (no son de la app) o que son el tablero mismo.
NO_SON_DEL_MAPA = {"TB": "es este tablero"}

# Frases que quedaron viejas y no pueden volver (revisión del mapa del 12 oct, «Bloquean» y «Arreglar»).
FRASES_VIEJAS = [
    "versión 2, f1944c6",
    "espera tu sí",
    "Espera el sí de Wilmer",
    "antes de la v7.65 (Textos)",
    "14 versiones",
    "210 de 300",
    "sin verificar todavía",
]
ARCHIVOS_FRASES = ["map.md", "../../docs/tablero/alcance-beta.md", "../../docs/tablero/chats.md", "../../docs/tablero/kanban/tarjetas.json"]

CAMPOS = ["Nombre:", "Type:", "Blocked by:", "Lo lleva:", "Frena:"]


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def filas_del_libro(texto):
    """(código, estado) de las tablas de las secciones 1 a 7."""
    texto = texto.split("\n## 8.")[0]
    filas = []
    for linea in texto.splitlines():
        if not linea.startswith("| ") or linea.startswith("| Código") or linea.startswith("|---"):
            continue
        celdas = [c.strip() for c in linea.strip("|").split("|")]
        if len(celdas) >= 3:
            filas.append((celdas[0], celdas[2]))
    return filas


def aparece(codigo, texto):
    return re.search(r"(^|[^A-Za-z0-9-])" + re.escape(codigo) + r"([^0-9A-Za-z]|$)", texto) is not None


def main():
    fallas = []
    if not os.environ.get("SIN_FETCH"):
        rama = LIBRO_REF.split(":")[0].split("/", 1)[1]
        f = subprocess.run(["git", "fetch", "-q", "origin", rama], capture_output=True, text=True, timeout=60)
        if f.returncode != 0:
            print("AVISO: no se pudo hacer git fetch; el libro puede estar viejo")
    libro = subprocess.run(["git", "show", LIBRO_REF], capture_output=True, text=True, check=True).stdout
    filas = filas_del_libro(libro)
    codigos_libro = {c for c, _ in filas}

    requeridos = {}
    for codigo, estado in filas:
        if codigo in NO_SON_DEL_MAPA:
            continue
        if estado.startswith("abierta") or estado.startswith("en construcción"):
            for c in (PM if codigo == "PM" else [codigo]):
                requeridos[c] = estado.split(":")[0]
    for codigo, motivo in PENDIENTES.items():
        if codigo not in codigos_libro:
            fallas.append(f"PENDIENTES nombra {codigo}, que no está en el libro")
        requeridos.setdefault(codigo, "pendiente: " + motivo)

    pasos = {}
    carpeta = os.path.join(RAIZ, "issues")
    for nombre in sorted(os.listdir(carpeta)):
        if nombre.endswith(".md"):
            pasos[nombre] = leer(os.path.join(carpeta, nombre))
    mapa = leer(os.path.join(RAIZ, "map.md"))
    todo = "\n".join(pasos.values()) + "\n" + mapa

    sin_paso = sorted(c for c in requeridos if not aparece(c, todo))
    for c in sin_paso:
        fallas.append(f"sin paso: {c} ({requeridos[c]})")
    for texto, motivo in TEXTOS.items():
        if texto not in "\n".join(pasos.values()):
            fallas.append(f"sin paso: {texto} ({motivo})")

    # Formato de cada paso
    numeros = {n[:2] for n in pasos}
    bloqueos = {}
    for nombre, texto in pasos.items():
        for campo in CAMPOS:
            if not re.search(r"^" + re.escape(campo), texto, re.M):
                fallas.append(f"{nombre}: falta «{campo}»")
        if "## Question" not in texto:
            fallas.append(f"{nombre}: falta «## Question»")
        st = re.search(r"^Status: (\S+)", texto, re.M)
        if st and st.group(1) not in ("claimed", "resolved"):
            fallas.append(f"{nombre}: Status raro «{st.group(1)}»")
        if st and st.group(1) == "resolved" and "## Answer" not in texto:
            fallas.append(f"{nombre}: resolved sin «## Answer»")
        bl = re.search(r"^Blocked by: (.*)$", texto, re.M)
        refs = re.findall(r"\d\d", bl.group(1)) if bl else []
        bloqueos[nombre[:2]] = refs
        for r in refs:
            if r not in numeros:
                fallas.append(f"{nombre}: Blocked by {r}, que no existe")
        if not re.search(r"\]\(issues/" + re.escape(nombre) + r"\)", mapa) and st and st.group(1) == "resolved":
            fallas.append(f"{nombre}: resuelto pero sin línea en «Decisions so far» de map.md")

    # Sin ciclos
    def ciclo(n, camino):
        if n in camino:
            return camino[camino.index(n):] + [n]
        for m in bloqueos.get(n, []):
            c = ciclo(m, camino + [n])
            if c:
                return c
        return None
    for n in bloqueos:
        c = ciclo(n, [])
        if c:
            fallas.append("ciclo de bloqueos: " + " → ".join(c))
            break

    # Frases viejas
    for rel in ARCHIVOS_FRASES:
        ruta = os.path.normpath(os.path.join(RAIZ, rel))
        if not os.path.exists(ruta):
            continue
        texto = leer(ruta)
        for frase in FRASES_VIEJAS:
            if frase in texto:
                fallas.append(f"{os.path.relpath(ruta, os.path.join(RAIZ, '../..'))}: frase vieja «{frase}»")
    for nombre, texto in pasos.items():
        for frase in FRASES_VIEJAS:
            if frase in texto:
                fallas.append(f"{nombre}: frase vieja «{frase}»")

    print(f"libro: {len(filas)} filas; requeridos: {len(requeridos)}; pasos: {len(pasos)}")
    for f in fallas:
        print("FALLA", f)
    print("OK" if not fallas else f"{len(fallas)} fallas")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
