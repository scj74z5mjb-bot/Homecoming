#!/usr/bin/env python3
"""Pruebas de «Tu turno en Homecoming» con Playwright y assert.

    python3 prueba/correr.py                 # todos los casos contra index.html
    python3 prueba/correr.py --solo C02      # un caso (prefijo del id)
    python3 prueba/correr.py --sabotajes     # cada caso tiene que FALLAR con alguna copia saboteada
    python3 prueba/correr.py --sabotaje S01  # la suite (los casos del sabotaje) contra una copia saboteada
    python3 prueba/correr.py --relleno       # fotos de relleno en vez de las de fotos/

Un solo navegador a la vez. Nada se publica, nada se toca fuera de esta carpeta.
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
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
CHROME = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"
FALSO_JS = (AQUI / "claude_falso.js").read_text(encoding="utf-8")
DATOS = json.loads((RAIZ / "datos.json").read_text(encoding="utf-8"))
QS = DATOS["preguntas"]
# Los casos de guardar usan una pregunta con opciones A y B y al menos dos fotos, y otra con la opción A.
# Por omisión: p2-reglas-montos y p0-prueba. Para otra tanda: TTH_ID_GUARDAR=... TTH_ID_PRUEBA=...
ID_GUARDAR = os.environ.get("TTH_ID_GUARDAR", "p2-reglas-montos")
ID_PRUEBA = os.environ.get("TTH_ID_PRUEBA", "p0-prueba")


def _precondiciones():
    por_id = {q["id"]: q for q in QS}
    for i in (ID_GUARDAR, ID_PRUEBA):
        if i not in por_id:
            sys.exit(f"datos.json no trae la pregunta «{i}». Poné TTH_ID_GUARDAR / TTH_ID_PRUEBA con ids que existan.")
    g, t = por_id[ID_GUARDAR], por_id[ID_PRUEBA]
    if [o["letra"] for o in g["opciones"]][:2] != ["A", "B"] or "A" not in [o["letra"] for o in t["opciones"]]:
        sys.exit(f"«{ID_GUARDAR}» tiene que tener las opciones A y B, y «{ID_PRUEBA}» la A: los casos las tocan por letra.")
    if len(g.get("fotos", [])) < 2 or not g.get("ejemplos"):
        sys.exit(f"«{ID_GUARDAR}» tiene que traer al menos 2 fotos y 1 ejemplo: los casos de fotos y de ejemplos la usan.")
    return g


Q_GUARDAR = _precondiciones()
LS_CLAVE = "tth.respuestas.v1"

SKELETON_ARRIBA = (
    '<!doctype html><html><head><meta charset=utf8>'
    '<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}'
    'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
    '</head><body>'
)
SKELETON_ABAJO = "</body></html>"

TXT_OK = "Tus respuestas se guardan aquí y Claude las lee. Cuando termines, escribí «listo» en el chat."
TXT_SIN = "Aquí no se pueden guardar tus respuestas. Contestá igual y, al final, tocá «Copiar mis respuestas»."
TXT_FALLA_TARJETA = "No se guardó. Al final, tocá «Copiar mis respuestas» y pegalas en el chat."
FRASE_MANUAL = "Tocá el texto, después «Seleccionar todo» y «Copiar»"


# --------------------------------------------------------------------------- servidor
class Estado:
    def __init__(self, index_ruta, relleno=False):
        self.paginas = {"/": SKELETON_ARRIBA + Path(index_ruta).read_text(encoding="utf-8") + SKELETON_ABAJO}
        self.db = {}
        self.rotas = set()
        self.relleno = relleno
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
            if u.path.startswith("/fotos/"):
                nombre = Path(u.path).name
                if nombre in est.rotas:
                    return self._enviar(404, "text/plain", "no hay")
                real = RAIZ / "fotos" / nombre
                relleno = AQUI / "relleno" / nombre
                f = relleno if (est.relleno or not real.exists()) else real
                if f.exists():
                    return self._enviar(200, "image/png", f.read_bytes())
                return self._enviar(404, "text/plain", "no hay")
            if u.path == "/__db/get":
                ruta = parse_qs(u.query).get("path", [""])[0]
                with est.lock:
                    existe = ruta in est.db
                    datos = json.loads(json.dumps(est.db[ruta])) if existe else None
                return self._enviar(200, "application/json", json.dumps({"exists": existe, "data": datos}))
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
    def __init__(self, pw, index_ruta, relleno=False, armar_ruta=None, plantilla_ruta=None):
        self.est = Estado(index_ruta, relleno)
        self.armar_ruta = armar_ruta or (RAIZ / "armar.py")
        self.plantilla_ruta = Path(plantilla_ruta or (RAIZ / "plantilla.html"))
        self.index_ruta = Path(index_ruta)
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


class P:
    """Una página abierta, con sus errores de consola."""

    def __init__(self, R, page, ctx):
        self.R, self.page, self.ctx = R, page, ctx
        self.errores = []
        self.permitir = []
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
          reducir=False, permitir=(), **cfg):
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
    page.goto(R.url(ruta))
    if esperar:
        esperar_listo(p, "sin" if modo in ("nulo", "sinclaude", "lectura") else "ok")
    return p


def esperar_listo(p, estado):
    p.page.wait_for_function(
        "e => { const n = document.getElementById('estado-guardado'); return n && n.dataset.estado === e; }", arg=estado)


def tarjeta(p, qid):
    return p.page.locator(f'article[data-id="{qid}"]')


def boton(p, qid, letra):
    return tarjeta(p, qid).locator(f'button.opcion-btn[data-letra="{letra}"]')


def nota(p, qid):
    return tarjeta(p, qid).locator("textarea")


def guardado(p, qid):
    return (tarjeta(p, qid).locator(".guardado").text_content() or "").strip()


def linea_estado(p):
    return (p.page.locator("#estado-guardado").text_content() or "").strip()


def esperar_guardada(p, qid):
    p.page.wait_for_function(
        "id => { const n = document.querySelector('article[data-id=\"' + id + '\"] .guardado'); return n && n.dataset.fase === 'ok'; }",
        arg=qid)


def esperar_fase(p, qid, fase):
    p.page.wait_for_function(
        "a => { const n = document.querySelector('article[data-id=\"' + a[0] + '\"] .guardado'); return n && n.dataset.fase === a[1]; }",
        arg=[qid, fase])


def presionado(p, qid, letra):
    return boton(p, qid, letra).get_attribute("aria-pressed")


def ls_leer(p):
    raw = p.page.evaluate(f"(() => {{ try {{ return localStorage.getItem('{LS_CLAVE}'); }} catch (e) {{ return null; }} }})()")
    return json.loads(raw) if raw else {}


def hoy():
    return datetime.now().strftime("%Y-%m-%d")


def doc_ejemplo(letra, nota="", fecha=None, titulo="x"):
    return {"letra": letra, "nota": nota, "fecha": fecha or datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.000Z"), "titulo": titulo}


# --------------------------------------------------------------------------- casos
CASOS = []


def caso(cid, descripcion):
    def deco(fn):
        CASOS.append((cid, descripcion, fn))
        return fn
    return deco


@caso("C01-estructura", "se ven las preguntas, opciones, ejemplos, fotos y listas de datos.json, en orden")
def c01(R):
    p = abrir(R)
    pg = p.page
    assert pg.locator("h1").text_content() == "Tu turno en Homecoming"
    assert (pg.locator("#actualizado").text_content()) == "Actualizado: " + DATOS["actualizado"]
    assert pg.locator("h2").all_text_contents() == [
        "En qué estoy", "Lo que sigue", "Lo que ya contestaste", "Preguntas para vos", "Tus respuestas"]
    assert pg.locator("#ahora").text_content() == DATOS["estado"]["ahora"]
    assert pg.evaluate("document.getElementById('sigue').tagName") == "OL", "«Lo que sigue» tiene que ser lista numerada"
    assert pg.locator("#sigue > li").all_text_contents() == DATOS["estado"]["sigue"]
    assert pg.locator("#decidido > li").all_text_contents() == DATOS["estado"]["decidido"]
    assert pg.locator("article.tarjeta").count() == len(QS)
    assert pg.locator("article.tarjeta").evaluate_all("els => els.map(e => e.dataset.id)") == [q["id"] for q in QS]
    for q in QS:
        t = tarjeta(p, q["id"])
        assert t.locator("h3").text_content() == q["titulo"]
        if q.get("contexto"):
            assert t.locator(".contexto").text_content() == q["contexto"]
        assert t.locator(".pregunta strong").text_content() == q["pregunta"]
        assert t.locator(".pregunta strong").evaluate("e => getComputedStyle(e).fontWeight") in ("700", "bold")
        assert t.locator("button.opcion-btn").count() == len(q["opciones"])
        assert t.locator(".opcion-btn .letra").all_text_contents() == [o["letra"] for o in q["opciones"]]
        assert t.locator(".opcion-btn .opt-linea").all_text_contents() == [o["texto"] for o in q["opciones"]]
        assert t.locator(".pill").count() == sum(1 for o in q["opciones"] if o.get("recomendada"))
        for o in q["opciones"]:
            if o.get("recomendada"):
                b = boton(p, q["id"], o["letra"])
                assert b.locator(".pill").text_content() == "Recomendada"
                assert t.locator(".porque").text_content() == o["porque"]
        assert t.locator(".porque").count() == sum(1 for o in q["opciones"] if o.get("recomendada") and o.get("porque"))
        ej = q.get("ejemplos", [])
        assert t.locator("li.ejemplo").count() == len(ej)
        for i, x in enumerate(ej):
            li = t.locator("li.ejemplo").nth(i)
            assert li.locator(".celda").nth(0).locator(".etq").text_content() == "Escribís"
            assert li.locator(".celda").nth(0).locator(".val").text_content() == x["escribis"]
            assert li.locator(".celda").nth(1).locator(".etq").text_content() == "Queda"
            assert li.locator(".celda").nth(1).locator(".val").text_content() == x["queda"]
            assert li.locator(".nota-ej").text_content() == x["nota"]
            # la nota va debajo de la fila
            a = li.locator(".par").bounding_box()
            b = li.locator(".nota-ej").bounding_box()
            assert b["y"] >= a["y"] + a["height"] - 1, "la nota tiene que ir debajo de la fila"
        fotos = q.get("fotos", [])
        assert t.locator("figure.foto").count() == len(fotos)
        for i, f in enumerate(fotos):
            fig = t.locator("figure.foto").nth(i)
            assert (fig.locator("img").get_attribute("src") or "") == f["src"]
            assert fig.locator("img").get_attribute("loading") == "lazy"
            assert fig.locator("figcaption").text_content() == f["pie"]
            assert fig.locator("img").evaluate("e => getComputedStyle(e).maxWidth") == "100%"
        assert t.locator("label").text_content() == "¿Algo más? (opcional)"
        assert t.locator("textarea").count() == 1
        assert t.locator("button", has_text="Guardar nota").count() == 1
    assert pg.locator("#copiar").text_content() == "Copiar mis respuestas"
    assert pg.locator("#copiar").is_visible()
    y_ult = pg.locator("article.tarjeta").last.bounding_box()
    y_cop = pg.locator("#copiar").bounding_box()
    assert y_cop["y"] > y_ult["y"] + y_ult["height"], "«Copiar mis respuestas» va al final"
    p.fin()


@caso("C02-tocar-letra-escribe", "tocar A escribe {letra:'A', nota, fecha, titulo} en respuestas/{id} y marca el botón")
def c02(R):
    p = abrir(R)
    assert linea_estado(p) == TXT_OK
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    d = R.db.get("respuestas/" + ID_GUARDAR)
    assert d is not None, "no se escribió el documento"
    assert d["letra"] == "A" and d["nota"] == "" and d["titulo"] == Q_GUARDAR["titulo"], d
    assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", d["fecha"]) and not isinstance(d["fecha"], int), d
    assert set(d) == {"letra", "nota", "fecha", "titulo"}, d
    assert presionado(p, ID_GUARDAR, "A") == "true" and presionado(p, ID_GUARDAR, "B") == "false"
    assert re.match(r"^Guardada · \d\d:\d\d$", guardado(p, ID_GUARDAR)), guardado(p, ID_GUARDAR)
    assert len(p.log()["intentos"]) == 1
    assert "respuestas/" + ID_PRUEBA not in R.db, "no debe escribir las otras preguntas"
    assert linea_estado(p) == TXT_OK
    p.fin()


@caso("C03-recarga-marca-letra", "al recargar la A sale marcada, venga de la base (otro teléfono) y sin escribir de nuevo")
def c03(R):
    p = abrir(R)
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    p.page.reload()
    esperar_listo(p, "ok")
    assert presionado(p, ID_GUARDAR, "A") == "true"
    assert re.match(r"^Guardada · \d\d:\d\d$", guardado(p, ID_GUARDAR))
    assert len(p.log()["intentos"]) == 0, "recargar no debe escribir si nada cambió"
    # otro teléfono: contexto nuevo, sin copia local
    q = abrir(R)
    assert presionado(q, ID_GUARDAR, "A") == "true", "la letra tiene que venir de la base"
    assert ls_leer(q).get(ID_GUARDAR, {}).get("letra") == "A", "al leerla, queda copia local"
    p.fin(); q.fin()


@caso("C04-nota-se-guarda", "«Guardar nota» guarda la nota (con o sin letra) y vuelve al recargar")
def c04(R):
    p = abrir(R)
    texto = "Me gusta, pero la nota 4 me confunde."
    nota(p, ID_GUARDAR).fill(texto)
    assert "todavía no está guardada" in guardado(p, ID_GUARDAR)
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["nota"] == texto and d["letra"] == "", d
    boton(p, ID_GUARDAR, "B").click()
    p.page.wait_for_function("() => document.querySelector('article[data-id=\"p2-reglas-montos\"] button[data-letra=\"B\"]').getAttribute('aria-pressed') === 'true'")
    esperar_guardada(p, ID_GUARDAR)
    d = R.db["respuestas/" + ID_GUARDAR]
    assert d["letra"] == "B" and d["nota"] == texto, d
    q = abrir(R)
    assert nota(q, ID_GUARDAR).input_value() == texto
    assert presionado(q, ID_GUARDAR, "B") == "true"
    # un clic en «Guardar nota» sin nada que guardar avisa
    r = abrir(R, ctx=None)
    tarjeta(r, ID_PRUEBA).get_by_role("button", name="Guardar nota").click()
    assert guardado(r, ID_PRUEBA) == "No hay nada que guardar."
    assert "respuestas/" + ID_PRUEBA not in R.db
    p.fin(); q.fin(); r.fin()


@caso("C05-nulo-aviso-y-copia", "con use()=null (o sin window.claude) sale el aviso y «Copiar mis respuestas» trae la respuesta")
def c05(R):
    for modo in ("nulo", "sinclaude"):
        p = abrir(R, modo=modo)
        assert linea_estado(p) == TXT_SIN, linea_estado(p)
        assert p.page.locator("#estado-guardado").get_attribute("data-estado") == "sin"
        assert "resaltado" in (p.page.locator("#copiar").get_attribute("class") or "")
        boton(p, ID_GUARDAR, "A").click()
        assert guardado(p, ID_GUARDAR) == TXT_FALLA_TARJETA, guardado(p, ID_GUARDAR)
        # nota con saltos de línea y espacios: sale en una sola línea
        nota(p, ID_GUARDAR).fill("  una   nota\ncon dos líneas ")
        p.page.locator("#copiar").click()
        p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
        assert (p.page.locator("#msg-copiar").text_content() or "") == "Copiado. Pegalo en el chat."
        texto = p.log()["portapapeles"][-1]["texto"]
        lineas = texto.split("\n")
        assert len(lineas) == 1, "una línea por pregunta contestada"
        m = re.match(r"^Tu turno en Homecoming \((\d{4}-\d{2}-\d{2})\) · " + ID_GUARDAR + r" · A · una nota con dos líneas$", lineas[0])
        assert m, lineas[0]
        assert m.group(1) in (hoy(),), m.group(1)
        # solo nota, sin letra, en otra pregunta
        nota(p, ID_PRUEBA).fill("solo nota")
        p.page.locator("#copiar").click()
        p.page.wait_for_function("() => true")
        texto = p.log()["portapapeles"][-1]["texto"].split("\n")
        assert len(texto) == 2 and texto[0].endswith(f"{ID_PRUEBA} · sin letra · solo nota"), texto
        p.fin()
    # nada contestado: no copia
    p = abrir(R, modo="nulo")
    p.page.locator("#copiar").click()
    assert "Todavía no contestaste nada" in (p.page.locator("#msg-copiar").text_content() or "")
    assert p.log()["portapapeles"] == []
    p.fin()


@caso("C06-falla-tarjeta-y-copia-local", "si la escritura rechaza: aviso en la tarjeta y arriba, copia local intacta, un solo reintento")
def c06(R):
    p = abrir(R, modo="falla")
    boton(p, ID_GUARDAR, "A").click()
    esperar_fase(p, ID_GUARDAR, "falla")
    assert guardado(p, ID_GUARDAR) == TXT_FALLA_TARJETA
    assert p.page.locator("#estado-guardado").get_attribute("data-estado") == "falla"
    assert "Algo no se guardó" in linea_estado(p) and linea_estado(p) != TXT_OK
    assert "resaltado" in (p.page.locator("#copiar").get_attribute("class") or "")
    lg = p.log()
    assert len(lg["intentos"]) == 2, f"unavailable se reintenta una vez: {len(lg['intentos'])}"
    assert lg["escrituras"] == [] and R.db == {}
    guardada = ls_leer(p).get(ID_GUARDAR)
    assert guardada and guardada["letra"] == "A" and guardada["subido"] is False, guardada
    assert presionado(p, ID_GUARDAR, "A") == "true"
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    assert f" · {ID_GUARDAR} · A" in p.log()["portapapeles"][-1]["texto"]
    p.fin()


@caso("C07-sin-reintento-si-no-sirve", "un rechazo que no es «unavailable» (quota_exceeded) no se reintenta")
def c07(R):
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
        if (r.width === 0 || r.height === 0 || e.closest('[hidden]')) return;
        if (r.left < 15.5 || r.right > w - 15.5) malos.push(e.tagName + '.' + e.className + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
      });
      const pg = document.getElementById('pagina').getBoundingClientRect();
      return { w, sw: document.documentElement.scrollWidth, bw: document.body.scrollWidth, malos: malos.slice(0, 6), izq: pg.left, der: w - pg.right };
    }""")
    assert r["sw"] <= r["w"] and r["bw"] <= r["w"], f"desplazamiento horizontal a {ancho}: {r}"
    assert not r["malos"], f"fuera del margen de 16 px a {ancho}: {r['malos']}"
    assert abs(r["izq"] - 16) < 0.6 and abs(r["der"] - 16) < 0.6 or r["w"] > 700, r
    return r


