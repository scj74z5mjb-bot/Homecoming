#!/usr/bin/env python3
"""Pruebas del «Tablero de Homecoming» con Playwright y assert. Parten de las de «Tu turno» (App).

    python3 prueba/correr.py                  # todos los casos contra index.html, y saca las 4 capturas
    python3 prueba/correr.py --solo K02 K27   # algunos casos (prefijo del id)
    python3 prueba/correr.py --sabotajes      # cada caso tiene que FALLAR con alguna copia saboteada
    python3 prueba/correr.py --sabotaje S32   # una sola copia saboteada (corre los casos que debería romper)

Un solo navegador a la vez. Nada se publica, nada se toca fuera de esta carpeta.
Chromium: CHROME=/ruta (por omisión /opt/pw-browsers/chromium-1194/chrome-linux/chrome).
"""
import argparse
import importlib.util
import json
import os
import random
import re
import subprocess
import sys
import threading
import time
import traceback
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
CHROME = os.environ.get("CHROME", "/opt/pw-browsers/chromium-1194/chrome-linux/chrome")
FALSO_JS = (AQUI / "claude_falso.js").read_text(encoding="utf-8")
DATOS = json.loads((RAIZ / "tarjetas.json").read_text(encoding="utf-8"))
TS = DATOS["tarjetas"]
META = DATOS["meta"]
POR_ID = {t["id"]: t for t in TS}
COLUMNAS = ["te-toca", "construccion", "iphone", "hecho"]
NOMBRES = {"te-toca": "Te toca", "construccion": "En construcción", "iphone": "Para mirar en el iPhone", "hecho": "Hecho"}
ESTADOS = {"hecha": "Hecha", "en-curso": "En curso", "falta": "Falta", "flexible": "Flexible"}
ID_GUARDAR = "app-ej-pegar-montos"   # te toca, A y B, 2 fotos, 2 ejemplos
ID_PRUEBA = "tab-ej-iphone"          # te toca, A y B
ID_SIN = "app-ej-resumen"            # te toca, sin pregunta
ID_ENLACE = "dis-ej-cambiar"         # te toca, con enlace y tres opciones
LS_CLAVE = "tablero.respuestas.v1"
LS_PESTANA = "tablero.pestana.v1"
AL_DIA = "Al día: 12 oct, 9:45 p. m."
COPIA_DEL = "Copia guardada en la página, del 12 oct, 9:45 p. m."


def _precondiciones():
    for i, letras in ((ID_GUARDAR, ["A", "B"]), (ID_PRUEBA, ["A", "B"])):
        t = POR_ID.get(i)
        assert t and t["columna"] == "te-toca" and [o["letra"] for o in t["opciones"]][:2] == letras, f"tarjetas.json: «{i}» tiene que estar en te-toca con A y B"
    assert len(POR_ID[ID_GUARDAR].get("fotos", [])) >= 2 and POR_ID[ID_GUARDAR].get("ejemplos"), "la tarjeta de guardar necesita 2 fotos y ejemplos"
    assert POR_ID[ID_SIN]["columna"] == "te-toca" and not POR_ID[ID_SIN].get("pregunta")
    assert POR_ID[ID_ENLACE].get("enlace")


_precondiciones()

SKELETON_ARRIBA = (
    '<!doctype html><html><head><meta charset=utf8>'
    '<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}'
    'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
    '</head><body>'
)
SKELETON_ABAJO = "</body></html>"

TXT_OK = "Tus respuestas se guardan aquí y cada chat lee las suyas."
TXT_SIN = "Aquí no se pueden guardar tus respuestas. Contestá igual y, al final, tocá «Copiar mis respuestas»."
TXT_FALLA_TARJETA = "No se guardó. Al final, tocá «Copiar mis respuestas» y pegalas en el chat."
FRASE_MANUAL = "Mantené el dedo sobre el texto"
# Los nombres van al revés para que este archivo no se nombre a sí mismo cuando la prueba lo revisa.
MODELOS = re.compile(r"\b(" + "|".join(n[::-1] for n in ("supo", "tennos", "ukiah", "d\\?-?tpg", "tpgtahc", "inimeg", "lartsim")) + r")\b", re.I)


# --------------------------------------------------------------------------- imágenes de relleno
def relleno(nombre):
    """PNG de relleno para /_blob/<nombre>: forma de captura de iPhone, o ancha si el nombre lo dice."""
    carpeta = AQUI / "relleno"
    carpeta.mkdir(exist_ok=True)
    ruta = carpeta / (re.sub(r"[^A-Za-z0-9_-]", "_", nombre) + ".png")
    if not ruta.exists():
        from PIL import Image, ImageDraw
        ancho, alto = (1600, 500) if "ancha" in nombre else (780, 1688)
        im = Image.new("RGB", (ancho, alto), (219, 229, 241))
        d = ImageDraw.Draw(im)
        for y in range(0, alto, 80):
            d.rectangle([0, y, ancho, y + 3], fill=(190, 205, 225))
        d.rectangle([0, 0, ancho, 60], fill=(48, 77, 181))
        d.text((20, 20), "RELLENO DE PRUEBA", fill=(255, 255, 255))
        d.text((20, 90), nombre, fill=(37, 43, 58))
        im.save(ruta, "PNG", optimize=True)
    return ruta


# --------------------------------------------------------------------------- servidor
class Estado:
    def __init__(self, index_ruta):
        self.paginas = {"/": SKELETON_ARRIBA + Path(index_ruta).read_text(encoding="utf-8") + SKELETON_ABAJO}
        self.db = {}
        self.rotas = set()
        self.lock = threading.Lock()

    def reset(self):
        with self.lock:
            self.db.clear()
            self.rotas.clear()


def hacer_handler(est):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _enviar(self, codigo, tipo, cuerpo):
            if isinstance(cuerpo, str):
                cuerpo = cuerpo.encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            u = urlparse(self.path)
            if u.path == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
                return
            if u.path in est.paginas:
                return self._enviar(200, "text/html; charset=utf-8", est.paginas[u.path])
            if u.path.startswith("/_blob/"):
                nombre = u.path[len("/_blob/"):]
                if nombre in est.rotas or not nombre:
                    return self._enviar(404, "text/plain", "no hay")
                return self._enviar(200, "image/png", relleno(nombre).read_bytes())
            if u.path == "/__db/get":
                ruta = parse_qs(u.query).get("path", [""])[0]
                with est.lock:
                    existe = ruta in est.db
                    datos = json.loads(json.dumps(est.db[ruta])) if existe else None
                return self._enviar(200, "application/json", json.dumps({"exists": existe, "data": datos}))
            if u.path == "/__db/list":
                col = parse_qs(u.query).get("col", [""])[0]
                with est.lock:
                    docs = [{"id": k[len(col) + 1:], "data": json.loads(json.dumps(v))}
                            for k, v in sorted(est.db.items())
                            if k.startswith(col + "/") and "/" not in k[len(col) + 1:]]
                return self._enviar(200, "application/json", json.dumps({"docs": docs}))
            self._enviar(404, "text/plain", "no hay")

        def do_POST(self):
            if self.path == "/__db/set":
                n = int(self.headers.get("Content-Length", "0"))
                cuerpo = json.loads(self.rfile.read(n).decode("utf-8"))
                with est.lock:
                    est.db[cuerpo["path"]] = cuerpo["data"]
                return self._enviar(200, "application/json", "{}")
            self._enviar(404, "text/plain", "no hay")

    return H


class Corredor:
    def __init__(self, pw, index_ruta, armar_ruta=None, plantilla_ruta=None, publicar_ruta=None):
        self.est = Estado(index_ruta)
        self.armar_ruta = armar_ruta or (RAIZ / "armar.py")
        self.plantilla_ruta = Path(plantilla_ruta or (RAIZ / "plantilla.html"))
        self.index_ruta = Path(index_ruta)
        self.publicar_ruta = Path(publicar_ruta or (RAIZ / "publicar.html"))
        for _ in range(100):
            self.puerto = random.randint(20000, 60000)
            try:
                self.srv = ThreadingHTTPServer(("127.0.0.1", self.puerto), hacer_handler(self.est))
                break
            except OSError:
                continue
        else:
            raise RuntimeError("no encontré un puerto libre")
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.browser = pw.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox"])
        self.ctxs = []

    @property
    def db(self):
        return self.est.db

    def url(self, ruta="/"):
        return f"http://127.0.0.1:{self.puerto}{ruta}"

    def reset(self):
        self.est.reset()

    def cerrar_contextos(self):
        for c in self.ctxs:
            try:
                c.close()
            except Exception:
                pass
        self.ctxs = []

    def cerrar(self):
        self.cerrar_contextos()
        self.browser.close()
        self.srv.shutdown()
        self.srv.server_close()


def sembrar(R, datos=None, choque=None):
    """La base como la dejaría el chat: una tarjeta por documento y los tres de meta."""
    d = datos or DATOS
    with R.est.lock:
        for t in d["tarjetas"]:
            R.db["tarjetas/" + t["id"]] = json.loads(json.dumps(t))
        for k in ("tablero", "camino", "chats"):
            R.db["meta/" + k] = json.loads(json.dumps(d["meta"][k]))
        if choque is not None:
            R.db["meta/tablero"]["choque"] = choque


class P:
    """Una página abierta, con sus errores de consola."""

    def __init__(self, R, page, ctx):
        self.R, self.page, self.ctx = R, page, ctx
        self.errores = []
        self.permitir = []
        self.externos = []
        page.on("console", self._consola)
        page.on("pageerror", lambda e: self.errores.append("pageerror: " + str(e)))

    def _consola(self, m):
        if m.type == "error" and not any(s in m.text for s in self.permitir):
            self.errores.append("consola: " + m.text)

    def log(self):
        return self.page.evaluate("window.__fake ? window.__fake.log : null")

    def fin(self):
        """Cada caso termina aquí: sin errores de consola y sin llamadas fuera del contrato."""
        assert not self.errores, f"errores de consola: {self.errores}"
        lg = self.log()
        if lg is not None:
            assert lg["violaciones"] == [], f"el falso vio llamadas fuera del contrato: {lg['violaciones']}"


def abrir(R, modo="ok", ancho=390, alto=844, esquema="light", ruta="/", ctx=None, esperar=True,
          reducir=False, permitir=(), fuente=None, **cfg):
    cfg["modo"] = modo
    if ctx is None:
        ctx = R.browser.new_context(
            viewport={"width": ancho, "height": alto}, color_scheme=esquema, device_scale_factor=1,
            reduced_motion="reduce" if reducir else "no-preference", locale="es-CR",
        )
        R.ctxs.append(ctx)
    page = ctx.new_page()
    page.set_default_timeout(6000)
    page.add_init_script("window.__CFG = " + json.dumps(cfg) + ";")
    page.add_init_script(FALSO_JS)
    p = P(R, page, ctx)
    p.permitir = list(permitir)
    base = R.url("")
    # Nada sale a internet: lo de otro sitio se anota y contesta 404.
    page.route(lambda u: not u.startswith(base), lambda r: (p.externos.append(r.request.url), r.fulfill(status=404, body="")))
    page.goto(R.url(ruta))
    if esperar:
        esperar_listo(p, "sin" if modo in ("nulo", "sinclaude", "lectura") else "ok")
        if fuente is None and modo in ("ok", "falla", "lectura") and cfg.get("snap", "ok") == "ok":
            fuente = ("base", "vacia")
        if fuente:
            esperar_fuente(p, fuente)
        if modo in ("ok", "falla", "lectura") and cfg.get("snap", "ok") == "ok":
            # Las cuatro suscripciones (tarjetas y los tres meta) ya entregaron una vez: lo de arriba está quieto.
            page.wait_for_function("() => Object.keys(window.__fake.log.entregasPor).length >= 4")
    return p


def esperar_listo(p, estado):
    p.page.wait_for_function(
        "e => { const n = document.getElementById('estado-guardado'); return n && n.dataset.estado === e; }", arg=estado)


def esperar_fuente(p, fuentes, timeout=6000):
    if isinstance(fuentes, str):
        fuentes = (fuentes,)
    p.page.wait_for_function(
        "f => f.indexOf(document.getElementById('al-dia').dataset.fuente) >= 0", arg=list(fuentes), timeout=timeout)


def tarjeta(p, tid):
    return p.page.locator(f'article[data-id="{tid}"]')


def boton(p, tid, letra):
    return tarjeta(p, tid).locator(f'button.opcion-btn[data-letra="{letra}"]')


def nota(p, tid):
    return tarjeta(p, tid).locator("textarea")


def guardado(p, tid):
    return (tarjeta(p, tid).locator(".guardado").text_content() or "").strip()


def linea_estado(p):
    return (p.page.locator("#estado-guardado").text_content() or "").strip()


def al_dia(p):
    return (p.page.locator("#al-dia").text_content() or "").strip()


def esperar_guardada(p, tid):
    p.page.wait_for_function(
        "id => { const n = document.querySelector('article[data-id=\"' + id + '\"] .guardado'); return n && n.dataset.fase === 'ok'; }",
        arg=tid)


def esperar_fase(p, tid, fase):
    p.page.wait_for_function(
        "a => { const n = document.querySelector('article[data-id=\"' + a[0] + '\"] .guardado'); return n && n.dataset.fase === a[1]; }",
        arg=[tid, fase])


def presionado(p, tid, letra):
    return boton(p, tid, letra).get_attribute("aria-pressed")


def ls_leer(p):
    raw = p.page.evaluate(f"(() => {{ try {{ return localStorage.getItem('{LS_CLAVE}'); }} catch (e) {{ return null; }} }})()")
    return json.loads(raw) if raw else {}


def ids_en(p, contenedor):
    return p.page.locator(f"#{contenedor} > article").evaluate_all("els => els.map(e => e.dataset.id)")


def pestanas(p):
    # «·» y el número van con un espacio que no se corta (&nbsp;): a 320 px el número no queda solo en una línea.
    return [(t or "").replace("\u00a0", " ").strip() for t in p.page.locator(".pestana").all_text_contents()]


def ir_a(p, columna):
    p.page.locator(f"#tab-{columna}").click()


def hoy():
    return datetime.now().strftime("%Y-%m-%d")


def ahora_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def doc_ejemplo(letra, nota="", fecha=None, titulo="x"):
    return {"letra": letra, "nota": nota, "fecha": fecha or ahora_iso(), "titulo": titulo}


def tarjeta_nueva(tid, columna="te-toca", orden=15, chat="App", titulo=None, **extra):
    t = {"id": tid, "chat": chat, "columna": columna, "orden": orden, "titulo": titulo or f"Prueba · {tid}",
         "pregunta": "¿Sí o no?", "opciones": [{"letra": "A", "texto": "Sí."}, {"letra": "B", "texto": "No."}],
         "fecha": ahora_iso()}
    t.update(extra)
    return t


def esperado_numeros(tarjetas, contestadas=()):
    r = {}
    for c in COLUMNAS:
        de = [t for t in tarjetas if t["columna"] == c]
        r[c] = len([t for t in de if t["id"] not in contestadas]) if c == "te-toca" else len(de)
    return r


def textos_pestanas(nums):
    return [f"{NOMBRES[c]} · {nums[c]}" for c in COLUMNAS]


# --------------------------------------------------------------------------- casos
CASOS = []


def caso(cid, descripcion):
    def deco(fn):
        CASOS.append((cid, descripcion, fn))
        return fn
    return deco