def cargar_fotos(p):
    p.page.evaluate("""async () => {
      for (const y of [0, 800, 1600, 2400, 3200, 4000, 4800, 99999]) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 80)); }
      await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
      window.scrollTo(0, 0);
    }""")


@caso("C08-sin-desborde", "a 320 y 390 px no hay desplazamiento horizontal, margen de 16 px, ejemplos apilados, fotos dentro")
def c08(R):
    for ancho in (320, 390):
        p = abrir(R, ancho=ancho, alto=700, portapapeles="rechaza")
        boton(p, ID_GUARDAR, "A").click()
        esperar_guardada(p, ID_GUARDAR)
        nota(p, ID_GUARDAR).fill("x" * 120 + " " + "y" * 90 + " texto normal para estresar el ancho")
        cargar_fotos(p)
        medir_desborde(p, ancho)
        # la foto sí cargó y cabe
        info = p.page.evaluate("""() => [...document.images].map(i => [i.naturalWidth, Math.round(i.getBoundingClientRect().width), Math.round(i.parentElement.getBoundingClientRect().width)])""")
        assert info and all(nw > 0 and w <= pw + 1 for nw, w, pw in info), info
        # los ejemplos se apilan: «Queda» queda debajo de «Escribís», sin tabla ancha
        c = p.page.evaluate("""() => { const l = document.querySelectorAll('li.ejemplo'); const a = l[Math.min(4, l.length - 1)].querySelectorAll('.celda'); const r0 = a[0].getBoundingClientRect(), r1 = a[1].getBoundingClientRect(); return [r0.left, r0.top, r1.left, r1.top]; }""")
        assert abs(c[0] - c[2]) < 1 and c[3] > c[1], f"a {ancho} px los ejemplos tienen que apilarse: {c}"
        assert p.page.locator("table").count() == 0
        # con el respaldo manual abierto tampoco desborda
        p.page.locator("#copiar").click()
        p.page.wait_for_selector("#respaldo:not([hidden])")
        medir_desborde(p, ancho)
        p.fin()
    # en ancho de escritorio, en cambio, van lado a lado
    p = abrir(R, ancho=700, alto=700)
    c = p.page.evaluate("""() => { const a = document.querySelectorAll('li.ejemplo')[0].querySelectorAll('.celda'); const r0 = a[0].getBoundingClientRect(), r1 = a[1].getBoundingClientRect(); return [r0.top, r1.top, r0.left, r1.left]; }""")
    assert abs(c[0] - c[1]) < 2 and c[3] > c[2], c
    p.fin()