@caso("K01-estructura", "arriba, camino, chats, pestañas con su número y cada tarjeta salen de la base, en orden")
def k01(R):
    sembrar(R)
    p = abrir(R)
    pg = p.page
    assert pg.locator("h1").text_content() == "Tablero de Homecoming"
    assert al_dia(p) == AL_DIA, al_dia(p)
    assert pg.locator("#choque").is_hidden()
    vs = META["camino"]["versiones"]
    assert pg.locator("#paradas > li").count() == len(vs) and pg.locator("#tira .seg").count() == len(vs)
    assert pg.locator("#paradas .v").all_text_contents() == [v["v"] for v in vs]
    assert pg.locator("#paradas .e").all_text_contents() == [ESTADOS[v["estado"]] for v in vs]
    hechas = sum(1 for v in vs if v["estado"] == "hecha")
    ahora = next(v for v in vs if v["estado"] == "en-curso")
    assert pg.locator("#camino-resumen").text_content() == f"{hechas} de {len(vs)} hechas · ahora: {ahora['v']} {ahora['nombre']}"
    chats = META["chats"]["chats"]
    assert pg.locator("#chats > li").all_text_contents() == [c["titulo"] + " · " + c["para"] for c in chats]
    assert pestanas(p) == textos_pestanas(esperado_numeros(TS)), pestanas(p)
    assert pg.locator("#tab-te-toca").get_attribute("aria-selected") == "true", "se abre en «Te toca»"
    assert pg.locator("#col-te-toca").is_visible() and all(pg.locator(f"#col-{c}").is_hidden() for c in COLUMNAS[1:])
    for c in COLUMNAS:
        esperado = [t["id"] for t in sorted([t for t in TS if t["columna"] == c], key=lambda t: (t.get("orden", 1e9), t["id"]))]
        assert ids_en(p, "lista-" + c) == esperado, (c, ids_en(p, "lista-" + c))
    for t in TS:
        a = tarjeta(p, t["id"])
        assert a.count() == 1
        assert a.locator("h3.titulo").text_content() == t["titulo"]
        assert (a.locator(".chat").text_content() or "").strip() == t["chat"]
        datos = [x for x in (("Frena " + t["version"]) if t.get("version") else None, t.get("codigo")) if x]
        assert a.locator(".datos").count() == (1 if datos else 0)
        if datos:
            assert a.locator(".datos").text_content() == " · ".join(datos)
        if t.get("contexto"):
            assert a.locator(".contexto").text_content() == t["contexto"]
        if t.get("pregunta"):
            assert a.locator(".pregunta strong").text_content() == t["pregunta"]
            assert a.locator(".pregunta strong").evaluate("e => getComputedStyle(e).fontWeight") in ("700", "bold")
        opciones = t.get("opciones", [])
        assert a.locator(".opcion-btn .letra").all_text_contents() == [o["letra"] for o in opciones]
        assert a.locator(".opcion-btn .opt-linea").all_text_contents() == [o["texto"] for o in opciones]
        assert a.locator(".pill").count() == sum(1 for o in opciones if o.get("recomendada"))
        for o in opciones:
            if o.get("recomendada"):
                assert a.locator(f'button[data-letra="{o["letra"]}"] .pill').text_content() == "Recomendada"
                assert a.locator(".porque").text_content() == o["porque"]
        fotos = t.get("fotos", [])
        assert a.locator("figure.foto").count() == len(fotos)
        for i, f in enumerate(fotos):
            fig = a.locator("figure.foto").nth(i)
            assert fig.locator("img").get_attribute("src") == f["src"] and fig.locator("img").get_attribute("loading") == "lazy"
            assert fig.locator("figcaption").text_content() == f["pie"]
        ej = t.get("ejemplos", [])
        assert a.locator("li.ejemplo").count() == len(ej)
        for i, x in enumerate(ej):
            li = a.locator("li.ejemplo").nth(i)
            assert li.locator(".celda .val").all_text_contents() == [x["escribis"], x["queda"]]
            assert li.locator(".etq").all_text_contents() == ["Escribís", "Queda"]
            assert li.locator(".nota-ej").text_content() == x["nota"]
        if t.get("enlace"):
            en = a.locator("a.btn-enlace")
            assert en.text_content() == t["enlace"]["texto"] and en.get_attribute("href") == t["enlace"]["url"]
            assert en.get_attribute("target") == "_blank" and "noopener" in en.get_attribute("rel")
        else:
            assert a.locator("a").count() == 0
        assert a.locator("label").text_content() == ("¿Algo más? (opcional)" if opciones else "Tu nota (opcional)")
        assert a.locator("textarea").count() == 1 and a.locator("button", has_text="Guardar nota").count() == 1
    assert pg.locator("#copiar").text_content() == "Copiar mis respuestas (0)"
    y_cols = pg.locator(".columnas").bounding_box()
    y_cop = pg.locator("#copiar").bounding_box()
    assert y_cop["y"] > y_cols["y"] + y_cols["height"], "«Copiar mis respuestas» va al final"
    orden_secciones = pg.evaluate("""() => ['h1', '#h-camino', '#h-chats', '#pestanas', '#copiar'].map(s => document.querySelector(s).getBoundingClientRect().top)""")
    assert orden_secciones == sorted(orden_secciones), orden_secciones
    p.fin()


@caso("K02-tocar-letra-escribe", "tocar A escribe {letra, nota, fecha, titulo, chat} en respuestas/{id} y marca el botón")
def k02(R):
    sembrar(R)
    p = abrir(R)
    assert linea_estado(p) == TXT_OK
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    d = R.db.get("respuestas/" + ID_GUARDAR)
    assert d is not None, "no se escribió el documento"
    assert d["letra"] == "A" and d["nota"] == "" and d["titulo"] == POR_ID[ID_GUARDAR]["titulo"], d
    assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", d["fecha"]), d
    assert set(d) == {"letra", "nota", "fecha", "titulo", "chat"}, d
    assert d["chat"] == POR_ID[ID_GUARDAR]["chat"] == "App", d
    assert presionado(p, ID_GUARDAR, "A") == "true" and presionado(p, ID_GUARDAR, "B") == "false"
    assert re.match(r"^Guardada · \d\d:\d\d$", guardado(p, ID_GUARDAR)), guardado(p, ID_GUARDAR)
    assert len(p.log()["intentos"]) == 1
    assert "respuestas/" + ID_PRUEBA not in R.db
    assert linea_estado(p) == TXT_OK
    # Cada respuesta lleva el chat de su tarjeta: así cada chat pide solo las suyas (where chat == «App»).
    boton(p, ID_PRUEBA, "A").click()
    esperar_guardada(p, ID_PRUEBA)
    boton(p, ID_ENLACE, "B").click()
    esperar_guardada(p, ID_ENLACE)
    nota(p, ID_SIN).fill("Leído.")
    tarjeta(p, ID_SIN).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_SIN)
    por_chat = {}
    for k, v in R.db.items():
        if k.startswith("respuestas/"):
            por_chat.setdefault(v["chat"], []).append(k[len("respuestas/"):])
    assert {c: sorted(v) for c, v in por_chat.items()} == {"App": sorted([ID_GUARDAR, ID_SIN]), "Tablero": [ID_PRUEBA], "Diseño": [ID_ENLACE]}, por_chat
    p.fin()


@caso("K03-recarga-marca-letra", "al recargar la A sale marcada (también en otro teléfono) y no se escribe de nuevo")
def k03(R):
    sembrar(R)
    p = abrir(R)
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    p.page.reload()
    esperar_listo(p, "ok")
    esperar_fuente(p, "base")
    assert presionado(p, ID_GUARDAR, "A") == "true"
    assert re.match(r"^Guardada · \d\d:\d\d$", guardado(p, ID_GUARDAR))
    assert len(p.log()["intentos"]) == 0, "recargar no debe escribir si nada cambió"
    q = abrir(R)
    assert presionado(q, ID_GUARDAR, "A") == "true", "la letra tiene que venir de la base"
    assert ls_leer(q).get(ID_GUARDAR, {}).get("letra") == "A"
    p.fin(); q.fin()


@caso("K04-nota-se-guarda", "«Guardar nota» guarda la nota (con o sin letra, y en tarjetas sin pregunta) y vuelve al recargar")
def k04(R):
    sembrar(R)
    p = abrir(R)
    texto = "Me gusta, pero la segunda foto me confunde."
    nota(p, ID_GUARDAR).fill(texto)
    assert "todavía no está guardada" in guardado(p, ID_GUARDAR)
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["nota"] == texto and d["letra"] == "", d
    boton(p, ID_GUARDAR, "B").click()
    p.page.wait_for_function("id => window.__fake.log.escrituras.filter(e => e.path === 'respuestas/' + id).length === 2", arg=ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["letra"] == "B" and d["nota"] == texto, d
    nota(p, ID_SIN).fill("Leído, todo bien.")
    tarjeta(p, ID_SIN).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_SIN)
    assert R.db["respuestas/" + ID_SIN]["nota"] == "Leído, todo bien." and R.db["respuestas/" + ID_SIN]["letra"] == ""
    q = abrir(R)
    assert nota(q, ID_GUARDAR).input_value() == texto and presionado(q, ID_GUARDAR, "B") == "true"
    assert nota(q, ID_SIN).input_value() == "Leído, todo bien."
    r = abrir(R)
    tarjeta(r, ID_PRUEBA).get_by_role("button", name="Guardar nota").click()
    assert guardado(r, ID_PRUEBA) == "No hay nada que guardar."
    assert "respuestas/" + ID_PRUEBA not in R.db
    p.fin(); q.fin(); r.fin()


@caso("K05-sin-base-aviso-y-copia", "sin db (null o sin window.claude): la copia de la página, el aviso y «Copiar mis respuestas» con el formato")
def k05(R):
    for modo in ("nulo", "sinclaude"):
        p = abrir(R, modo=modo)
        assert linea_estado(p) == TXT_SIN, linea_estado(p)
        assert al_dia(p) == COPIA_DEL + " Aquí la base no está disponible.", al_dia(p)
        assert p.page.locator("article.tarjeta").count() == len(TS), "sin base se ven las tarjetas de la copia"
        assert "resaltado" in (p.page.locator("#copiar").get_attribute("class") or "")
        boton(p, ID_GUARDAR, "A").click()
        assert guardado(p, ID_GUARDAR) == TXT_FALLA_TARJETA, guardado(p, ID_GUARDAR)
        nota(p, ID_GUARDAR).fill("  una   nota\ncon dos líneas ")
        assert p.page.locator("#copiar").text_content() == "Copiar mis respuestas (1)"
        p.page.locator("#copiar").click()
        p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
        assert p.page.locator("#msg-copiar").text_content() == "Copiado. Pegalo en el chat."
        lineas = p.log()["portapapeles"][-1]["texto"].split("\n")
        assert len(lineas) == 1, lineas
        m = re.match(r"^Tablero de Homecoming \((\d{4}-\d{2}-\d{2})\) · " + ID_GUARDAR + r" · A · una nota con dos líneas$", lineas[0])
        assert m and m.group(1) == hoy(), lineas[0]
        nota(p, ID_PRUEBA).fill("solo nota")
        p.page.locator("#copiar").click()
        p.page.wait_for_function("() => window.__fake.log.portapapeles.length === 2")
        texto = p.log()["portapapeles"][-1]["texto"].split("\n")
        assert len(texto) == 2 and texto[1].endswith(f"{ID_PRUEBA} · sin letra · solo nota"), texto
        p.fin()
    p = abrir(R, modo="nulo")
    p.page.locator("#copiar").click()
    assert "Todavía no contestaste nada" in (p.page.locator("#msg-copiar").text_content() or "")
    assert p.log()["portapapeles"] == []
    p.fin()


@caso("K06-falla-tarjeta-y-copia-local", "si la escritura rechaza: aviso en la tarjeta y arriba, copia local intacta, un solo reintento")
def k06(R):
    sembrar(R)
    p = abrir(R, modo="falla")
    boton(p, ID_GUARDAR, "A").click()
    esperar_fase(p, ID_GUARDAR, "falla")
    assert guardado(p, ID_GUARDAR) == TXT_FALLA_TARJETA
    assert p.page.locator("#estado-guardado").get_attribute("data-estado") == "falla"
    assert "Algo no se guardó" in linea_estado(p)
    assert "resaltado" in (p.page.locator("#copiar").get_attribute("class") or "")
    lg = p.log()
    assert len(lg["intentos"]) == 2, f"unavailable se reintenta una vez: {len(lg['intentos'])}"
    assert lg["escrituras"] == [] and not any(k.startswith("respuestas/") for k in R.db)
    g = ls_leer(p).get(ID_GUARDAR)
    assert g and g["letra"] == "A" and g["subido"] is False, g
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    assert f" · {ID_GUARDAR} · A" in p.log()["portapapeles"][-1]["texto"]
    p.fin()


@caso("K07-sin-reintento-si-no-sirve", "un rechazo que no es «unavailable» (quota_exceeded) no se reintenta")
def k07(R):
    sembrar(R)
    p = abrir(R, modo="falla", codigo="quota_exceeded")
    boton(p, ID_GUARDAR, "A").click()
    esperar_fase(p, ID_GUARDAR, "falla")
    p.page.wait_for_timeout(900)
    assert len(p.log()["intentos"]) == 1, len(p.log()["intentos"])
    p.fin()


def medir_desborde(p, ancho):
    r = p.page.evaluate("""() => {
      const w = window.innerWidth;
      const malos = [];
      document.querySelectorAll('.pagina *').forEach(e => {
        const r = e.getBoundingClientRect();
        if (r.width === 0 || r.height === 0 || e.closest('[hidden]') || e.closest('.paradas-caja') || e.closest('.solo-lector') || e.closest('.col-titulo')) return;
        if (r.left < 15.5 || r.right > w - 15.5) malos.push(e.tagName + '.' + e.className + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
      });
      const pg = document.getElementById('pagina').getBoundingClientRect();
      return { w, sw: document.documentElement.scrollWidth, bw: document.body.scrollWidth, malos: malos.slice(0, 6), izq: pg.left, der: w - pg.right };
    }""")
    assert r["sw"] <= r["w"] and r["bw"] <= r["w"], f"desplazamiento horizontal a {ancho}: {r}"
    assert not r["malos"], f"fuera del margen de 16 px a {ancho}: {r['malos']}"
    assert (abs(r["izq"] - 16) < 0.6 and abs(r["der"] - 16) < 0.6) or r["w"] >= 700, r
    return r


def cargar_fotos(p):
    p.page.evaluate("""async () => {
      for (const y of [0, 800, 1600, 2400, 3200, 4000, 4800, 99999]) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); }
      await Promise.all([...document.images].filter(i => i.getClientRects().length).map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
      window.scrollTo(0, 0);
    }""")