@caso("C09-tema-claro-oscuro", "el fondo del body cambia entre claro y oscuro, también con data-theme")
def c09(R):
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
    # el interruptor del visor gana sobre el sistema en las dos direcciones
    for esquema, forzado, bg in (("light", "dark", "rgb(32, 37, 50)"), ("dark", "light", "rgb(246, 241, 231)")):
        p = abrir(R, esquema=esquema)
        p.page.evaluate(f"document.documentElement.setAttribute('data-theme', '{forzado}')")
        assert p.page.evaluate("getComputedStyle(document.body).backgroundColor") == bg, (esquema, forzado)
        p.fin()


@caso("C10-consola-limpia", "un recorrido completo no deja errores de consola ni llamadas fuera del contrato")
def c10(R):
    p = abrir(R)
    for l in ("A", "B", "A"):
        boton(p, ID_GUARDAR, l).click()
        esperar_guardada(p, ID_GUARDAR)
    boton(p, ID_PRUEBA, "A").click()
    esperar_guardada(p, ID_PRUEBA)
    nota(p, ID_GUARDAR).fill("probando")
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    esperar_guardada(p, ID_GUARDAR)
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    p.page.reload()
    esperar_listo(p, "ok")
    cargar_fotos(p)
    p.fin()


def datos_con_ataque():
    """datos.json con HTML en cada texto, para ver que nada se ejecuta."""
    mal = lambda s: f'<img src=x onerror="window.__xss=1">{s}</script><script>window.__xss=2</script><!--'
    d = json.loads(json.dumps(DATOS))
    d["actualizado"] = mal(d["actualizado"])
    d["estado"]["ahora"] = mal("ahora")
    d["estado"]["sigue"] = [mal("sigue " + str(i)) for i in range(2)]
    d["estado"]["decidido"] = [mal("decidido")]
    for q in d["preguntas"]:
        for k in ("titulo", "contexto", "pregunta"):
            if k in q:
                q[k] = mal(q[k])
        for o in q["opciones"]:
            o["texto"] = mal(o["texto"])
            if "porque" in o:
                o["porque"] = mal(o["porque"])
        for e in q.get("ejemplos", []):
            for k in ("escribis", "queda", "nota"):
                e[k] = mal(e[k])
        for f in q.get("fotos", []):
            f["pie"] = mal(f["pie"])
    return d


def cargar_armar(ruta):
    spec = importlib.util.spec_from_file_location("armar_" + str(abs(hash(str(ruta)))), ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@caso("C11-datos-como-texto", "un <img onerror> y un </script> en datos.json salen como texto, no como HTML")
def c11(R):
    ataque = datos_con_ataque()
    destino = AQUI / "xss"
    destino.mkdir(exist_ok=True)
    (destino / "datos.json").write_text(json.dumps(ataque, ensure_ascii=False), encoding="utf-8")
    m = cargar_armar(R.armar_ruta)
    m.armar(destino / "datos.json", R.plantilla_ruta, destino / "index.html")
    R.est.paginas["/xss"] = SKELETON_ARRIBA + (destino / "index.html").read_text(encoding="utf-8") + SKELETON_ABAJO
    p = abrir(R, ruta="/xss", permitir=["Failed to load resource"])
    pg = p.page
    pg.wait_for_timeout(300)
    assert pg.evaluate("typeof window.__xss") == "undefined", "se ejecutó código que venía en datos.json"
    assert pg.evaluate("document.querySelectorAll('img[src=\"x\"]').length") == 0
    assert pg.evaluate("document.querySelectorAll('script').length") == 2, "aparecieron <script> de más"
    assert '<img src=x onerror="window.__xss=1">' in (tarjeta(p, ID_GUARDAR).locator("h3").text_content() or "")
    assert '<img src=x onerror="window.__xss=1">' in (pg.locator("#ahora").text_content() or "")
    assert '<img src=x onerror="window.__xss=1">' in (pg.locator("#actualizado").text_content() or "")
    assert '<img src=x onerror="window.__xss=1">' in (tarjeta(p, ID_GUARDAR).locator(".nota-ej").first.text_content() or "")
    n_fotos = sum(len(q.get("fotos", [])) for q in QS)
    assert pg.evaluate("document.images.length") == n_fotos, "aparecieron <img> que no son las fotos"
    assert pg.evaluate("document.querySelectorAll('.tarjeta b, .tarjeta i, .tarjeta a, .tarjeta svg').length") == 0
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    assert pg.evaluate("typeof window.__xss") == "undefined"
    assert R.db["respuestas/" + ID_GUARDAR]["titulo"].startswith("<img src=x")   # se guarda como texto
    p.fin()


@caso("C12-foto-que-no-carga", "si una foto no carga se ve el pie y un aviso corto, no un ícono roto")
def c12(R):
    rota = Path(Q_GUARDAR["fotos"][1]["src"]).name
    R.est.rotas.add(rota)
    p = abrir(R, permitir=["Failed to load resource"])
    cargar_fotos(p)
    figs = tarjeta(p, ID_GUARDAR).locator("figure.foto")
    f = figs.nth(1)
    assert f.locator("img").evaluate("e => getComputedStyle(e).display") == "none", "la imagen rota sigue visible"
    av = f.locator(".aviso-foto")
    assert av.count() == 1 and av.is_visible() and len(av.text_content()) < 80, av.text_content()
    assert f.locator("figcaption").is_visible() and f.locator("figcaption").text_content() == Q_GUARDAR["fotos"][1]["pie"]
    for i in (0, 2):
        assert figs.nth(i).locator("img").evaluate("e => e.naturalWidth") > 0
        assert figs.nth(i).locator(".aviso-foto").count() == 0
    visibles_rotas = p.page.evaluate("[...document.images].filter(i => i.complete && i.naturalWidth === 0 && getComputedStyle(i).display !== 'none').length")
    assert visibles_rotas == 0
    p.fin()


@caso("C13-escrituras-ordenadas", "una escritura a la vez por documento y solo si algo cambió")
def c13(R):
    p = abrir(R)
    # tres toques en el mismo instante: A, B, A
    p.page.evaluate("""() => { const q = id => document.querySelector('article[data-id="' + id + '"]');
      const b = l => q('p2-reglas-montos').querySelector('button[data-letra="' + l + '"]');
      b('A').click(); b('B').click(); b('A').click(); }""")
    esperar_guardada(p, ID_GUARDAR)
    p.page.wait_for_timeout(250)
    lg = p.log()
    assert lg["violaciones"] == [], lg["violaciones"]
    assert len(lg["intentos"]) == 1 and lg["intentos"][0]["data"]["letra"] == "A", [i["data"]["letra"] for i in lg["intentos"]]
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A"
    # tocar la misma letra otra vez, o «Guardar nota» sin cambios, no escribe
    boton(p, ID_GUARDAR, "A").click()
    tarjeta(p, ID_GUARDAR).get_by_role("button", name="Guardar nota").click()
    p.page.wait_for_timeout(250)
    assert len(p.log()["intentos"]) == 1, f"escribió sin que cambiara nada: {len(p.log()['intentos'])}"
    # cambiar de verdad sí escribe, una vez
    boton(p, ID_GUARDAR, "B").click()
    p.page.wait_for_function("() => window.__fake.log.escrituras.length === 2")
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "B"
    assert p.log()["violaciones"] == []
    p.fin()


@caso("C14-dibuja-antes-de-conectar", "la página se ve con «Conectando…» antes de que use() conteste, y lo tocado entretanto se guarda")
def c14(R):
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "de otro teléfono", "2099-01-01T10:00:00.000Z")
    R.db["respuestas/" + ID_PRUEBA] = doc_ejemplo("A", "hola", "2026-10-11T15:30:00.000Z")
    p = abrir(R, modo="lento", esperar=False)
    p.page.wait_for_selector("article.tarjeta")
    assert linea_estado(p) == "Conectando…"
    assert p.page.locator("article.tarjeta").count() == len(QS)
    assert p.page.locator("button.opcion-btn").count() == sum(len(q["opciones"]) for q in QS)
    assert p.page.locator("#copiar").is_visible()
    boton(p, ID_GUARDAR, "A").click()
    assert guardado(p, ID_GUARDAR) == "Guardando…", guardado(p, ID_GUARDAR)
    assert p.log()["intentos"] == [] and p.log()["lecturas"] == []
    p.page.evaluate("window.__fake.soltar()")
    esperar_listo(p, "ok")
    esperar_guardada(p, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A", "lo que tocó mientras conectaba tiene que ganarle a la base"
    assert presionado(p, ID_GUARDAR, "A") == "true"
    # lo que ya había en la base sale marcado, sin escribirlo de nuevo
    assert presionado(p, ID_PRUEBA, "A") == "true" and nota(p, ID_PRUEBA).input_value() == "hola"
    assert re.match(r"^Guardada · \d\d:\d\d$", guardado(p, ID_PRUEBA))
    assert [i["path"] for i in p.log()["intentos"]] == ["respuestas/" + ID_GUARDAR]
    p.fin()


@caso("C15-sin-permiso-de-escribir", "user.can('data.write') = false: no intenta escribir; = null: sigue guardando")
def c15(R):
    p = abrir(R, modo="lectura")
    assert linea_estado(p) == TXT_SIN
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


@caso("C16-sin-localstorage", "si localStorage lanza SecurityError la página funciona igual (guardando y copiando)")
def c16(R):
    p = abrir(R, ls="lanza")
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A"
    p.fin()
    q = abrir(R, modo="nulo", ls="lanza")
    boton(q, ID_GUARDAR, "B").click()
    q.page.locator("#copiar").click()
    q.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    assert f" · {ID_GUARDAR} · B" in q.log()["portapapeles"][-1]["texto"]
    q.fin()


@caso("C17-sube-lo-que-quedo-sin-subir", "lo que no llegó a la base se sube al volver a abrir; si la base tiene algo más nuevo, gana la base")
def c17(R):
    # 1. contestó sin que db funcionara; después abre con db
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
    # 2. la base tiene algo más nuevo que la copia sin subir: gana la base
    R.reset()
    p2 = abrir(R, modo="nulo")
    boton(p2, ID_GUARDAR, "A").click()
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "de la base", "2099-01-01T00:00:00.000Z")
    q2 = abrir(R, modo="ok", ctx=p2.ctx)
    esperar_listo(q2, "ok")
    assert presionado(q2, ID_GUARDAR, "B") == "true" and nota(q2, ID_GUARDAR).input_value() == "de la base"
    assert q2.log()["intentos"] == []
    # 3. la base tiene algo más viejo: gana lo que estaba sin subir
    R.reset()
    p3 = abrir(R, modo="nulo")
    boton(p3, ID_GUARDAR, "A").click()
    R.db["respuestas/" + ID_GUARDAR] = doc_ejemplo("B", "vieja", "2020-01-01T00:00:00.000Z")
    q3 = abrir(R, modo="ok", ctx=p3.ctx)
    esperar_guardada(q3, ID_GUARDAR)
    assert R.db["respuestas/" + ID_GUARDAR]["letra"] == "A"
    assert presionado(q3, ID_GUARDAR, "A") == "true"
    for x in (p, q, p2, q2, p3, q3):
        x.fin()