@caso("K08-sin-desborde", "a 320 y 390 no hay desplazamiento horizontal, margen de 16 px, en cada pestaña; fotos dentro; ejemplos apilados")
def k08(R):
    sembrar(R, choque="Ejemplo · " + "un choque largo " * 12)
    for ancho in (320, 390):
        p = abrir(R, ancho=ancho, alto=700, portapapeles="rechaza")
        boton(p, ID_GUARDAR, "A").click()
        esperar_guardada(p, ID_GUARDAR)
        nota(p, ID_GUARDAR).fill("x" * 120 + " " + "y" * 90 + " texto normal para estresar el ancho")
        cargar_fotos(p)
        medir_desborde(p, ancho)
        info = p.page.evaluate("""() => [...document.images].filter(i => i.getClientRects().length).map(i => [i.naturalWidth, Math.round(i.getBoundingClientRect().width), Math.round(i.parentElement.getBoundingClientRect().width)])""")
        assert info and all(nw > 0 and w <= pw + 1 for nw, w, pw in info), info
        c = p.page.evaluate("""() => { const a = document.querySelector('li.ejemplo').querySelectorAll('.celda'); const r0 = a[0].getBoundingClientRect(), r1 = a[1].getBoundingClientRect(); return [r0.left, r0.top, r1.left, r1.top]; }""")
        assert abs(c[0] - c[2]) < 1 and c[3] > c[1], f"a {ancho} px los ejemplos se apilan: {c}"
        for col in COLUMNAS[1:]:
            ir_a(p, col)
            medir_desborde(p, ancho)
        p.page.locator("#copiar").click()
        p.page.wait_for_selector("#respaldo:not([hidden])")
        medir_desborde(p, ancho)
        p.fin()
    p = abrir(R, ancho=700, alto=700)
    c = p.page.evaluate("""() => { const a = document.querySelector('li.ejemplo').querySelectorAll('.celda'); const r0 = a[0].getBoundingClientRect(), r1 = a[1].getBoundingClientRect(); return [r0.top, r1.top, r0.left, r1.left]; }""")
    assert abs(c[0] - c[1]) < 2 and c[3] > c[2], c
    medir_desborde(p, 700)
    p.fin()


@caso("K09-tema-claro-oscuro", "el fondo del body, las tarjetas y el texto cambian entre claro y oscuro, también con data-theme")
def k09(R):
    sembrar(R)
    colores = {}
    for esquema in ("light", "dark"):
        p = abrir(R, esquema=esquema)
        colores[esquema] = p.page.evaluate("""() => ({ bg: getComputedStyle(document.body).backgroundColor, fg: getComputedStyle(document.body).color,
          card: getComputedStyle(document.querySelector('.tarjeta')).backgroundColor, cs: getComputedStyle(document.documentElement).colorScheme })""")
        p.fin()
    assert colores["light"]["bg"] == "rgb(246, 241, 231)" and colores["dark"]["bg"] == "rgb(32, 37, 50)", colores
    assert colores["light"]["card"] == "rgb(251, 248, 241)" and colores["dark"]["card"] == "rgb(39, 46, 61)", colores
    assert colores["light"]["fg"] == "rgb(37, 43, 58)" and colores["dark"]["fg"] == "rgb(246, 241, 231)", colores
    assert colores["dark"]["cs"] == "dark"
    for esquema, forzado, bg in (("light", "dark", "rgb(32, 37, 50)"), ("dark", "light", "rgb(246, 241, 231)")):
        p = abrir(R, esquema=esquema)
        p.page.evaluate(f"document.documentElement.setAttribute('data-theme', '{forzado}')")
        assert p.page.evaluate("getComputedStyle(document.body).backgroundColor") == bg, (esquema, forzado)
        p.fin()


@caso("K10-consola-limpia", "un recorrido completo (letras, nota, pestañas, copiar, recargar) no deja errores ni llamadas fuera del contrato")
def k10(R):
    sembrar(R)
    p = abrir(R)
    for l in ("A", "B", "A"):
        boton(p, ID_GUARDAR, l).click()
        esperar_guardada(p, ID_GUARDAR)
    boton(p, ID_PRUEBA, "A").click()
    esperar_guardada(p, ID_PRUEBA)
    nota(p, ID_GUARDAR).fill("probando")
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_GUARDAR)
    for c in COLUMNAS[1:] + ["te-toca"]:
        ir_a(p, c)
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    p.page.reload()
    esperar_listo(p, "ok")
    esperar_fuente(p, "base")
    cargar_fotos(p)
    assert p.log()["subs"] == ["tarjetas", "meta/tablero", "meta/camino", "meta/chats"], p.log()["subs"]
    p.fin()


def ataque(s):
    return f'<img src=x onerror="window.__xss=1">{s}</script><script>window.__xss=2</script><!--'


def datos_con_ataque():
    d = json.loads(json.dumps(DATOS))
    d["meta"]["tablero"]["choque"] = ataque("choque")
    for v in d["meta"]["camino"]["versiones"]:
        v["nombre"] = ataque(v["nombre"])
    for c in d["meta"]["chats"]["chats"]:
        c["titulo"] = ataque(c["titulo"])
        c["para"] = ataque(c["para"])
    for t in d["tarjetas"]:
        for k in ("titulo", "contexto", "pregunta"):
            if k in t:
                t[k] = ataque(t[k])
        for o in t.get("opciones", []):
            o["texto"] = ataque(o["texto"])
            if "porque" in o:
                o["porque"] = ataque(o["porque"])
        for e in t.get("ejemplos", []):
            for k in ("escribis", "queda", "nota"):
                e[k] = ataque(e[k])
        for f in t.get("fotos", []):
            f["pie"] = ataque(f["pie"])
        if t.get("enlace"):
            t["enlace"]["texto"] = ataque("Abrir")
    return d