def leer_css(html):
    css = re.search(r"<style>(.*?)</style>", html, re.S).group(1)
    return css


def limites(css, inicio):
    """(desde, hasta, contenido) del bloque que empieza con `inicio`, con llaves anidadas."""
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


@caso("C18-contrato-del-visor", "sin doctype/html/head/body, título primero, menos de 60 KB, sin alert/innerHTML/librerías, tokens claro/oscuro")
def c18(R):
    html = R.index_ruta.read_text(encoding="utf-8")
    assert len(html.encode("utf-8")) < 60 * 1024, len(html.encode("utf-8"))
    assert html.startswith("<title>Tu turno en Homecoming</title>\n<style>"), html[:80]
    for prohibido in (r"<!doctype", r"<html[\s>]", r"<head[\s>]", r"<body[\s>]"):
        assert not re.search(prohibido, html, re.I), prohibido
    assert not re.search(r"\b(alert|confirm|prompt)\s*\(", html)
    assert not re.search(r"innerHTML|outerHTML|insertAdjacentHTML|document\.write", html)
    assert not re.search(r"(src|href)\s*=\s*[\"']?(https?:)?//", html), "recurso externo"
    assert not re.search(r"@import|url\(", html)
    assert "(?<" not in html and not re.search(r"[A-Za-z_\])]\?\.[A-Za-z_\[(]", html) and "??" not in html
    assert "__fake" not in html and "__CFG" not in html
    assert re.search(r"<script type=\"application/json\" id=\"datos\">", html)
    # los datos incrustados son exactamente datos.json y no traen «</»
    m = re.search(r'<script type="application/json" id="datos">(.*?)</script>', html, re.S)
    assert "</" not in m.group(1) and "<!--" not in m.group(1)
    assert json.loads(m.group(1)) == DATOS
    css = leer_css(html)
    claro = variables(bloque(css, ":root {"))
    oscuro_media = variables(bloque(css, ":root:not([data-theme=\"light\"])"))
    oscuro_attr = variables(bloque(css, ":root[data-theme=\"dark\"]"))
    assert "@media (prefers-color-scheme: dark)" in css
    esperado_claro = {"--ink": "#F6F1E7", "--card": "#FBF8F1", "--text": "#252B3A", "--muted": "#53596A", "--accent": "#304DB5",
                      "--accent-soft": "#DBE5F1", "--apricot": "#F1B38C", "--on-apricot": "#252B3A", "--hair": "#D3CEC4", "--red": "#B3261E"}
    esperado_oscuro = {"--ink": "#202532", "--card": "#272E3D", "--text": "#F6F1E7", "--muted": "#CFD2DC", "--accent": "#B5C6FF",
                       "--accent-soft": "#343F60", "--apricot": "#F1B38C", "--on-apricot": "#252B3A", "--hair": "#424C60", "--red": "#F08A82"}
    for k, v in esperado_claro.items():
        assert claro[k] == v, (k, claro.get(k))
    for k, v in esperado_oscuro.items():
        assert oscuro_media[k] == v and oscuro_attr[k] == v, (k, oscuro_media.get(k), oscuro_attr.get(k))
    assert oscuro_media == oscuro_attr, "los dos bloques oscuros tienen que ser iguales"
    assert set(oscuro_media) <= set(claro), "todo token tiene su primera definición en :root"
    assert re.search(r"color-scheme:\s*dark", bloque(css, ":root:not([data-theme=\"light\"])") + bloque(css, ":root[data-theme=\"dark\"]"))
    resto = css
    for ini in (":root {", ":root:not([data-theme=\"light\"])", ":root[data-theme=\"dark\"]"):
        desde, hasta, _ = limites(resto, ini)
        resto = resto[:desde] + resto[hasta:]
    resto = re.sub(r"/\*.*?\*/", "", resto, flags=re.S)
    assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", resto), "colores sueltos fuera de los tokens"
    assert re.search(r"body\s*\{[^}]*background:\s*var\(--ink\)", css)
    assert "prefers-reduced-motion: reduce" in css
    assert "system-ui, -apple-system, \"Segoe UI\", sans-serif" in css
    # el script de datos antecede a su uso y localStorage solo se toca dentro de try
    for m in re.finditer(r"localStorage", html):
        antes = html[max(0, m.start() - 260):m.start()]
        assert "try {" in antes, antes


@caso("C19-armar", "armar.py escapa «<», es repetible y rechaza datos mal armados")
def c19(R):
    m = cargar_armar(R.armar_ruta)
    tmp = AQUI / "xss"
    tmp.mkdir(exist_ok=True)
    d = json.loads(json.dumps(DATOS))
    d["estado"]["ahora"] = "texto </script><script>window.__xss=3</script> y <!-- comentario"
    (tmp / "d2.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    h1 = m.armar(tmp / "d2.json", R.plantilla_ruta, tmp / "i2.html")
    h2 = m.armar(tmp / "d2.json", R.plantilla_ruta, tmp / "i2b.html")
    assert h1 == h2, "armar no es repetible"
    bloque_json = re.search(r'<script type="application/json" id="datos">(.*?)</script>', h1, re.S).group(1)
    assert "</" not in bloque_json and "<!--" not in bloque_json
    assert json.loads(bloque_json) == d
    assert h1.count("<script") == 2
    # index.html está armado con la plantilla y los datos de hoy
    al_dia = m.armar(RAIZ / "datos.json", R.plantilla_ruta, tmp / "al_dia.html")
    assert al_dia == R.index_ruta.read_text(encoding="utf-8"), "index.html no está al día: corré python3 armar.py"
    # lo malo no entra
    malo = json.loads(json.dumps(DATOS))
    malo["preguntas"][0]["id"] = "con espacio"
    (tmp / "malo.json").write_text(json.dumps(malo), encoding="utf-8")
    try:
        m.armar(tmp / "malo.json", R.plantilla_ruta, tmp / "malo.html")
    except SystemExit as e:
        assert "no sirve" in str(e)
    else:
        raise AssertionError("armar aceptó un id con espacio")


def altura_minima(p, ancho):
    r = p.page.evaluate("""() => [...document.querySelectorAll('button, textarea')].filter(e => !e.closest('[hidden]')).map(e => { const r = e.getBoundingClientRect(); return [e.tagName + '.' + e.className, Math.round(r.height * 10) / 10, Math.round(r.width * 10) / 10]; })""")
    malos = [x for x in r if x[1] < 43.9 or x[2] < 43.9]
    assert r and not malos, f"botones o campos de menos de 44 px a {ancho}: {malos}"


@caso("C20-botones-44", "todo botón y campo mide 44 px o más, a 320 y 390")
def c20(R):
    for ancho in (320, 390):
        p = abrir(R, ancho=ancho, portapapeles="rechaza")
        altura_minima(p, ancho)
        boton(p, ID_GUARDAR, "A").click()
        p.page.locator("#copiar").click()
        p.page.wait_for_selector("#respaldo:not([hidden])")
        altura_minima(p, ancho)
        p.fin()


@caso("C21-foco-visible", "con teclado, cada parada tiene un anillo de foco visible")
def c21(R):
    p = abrir(R)
    paradas = []
    for _ in range(8):
        p.page.keyboard.press("Tab")
        paradas.append(p.page.evaluate("""() => { const e = document.activeElement; const c = getComputedStyle(e);
          return { tag: e.tagName, clase: e.className, visible: e.matches(':focus-visible'), estilo: c.outlineStyle, ancho: parseFloat(c.outlineWidth) }; }"""))
    tags = [x["tag"] for x in paradas]
    assert tags.count("BUTTON") >= 6 and "TEXTAREA" in tags, tags
    for x in paradas:
        assert x["visible"] and x["estilo"] != "none" and x["ancho"] >= 2, x
    p.fin()


@caso("C22-reducir-movimiento", "con prefers-reduced-motion: reduce no hay transiciones")
def c22(R):
    js = "() => [...document.querySelectorAll('.opcion-btn, .btn, textarea, .letra')].map(e => getComputedStyle(e).transitionDuration)"
    normal = abrir(R)
    d1 = normal.page.evaluate(js)
    assert any(x != "0s" for x in d1), f"sin la preferencia debería haber transiciones: {d1}"
    normal.fin()
    p = abrir(R, reducir=True)
    d2 = p.page.evaluate(js)
    assert d2 and all(x == "0s" for x in d2), d2
    p.fin()


@caso("C23-copiar-y-respaldo-manual", "la copia se pide dentro del clic; si rechaza (o no hay portapapeles) sale el texto seleccionado")
def c23(R):
    # bien
    p = abrir(R)
    boton(p, ID_GUARDAR, "A").click()
    esperar_guardada(p, ID_GUARDAR)
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    lg = p.log()["portapapeles"]
    assert len(lg) == 1 and lg[0]["enClic"] is True, "writeText se llamó fuera de la tarea del clic"
    assert p.page.locator("#msg-copiar").text_content() == "Copiado. Pegalo en el chat."
    assert p.page.locator("#respaldo").is_hidden()
    p.fin()
    # rechaza o no existe
    for cb in ("rechaza", "ausente"):
        q = abrir(R, portapapeles=cb)
        boton(q, ID_GUARDAR, "A").click()
        esperar_guardada(q, ID_GUARDAR)
        q.page.locator("#copiar").click()
        q.page.wait_for_selector("#respaldo:not([hidden])")
        assert FRASE_MANUAL in (q.page.locator("#respaldo").text_content() or "")
        r = q.page.evaluate("""() => { const t = document.getElementById('respaldo-texto'); return { v: t.value, a: t.selectionStart, b: t.selectionEnd, foco: document.activeElement === t, ro: t.readOnly, msg: document.getElementById('msg-copiar').textContent }; }""")
        assert r["v"].split("\n")[0].endswith(f"{ID_GUARDAR} · A"), r
        assert r["a"] == 0 and r["b"] == len(r["v"]), "el texto tiene que quedar seleccionado"
        assert r["foco"] and r["msg"] == "", r
        q.fin()


@caso("C24-lo-de-la-base-no-es-confiable", "letras raras, notas largas, fechas rotas y HTML que vengan de la base no se ejecutan ni se aceptan")
def c24(R):
    R.db["respuestas/" + ID_GUARDAR] = {"letra": '<img src=x onerror="window.__xss=1">', "nota": '<img src=x onerror="window.__xss=2">',
                                         "fecha": "no es una fecha", "titulo": 5, "extra": [1, 2]}
    R.db["respuestas/" + ID_PRUEBA] = {"letra": 7, "nota": "y" * 100000, "fecha": "2026-10-11T15:30:00.000Z"}
    p = abrir(R)
    p.page.wait_for_timeout(200)
    assert p.page.evaluate("typeof window.__xss") == "undefined"
    assert p.page.evaluate("document.querySelectorAll('img[src=\"x\"]').length") == 0
    assert presionado(p, ID_GUARDAR, "A") == "false" and presionado(p, ID_GUARDAR, "B") == "false", "una letra inventada no marca nada"
    assert nota(p, ID_GUARDAR).input_value() == '<img src=x onerror="window.__xss=2">'
    assert len(nota(p, ID_PRUEBA).input_value()) <= 2000
    p.page.locator("#copiar").click()
    p.page.wait_for_function("() => document.getElementById('msg-copiar').textContent.length > 0")
    texto = p.log()["portapapeles"][-1]["texto"]
    assert f"{ID_GUARDAR} · sin letra · <img src=x onerror=" in texto, texto
    assert "window.__xss=1" not in texto, "la letra inventada no puede llegar al texto"
    assert p.log()["intentos"] == [], "leer datos raros no es motivo para escribir"
    p.fin()


@caso("C25-contador", "«Contestaste X de Y» cuenta las preguntas de datos.json")
def c25(R):
    p = abrir(R)
    n = len(QS)
    assert p.page.locator("#avance").text_content() == f"Contestaste 0 de {n}"
    boton(p, ID_GUARDAR, "A").click()
    assert p.page.locator("#avance").text_content() == f"Contestaste 1 de {n}"
    boton(p, ID_PRUEBA, "A").click()
    assert p.page.locator("#avance").text_content() == f"Contestaste 2 de {n}"
    p.fin()


# --------------------------------------------------------------------------- sabotajes
def reemplazar(html, viejo, nuevo, veces=1):
    assert html.count(viejo) == veces, f"el texto a saboteado aparece {html.count(viejo)} veces (esperaba {veces}): {viejo[:70]!r}"
    return html.replace(viejo, nuevo)


def s_no_escribe(h):
    return reemplazar(h, "await escribirDoc(ref, { letra: snap.letra, nota: snap.nota, fecha: snap.fecha, titulo: e.q.titulo });", "await Promise.resolve();")


def s_innerhtml(h):
    return reemplazar(h, "{ n.textContent = texto; }", "{ n.innerHTML = texto; }")


def s_ls_sin_try(h):
    h = reemplazar(h, "} catch (x) { return {}; }", "} catch (x) { throw x; }")
    return reemplazar(h, "} catch (x) { /* sin almacenamiento: el respaldo sigue con lo que hay en pantalla */ }", "} catch (x) { throw x; }")


def s_sin_copia_local(h):
    return reemplazar(h, "localStorage.setItem(LS_CLAVE, JSON.stringify(o));", "void o;")


def s_sin_aviso_falla(h):
    return reemplazar(h, "else if (fase === 'falla') { texto = TXT.fallaTarjeta; }", "else if (fase === 'falla') { texto = ''; }")


def s_clip_tras_await(h):
    h = reemplazar(h, "function copiar() {", "async function copiar() {")
    return reemplazar(h, "var p;", "await new Promise(function (r) { setTimeout(r, 30); }); var p;")


def s_sin_manual(h):
    return reemplazar(h, "function mostrarManual(texto) {", "function mostrarManual(texto) { return;")


def s_desborde(h):
    h = reemplazar(h, ".foto img { display: block; max-width: 100%; height: auto;", ".foto img { display: block; width: 900px; max-width: none; height: auto;")
    return reemplazar(h, "gap: 6px; max-width: 390px; }", "gap: 6px; }")


def s_sin_oscuro(h):
    h = reemplazar(h, "@media (prefers-color-scheme: dark)", "@media print")
    return reemplazar(h, ':root[data-theme="dark"] {', ':root[data-theme="darkx"] {')


def s_sin_cola(h):
    return reemplazar(h, "if (e.enVuelo) { return; }", "")


def s_escribe_siempre(h):
    return reemplazar(h, "if (iguales(e, snap)) { if (e.escrito) { e.fase = 'ok'; } continue; }", "")


def s_sin_revisar_null(h):
    return reemplazar(h, "if (!db) { sinGuardar(); return; }", "")


def s_dibuja_despues(h):
    return reemplazar(h, "  dibujar();\n  conectar();\n})();", "  conectar().then(dibujar);\n})();")


def s_botones_chicos(h):
    return reemplazar(h, "min-height: 44px; padding: 0 20px;", "min-height: 30px; padding: 0 20px;")


def s_sin_foco(h):
    return reemplazar(h, ":focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }", ":focus-visible { outline: none; }")


def s_sin_reducir(h):
    return reemplazar(h, "@media (prefers-reduced-motion: reduce) {", "@media print {")


def s_reintenta_siempre(h):
    return reemplazar(h, "if (err && err.code === 'unavailable') {", "if (err) {")


def s_ignora_can(h):
    return reemplazar(h, "if (puede === false) { sinGuardar(); return; }", "")


def s_letra_sin_revisar(h):
    return reemplazar(h, "var letra = (typeof d.letra === 'string' && letrasDe(q).indexOf(d.letra) >= 0) ? d.letra : '';", "var letra = d.letra;")


def s_orden_invertido(h):
    return reemplazar(h, "D.preguntas.forEach(function (q, i) { $('tarjetas').appendChild(tarjeta(q, i)); });",
                      "D.preguntas.slice().reverse().forEach(function (q, i) { $('tarjetas').appendChild(tarjeta(q, i)); });")


def s_foto_sin_aviso(h):
    return reemplazar(h, "img.addEventListener('error', function () {", "img.addEventListener('xerror', function () {")


def s_doctype_y_alert(h):
    h = reemplazar(h, "'use strict';", "'use strict'; if (false) { alert('x'); }")
    return "<!doctype html>" + h


def s_formato(h):
    return reemplazar(h, "partes.join(' · ')", "partes.join(' - ')")


def s_contador(h):
    return reemplazar(h, "'Contestaste ' + hechas + ' de '", "'Contestaste ' + 0 + ' de '")


def s_llama_inexistente(h):
    return reemplazar(h, "async function leerRespuestas(db) {", "async function leerRespuestas(db) { try { db.leerTodo(); } catch (x) { /* a propósito */ }")


def s_sin_aviso_global(h):
    return reemplazar(h, "else if (hayFallas()) { k = 'falla'; }", "")


def s_no_espera_conexion(h):
    return reemplazar(h, "    e.sucio = true;\n    pintarTarjeta(e.q);\n    if (S.conn === 'ok')", "    e.sucio = (S.conn === 'ok');\n    pintarTarjeta(e.q);\n    if (S.conn === 'ok')")


def s_base_pisa(h):
    return reemplazar(h, "if (e.sucio) { return; }", "")


def s_no_resube(h):
    return reemplazar(h, "if (gana) { e.sucio = true; return; }", "")


def s_boton_roto(h):
    return reemplazar(h, "function guardarNota(q) {", "function guardarNota(q) { null.x;")


def s_armar_sin_escape(h):
    return h   # el sabotaje real está en armar.py; ver SABOTAJE_ARMAR


SABOTAJES = [
    # id, qué se rompe, función, casos que se corren (los que deben fallar y alguno más de contraste)
    ("S01", "no escribe en la base (finge que guardó)", s_no_escribe, ["C02", "C03", "C04", "C14", "C17"]),
    ("S02", "textos con innerHTML", s_innerhtml, ["C11"]),
    ("S03", "localStorage sin try/catch", s_ls_sin_try, ["C16"]),
    ("S04", "no guarda la copia local", s_sin_copia_local, ["C06", "C17"]),
    ("S05", "no muestra el aviso de «No se guardó»", s_sin_aviso_falla, ["C05", "C06"]),
    ("S06", "pide el portapapeles después de un await", s_clip_tras_await, ["C23"]),
    ("S07", "sin textarea de respaldo manual", s_sin_manual, ["C23"]),
    ("S08", "foto de 900 px fija (desborda)", s_desborde, ["C08"]),
    ("S09", "sin bloques oscuros", s_sin_oscuro, ["C09", "C18"]),
    ("S10", "sin cola: escrituras a la vez", s_sin_cola, ["C13"]),
    ("S11", "escribe aunque no cambie nada", s_escribe_siempre, ["C13"]),
    ("S12", "no revisa que use('db') dé null", s_sin_revisar_null, ["C05", "C15"]),
    ("S13", "dibuja solo cuando use() contesta", s_dibuja_despues, ["C14"]),
    ("S14", "botones de 30 px", s_botones_chicos, ["C20"]),
    ("S15", "sin anillo de foco", s_sin_foco, ["C21"]),
    ("S16", "no respeta reduced-motion", s_sin_reducir, ["C22"]),
    ("S17", "reintenta con cualquier error", s_reintenta_siempre, ["C07"]),
    ("S18", "ignora user.can('data.write') = false", s_ignora_can, ["C15"]),
    ("S19", "acepta cualquier letra que venga de la base", s_letra_sin_revisar, ["C24"]),
    ("S20", "preguntas en orden inverso", s_orden_invertido, ["C01"]),
    ("S21", "foto rota sin aviso", s_foto_sin_aviso, ["C12"]),
    ("S22", "con doctype y alert()", s_doctype_y_alert, ["C18"]),
    ("S23", "armar.py sin escapar «<»", s_armar_sin_escape, ["C11", "C19"]),
    ("S24", "separador distinto en la copia", s_formato, ["C05", "C23"]),
    ("S25", "contador fijo en 0", s_contador, ["C25"]),
    ("S26", "llama algo que no existe en db", s_llama_inexistente, ["C02", "C10"]),
    ("S27", "la línea de arriba no avisa de la falla", s_sin_aviso_global, ["C06"]),
    ("S28", "lo tocado antes de conectar se pierde", s_no_espera_conexion, ["C14"]),
    ("S29", "la base pisa lo tocado mientras conectaba", s_base_pisa, ["C14"]),
    ("S30", "no sube lo que quedó sin subir", s_no_resube, ["C17"]),
    ("S31", "«Guardar nota» lanza un error", s_boton_roto, ["C04", "C10"]),
]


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
        except BaseException as e:   # AssertionError, error de Playwright, timeout
            txt = str(e).strip()
            if not txt:   # assert sin mensaje: mostrar la línea que falló
                txt = "en: " + traceback.extract_tb(e.__traceback__)[-1].line
            res[cid] = (False, f"{type(e).__name__}: {' '.join(txt.splitlines()[:2])[:260]}", time.time() - t0)
        finally:
            R.cerrar_contextos()
    return res


def imprimir(res, titulo):
    print(f"\n== {titulo}")
    for cid, (ok, msg, dt) in res.items():
        print(f"  {'PASA ' if ok else 'FALLA'} {cid} ({dt:.1f} s){'' if ok else '  -> ' + msg}")


def capturas(R):
    destino = AQUI / "capturas"
    destino.mkdir(exist_ok=True)
    plan = [("390-claro", 390, "light", "ok"), ("390-oscuro", 390, "dark", "ok"), ("320-claro", 320, "light", "ok"), ("nulo-390", 390, "light", "nulo")]
    for nombre, ancho, esquema, modo in plan:
        R.reset()
        p = abrir(R, modo=modo, ancho=ancho, alto=844, esquema=esquema)
        boton(p, ID_GUARDAR, "A").click()
        if modo == "ok":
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
    ap.add_argument("--relleno", action="store_true")
    ap.add_argument("--sin-capturas", action="store_true")
    a = ap.parse_args()
    if not (AQUI / "relleno").exists() or a.relleno:
        subprocess.run([sys.executable, str(AQUI / "hacer_relleno.py")], check=True)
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
                if sid == "S23":      # el que se sabotea es armar.py: sin escapar «<»
                    fuente = (RAIZ / "armar.py").read_text(encoding="utf-8")
                    armar_ruta = carpeta / "armar.py"
                    armar_ruta.write_text(reemplazar(fuente, 'texto = texto.replace("<", "\\\\u003c")\n    assert "</" not in texto', "pass"), encoding="utf-8")
                else:
                    texto_plantilla = fn(texto_plantilla)
                plantilla.write_text(texto_plantilla, encoding="utf-8")
                index_saboteado = carpeta / "index.html"
                cargar_armar(armar_ruta).armar(RAIZ / "datos.json", plantilla, index_saboteado)
                R = Corredor(pw, index_saboteado, a.relleno, armar_ruta, plantilla)
                try:
                    res = ejecutar(R, casos)
                finally:
                    R.cerrar()
                imprimir(res, f"{sid} · {desc}")
                for cid, (ok, msg, dt) in res.items():
                    if not ok:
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
        R = Corredor(pw, index, a.relleno)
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