def cargar_armar(ruta):
    spec = importlib.util.spec_from_file_location("armar_" + str(abs(hash(str(ruta)))), ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def revisar_sin_ejecutar(p, n_scripts=2):
    pg = p.page
    pg.wait_for_timeout(300)
    assert pg.evaluate("typeof window.__xss") == "undefined", "se ejecutó código que venía en los datos"
    assert pg.evaluate("document.querySelectorAll('img[src=\"x\"]').length") == 0
    assert pg.evaluate("document.querySelectorAll('script').length") == n_scripts, "aparecieron <script> de más"
    assert pg.evaluate("document.querySelectorAll('.pagina b, .pagina i, .pagina svg, .pagina iframe').length") == 0


@caso("K11-copia-como-texto", "un <img onerror> y un </script> en tarjetas.json (la copia) salen como texto, no como HTML")
def k11(R):
    d = datos_con_ataque()
    destino = AQUI / "xss"
    destino.mkdir(exist_ok=True)
    (destino / "tarjetas.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    cargar_armar(R.armar_ruta).armar(destino / "tarjetas.json", R.plantilla_ruta, destino / "index.html")
    R.est.paginas["/xss"] = SKELETON_ARRIBA + (destino / "index.html").read_text(encoding="utf-8") + SKELETON_ABAJO
    p = abrir(R, modo="nulo", ruta="/xss", permitir=["Failed to load resource"])
    revisar_sin_ejecutar(p)
    pg = p.page
    malo = '<img src=x onerror="window.__xss=1">'
    assert malo in (tarjeta(p, ID_GUARDAR).locator("h3").text_content() or "")
    assert malo in (pg.locator("#choque-texto").text_content() or "") and pg.locator("#choque").is_visible()
    assert malo in (pg.locator("#chats li").first.text_content() or "")
    assert malo in (pg.locator("#paradas .n").first.text_content() or "")
    assert malo in (tarjeta(p, ID_GUARDAR).locator(".nota-ej").first.text_content() or "")
    assert malo in (tarjeta(p, ID_ENLACE).locator("a.btn-enlace").text_content() or "")
    n_fotos = sum(len(t.get("fotos", [])) for t in TS if t["columna"] == "te-toca")
    assert pg.evaluate("[...document.images].length") == n_fotos, "aparecieron <img> que no son las fotos"
    boton(p, ID_GUARDAR, "A").click()
    assert pg.evaluate("typeof window.__xss") == "undefined"
    p.fin()


@caso("K12-foto-que-no-carga", "si una foto no carga se ve el pie y un aviso corto, no un ícono roto")
def k12(R):
    sembrar(R)
    rota = POR_ID[ID_GUARDAR]["fotos"][1]["src"][len("/_blob/"):]
    R.est.rotas.add(rota)
    p = abrir(R, permitir=["Failed to load resource"])
    cargar_fotos(p)
    figs = tarjeta(p, ID_GUARDAR).locator("figure.foto")
    f = figs.nth(1)
    assert f.locator("img").evaluate("e => getComputedStyle(e).display") == "none", "la imagen rota sigue visible"
    av = f.locator(".aviso-foto")
    assert av.count() == 1 and av.is_visible() and len(av.text_content()) < 80, av.text_content()
    assert f.locator("figcaption").is_visible() and f.locator("figcaption").text_content() == POR_ID[ID_GUARDAR]["fotos"][1]["pie"]
    assert figs.nth(0).locator("img").evaluate("e => e.naturalWidth") > 0 and figs.nth(0).locator(".aviso-foto").count() == 0
    p.fin()


@caso("K13-escrituras-ordenadas", "una escritura a la vez por documento y solo si algo cambió")
def k13(R):
    sembrar(R)
    p = abrir(R)
    p.page.evaluate("""id => { const q = document.querySelector('article[data-id="' + id + '"]');
      const b = l => q.querySelector('button[data-letra="' + l + '"]');
      b('A').click(); b('B').click(); b('A').click(); }""", ID_GUARDAR)
    esperar_guardada(p, ID_GUARDAR)
    p.page.wait_for_timeout(250)
    lg = p.log()
    assert lg["violaciones"] == [], lg["violaciones"]
    assert len(lg["intentos"]) == 1 and lg["intentos"][0]["data"]["letra"] == "A", [i["data"]["letra"] for i in lg["intentos"]]
    boton(p, ID_GUARDAR, "A").click()
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    p.page.wait_for_timeout(250)
    assert len(p.log()["intentos"]) == 1, f"escribió sin que cambiara nada: {len(p.log()['intentos'])}"
    boton(p, ID_GUARDAR, "B").click()
    p.page.wait_for_function("() => window.__fake.log.escrituras.length === 2")
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "B"
    p.fin()


@caso("K14-dibuja-antes-de-conectar", "con use() sin contestar se ve la copia y «Conectando…»; lo tocado entretanto se guarda y le gana a la base")
def k14(R):
    sembrar(R)
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "de otro teléfono", "2099-01-01T10:00:00.000Z")
    R.db["respuestas/" + ID_PRUEBA] = doc_ejemplo("A", "hola", "2026-10-11T15:30:00.000Z")
    p = abrir(R, modo="lento", esperar=False)
    p.page.wait_for_selector("article.tarjeta")
    assert linea_estado(p) == "Conectando…"
    assert al_dia(p) == COPIA_DEL + " Buscando lo de hoy…", al_dia(p)
    assert p.page.locator("article.tarjeta").count() == len(TS)
    assert p.page.locator("#paradas > li").count() == len(META["camino"]["versiones"])
    boton(p, ID_GUARDAR, "A").click()
    assert guardado(p, ID_GUARDAR) == "Guardando…", guardado(p, ID_GUARDAR)
    assert p.log()["intentos"] == [] and p.log()["lecturas"] == []
    p.page.evaluate("window.__fake.soltar()")
    esperar_listo(p, "ok")
    esperar_guardada(p, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A", "lo que tocó mientras conectaba le gana a la base"
    assert presionado(p, ID_GUARDAR, "A") == "true"
    assert presionado(p, ID_PRUEBA, "A") == "true" and nota(p, ID_PRUEBA).input_value() == "hola"
    assert [i["path"] for i in p.log()["intentos"]] == ["respuestas/" + ID_GUARDAR]
    esperar_fuente(p, "base")
    p.fin()


@caso("K15-sin-permiso-de-escribir", "user.can('data.write') = false: no intenta escribir; = null: sigue guardando")
def k15(R):
    sembrar(R)
    p = abrir(R, modo="lectura")
    assert linea_estado(p) == TXT_SIN
    esperar_fuente(p, "base")
    boton(p, ID_GUARDAR, "A").click()
    assert guardado(p, ID_GUARDAR) == TXT_FALLA_TARJETA
    assert p.log()["intentos"] == [], "no debía llamar a set()"
    p.fin()
    q = abrir(R, can=None)
    assert linea_estado(q) == TXT_OK
    boton(q, ID_GUARDAR, "A").click()
    esperar_guardada(q, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A"
    q.fin()


@caso("K16-sin-localstorage", "si localStorage lanza SecurityError la página funciona igual (guardando, pestañas y copiando)")
def k16(R):
    sembrar(R)
    p = abrir(R, ls="lanza")
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A"
    ir_a(p, "hecho")
    assert p.page.locator("#col-hecho").is_visible()
    p.fin()
    q = abrir(R, modo="nulo", ls="lanza")
    boton(q, ID_GUARDAR, "B").click()
    q.page.locator("#copiar").click()
    q.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    assert f" · {ID_GUARDAR} · B" in q.log()["portapapeles"][-1]["texto"]
    q.fin()


@caso("K17-sube-lo-que-quedo-sin-subir", "lo que no llegó a la base se sube al volver a abrir; si la base tiene algo más nuevo, gana la base")
def k17(R):
    sembrar(R)
    p = abrir(R, modo="nulo")
    boton(p, ID_GUARDAR, "A").click()
    nota(p, ID_GUARDAR).fill("va para la base")
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    assert ls_leer(p)[ID_GUARDAR]["subido"] is False
    q = abrir(R, modo="ok", ctx=p.ctx)
    esperar_guardada(q, ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["letra"] == "A" and d["nota"] == "va para la base", d
    assert len(q.log()["intentos"]) == 1
    assert ls_leer(q)[ID_GUARDAR]["subido"] is True
    R.reset(); sembrar(R)
    p2 = abrir(R, modo="nulo")
    boton(p2, ID_GUARDAR, "A").click()
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "de la base", "2099-01-01T00:00:00.000Z")
    q2 = abrir(R, modo="ok", ctx=p2.ctx)
    assert presionado(q2, ID_GUARDAR, "B") == "true" and nota(q2, ID_GUARDAR).input_value() == "de la base"
    assert q2.log()["intentos"] == []
    R.reset(); sembrar(R)
    p3 = abrir(R, modo="nulo")
    boton(p3, ID_GUARDAR, "A").click()
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "vieja", "2020-01-01T00:00:00.000Z")
    q3 = abrir(R, modo="ok", ctx=p3.ctx)
    esperar_guardada(q3, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A" and presionado(q3, ID_GUARDAR, "A") == "true"
    for x in (p, q, p2, q2, p3, q3):
        x.fin()


def es_iso_utc(v):
    return isinstance(v, str) and re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", v) is not None


def leer_css(html):
    return re.search(r"<style>(.*?)</style>", html, re.S).group(1)


def limites(css, inicio):
    i = css.index(inicio)
    j = css.index("{", i)
    n, k = 1, j + 1
    while n:
        n += {"{": 1, "}": -1}.get(css[k], 0)
        k += 1
    return i, k, css[j + 1:k - 1]


def bloque(css, inicio):
    return limites(css, inicio)[2]


def variables(txt):
    return dict(re.findall(r"(--[a-z-]+):\s*([^;]+);", txt))


ENTREGABLES = ["plantilla.html", "index.html", "publicar.html", "armar.py", "tarjetas.json", "tarjetas-real.json", "FORMATO.md", "LEEME.md",
               "prueba/correr.py", "prueba/claude_falso.js"]


@caso("K18-contrato-del-visor", "sin doctype ni alert ni innerHTML ni recursos externos, título primero, < 60 KB, tokens de la app, sin nombres de modelos")
def k18(R):
    html = R.index_ruta.read_text(encoding="utf-8")
    assert len(html.encode("utf-8")) < 60 * 1024, len(html.encode("utf-8"))
    assert html.startswith("<title>Tablero de Homecoming</title>\n<style>"), html[:80]
    for prohibido in (r"<!doctype", r"<html[\s>]", r"<head[\s>]", r"<body[\s>]"):
        assert not re.search(prohibido, html, re.I), prohibido
    assert not re.search(r"\b(alert|confirm|prompt)\s*\(", html)
    assert not re.search(r"innerHTML|outerHTML|insertAdjacentHTML|document\.write|eval\(|new Function", html)
    assert not re.search(r"(src|href)\s*=\s*[\"']?(https?:)?//", html), "recurso externo"
    assert not re.search(r"@import|url\(", html)
    assert "(?<" not in html and not re.search(r"[A-Za-z_\])]\?\.[A-Za-z_\[(]", html) and "??" not in html
    assert "__fake" not in html and "__CFG" not in html
    assert "Wilmer" not in html, "la página le habla de vos; no dice el nombre"
    m = re.search(r'<script type="application/json" id="copia">(.*?)</script>', html, re.S)
    assert m and "</" not in m.group(1) and "<!--" not in m.group(1)
    assert json.loads(m.group(1)) == {"meta": DATOS["meta"], "tarjetas": DATOS["tarjetas"]}
    css = leer_css(html)
    claro = variables(bloque(css, ":root {"))
    oscuro_media = variables(bloque(css, ":root:not([data-theme=\"light\"])"))
    oscuro_attr = variables(bloque(css, ":root[data-theme=\"dark\"]"))
    esperado_claro = {"--ink": "#F6F1E7", "--card": "#FBF8F1", "--text": "#252B3A", "--muted": "#53596A", "--accent": "#304DB5",
                      "--accent-soft": "#DBE5F1", "--apricot": "#F1B38C", "--on-apricot": "#252B3A", "--hair": "#D3CEC4", "--red": "#B3261E",
                      "--green": "#285F55", "--green-soft": "#E1EBE6", "--line": "#9D9FAD"}
    esperado_oscuro = {"--ink": "#202532", "--card": "#272E3D", "--text": "#F6F1E7", "--muted": "#CFD2DC", "--accent": "#B5C6FF",
                       "--accent-soft": "#343F60", "--apricot": "#F1B38C", "--on-apricot": "#252B3A", "--hair": "#424C60", "--red": "#F08A82",
                       "--green": "#A8D4C8", "--green-soft": "#2B413E", "--line": "#657084"}
    for k, v in esperado_claro.items():
        assert claro.get(k) == v, (k, claro.get(k))
    for k, v in esperado_oscuro.items():
        assert oscuro_media.get(k) == v and oscuro_attr.get(k) == v, (k, oscuro_media.get(k), oscuro_attr.get(k))
    assert oscuro_media == oscuro_attr and set(oscuro_media) <= set(claro)
    assert re.search(r"color-scheme:\s*dark", bloque(css, ":root:not([data-theme=\"light\"])"))
    resto = css
    for ini in (":root {", ":root:not([data-theme=\"light\"])", ":root[data-theme=\"dark\"]"):
        desde, hasta, _ = limites(resto, ini)
        resto = resto[:desde] + resto[hasta:]
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", resto), "colores sueltos fuera de los tokens"
    assert re.search(r"body\s*\{[^}]*background:\s*var\(--ink\)", css)
    assert "prefers-reduced-motion: reduce" in css
    for m in re.finditer(r"localStorage", html):
        antes = html[max(0, m.start() - 200):m.start()]
        assert "try {" in antes, antes
    for f in ENTREGABLES:
        ruta = RAIZ / f
        if ruta.exists():
            hallado = MODELOS.search(ruta.read_text(encoding="utf-8"))
            assert not hallado, f"{f} nombra un modelo: {hallado.group(0)}"
    assert not list(RAIZ.rglob("*.xlsx")), "nada de .xlsx"


@caso("K19-armar", "armar.py escapa «<», es repetible, rechaza datos malos e index.html está al día")
def k19(R):
    m = cargar_armar(R.armar_ruta)
    tmp = AQUI / "xss"
    tmp.mkdir(exist_ok=True)
    d = json.loads(json.dumps(DATOS))
    d["tarjetas"][0]["contexto"] = "texto </script><script>window.__xss=3</script> y <!-- comentario"
    (tmp / "d2.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    h1 = m.armar(tmp / "d2.json", R.plantilla_ruta, tmp / "i2.html")
    h2 = m.armar(tmp / "d2.json", R.plantilla_ruta, tmp / "i2b.html")
    assert h1 == h2, "armar no es repetible"
    bloque_json = re.search(r'<script type="application/json" id="copia">(.*?)</script>', h1, re.S).group(1)
    assert "</" not in bloque_json and "<!--" not in bloque_json
    assert json.loads(bloque_json)["tarjetas"] == d["tarjetas"]
    assert h1.count("<script") == 2
    al_dia_html = m.armar(RAIZ / "tarjetas.json", R.plantilla_ruta, tmp / "al_dia.html")
    assert al_dia_html == R.index_ruta.read_text(encoding="utf-8"), "index.html no está al día: corré python3 armar.py"
    malos = {
        "id con espacio": lambda x: x["tarjetas"][0].__setitem__("id", "app con espacio"),
        "prefijo de otro chat": lambda x: x["tarjetas"][0].__setitem__("id", "dis-ajena"),
        "letra Z": lambda x: x["tarjetas"][0]["opciones"][0].__setitem__("letra", "Z"),
        "columna inventada": lambda x: x["tarjetas"][0].__setitem__("columna", "mañana"),
        "foto de otro sitio": lambda x: x["tarjetas"][0]["fotos"][0].__setitem__("src", "http://otro.sitio/x.png"),
        "enlace javascript": lambda x: x["tarjetas"][2].__setitem__("enlace", {"url": "javascript:alert(1)", "texto": "Abrir"}),
        "estado del camino": lambda x: x["meta"]["camino"]["versiones"][0].__setitem__("estado", "casi"),
        "ids repetidos": lambda x: x["tarjetas"][1].__setitem__("id", x["tarjetas"][0]["id"]),
    }
    for nombre, romper in malos.items():
        x = json.loads(json.dumps(DATOS))
        romper(x)
        (tmp / "malo.json").write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
        try:
            m.armar(tmp / "malo.json", R.plantilla_ruta, tmp / "malo.html")
        except SystemExit as e:
            assert "no sirve" in str(e), (nombre, str(e))
        else:
            raise AssertionError(f"armar aceptó: {nombre}")
    # --real: lo que se publica no puede traer nada de ejemplo, y publicar.html está al día.
    real = json.loads((RAIZ / "tarjetas-real.json").read_text(encoding="utf-8"))
    assert real["tarjetas"] == [], "la copia que se publica no lleva tarjetas: las siembra el chat Tablero en la base"
    versiones = [(v["v"], v["estado"]) for v in real["meta"]["camino"]["versiones"]]
    assert [v for v, e in versiones if e == "en-curso"] == ["v7.60"] and [v for v, e in versiones if e == "flexible"] == ["v7.73"], versiones
    assert all(e == "falta" for v, e in versiones if v not in ("v7.60", "v7.73")) and versiones[-1][0] == "Beta" and len(versiones) == 15, versiones
    assert len(real["meta"]["chats"]["chats"]) == 3 and real["meta"]["tablero"]["choque"] == ""
    assert es_iso_utc(real["meta"]["tablero"]["fecha"]), real["meta"]["tablero"]["fecha"]
    h_real = m.armar(RAIZ / "tarjetas-real.json", R.plantilla_ruta, tmp / "real.html", real=True)
    publicada = R.publicar_ruta.read_text(encoding="utf-8")
    assert h_real == publicada, "publicar.html no está al día: corré python3 armar.py --real"
    assert len(publicada.encode("utf-8")) < 60 * 1024 and publicada.startswith("<title>Tablero de Homecoming</title>\n<style>")
    assert "Wilmer" not in publicada, "publicar.html: la página le habla de vos; no dice el nombre (K18 solo mira index.html)"
    copia_real =re.search(r'<script type="application/json" id="copia">(.*?)</script>', publicada, re.S).group(1)
    assert json.loads(copia_real)["tarjetas"] == [] and "jemplo" not in copia_real, "la copia que se publica no trae ejemplos"
    assert not re.search(r"[A-Za-z_\])]\?\.[A-Za-z_\[(]|\?\?|\(\?<", publicada.replace(copia_real, "")), "sin ?., ?? ni lookbehind"
    bien = json.loads(json.dumps(real))
    bien["tarjetas"] = [tarjeta_nueva("app-real-uno", titulo="Una pregunta de verdad", contexto="Mirá esto, por ejemplo, y decime.",
                                     fotos=[{"src": "/_blob/0123456789abcdef0123456789abcdef", "pie": "Así se ve."}])]
    (tmp / "bien.json").write_text(json.dumps(bien, ensure_ascii=False), encoding="utf-8")
    m.armar(tmp / "bien.json", R.plantilla_ruta, tmp / "bien.html", real=True)     # «por ejemplo» es castellano normal
    de_ejemplo = {
        "«Ejemplo» en el título": lambda x: x["tarjetas"][0].__setitem__("titulo", "Ejemplo · otra pregunta"),
        "«ejemplo» en el contexto": lambda x: x["tarjetas"][0].__setitem__("contexto", "Tarjeta de ejemplo."),
        "foto /_blob/ejemplo": lambda x: x["tarjetas"][0]["fotos"][0].__setitem__("src", "/_blob/ejemplo-pegar-antes"),
    }
    for nombre, romper in de_ejemplo.items():
        x = json.loads(json.dumps(bien))
        romper(x)
        (tmp / "ej.json").write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
        m.armar(tmp / "ej.json", R.plantilla_ruta, tmp / "ej.html")                # sin --real, para probar, se arma
        try:
            m.armar(tmp / "ej.json", R.plantilla_ruta, tmp / "ej-real.html", real=True)
        except SystemExit as e:
            assert "ejemplo" in str(e).lower(), (nombre, str(e))
        else:
            raise AssertionError(f"armar --real aceptó: {nombre}")
    try:
        m.armar(RAIZ / "tarjetas.json", R.plantilla_ruta, tmp / "ej-real.html", real=True)
    except SystemExit:
        pass
    else:
        raise AssertionError("armar --real aceptó tarjetas.json, que son todas de ejemplo")
    salida_cli = tmp / "cli.html"
    salida_cli.unlink(missing_ok=True)
    cli = subprocess.run([sys.executable, str(R.armar_ruta), "--real", "--datos", str(RAIZ / "tarjetas.json"),
                          "--plantilla", str(R.plantilla_ruta), "--salida", str(salida_cli)], capture_output=True, text=True)
    assert cli.returncode != 0 and "ejemplo" in (cli.stderr + cli.stdout).lower() and not salida_cli.exists(), (cli.returncode, cli.stderr[:200])
    grande = json.loads(json.dumps(DATOS))
    grande["tarjetas"] = [dict(DATOS["tarjetas"][0], id=f"app-relleno-{i}", contexto="x" * 900) for i in range(80)]
    (tmp / "grande.json").write_text(json.dumps(grande, ensure_ascii=False), encoding="utf-8")
    try:
        m.armar(tmp / "grande.json", R.plantilla_ruta, tmp / "grande.html")
    except SystemExit as e:
        assert "60 KB" in str(e), str(e)
    else:
        raise AssertionError("armar aceptó una página de más de 60 KB")


def altura_minima(p, ancho):
    r = p.page.evaluate("""() => [...document.querySelectorAll('button, textarea, a.btn')].filter(e => e.getClientRects().length && !e.closest('[hidden]')).map(e => { const r = e.getBoundingClientRect(); return [e.tagName + '.' + e.className, Math.round(r.height * 10) / 10, Math.round(r.width * 10) / 10]; })""")
    malos = [x for x in r if x[1] < 43.9 or x[2] < 43.9]
    assert r and not malos, f"botones o campos de menos de 44 px a {ancho}: {malos}"


@caso("K20-botones-44", "todo botón, pestaña, enlace y campo mide 44 px o más, a 320 y 390")
def k20(R):
    sembrar(R)
    for ancho in (320, 390):
        p = abrir(R, ancho=ancho, portapapeles="rechaza")
        altura_minima(p, ancho)
        boton(p, ID_GUARDAR, "A").click()
        p.page.locator("#copiar").click()
        p.page.wait_for_selector("#respaldo:not([hidden])")
        altura_minima(p, ancho)
        ir_a(p, "iphone")
        altura_minima(p, ancho)
        p.fin()


@caso("K21-foco-visible", "con teclado, cada parada tiene un anillo de foco visible")
def k21(R):
    sembrar(R)
    p = abrir(R)
    paradas = []
    for _ in range(13):
        p.page.keyboard.press("Tab")
        paradas.append(p.page.evaluate("""() => { const e = document.activeElement; const c = getComputedStyle(e);
          return { tag: e.tagName, id: e.id, clase: e.className, visible: e.matches(':focus-visible'), estilo: c.outlineStyle, ancho: parseFloat(c.outlineWidth) }; }"""))
    tags = [x["tag"] for x in paradas]
    assert "BUTTON" in tags and "A" in tags and any(x["id"] == "tab-te-toca" for x in paradas) and any(x["id"] == "paradas-caja" for x in paradas), paradas
    for x in paradas:
        assert x["visible"] and x["estilo"] != "none" and x["ancho"] >= 2, x
    p.fin()


@caso("K22-reducir-movimiento", "con prefers-reduced-motion: reduce no hay transiciones")
def k22(R):
    sembrar(R)
    js = "() => [...document.querySelectorAll('.opcion-btn, .btn, .pestana, textarea, .letra')].map(e => getComputedStyle(e).transitionDuration)"
    normal = abrir(R)
    d1 = normal.page.evaluate(js)
    assert any(x != "0s" for x in d1), f"sin la preferencia debería haber transiciones: {d1}"
    normal.fin()
    p = abrir(R, reducir=True)
    d2 = p.page.evaluate(js)
    assert d2 and all(x == "0s" for x in d2), d2
    p.fin()


@caso("K23-copiar-y-respaldo-manual", "la copia se pide dentro del clic y cuenta las respuestas; si rechaza (o no hay portapapeles) sale el texto seleccionado")
def k23(R):
    sembrar(R)
    p = abrir(R)
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    assert p.page.locator("#copiar").text_content() == "Copiar mis respuestas (1)"
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    lg = p.log()["portapapeles"]
    assert len(lg) == 1 and lg[0]["enClic"] is True, "writeText se llamó fuera de la tarea del clic"
    assert lg[0]["texto"] == f"Tablero de Homecoming ({hoy()}) · {ID_GUARDAR} · A", lg[0]["texto"]
    assert p.page.locator("#respaldo").is_hidden()
    p.fin()
    for cb in ("rechaza", "ausente"):
        q = abrir(R, portapapeles=cb)
        boton(q, ID_GUARDAR, "A").click()
        esperar_guardada(q, ID_GUARDAR)
        q.page.locator("#copiar").click()
        q.page.wait_for_selector("#respaldo:not([hidden])")
        assert FRASE_MANUAL in (q.page.locator("#respaldo").text_content() or "")
        r = q.page.evaluate("""() => { const t = document.getElementById('respaldo-texto'); return { v: t.value, a: t.selectionStart, b: t.selectionEnd, foco: document.activeElement === t, msg: document.getElementById('msg-copiar').textContent }; }""")
        assert r["v"].split("\n")[0].endswith(f"{ID_GUARDAR} · A"), r
        assert r["a"] == 0 and r["b"] == len(r["v"]) and r["foco"] and r["msg"] == "", r
        q.fin()


@caso("K24-respuestas-raras-de-la-base", "letras inventadas, notas largas, fechas rotas y HTML en respuestas/ no se ejecutan ni se aceptan")
def k24(R):
    sembrar(R)
    R.db["respuestas/" + ID_GUARDAR] = {"letra": '<img src=x onerror="window.__xss=1">', "nota": '<img src=x onerror="window.__xss=2">',
                                         "fecha": "no es una fecha", "titulo": 5, "extra": [1, 2]}
    R.db["respuestas/" + ID_PRUEBA] = {"letra": "Z", "nota": "y" * 100000, "fecha": "2026-10-11T15:30:00.000Z"}
    R.db["respuestas/" + ID_ENLACE] = {"letra": "F", "nota": "", "fecha": "2026-10-11T15:30:00.000Z"}
    p = abrir(R)
    p.page.wait_for_timeout(200)
    revisar_sin_ejecutar(p)
    assert presionado(p, ID_GUARDAR, "A") == "false" and presionado(p, ID_GUARDAR, "B") == "false"
    assert presionado(p, ID_PRUEBA, "A") == "false" and presionado(p, ID_PRUEBA, "B") == "false", "la Z no marca nada"
    assert all(presionado(p, ID_ENLACE, l) == "false" for l in "ABC"), "una F que la tarjeta no tiene no marca nada"
    assert nota(p, ID_GUARDAR).input_value() == '<img src=x onerror="window.__xss=2">'
    assert len(nota(p, ID_PRUEBA).input_value()) <= 2000
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    texto = p.log()["portapapeles"][-1]["texto"]
    assert f"{ID_GUARDAR} · sin letra · <img src=x onerror=" in texto and "window.__xss=1" not in texto, texto
    assert f"{ID_PRUEBA} · sin letra · yyy" in texto and f"{ID_ENLACE} · F" not in texto, texto[:300]
    assert p.log()["intentos"] == [], "leer datos raros no es motivo para escribir"
    # Guardar una nota en esa tarjeta no devuelve la Z a la base.
    nota(p, ID_PRUEBA).fill("una nota")
    tarjeta(p, ID_PRUEBA).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_PRUEBA)
    assert R.db["respuestas/" + ID_PRUEBA]["letra"] == "" and R.db["respuestas/" + ID_PRUEBA]["nota"] == "una nota", R.db["respuestas/" + ID_PRUEBA]
    p.fin()


@caso("K25-columnas-y-numero", "cuatro pestañas con su número («Te toca» cuenta lo que falta contestar); desde 900 px, las cuatro columnas lado a lado")
def k25(R):
    sembrar(R)
    p = abrir(R)
    nums = esperado_numeros(TS)
    assert pestanas(p) == textos_pestanas(nums), pestanas(p)
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    nums2 = esperado_numeros(TS, contestadas={ID_GUARDAR})
    assert pestanas(p) == textos_pestanas(nums2), pestanas(p)
    for c in COLUMNAS:
        ir_a(p, c)
        visibles = [x for x in COLUMNAS if p.page.locator(f"#col-{x}").is_visible()]
        assert visibles == [c], (c, visibles)
        assert p.page.locator(f"#tab-{c}").get_attribute("aria-selected") == "true"
    p.fin()
    for ancho in (1000, 1280):
        q = abrir(R, ancho=ancho, alto=900)
        assert q.page.locator("#pestanas").is_hidden(), "desde 900 px no hay pestañas"
        cajas = [q.page.locator(f"#col-{c}").bounding_box() for c in COLUMNAS]
        assert all(b and b["width"] > 150 for b in cajas), cajas
        assert max(b["y"] for b in cajas) - min(b["y"] for b in cajas) < 2, "las cuatro columnas arrancan a la misma altura"
        assert all(cajas[i]["x"] + cajas[i]["width"] <= cajas[i + 1]["x"] + 1 for i in range(3)), "lado a lado, en orden"
        assert [(t or "").replace("\u00a0", " ").strip() for t in q.page.locator(".col-titulo").all_text_contents()] == textos_pestanas(nums2)
        medir_desborde(q, ancho)
        q.fin()


@caso("K26-orden-y-contestadas", "«Te toca» va en orden; las contestadas van abajo, aparte; lo que contestás ahora no salta hasta volver a abrir")
def k26(R):
    datos = json.loads(json.dumps(DATOS))
    ordenes = {ID_GUARDAR: 40, ID_PRUEBA: 5, ID_ENLACE: 22, ID_SIN: 30}
    for t in datos["tarjetas"]:
        if t["id"] in ordenes:
            t["orden"] = ordenes[t["id"]]
    sembrar(R, datos)
    R.db["respuestas/" + ID_ENLACE] = doc_ejemplo("B", "", "2026-10-12T20:00:00.000Z")
    R.db["respuestas/" + ID_SIN] = doc_ejemplo("", "Leído.", "2026-10-12T20:00:00.000Z")
    p = abrir(R)
    assert ids_en(p, "lista-te-toca") == [ID_PRUEBA, ID_GUARDAR], ids_en(p, "lista-te-toca")
    assert ids_en(p, "lista-contestadas") == [ID_ENLACE, ID_SIN], ids_en(p, "lista-contestadas")
    assert p.page.locator("#bloque-contestadas > h3").text_content() == "Ya contestaste: espera al chat"
    assert p.page.locator("#bloque-contestadas").is_visible()
    yt = p.page.locator("#lista-te-toca").bounding_box()
    yc = p.page.locator("#bloque-contestadas").bounding_box()
    assert yc["y"] >= yt["y"] + yt["height"], "las contestadas van abajo"
    assert pestanas(p)[0] == "Te toca · 2"
    boton(p, ID_PRUEBA, "A").click()
    esperar_guardada(p, ID_PRUEBA)
    assert pestanas(p)[0] == "Te toca · 1"
    # Otra tarjeta cambia en la base: la página se vuelve a pintar, pero la que contestaste no salta.
    R.db["tarjetas/" + ID_GUARDAR] = dict(R.db["tarjetas/" + ID_GUARDAR], titulo="Ejemplo · título cambiado")
    p.page.wait_for_function("id => document.querySelector('article[data-id=\"' + id + '\"] h3').textContent === 'Ejemplo · título cambiado'", arg=ID_GUARDAR)
    assert ids_en(p, "lista-te-toca") == [ID_PRUEBA, ID_GUARDAR], ids_en(p, "lista-te-toca")
    p.page.reload()
    esperar_listo(p, "ok")
    esperar_fuente(p, "base")
    assert ids_en(p, "lista-te-toca") == [ID_GUARDAR], "al volver a abrir, la contestada baja"
    assert ids_en(p, "lista-contestadas") == [ID_PRUEBA, ID_ENLACE, ID_SIN], ids_en(p, "lista-contestadas")
    p.fin()


@caso("K27-tarjeta-nueva-en-vivo", "una tarjeta nueva que llega por onSnapshot aparece sin recargar, en su lugar, y sin suscripciones de más")
def k27(R):
    sembrar(R)
    p = abrir(R)
    p.page.evaluate("window.__marca = 'misma página'")
    nueva = tarjeta_nueva("app-nueva-en-vivo", orden=15, titulo="Prueba · llegó en vivo")
    R.db["tarjetas/" + nueva["id"]] = nueva
    p.page.wait_for_selector('article[data-id="app-nueva-en-vivo"]')
    assert p.page.evaluate("window.__marca") == "misma página", "no tiene que recargar"
    assert ids_en(p, "lista-te-toca")[:2] == [ID_GUARDAR, "app-nueva-en-vivo"], ids_en(p, "lista-te-toca")
    assert pestanas(p)[0] == f"Te toca · {esperado_numeros(TS)['te-toca'] + 1}"
    R.db["tarjetas/app-nueva-hecha"] = tarjeta_nueva("app-nueva-hecha", columna="hecho", orden=1)
    p.page.wait_for_function("() => document.getElementById('num-tab-hecho').textContent === '" + str(esperado_numeros(TS)["hecho"] + 1) + "'")
    R.db["meta/tablero"] = {"fecha": "2026-10-13T15:05:00Z", "choque": ""}
    p.page.wait_for_function("() => document.getElementById('al-dia').textContent === 'Al día: 13 oct, 9:05 a. m.'")
    lg = p.log()
    assert lg["subs"] == ["tarjetas", "meta/tablero", "meta/camino", "meta/chats"], f"se suscribe una vez por cosa: {lg['subs']}"
    assert p.page.evaluate("window.__fake.activas()") == 4
    p.fin()


@caso("K28-tarjeta-se-mueve", "una tarjeta que cambia de columna se mueve; una que cambia se rehace; lo que escribías en otra no se pierde")
def k28(R):
    sembrar(R)
    p = abrir(R)
    nota(p, ID_GUARDAR).fill("borrador sin guardar")
    nota(p, ID_GUARDAR).focus()
    R.db["tarjetas/" + ID_ENLACE] = dict(R.db["tarjetas/" + ID_ENLACE], columna="construccion", orden=1)
    p.page.wait_for_function("id => !!document.querySelector('#lista-construccion > article[data-id=\"' + id + '\"]')", arg=ID_ENLACE)
    assert ID_ENLACE not in ids_en(p, "lista-te-toca")
    n = esperado_numeros(TS)
    assert pestanas(p)[:2] == [f"Te toca · {n['te-toca'] - 1}", f"En construcción · {n['construccion'] + 1}"], pestanas(p)
    assert nota(p, ID_GUARDAR).input_value() == "borrador sin guardar", "lo que escribías no se pierde"
    assert p.page.evaluate("id => document.activeElement === document.querySelector('article[data-id=\"' + id + '\"] textarea')", ID_GUARDAR), "el foco se queda"
    R.db["tarjetas/" + ID_GUARDAR] = dict(R.db["tarjetas/" + ID_GUARDAR], contexto="Contexto nuevo.")
    p.page.wait_for_function("id => document.querySelector('article[data-id=\"' + id + '\"] .contexto').textContent === 'Contexto nuevo.'", arg=ID_GUARDAR)
    assert nota(p, ID_GUARDAR).input_value() == "borrador sin guardar", "la tarjeta se rehízo pero el borrador sigue"
    with R.est.lock:
        del R.db["tarjetas/" + ID_PRUEBA]
    p.page.wait_for_function("id => !document.querySelector('article[data-id=\"' + id + '\"]')", arg=ID_PRUEBA)
    p.fin()


def basura():
    """Tarjetas y meta que un chat podría escribir mal. Ninguna tiene que ejecutarse ni romper la página."""
    t = []
    t.append(tarjeta_nueva("app-letra-z", orden=1, titulo="Prueba · letra Z",
                           opciones=[{"letra": "Z", "texto": "zeta"}, {"letra": "A", "texto": "a buena"}, {"letra": "a", "texto": "minúscula"},
                                     {"letra": "AB", "texto": "dos"}, {"letra": "B", "texto": "<b>negrita</b>"}, {"letra": "B", "texto": "repetida"}]))
    t.append(tarjeta_nueva("app-enlace-js", orden=2, enlace={"url": "javascript:window.__xss=5", "texto": "Abrir"}))
    t.append(tarjeta_nueva("app-enlace-http", orden=3, enlace={"url": "http://otro.sitio/", "texto": "Abrir"}))
    t.append(tarjeta_nueva("app-enlace-raro", orden=4, enlace={"url": "https://bien.sitio/a b\"onclick=", "texto": "Abrir"}))
    t.append(tarjeta_nueva("app-fotos", orden=5, fotos=[
        {"src": "http://otro.sitio/x.png", "pie": "http"}, {"src": "//otro.sitio/x.png", "pie": "sin esquema"},
        {"src": "data:image/png;base64,iVBORw0KGgo=", "pie": "data"}, {"src": "javascript:window.__xss=6", "pie": "js"},
        {"src": "/_blob/foto-buena", "pie": "la buena"}, {"src": "fotos/relativa.png", "pie": "relativa"}]))
    t.append(tarjeta_nueva("app-html", orden=6, titulo=ataque("título"), contexto=ataque("contexto"), version="<i>v</i>", codigo=ataque("c")))
    t.append(tarjeta_nueva("app-columna-rara", columna="mañana"))
    t.append(tarjeta_nueva("app-chat-raro", chat="Otro"))
    t.append(tarjeta_nueva("app-sin-titulo", titulo=" "))
    t.append(tarjeta_nueva("app-largo", orden=7, titulo="L" * 5000, contexto="c" * 50000, pregunta="p" * 3000))
    t.append(tarjeta_nueva("app-orden-raro", orden="primero"))
    t.append({"id": "app-no-objeto", "chat": "App", "columna": "te-toca", "titulo": "x", "opciones": "A,B", "fotos": "x", "enlace": "https://a"})
    return t


@caso("K29-datos-malos-de-la-base", "letra Z, javascript: en el enlace, fotos de otro sitio, HTML, columna o chat inventados, 500 tarjetas: nada se ejecuta ni rompe")
def k29(R):
    sembrar(R)
    for t in basura():
        R.db["tarjetas/" + t["id"]] = t
    R.db["tarjetas/mal id con espacio"] = tarjeta_nueva("mal id con espacio")
    R.db["meta/camino"] = {"versiones": [{"v": "v1", "nombre": ataque("n"), "estado": "hecha"}, {"v": "v2", "nombre": "x", "estado": "rara"},
                                         {"v": "", "nombre": "sin v", "estado": "falta"}, "texto", {"v": "v3", "estado": "en-curso"}]}
    R.db["meta/chats"] = {"chats": [{"titulo": ataque("chat"), "para": ataque("para")}, {"para": "sin título"}, 7]}
    R.db["meta/tablero"] = {"fecha": "no es fecha", "choque": ataque("choque")}
    p = abrir(R, permitir=["Failed to load resource"])
    pg = p.page
    revisar_sin_ejecutar(p)
    a = tarjeta(p, "app-letra-z")
    assert a.locator(".opcion-btn .letra").all_text_contents() == ["A", "B"], a.locator(".opcion-btn .letra").all_text_contents()
    assert a.locator(".opt-linea").all_text_contents() == ["a buena", "<b>negrita</b>"]
    for i in ("app-enlace-js", "app-enlace-http", "app-enlace-raro"):
        assert tarjeta(p, i).locator("a").count() == 0, f"{i}: un enlace que no es https:// limpio no se pone"
    srcs = tarjeta(p, "app-fotos").locator("img").evaluate_all("els => els.map(e => e.getAttribute('src'))")
    assert srcs == ["/_blob/foto-buena"], srcs
    assert tarjeta(p, "app-fotos").locator("figcaption").all_text_contents() == ["la buena"]
    assert not [u for u in p.externos if "otro.sitio" in u], p.externos
    h = tarjeta(p, "app-html")
    assert h.locator("h3").text_content().startswith("<img src=x") and h.locator(".datos").text_content().startswith("Frena <i>v</i>")
    for i in ("app-columna-rara", "app-chat-raro", "app-sin-titulo", "mal id con espacio"):
        assert pg.locator(f'article[data-id="{i}"]').count() == 0, f"{i} tenía que ignorarse"
    largo = tarjeta(p, "app-largo")
    assert len(largo.locator("h3").text_content()) <= 200 and len(largo.locator(".contexto").text_content()) <= 1500
    assert len(largo.locator(".pregunta").text_content()) <= 400
    assert ids_en(p, "lista-te-toca")[-1] == "app-orden-raro", "sin orden válido va al final"
    nob = tarjeta(p, "app-no-objeto")
    assert nob.count() == 1 and nob.locator(".opcion-btn, img, a").count() == 0
    assert pg.locator("#paradas .v").all_text_contents() == ["v1", "v3"], pg.locator("#paradas .v").all_text_contents()
    assert pg.locator("#paradas .n").first.text_content().startswith("<img")
    assert pg.locator("#chats li").count() == 1 and pg.locator("#chats li").first.text_content().startswith("<img")
    assert pg.locator("#choque").is_visible() and pg.locator("#choque-texto").text_content().startswith("<img")
    assert al_dia(p).startswith("Al día: "), al_dia(p)
    boton(p, "app-letra-z", "A").click()
    esperar_guardada(p, "app-letra-z")
    p.fin()
    # 500 tarjetas
    R.reset()
    sembrar(R)
    for i in range(500):
        t = tarjeta_nueva(f"app-mucho-{i:03d}", columna=COLUMNAS[i % 4], orden=i, contexto="Contexto " * 20)
        R.db["tarjetas/" + t["id"]] = t
    t0 = time.time()
    q = abrir(R, poll=1500)
    tardo = time.time() - t0
    assert q.page.locator("article.tarjeta").count() == 500 + len(TS)
    assert tardo < 8, f"500 tarjetas tardaron {tardo:.1f} s"
    boton(q, "app-mucho-000", "A").click()
    esperar_guardada(q, "app-mucho-000")
    assert q.page.evaluate("document.documentElement.scrollWidth") <= 390
    q.fin()


@caso("K30-sin-base-se-ve-la-copia", "sin base, con error, sin respuesta o vacía: la copia (o el vacío explicado) y lo dice arriba")
def k30(R):
    sembrar(R)
    p = abrir(R, modo="nulo")
    assert al_dia(p) == COPIA_DEL + " Aquí la base no está disponible."
    assert p.page.locator("article.tarjeta").count() == len(TS)
    p.fin()
    q = abrir(R, snap="error", fuente="copia-falla")
    assert al_dia(q) == COPIA_DEL + " La base no respondió.", al_dia(q)
    assert q.page.locator("article.tarjeta").count() == len(TS)
    assert q.page.locator("#paradas > li").count() == len(META["camino"]["versiones"])
    q.fin()
    r = abrir(R, snap="mudo", fuente="copia")
    assert al_dia(r) == COPIA_DEL + " Buscando lo de hoy…"
    esperar_fuente(r, "copia-falla", timeout=14000)
    assert al_dia(r) == COPIA_DEL + " La base no respondió."
    assert r.page.locator("article.tarjeta").count() == len(TS)
    r.fin()
    # Base vacía: el vacío explicado, no la copia.
    R.reset()
    s = abrir(R, fuente="vacia")
    assert s.page.locator("article.tarjeta").count() == 0
    assert s.page.locator("#sin-tarjetas").is_visible()
    texto = s.page.locator("#sin-tarjetas").text_content()
    assert "Todavía no hay tarjetas" in texto and "Las ponen los chats" in texto and "«Te toca»" in texto, texto
    assert s.page.locator("#vacia-te-toca").is_visible() and s.page.locator("#vacia-te-toca").text_content() == "Aquí sale lo que espera tu respuesta, en orden."
    assert al_dia(s) == "Al día: sin fecha todavía", al_dia(s)
    assert s.page.locator("#paradas > li").count() == len(META["camino"]["versiones"]), "sin meta en la base, el camino de la copia"
    s.fin()
    # Primera entrega vacía desde la caché: no borra la copia; después llega la base.
    sembrar(R)
    u = abrir(R, snap="cache-vacio", esperar=False)
    esperar_listo(u, "ok")
    u.page.wait_for_function("() => (window.__fake.log.entregasPor.tarjetas || 0) >= 1")
    assert u.page.locator("article.tarjeta").count() == len(TS) and u.page.locator("#sin-tarjetas").is_hidden(), "la entrega de caché vacía no borra la copia"
    esperar_fuente(u, "base")
    u.fin()


@caso("K31-camino-a-320", "el camino a 320 px: la tira entera, las paradas se deslizan dentro de su caja, la de ahora a la vista, la página quieta")
def k31(R):
    datos = json.loads(json.dumps(DATOS))
    vs = datos["meta"]["camino"]["versiones"]
    for i, v in enumerate(vs):
        v["estado"] = "hecha" if i < 8 else ("en-curso" if i == 8 else v["estado"])
    sembrar(R, datos)
    p = abrir(R, ancho=320, alto=700)
    pg = p.page
    r = pg.evaluate("""() => {
      const t = document.getElementById('tira').getBoundingClientRect();
      const segs = [...document.querySelectorAll('#tira .seg')].map(s => s.getBoundingClientRect());
      const caja = document.getElementById('paradas-caja');
      const cb = caja.getBoundingClientRect();
      const ahora = document.querySelector('.parada[data-estado="en-curso"]').getBoundingClientRect();
      return { tl: t.left, tr: t.right, segs: segs.map(s => [s.left, s.right, s.width]), sw: caja.scrollWidth, cw: caja.clientWidth, sl: caja.scrollLeft,
               cl: cb.left, cr: cb.right, al: ahora.left, ar: ahora.right, pagina: document.documentElement.scrollWidth, y: window.scrollY };
    }""")
    assert r["tl"] >= 15.5 and r["tr"] <= 304.5, r
    assert len(r["segs"]) == len(vs) and all(w > 2 and a >= 15.5 and b <= 304.5 for a, b, w in r["segs"]), r["segs"]
    assert r["sw"] > r["cw"], "las paradas se deslizan dentro de su caja"
    assert r["cl"] >= 15.5 and r["cr"] <= 304.5, r
    assert r["sl"] > 0 and r["al"] >= r["cl"] - 1 and r["ar"] <= r["cr"] + 1, f"la parada de ahora tiene que verse: {r}"
    assert r["pagina"] <= 320 and r["y"] == 0, r
    assert pg.locator("#camino-resumen").text_content() == "8 de 15 hechas · ahora: v7.68 ¿Ya pagaste?"
    estados = pg.locator("#paradas .e").all_text_contents()
    assert estados[:8] == ["Hecha"] * 8 and estados[8] == "En curso" and "Flexible" in estados, estados
    marcas = pg.evaluate("""() => [...document.querySelectorAll('#paradas .parada')].map(li => { const c = getComputedStyle(li.querySelector('.mk')); return li.dataset.estado + '|' + c.backgroundColor + '|' + c.borderStyle; })""")
    assert len(set(m.split("|", 1)[1] for m in marcas)) == 4, f"cada estado se dibuja distinto: {set(marcas)}"
    p.fin()


@caso("K32-pestanas-con-teclado", "las pestañas se mueven con flechas, Inicio y Fin; la elegida se recuerda; sin localStorage abre en «Te toca»")
def k32(R):
    sembrar(R)
    p = abrir(R)
    pg = p.page
    pg.locator("#tab-te-toca").focus()
    def sel():
        return pg.evaluate("() => [...document.querySelectorAll('.pestana')].filter(b => b.getAttribute('aria-selected') === 'true').map(b => [b.id, b.tabIndex, document.activeElement === b])")
    pg.keyboard.press("ArrowRight")
    assert sel() == [["tab-construccion", 0, True]], sel()
    assert pg.locator("#col-construccion").is_visible() and pg.locator("#col-te-toca").is_hidden()
    pg.keyboard.press("End")
    assert sel() == [["tab-hecho", 0, True]], sel()
    pg.keyboard.press("Home")
    assert sel() == [["tab-te-toca", 0, True]], sel()
    pg.keyboard.press("ArrowLeft")
    assert sel() == [["tab-hecho", 0, True]], sel()
    assert pg.evaluate("() => [...document.querySelectorAll('.pestana')].filter(b => b.tabIndex === 0).length") == 1
    assert pg.locator("#tab-hecho").evaluate("e => e.matches(':focus-visible') && parseFloat(getComputedStyle(e).outlineWidth) >= 2")
    pg.locator("#tab-iphone").click()
    pg.reload()
    esperar_listo(p, "ok")
    assert pg.locator("#tab-iphone").get_attribute("aria-selected") == "true" and pg.locator("#col-iphone").is_visible(), "la pestaña elegida se recuerda"
    p.fin()
    q = abrir(R, ls="lanza")
    assert q.page.locator("#tab-te-toca").get_attribute("aria-selected") == "true"
    q.page.locator("#tab-te-toca").focus()
    q.page.keyboard.press("ArrowRight")
    assert q.page.locator("#col-construccion").is_visible()
    q.fin()


CONTRASTE_JS = """() => {
  function rgb(c) { const m = c.match(/[\\d.]+/g).map(Number); return m.slice(0, 3); }
  function lum(c) { return rgb(c).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); })
    .reduce((s, v, i) => s + v * [0.2126, 0.7152, 0.0722][i], 0); }
  function fondo(e) { while (e) { const c = getComputedStyle(e).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)') return c; e = e.parentElement; } return getComputedStyle(document.body).backgroundColor; }
  function ratio(e) { const a = lum(getComputedStyle(e).color), b = lum(fondo(e)); return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); }
  const sel = ['h1', '.al-dia', '#camino-resumen', '.parada .e', '.parada .v', '.lista-chats .para', '.pestana', '.pestana[aria-selected="true"]',
    '.tarjeta h3', '.contexto', '.datos', '.chat', '.porque', '.pill', '.opt-linea', '.letra', '.btn-sec', '.btn-enlace', '.choque p', '#estado-guardado'];
  const r = {};
  sel.forEach(s => { const els = [...document.querySelectorAll(s)].filter(e => e.getClientRects().length); r[s] = els.length ? Math.min(...els.map(ratio)) : null; });
  const chips = {};
  ['app', 'dis', 'tab'].forEach(k => { const c = document.querySelector('.tarjeta[data-chat="' + k + '"] .chat'); chips[k] = c ? [getComputedStyle(c).backgroundColor, getComputedStyle(c.querySelector('.punto')).backgroundColor] : null; });
  return { r, chips };
}"""


@caso("K33-dia-y-noche", "de día y de noche: cada texto con contraste de 4,5:1 o más y cada chat con su color")
def k33(R):
    sembrar(R, choque="Ejemplo · App y Diseño anotaron cosas distintas.")
    for esquema in ("light", "dark"):
        p = abrir(R, esquema=esquema)
        res = p.page.evaluate(CONTRASTE_JS)
        bajos = {k: round(v, 2) for k, v in res["r"].items() if v is not None and v < 4.5}
        faltan = [k for k, v in res["r"].items() if v is None]
        assert not bajos, f"{esquema}: contraste bajo {bajos}"
        assert not faltan, f"{esquema}: no encontré {faltan}"
        chips = res["chips"]
        assert all(chips.values()), chips
        assert len({c[0] for c in chips.values()}) == 3 and len({c[1] for c in chips.values()}) == 3, f"{esquema}: cada chat con su color: {chips}"
        p.fin()


@caso("K34-choque", "si meta/tablero.choque tiene texto sale un aviso arriba de todo; si se vacía, se va sin recargar")
def k34(R):
    sembrar(R, choque="Ejemplo · App y Diseño anotaron cosas distintas para la v7.61.")
    p = abrir(R)
    pg = p.page
    assert pg.locator("#choque").is_visible()
    assert pg.locator("#choque h2").text_content() == "Choque entre chats"
    assert pg.locator("#choque-texto").text_content() == "Ejemplo · App y Diseño anotaron cosas distintas para la v7.61."
    y = pg.evaluate("() => ['#al-dia', '#choque', '#h-camino', '#pestanas'].map(s => document.querySelector(s).getBoundingClientRect().top)")
    assert y == sorted(y), f"el choque va arriba, antes del camino: {y}"
    R.db["meta/tablero"] = {"fecha": META["tablero"]["fecha"], "choque": ""}
    pg.wait_for_function("() => document.getElementById('choque').hidden")
    p.fin()


@caso("K35-visor-que-no-contesta", "lectura de respuestas que rechaza o no contesta, y escritura que no contesta: la página no se queda pegada y sube lo pendiente")
def k35(R):
    sembrar(R)
    for modo_get in ("rechaza", "cuelga"):
        R.reset(); sembrar(R)
        p = abrir(R, modo="nulo")
        boton(p, ID_GUARDAR, "A").click()
        assert ls_leer(p)[ID_GUARDAR]["subido"] is False
        q = abrir(R, ctx=p.ctx, get=modo_get, esperar=False)
        q.page.wait_for_function("() => document.getElementById('estado-guardado').dataset.estado !== 'conectando'", timeout=12000)
        q.page.wait_for_function("id => !!window.__fake.log.escrituras.find(e => e.path === 'respuestas/' + id)", arg=ID_GUARDAR, timeout=4000)
        assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A", modo_get
        assert linea_estado(q) == TXT_OK, (modo_get, linea_estado(q))
        p.fin(); q.fin()
    R.reset(); sembrar(R)
    s = abrir(R, set="cuelga")
    boton(s, ID_GUARDAR, "A").click()
    esperar_fase(s, ID_GUARDAR, "guardando")
    s.page.wait_for_function("id => document.querySelector('article[data-id=\"' + id + '\"] .guardado').dataset.fase === 'falla'", arg=ID_GUARDAR, timeout=11000)
    assert s.page.locator("#estado-guardado").get_attribute("data-estado") == "falla"
    assert len(s.log()["intentos"]) == 1, "un tope no se reintenta"
    s.fin()


TOKENS_LARGOS = {
    "url": "https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k",
    "ruta": "docs/tablero/kanban/prueba/claude_falso.js",
    "300 letras": "abcdefghij" * 30,
    "300 W (las letras más anchas)": "W" * 300,
}


def tarjeta_larga(tid, columna, tok):
    """Una tarjeta con la misma palabra larga (sin espacios) en cada campo de texto."""
    return tarjeta_nueva(
        tid, columna=columna, orden=1, titulo=tok, contexto=tok, pregunta=tok, version=tok, codigo=tok,
        opciones=[{"letra": "A", "texto": tok, "recomendada": True, "porque": tok}, {"letra": "B", "texto": "Usar " + tok + " aquí"}],
        ejemplos=[{"escribis": tok, "queda": tok, "nota": tok}],
        fotos=[{"src": "/_blob/foto-larga", "pie": tok}],
        enlace={"url": "https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k", "texto": tok})


@caso("K36-textos-largos-sin-espacios", "una URL, una ruta o 300 letras seguidas en cualquier campo de texto no ensanchan la página (320, 390 y 1000 px)")
def k36(R):
    for nombre, tok in TOKENS_LARGOS.items():
        R.reset()
        sembrar(R, choque=tok)
        R.db["meta/chats"] = {"chats": [{"titulo": tok, "para": tok}]}
        R.db["meta/camino"] = {"versiones": [{"v": tok, "nombre": tok, "estado": "en-curso"}, {"v": "v7.99", "nombre": tok, "estado": "falta"}]}
        for i, col in enumerate(COLUMNAS):
            R.db[f"tarjetas/app-larga-{i}"] = tarjeta_larga(f"app-larga-{i}", col, tok)
        for ancho in (320, 390, 1000):
            p = abrir(R, ancho=ancho, alto=800, portapapeles="rechaza", permitir=["Failed to load resource"])
            cargar_fotos(p)
            for col in (COLUMNAS if ancho < 900 else [None]):
                if col:
                    ir_a(p, col)
                try:
                    r = medir_desborde(p, ancho)
                except AssertionError as e:
                    raise AssertionError(f"{nombre} a {ancho} px ({col or 'las cuatro columnas'}): {e}")
                assert r["sw"] <= ancho, (nombre, ancho, r)
            p.fin()
            R.cerrar_contextos()


@caso("K37-espacios-sin-fin", "100 000 espacios en medio de un contexto y de una nota no congelan la página: abre en menos de 2 s")
def k37(R):
    sembrar(R)
    raro = "a" + " " * 100000 + "b"
    R.db["tarjetas/app-espacios"] = tarjeta_nueva("app-espacios", orden=1, contexto=raro)
    R.db["respuestas/app-espacios"] = {"letra": "A", "nota": raro, "fecha": "2026-10-12T20:00:00.000Z", "titulo": "x"}
    t0 = time.time()
    p = abrir(R, esperar=False)
    p.page.wait_for_function("() => document.getElementById('estado-guardado').dataset.estado === 'ok'", timeout=90000)
    p.page.wait_for_selector('article[data-id="app-espacios"]', timeout=90000)
    dt = time.time() - t0
    assert dt < 2, f"abrir con 100 000 espacios tardó {dt:.1f} s"
    assert presionado(p, "app-espacios", "A") == "true"
    assert len(tarjeta(p, "app-espacios").locator(".contexto").text_content()) <= 1500
    assert len(nota(p, "app-espacios").input_value()) <= 2000
    p.fin()


@caso("K38-can-que-no-contesta", "user.can() que nunca contesta: no queda «Conectando…» ni «Guardando…» para siempre; sigue como si diera null y escribe")
def k38(R):
    sembrar(R)
    p = abrir(R, can="cuelga", esperar=False)
    p.page.wait_for_selector("article.tarjeta")
    assert linea_estado(p) == "Conectando…"
    boton(p, ID_GUARDAR, "A").click()
    assert guardado(p, ID_GUARDAR) == "Guardando…"
    p.page.wait_for_function(
        "id => { const n = document.querySelector('article[data-id=\"' + id + '\"] .guardado'); return n && (n.dataset.fase === 'ok' || n.dataset.fase === 'falla'); }",
        arg=ID_GUARDAR, timeout=14000)
    assert guardado(p, ID_GUARDAR).startswith("Guardada"), guardado(p, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A", "tras el tope intentó escribir como si can() diera null"
    assert linea_estado(p) == TXT_OK, linea_estado(p)
    esperar_fuente(p, "base")
    p.fin()


@caso("K39-respuesta-de-tarjeta-que-ya-no-esta", "una respuesta sin subir de una tarjeta que ya no está se sube con su título y su chat")
def k39(R):
    p = abrir(R, modo="nulo")
    boton(p, ID_GUARDAR, "A").click()
    g = ls_leer(p)[ID_GUARDAR]
    assert g["subido"] is False and g["chat"] == "App", g
    sin = json.loads(json.dumps(DATOS))
    sin["tarjetas"] = [t for t in sin["tarjetas"] if t["id"] != ID_GUARDAR]
    destino = AQUI / "xss"
    destino.mkdir(exist_ok=True)
    (destino / "sin-tarjeta.json").write_text(json.dumps(sin, ensure_ascii=False), encoding="utf-8")
    cargar_armar(R.armar_ruta).armar(destino / "sin-tarjeta.json", R.plantilla_ruta, destino / "sin-tarjeta.html")
    R.est.paginas["/sin"] = SKELETON_ARRIBA + (destino / "sin-tarjeta.html").read_text(encoding="utf-8") + SKELETON_ABAJO
    sembrar(R, sin)
    q = abrir(R, modo="ok", ctx=p.ctx, ruta="/sin")
    q.page.wait_for_function("id => !!window.__fake.log.escrituras.find(e => e.path === 'respuestas/' + id)", arg=ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["letra"] == "A" and d["chat"] == "App" and d["titulo"] == POR_ID[ID_GUARDAR]["titulo"], d
    assert q.page.locator(f'article[data-id="{ID_GUARDAR}"]').count() == 0
    p.fin(); q.fin()


def aviso_malas(p):
    """La línea de «tarjetas que no se pudieron leer»: None si la página ni la tiene; si no, si se ve y qué dice."""
    return p.page.evaluate("""() => { const n = document.getElementById('aviso-tarjetas');
      return n ? { visible: !n.hidden && n.getClientRects().length > 0, texto: n.textContent } : null; }""")


def esperar_aviso(p, texto):
    """Espera la línea con ese texto (None: que no se vea). Si no llega, el error dice cómo estaba."""
    try:
        p.page.wait_for_function(
            """t => { const n = document.getElementById('aviso-tarjetas'); const ve = !!n && !n.hidden && n.getClientRects().length > 0;
              return t === null ? !ve : (ve && n.textContent === t); }""", arg=texto, timeout=4000)
    except Exception:
        raise AssertionError(f"la línea tenía que decir {texto!r} y está así: {aviso_malas(p)}")


@caso("K40-tarjetas-que-no-se-pudieron-leer", "una tarjeta de la base que no se puede leer no desaparece en silencio: una línea arriba las cuenta y se va en vivo cuando se arreglan o se borran")
def k40(R):
    buena = tarjeta_nueva("app-k40-buena", orden=1, titulo="Prueba · la buena")
    sin_enie = tarjeta_nueva("dis-k40-sin-enie", chat="Diseno", titulo="Prueba · chat sin ñ")
    col_mala = tarjeta_nueva("app-k40-columna", columna="te toca", titulo="Prueba · columna con espacio")
    id_malo = tarjeta_nueva("app-v7.61-x", titulo="Prueba · id con punto")
    todas = (buena, sin_enie, col_mala, id_malo)
    TRES = "3 tarjetas no se pudieron leer. Tablero las revisa."
    # Tres malas y una buena: la buena sale, las malas no, y la línea las cuenta.
    sembrar(R)
    for t in todas:
        R.db["tarjetas/" + t["id"]] = t
    p = abrir(R)
    pg = p.page
    pg.evaluate("window.__marca = 'misma página'")
    esperar_aviso(p, TRES)
    assert tarjeta(p, buena["id"]).count() == 1, "la buena sale"
    for t in (sin_enie, col_mala, id_malo):
        assert tarjeta(p, t["id"]).count() == 0, f"{t['id']} no se puede leer: no sale"
    assert pg.locator("article.tarjeta").count() == len(TS) + 1
    assert pg.locator("#sin-tarjetas").is_hidden()
    y = pg.evaluate("() => ['#al-dia', '#aviso-tarjetas', '#h-camino', '#pestanas'].map(s => document.querySelector(s).getBoundingClientRect().top)")
    assert y == sorted(y), f"la línea va arriba, antes del camino: {y}"
    assert pg.locator("#aviso-tarjetas").get_attribute("role") == "status"
    # En vivo y sin recargar: arreglar baja la cuenta (y la tarjeta aparece); con una sola, singular; borrar la última la quita.
    R.db["tarjetas/" + sin_enie["id"]] = dict(sin_enie, chat="Diseño")
    esperar_aviso(p, "2 tarjetas no se pudieron leer. Tablero las revisa.")
    pg.wait_for_selector(f'article[data-id="{sin_enie["id"]}"]')
    R.db["tarjetas/" + col_mala["id"]] = dict(col_mala, columna="construccion")
    esperar_aviso(p, "1 tarjeta no se pudo leer. Tablero la revisa.")
    pg.wait_for_selector(f'#lista-construccion > article[data-id="{col_mala["id"]}"]', state="attached")   # su pestaña no está abierta
    with R.est.lock:
        del R.db["tarjetas/" + id_malo["id"]]
    esperar_aviso(p, None)
    assert pg.evaluate("window.__marca") == "misma página", "no tiene que recargar"
    assert pg.locator("article.tarjeta").count() == len(TS) + 3
    p.fin()
    # Mientras la base no contesta se ve la copia y la línea no sale (la copia la revisa armar.py).
    R.reset()
    sembrar(R)
    for t in todas:
        R.db["tarjetas/" + t["id"]] = t
    c = abrir(R, snap="error", fuente="copia-falla")
    assert aviso_malas(c) is not None and not aviso_malas(c)["visible"], aviso_malas(c)
    assert c.page.locator("article.tarjeta").count() == len(TS)
    c.fin()
    # A 320 px, de día y de noche: sin desplazamiento horizontal, con el margen de 16 px y legible.
    CONTRASTE = CONTRASTE_JS.replace("'#estado-guardado'];", "'#estado-guardado', '#aviso-tarjetas'];")
    assert CONTRASTE != CONTRASTE_JS
    for esquema in ("light", "dark"):
        R.reset()
        sembrar(R, choque="Ejemplo · App y Diseño anotaron cosas distintas.")
        for t in todas:
            R.db["tarjetas/" + t["id"]] = t
        q = abrir(R, ancho=320, alto=700, esquema=esquema)
        esperar_aviso(q, TRES)
        medir_desborde(q, 320)
        res = q.page.evaluate(CONTRASTE)
        assert res["r"]["#aviso-tarjetas"] is not None and res["r"]["#aviso-tarjetas"] >= 4.5, (esquema, res["r"]["#aviso-tarjetas"])
        y = q.page.evaluate("() => ['#choque', '#aviso-tarjetas', '#h-camino'].map(s => document.querySelector(s).getBoundingClientRect().top)")
        assert y == sorted(y), f"{esquema}: el choque va primero y la línea después, antes del camino: {y}"
        q.fin()
        R.cerrar_contextos()
    # Si son todas malas la página sigue diciendo que no hay tarjetas, y además sale la línea (de dos cifras).
    R.reset()
    vacio = json.loads(json.dumps(DATOS))
    vacio["tarjetas"] = []
    sembrar(R, vacio)
    for i in range(12):
        R.db[f"tarjetas/app-k40-mala-{i:02d}"] = tarjeta_nueva(f"app-k40-mala-{i:02d}", columna="mañana")
    s = abrir(R, fuente="vacia")
    esperar_aviso(s, "12 tarjetas no se pudieron leer. Tablero las revisa.")
    assert s.page.locator("article.tarjeta").count() == 0
    assert s.page.locator("#sin-tarjetas").is_visible() and "Todavía no hay tarjetas" in s.page.locator("#sin-tarjetas").text_content()
    for i in range(12):
        R.db[f"tarjetas/app-k40-mala-{i:02d}"] = tarjeta_nueva(f"app-k40-mala-{i:02d}", columna="hecho")
    esperar_aviso(s, None)
    s.page.wait_for_function("() => document.getElementById('sin-tarjetas').hidden && document.querySelectorAll('article.tarjeta').length === 12")
    s.fin()
    # Un id con el nombre de algo interno (__proto__, constructor) se descarta y se cuenta; no rompe nada.
    R.reset()
    sembrar(R)
    R.db["tarjetas/" + buena["id"]] = buena
    R.db["tarjetas/__proto__"] = tarjeta_nueva("__proto__", titulo="Prueba · id __proto__")
    R.db["tarjetas/constructor"] = tarjeta_nueva("constructor", titulo="Prueba · id constructor")
    u = abrir(R)
    esperar_aviso(u, "2 tarjetas no se pudieron leer. Tablero las revisa.")
    assert tarjeta(u, buena["id"]).count() == 1 and u.page.locator("article.tarjeta").count() == len(TS) + 1
    boton(u, buena["id"], "A").click()
    esperar_guardada(u, buena["id"])
    u.fin()


# --------------------------------------------------------------------------- sabotajes
def reemplazar(html, viejo, nuevo, veces=1):
    assert html.count(viejo) == veces, f"el texto a sabotear aparece {html.count(viejo)} veces (esperaba {veces}): {viejo[:70]!r}"
    return html.replace(viejo, nuevo)


def r(viejo, nuevo, veces=1):
    return lambda h: reemplazar(h, viejo, nuevo, veces)


def varios(*fs):
    def f(h):
        for g in fs:
            h = g(h)
        return h
    return f


SABOTAJES = [
    ("S01", "no escribe en la base (finge que guardó)", r("await escribirDoc(ref, { letra: snap.letra, nota: snap.nota, fecha: snap.fecha, titulo: titulo, chat: chat });", "await Promise.resolve();"), ["K02", "K03", "K04", "K14", "K17"]),
    ("S02", "textos con innerHTML", r("{ n.textContent = texto; }", "{ n.innerHTML = texto; }"), ["K11", "K29"]),
    ("S03", "localStorage sin try/catch", varios(r("} catch (x) { return {}; }", "} catch (x) { throw x; }"), r("} catch (x) { /* sin almacenamiento: el respaldo sigue con lo que hay en pantalla */ }", "} catch (x) { throw x; }")), ["K16"]),
    ("S04", "no guarda la copia local", r("localStorage.setItem(LS_CLAVE, JSON.stringify(o));", "void o;"), ["K06", "K17"]),
    ("S05", "no muestra el aviso de «No se guardó»", r("else if (fase === 'falla') { texto = TXT.fallaTarjeta; }", "else if (fase === 'falla') { texto = ''; }"), ["K05", "K06"]),
    ("S06", "pide el portapapeles después de un await", varios(r("function copiar() {", "async function copiar() {"), r("var p;\n", "await new Promise(function (r) { setTimeout(r, 30); }); var p;\n")), ["K23"]),
    ("S07", "sin texto de respaldo manual", r("function mostrarManual(texto) {", "function mostrarManual(texto) { return;"), ["K23"]),
    ("S08", "foto de 900 px fija (desborda)", varios(r(".foto img { display: block; max-width: 100%; height: auto;", ".foto img { display: block; width: 900px; max-width: none; height: auto;"), r("gap: 6px; max-width: 390px; }", "gap: 6px; }")), ["K08"]),
    ("S09", "sin bloques oscuros", varios(r("@media (prefers-color-scheme: dark)", "@media print"), r(':root[data-theme="dark"] {', ':root[data-theme="darkx"] {')), ["K09", "K18", "K33"]),
    ("S10", "sin cola: escrituras a la vez", r("if (e.enVuelo) { return; }", ""), ["K13"]),
    ("S11", "escribe aunque no cambie nada", r("if (iguales(e, snap)) { if (e.escrito) { e.fase = 'ok'; } continue; }", ""), ["K13"]),
    ("S12", "no revisa que use('db') dé null", r("if (!db) { S.fuente = 'copia-sin'; pintarCabecera(); sinGuardar(); return; }", ""), ["K05", "K30"]),
    ("S13", "dibuja solo cuando use() contesta", r("  pintarTodo();\n  conectar();\n})();", "  conectar().then(pintarTodo);\n})();"), ["K14"]),
    ("S14", "botones de 30 px", r("min-height: 44px; padding: 0 20px;", "min-height: 30px; padding: 0 20px;"), ["K20"]),
    ("S15", "sin anillo de foco", r(":focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }", ":focus-visible { outline: none; }"), ["K21", "K32"]),
    ("S16", "no respeta reduced-motion", r("@media (prefers-reduced-motion: reduce) {", "@media print {"), ["K22"]),
    ("S17", "reintenta con cualquier error", r("if (CODIGOS_FIJOS.indexOf(codigo) < 0) {", "if (true) {"), ["K07"]),
    ("S18", "ignora user.can('data.write') = false", r("if (puede === false) { sinGuardar(); return; }", ""), ["K15"]),
    ("S19", "acepta cualquier letra que venga de respuestas/", r("var vale = typeof d.letra === 'string' && LETRA_OK.test(d.letra) && (!t || letrasDe(t).indexOf(d.letra) >= 0);", "var vale = typeof d.letra === 'string';"), ["K24"]),
    ("S20", "orden al revés dentro de la columna", r("function ordenar(a, b) { return (a.orden - b.orden)", "function ordenar(a, b) { return (b.orden - a.orden)"), ["K01", "K26"]),
    ("S21", "foto rota sin aviso", r("img.addEventListener('error', function () {", "img.addEventListener('xerror', function () {"), ["K12"]),
    ("S22", "con doctype y alert()", lambda h: "<!doctype html>" + reemplazar(h, "'use strict';", "'use strict'; if (false) { alert('x'); }"), ["K18"]),
    ("S23", "armar.py sin escapar «<»", None, ["K11", "K19"]),
    ("S24", "separador distinto en la copia", r("lineas.push(partes.join(' · '));", "lineas.push(partes.join(' - '));"), ["K05", "K23"]),
    ("S25", "«Te toca» cuenta todas, no las que faltan", r("var n = c === 'te-toca' ? lista.filter(function (t) { return !contestada(t); }).length : lista.length;", "var n = lista.length;"), ["K25", "K26"]),
    ("S26", "llama algo que no existe en db", r("async function leerRespuestas(db) {", "async function leerRespuestas(db) { try { db.leerTodo(); } catch (x) { /* a propósito */ }"), ["K02", "K10"]),
    ("S27", "la línea de arriba no avisa de la falla", r("else if (hayFallas()) { k = 'falla'; }", ""), ["K06"]),
    ("S28", "lo tocado antes de conectar se pierde", r("    e.sucio = true;\n    pintarTarjeta(e.id);\n    if (S.conn === 'ok')", "    e.sucio = (S.conn === 'ok');\n    pintarTarjeta(e.id);\n    if (S.conn === 'ok')"), ["K14"]),
    ("S29", "la base pisa lo tocado mientras conectaba", r("if (e.sucio) { return; }                       // tocó mientras conectaba: gana lo suyo", ""), ["K14"]),
    ("S30", "no sube lo que quedó sin subir", r("if (gana) { e.sucio = true; return; }", ""), ["K17"]),
    ("S31", "«Guardar nota» lanza un error", r("function guardarNota(id) {", "function guardarNota(id) { null.x;"), ["K04", "K10"]),
    ("S32", "lee las tarjetas una vez (sin onSnapshot)", r("db.collection('tarjetas').onSnapshot(function (snap) {", "db.collection('tarjetas').get().then(function (snap) {"), ["K27", "K28"]),
    ("S33", "se suscribe otra vez en cada pintado", r("  function pintarColumnas() {\n    enLote = true;", "  function pintarColumnas() {\n    if (S.db) { S.db.collection('tarjetas').onSnapshot(function () {}, function () {}); }\n    enLote = true;"), ["K27", "K10"]),
    ("S34", "las contestadas no bajan", varios(r("return !contestada(t) || fijas[t.id];", "return true;"), r("return contestada(t) && !fijas[t.id];", "return false;")), ["K26"]),
    ("S35", "la tarjeta salta apenas la contestás", r("if (!contestada(t)) { fijas[id] = true; }", "", veces=2), ["K26"]),
    ("S36", "acepta una columna inventada (la manda a «Te toca»)", r("var columna = (typeof d.columna === 'string' && COLUMNAS.indexOf(d.columna) >= 0) ? d.columna : '';", "var columna = COLUMNAS.indexOf(d.columna) >= 0 ? d.columna : 'te-toca';"), ["K29"]),
    ("S37", "enlace sin revisar", r("if (typeof v !== 'string' || v.length > 2048 || /[\\s\"'<>\\\\]/.test(v) || v.indexOf('https://') !== 0) { return ''; }", "if (typeof v === 'string') { return v; }"), ["K29"]),
    ("S38", "foto sin revisar el src", r("if (typeof v !== 'string' || v.length > 2048 || /[\\s\"'<>\\\\]/.test(v)) { return ''; }", "if (typeof v === 'string') { return v; }"), ["K29"]),
    ("S39", "sin base no se ve la copia", r("if (!db) { S.fuente = 'copia-sin'; pintarCabecera(); sinGuardar(); return; }", "if (!db) { T = []; S.fuente = 'vacia'; pintarColumnas(); pintarCabecera(); sinGuardar(); return; }"), ["K05", "K30"]),
    ("S40", "sin tope: la base que no contesta deja «Buscando…» para siempre", r("}, TOPE_BASE_MS);", "}, 9e9);"), ["K30"]),
    ("S41", "una entrega vacía de la caché borra la copia", r("if (!lista.length && snap.metadata && snap.metadata.fromCache && !deLaBase()) { return; }", ""), ["K30"]),
    ("S42", "base vacía sin explicación", r("$('sin-tarjetas').hidden = T.length > 0;", "$('sin-tarjetas').hidden = true;"), ["K30"]),
    ("S43", "la tira con ancho fijo (desborda a 320)", r(".tira { display: flex; gap: 2px;", ".tira { width: 600px; display: flex; gap: 2px;"), ["K31", "K08"]),
    ("S44", "las paradas sin caja propia (mueven la página)", r("overflow-x: auto; overscroll-behavior-x: contain;", "overflow-x: visible;"), ["K31", "K08"]),
    ("S45", "la caja no lleva a la parada de ahora", r("caja.scrollLeft = ancla ? Math.max(0, ancla.offsetLeft - 24) : 0;", "caja.scrollLeft = 0;"), ["K31"]),
    ("S46", "pestañas sin flechas", r("$('pestanas').addEventListener('keydown',", "$('pestanas').addEventListener('xkeydown',"), ["K32"]),
    ("S47", "no recuerda la pestaña", r("elegirPestana(c, false); guardarPestana(c); });", "elegirPestana(c, false); });"), ["K32"]),
    ("S48", "Diseño con el color de App", r('.tarjeta[data-chat="dis"] .chat { background: var(--apricot-soft); }', ""), ["K33"]),
    ("S49", "texto tenue de noche", r("--muted: #CFD2DC;", "--muted: #5A6275;", veces=2), ["K33", "K18"]),
    ("S50", "el choque no sale", r("$('choque').hidden = !choque;", "$('choque').hidden = true;"), ["K34", "K11"]),
    ("S51", "la copia no se ve mientras conecta", r("var T = COPIA.tarjetas;", "var T = [];"), ["K14", "K30"]),
    ("S52", "a 900 px las columnas siguen una debajo de otra", r(".columnas { grid-template-columns: repeat(4, minmax(0, 1fr)); align-items: start; }", ".columnas { align-items: start; }"), ["K25"]),
    ("S53", "la fecha en UTC, no en hora de Costa Rica", r("Date.parse(iso) - 6 * 3600 * 1000", "Date.parse(iso)"), ["K01", "K27"]),
    ("S54", "letras de la A a la Z", r("var LETRA_OK = /^[A-F]$/;", "var LETRA_OK = /^[A-Z]$/;"), ["K29", "K24"]),
    ("S55", "acepta tarjetas sin título", r("if (!chat || !columna || !titulo) { return null; }", "if (!chat || !columna) { return null; }"), ["K29"]),
    ("S56", "rehace todas las tarjetas en cada entrega (se pierde lo que escribís)", varios(r("if (viejo && viejo.firma === firma) { return viejo.art; }", ""), r("n.ta.value = viejo.ta.value;", "")), ["K28"]),
    ("S57", "Te toca no está primero al abrir", r("return COLUMNAS.indexOf(p) >= 0 ? p : 'te-toca';", "return COLUMNAS.indexOf(p) >= 0 ? p : 'hecho';"), ["K01", "K32"]),
    ("S58", "el camino dibuja igual los cuatro estados", r('.parada[data-estado="flexible"] .mk { border-style: dashed; }', ""), ["K31"]),
    ("S59", "sin tope de tiempo para el visor", r("return Promise.race([p, pausa(TOPE_MS).then(function () { throw { code: 'tope', message: 'sin respuesta' }; })]);", "return p;"), ["K35"]),
    ("S60", "si no pudo leer las respuestas, no sube lo pendiente", r("Object.keys(est).forEach(function (id) { var e = est[id]; if ((e.letra || e.nota) && !e.subido) { e.sucio = true; } });", ""), ["K35"]),
    ("S61", "las reglas de B1: la opción con texto largo sin espacios no se parte ni se acota", varios(r(".opt-linea { display: block; line-height: 1.35; overflow-wrap: break-word; word-break: break-word; }", ".opt-linea { display: block; line-height: 1.35; }"), r(".opciones { display: grid; gap: 12px; grid-template-columns: minmax(0, 1fr); }", ".opciones { display: grid; gap: 12px; }")), ["K36"]),
    ("S62", "versión y código no cortan palabras largas", r("font-variant-numeric: tabular-nums; overflow-wrap: break-word; word-break: break-word; }", "font-variant-numeric: tabular-nums; }"), ["K36"]),
    ("S63", "títulos, contexto, pregunta, porqué, pies y enlaces no cortan palabras largas", r("p, li, h1, h2, h3, figcaption, a { overflow-wrap: break-word; word-break: break-word; }", "p, li, h1, h2, h3, figcaption, a { }"), ["K36"]),
    ("S64", "recorte con expresión regular cuadrática (corto y limpiarNota)", varios(r("var t = v.trim();", "var t = v.replace(/^\\s+|\\s+$/g, '');"), r("return (typeof t === 'string' ? t : '').trim().slice(0, MAX_NOTA);", "return (typeof t === 'string' ? t : '').replace(/^\\s+|\\s+$/g, '').slice(0, MAX_NOTA);")), ["K37"]),
    ("S65", "user.can() sin tope de tiempo", r("puede = await conTope(user.can('data.write'));", "puede = await user.can('data.write');"), ["K38"]),
    ("S66", "armar --real no revisa los ejemplos", None, ["K19"]),
    ("S67", "la página no escribe el chat en la respuesta", r("titulo: titulo, chat: chat });", "titulo: titulo });"), ["K02", "K39"]),
    ("S68", "una respuesta de una tarjeta que ya no está sale sin chat", r("var chat = porId[e.id] ? porId[e.id].chat : e.chat;", "var chat = porId[e.id] ? porId[e.id].chat : '';"), ["K39"]),
    ("S69", "el chat no se guarda en la copia local", r("titulo: e.titulo, chat: e.chat, subido: e.subido };", "titulo: e.titulo, subido: e.subido };"), ["K39"]),
    ("S70", "la línea de «tarjetas que no se pudieron leer» no se muestra", r("aviso.hidden = nm < 1;", "aviso.hidden = true;"), ["K40"]),
]

# Sabotajes que no tocan la plantilla sino armar.py (fn = None): cada uno recibe el texto de armar.py.
SABOTAJES_ARMAR = {
    "S23": lambda fuente: reemplazar(fuente, 'texto_json = texto_json.replace("<", "\\\\u003c")\n    assert "</" not in texto_json and "<!--" not in texto_json', "pass"),
    "S66": lambda fuente: reemplazar(fuente, "    if real:\n        revisar_real(datos)\n", ""),
}


# --------------------------------------------------------------------------- ejecución
def ejecutar(R, prefijos=None):
    res = {}
    for cid, desc, fn in CASOS:
        if prefijos and not any(cid.startswith(x) for x in prefijos):
            continue
        R.reset()
        t0 = time.time()
        try:
            fn(R)
            res[cid] = (True, "", time.time() - t0)
        except BaseException as e:
            if isinstance(e, KeyboardInterrupt):
                raise
            txt = str(e).strip()
            if not txt:
                txt = "en: " + traceback.extract_tb(e.__traceback__)[-1].line
            res[cid] = (False, f"{type(e).__name__}: {' '.join(txt.splitlines()[:2])[:260]}", time.time() - t0)
        finally:
            R.cerrar_contextos()
    return res


def imprimir(res, titulo):
    print(f"\n== {titulo}", flush=True)
    for cid, (ok, msg, dt) in res.items():
        print(f"  {'PASA ' if ok else 'FALLA'} {cid} ({dt:.1f} s){'' if ok else '  -> ' + msg}", flush=True)


def capturas(R):
    destino = AQUI / "capturas"
    destino.mkdir(exist_ok=True)
    plan = [("390-claro", 390, "light"), ("390-oscuro", 390, "dark"), ("320-claro", 320, "light"), ("1000-claro", 1000, "light")]
    for nombre, ancho, esquema in plan:
        R.reset()
        sembrar(R, choque="Ejemplo · App y Diseño anotaron cosas distintas para la v7.61. Tablero lo aclara mañana.")
        R.db["respuestas/" + ID_PRUEBA] = doc_ejemplo("A", "", "2026-10-13T02:50:00.000Z", POR_ID[ID_PRUEBA]["titulo"])
        p = abrir(R, ancho=ancho, alto=844, esquema=esquema)
        boton(p, ID_GUARDAR, "A").click()
        esperar_guardada(p, ID_GUARDAR)
        nota(p, ID_GUARDAR).fill("La coma de miles me gusta.")
        cargar_fotos(p)
        p.page.screenshot(path=str(destino / f"{nombre}.png"), full_page=True)
        p.fin()
        R.cerrar_contextos()
    print("capturas en", destino)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--sabotajes", action="store_true")
    ap.add_argument("--sabotaje")
    ap.add_argument("--sin-capturas", action="store_true")
    a = ap.parse_args()
    index = RAIZ / "index.html"
    saboteadas = AQUI / "saboteadas"
    with sync_playwright() as pw:
        if a.sabotaje or a.sabotajes:
            lista = [s for s in SABOTAJES if not a.sabotaje or s[0] == a.sabotaje]
            cubiertos = {}
            for sid, desc, fn, casos in lista:
                carpeta = saboteadas / sid
                carpeta.mkdir(parents=True, exist_ok=True)
                plantilla = carpeta / "plantilla.html"
                armar_ruta = RAIZ / "armar.py"
                texto_plantilla = (RAIZ / "plantilla.html").read_text(encoding="utf-8")
                if fn is None:        # el que se sabotea es armar.py (S23: sin escapar «<»; S66: sin revisar --real)
                    fuente = (RAIZ / "armar.py").read_text(encoding="utf-8")
                    armar_ruta = carpeta / "armar.py"
                    armar_ruta.write_text(SABOTAJES_ARMAR[sid](fuente), encoding="utf-8")
                else:
                    texto_plantilla = fn(texto_plantilla)
                plantilla.write_text(texto_plantilla, encoding="utf-8")
                index_saboteado = carpeta / "index.html"
                cargar_armar(armar_ruta).armar(RAIZ / "tarjetas.json", plantilla, index_saboteado)
                publicar_saboteado = carpeta / "publicar.html"
                cargar_armar(armar_ruta).armar(RAIZ / "tarjetas-real.json", plantilla, publicar_saboteado, real=True)
                R = Corredor(pw, index_saboteado, armar_ruta, plantilla, publicar_saboteado)
                try:
                    res = ejecutar(R, casos)
                finally:
                    R.cerrar()
                imprimir(res, f"{sid} · {desc}")
                fallaron = [cid for cid, (ok, _, _) in res.items() if not ok]
                if not fallaron:
                    print(f"  ** {sid} NO HIZO FALLAR NINGÚN CASO", flush=True)
                for cid in fallaron:
                    cubiertos.setdefault(cid, []).append(sid)
            if a.sabotajes:
                print("\n== Qué casos se vieron fallar")
                sin_ver = []
                for cid, desc, fn in CASOS:
                    quien = cubiertos.get(cid, [])
                    print(f"  {cid}: {'falla con ' + ', '.join(quien) if quien else 'NUNCA SE VIO FALLAR'}")
                    if not quien:
                        sin_ver.append(cid)
                assert not sin_ver, f"casos que nunca se vieron fallar: {sin_ver}"
            return 0
        R = Corredor(pw, index)
        try:
            res = ejecutar(R, a.solo)
            imprimir(res, "index.html")
            if not a.solo and not a.sin_capturas:
                capturas(R)
        finally:
            R.cerrar()
        malos = [c for c, (ok, _, _) in res.items() if not ok]
        print(f"\n{len(res) - len(malos)} de {len(res)} casos pasan")
        return 1 if malos else 0


if __name__ == "__main__":
    sys.exit(main())
