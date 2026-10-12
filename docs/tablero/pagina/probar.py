"""Prueba de la página del tablero (docs/tablero/pagina/index.html).

Mide, con Chromium (Playwright):
  peso                       el HTML pesa menos de 60 KB
  copia_igual_a_filas        la copia de adentro es igual a docs/tablero/filas.json
  filas_json                 cada fila tiene sus campos, su estado y un archivo de fuente que existe
  sin_nombres_de_modelos     ni nombres de modelos ni la línea de las imágenes en los archivos de la página
  sin_scroll_lateral         a 320, 360, 390 y 414 px, de día y de noche, nada se sale de lado
  noche                      de noche el fondo es el oscuro; de día, el claro
  estado_en_texto            cada fila dice su estado con palabras (no solo color) y se lee (contraste 4,5:1)
  origen_base                con la base respondiendo, la página usa sus filas y dice su fecha
  choque_sale                con una fila de choque, el aviso «Choque» sale
  choque_no_sale             sin filas de choque, el aviso no sale
  copia_si_falla             si la base no está, falla, está vacía o no contesta, sale la copia con su fecha
  tema_manual                el tema elegido a mano (data-theme) gana al del teléfono
  datos_raros_no_se_ejecutan un texto con HTML o un enlace javascript: que llegue de la base no se ejecuta
  consola                    sin errores de consola

Uso:
  python probar.py                  corre todo; sale con 1 si algo falla
  python probar.py --romper         daña a propósito cada cosa que mide y confirma que la prueba falla
  python probar.py --romper ancho   una sola de esas roturas
  SHOTS=carpeta python probar.py    guarda capturas (día y noche, cada ancho)
Chromium: CHROME=/ruta/al/chrome (por defecto /opt/pw-browsers/chromium-1194/chrome-linux/chrome si existe).
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
HTML = AQUI / "index.html"
FILAS = AQUI.parent / "filas.json"
LIMITE = 60 * 1024
ANCHOS = [320, 360, 390, 414]
ESTADOS = ["Hecho", "En curso", "Falta", "Espera a Wilmer", "Logro"]
TIPOS = {"chat", "etapa", "paso", "choque", "logro"}
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "set", "oct", "nov", "dic"]
FONDO = {"light": "rgb(246, 241, 231)", "dark": "rgb(32, 37, 50)"}  # --bg de día y de noche en index.html
META_BASE = {"fecha": "2026-10-13", "hora": "21:45"}
TEXTO_BASE = "13 oct 2026, 9:45 p. m."
FILA_BASE = {"id": "prueba-base", "tipo": "paso", "carril": "Tablero", "orden": 99, "titulo": "FILA DE PRUEBA DE LA BASE",
             "estado": "En curso", "detalle": "Solo existe en la base falsa de la prueba.", "fuente": "docs/tablero/pagina/probar.py", "fecha": "2026-10-13"}
FILAS_RARAS = [
    {"id": "raro-1", "tipo": "paso", "carril": "App", "orden": 1, "estado": "Falta", "fuente": "x", "fecha": "2026-10-13",
     "titulo": '<img src="nada.png" onerror="window.__xss=1">', "detalle": "<script>window.__xss=2</script>",
     "enlace": "javascript:window.__xss=3"},
    {"id": "raro-2", "tipo": "chat", "carril": "Chats", "orden": 1, "estado": "En curso", "fuente": "x",
     "titulo": "<b>chat</b>", "enlace": "javascript:window.__xss=4"},
]

ESQUELETO = ('<!doctype html><html><head><meta charset=utf8>'
             '<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
             '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);'
             'padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}'
             'img{max-width:100%}[hidden]{display:none!important}</style></head><body>')

BASE_FALSA = """
(() => {
  const cfg = __CFG__;
  if (cfg.modo === 'sin-claude') return;
  const meta = {fromCache: false, hasPendingWrites: false};
  const docs = rows => rows.map(r => ({id: r.id, exists: true, data: () => Object.freeze(Object.assign({}, r)), metadata: meta}));
  const db = {
    collection(path) {
      return {onSnapshot(next, err) {
        if (cfg.modo === 'calla') return () => {};
        setTimeout(() => {
          if (cfg.modo === 'falla') { err && err({code: 'unavailable', message: 'prueba'}); return; }
          const rows = (path === 'filas' && cfg.modo !== 'vacia') ? cfg.filas : [];
          next({docs: docs(rows), size: rows.length, empty: rows.length === 0, docChanges: () => [], metadata: meta});
        }, 30);
        return () => {};
      }};
    },
    doc(path) {
      return {onSnapshot(next, err) {
        if (cfg.modo === 'calla') return () => {};
        setTimeout(() => next(cfg.meta && path === 'meta/tablero'
          ? {id: 'tablero', exists: true, data: () => cfg.meta, metadata: meta}
          : {id: 'tablero', exists: false, data: () => undefined, metadata: meta}), 10);
        return () => {};
      }};
    },
  };
  window.claude = {use: async name => (cfg.modo === 'nulo' ? null : name === 'db' ? db : null)};
})();
"""

MEDIR = """
(estados) => {
  const W = window.innerWidth;
  const raiz = document.getElementById('tablero');
  const rgb = s => { const m = (s || '').match(/[\\d.]+/g) || []; return m.map(Number); };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
                     return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const fondoDe = n => { for (; n; n = n.parentElement) { const c = rgb(getComputedStyle(n).backgroundColor);
                          if (c.length >= 3 && (c.length < 4 || c[3] > 0)) return c; } return [255, 255, 255]; };
  const contraste = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const fuera = [];
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect();
    if (!r.width && !r.height) continue;
    if (r.right > W + 0.5 || r.left < -0.5) fuera.push((e.id || e.className || e.tagName) + ' ' + Math.round(r.left) + '→' + Math.round(r.right));
  }
  const malas = [];
  const filas = [...document.querySelectorAll('[data-fila]')];
  for (const li of filas) {
    const p = li.querySelectorAll(':scope > .cabeza > .estado');
    if (p.length !== 1) { malas.push(li.dataset.fila + ': ' + p.length + ' estados'); continue; }
    const e = p[0], cs = getComputedStyle(e), texto = e.textContent.trim();
    const c = contraste(rgb(cs.color), fondoDe(e));
    if (!estados.includes(texto)) malas.push(li.dataset.fila + ': texto «' + texto + '»');
    else if (!e.checkVisibility() || parseFloat(cs.fontSize) < 11) malas.push(li.dataset.fila + ': no se ve');
    else if (c < 4.5) malas.push(li.dataset.fila + ': contraste ' + c.toFixed(2));
  }
  const sueltas = [...document.querySelectorAll('.estado')].filter(e => e.checkVisibility() && !estados.includes(e.textContent.trim()));
  const choque = document.getElementById('choque');
  const hrefs = [...document.querySelectorAll('a')].map(a => a.getAttribute('href') || '');
  return {
    scrollW: document.documentElement.scrollWidth, clientW: document.documentElement.clientWidth,
    bodyScrollW: document.body.scrollWidth, fuera: fuera.slice(0, 4), nFuera: fuera.length,
    origen: raiz.dataset.origen, motivo: raiz.dataset.motivo, textoOrigen: document.getElementById('origen').textContent,
    choqueVisible: choque.checkVisibility(), choqueTexto: choque.checkVisibility() ? choque.innerText.slice(0, 60) : '',
    nFilas: filas.length, malas: malas.slice(0, 4), nMalas: malas.length, sueltas: sueltas.length,
    titulos: filas.map(li => li.dataset.fila), fondo: getComputedStyle(document.body).backgroundColor,
    xss: window.__xss || 0, imgs: document.querySelectorAll('img').length,
    hrefsJs: hrefs.filter(h => /^\\s*javascript:/i.test(h)).length,
    hayTextoRaro: document.body.innerText.includes('<img src="nada.png"'),
  };
}
"""


def chrome():
    ruta = os.environ.get("CHROME")
    if ruta:
        return ruta
    defecto = "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"
    return defecto if os.path.exists(defecto) else None


def existe(ruta):
    """Un archivo de esta rama, o «rama:ruta» de otra (hay que haber hecho git fetch de esa rama)."""
    m = re.fullmatch(r"(claude/[A-Za-z0-9._-]+|proto/[A-Za-z0-9._-]+|beta-prueba|main):(.+)", ruta)
    if not m:
        return (RAIZ / ruta).exists()
    r = subprocess.run(["git", "-C", str(RAIZ), "cat-file", "-e", f"origin/{m.group(1)}:{m.group(2)}"], capture_output=True)
    return r.returncode == 0


def leer_copia(html):
    m = re.search(r'<script type="application/json" id="copia">(.*?)</script>', html, re.S)
    return json.loads(m.group(1).replace("<\\/", "</")) if m else None


def fecha_texto(fecha):
    a, m, d = fecha.split("-")
    return f"{int(d)} {MESES[int(m) - 1]} {a}"


def con_estado(filas):
    """Ids de las filas que la página muestra con su estado: etapas, pasos y logros."""
    return [f["id"] for f in filas if f["tipo"] in ("etapa", "paso", "logro")]


# ---------- revisiones sin navegador ----------

def revisar_archivos(html, datos):
    r = {}
    peso = len(html.encode("utf-8"))
    r["peso"] = {"ok": peso < LIMITE, "bytes": peso, "limite": LIMITE}

    copia = leer_copia(html)
    r["copia_igual_a_filas"] = {"ok": copia == datos, "filas_copia": len(copia["filas"]) if copia else None,
                                "filas_json": len(datos["filas"])}

    problemas, ids = [], set()
    for f in datos["filas"]:
        fid = f.get("id", "?")
        for campo in ("id", "tipo", "carril", "titulo", "estado", "detalle", "fuente", "fecha"):
            if not isinstance(f.get(campo), str) or not f.get(campo).strip():
                problemas.append(f"{fid}: falta {campo}")
        if fid in ids:
            problemas.append(f"{fid}: id repetido")
        ids.add(fid)
        if f.get("tipo") not in TIPOS:
            problemas.append(f"{fid}: tipo {f.get('tipo')}")
        if f.get("estado") not in ESTADOS:
            problemas.append(f"{fid}: estado {f.get('estado')}")
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", fid):
            problemas.append(f"{fid}: id con caracteres raros")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", f.get("fecha", "")):
            problemas.append(f"{fid}: fecha {f.get('fecha')}")
        for parte in (f.get("fuente") or "").split(", "):
            ruta = parte.split(" · ")[0].strip()
            if not ruta or not existe(ruta):
                problemas.append(f"{fid}: la fuente «{ruta}» no existe")
        if f.get("enlace") and not str(f["enlace"]).startswith("https://"):
            problemas.append(f"{fid}: enlace sin https")
    for f in datos["filas"]:
        for ref in f.get("frenan", []):
            if ref not in ids:
                problemas.append(f"{f['id']}: frenan «{ref}», que no existe")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", datos.get("fecha", "")) or not re.fullmatch(r"\d{2}:\d{2}", datos.get("hora", "")):
        problemas.append("filas.json: fecha u hora de arriba con otro formato")
    r["filas_json"] = {"ok": not problemas, "filas": len(datos["filas"]), "problemas": problemas[:6]}

    prohibido = re.compile(r"\b(" + "|".join(["op" + "us", "son" + "net", "hai" + "ku"]) + r")\b|const " + "WEBP=", re.I)
    hallados = []
    for nombre, texto in (("index.html", html), ("filas.json", FILAS.read_text(encoding="utf-8")),
                          ("armar.py", (AQUI / "armar.py").read_text(encoding="utf-8")),
                          ("LEEME.md", (AQUI / "LEEME.md").read_text(encoding="utf-8") if (AQUI / "LEEME.md").exists() else "")):
        hallados += [f"{nombre}: {m.group(0)}" for m in prohibido.finditer(texto)]
    r["sin_nombres_de_modelos"] = {"ok": not hallados, "hallados": hallados[:4]}
    return r


# ---------- revisiones con navegador ----------

class Navegador:
    def __init__(self, pw, html):
        self.browser = pw.chromium.launch(executable_path=chrome())
        self.dir = tempfile.mkdtemp(prefix="tablero-")
        self.ruta = pathlib.Path(self.dir) / "pagina.html"
        self.ruta.write_text(ESQUELETO + html + "</body></html>", encoding="utf-8")
        self.errores = []

    def abrir(self, ancho, tema, modo, filas=None, meta=None, data_theme=None, captura=None):
        ctx = self.browser.new_context(viewport={"width": ancho, "height": 800}, color_scheme=tema,
                                       is_mobile=True, has_touch=True, device_scale_factor=2)
        cfg = {"modo": modo, "filas": filas or [], "meta": meta}
        ctx.add_init_script(BASE_FALSA.replace("__CFG__", json.dumps(cfg, ensure_ascii=False)))
        page = ctx.new_page()
        etiqueta = f"{modo} {ancho} {tema}"
        page.on("console", lambda m: m.type == "error" and self.errores.append(f"{etiqueta}: {m.text[:120]}"))
        page.on("pageerror", lambda e: self.errores.append(f"{etiqueta}: {str(e)[:120]}"))
        if modo == "calla":
            page.clock.install()
        page.goto(self.ruta.as_uri())
        if data_theme:
            page.evaluate("t => document.documentElement.setAttribute('data-theme', t)", data_theme)
        if modo == "calla":
            page.clock.run_for(13000)
        try:
            page.wait_for_function("() => { const m = document.getElementById('tablero').dataset.motivo; return m !== undefined && m !== 'buscando'; }",
                                   timeout=4000)
        except Exception:
            pass
        page.wait_for_timeout(80)
        datos = page.evaluate(MEDIR, ESTADOS)
        if captura:
            page.screenshot(path=captura, full_page=True)
        ctx.close()
        return datos

    def cerrar(self):
        self.browser.close()


def revisar_navegador(nav, datos, shots=None):
    r = {}
    copia_filas = datos["filas"]
    base = copia_filas + [FILA_BASE]
    esperadas_base = con_estado(base)
    esperadas_copia = con_estado(copia_filas)

    scroll, noche, estado, origen, choque = [], [], [], [], []
    for tema in ("light", "dark"):
        for ancho in ANCHOS:
            cap = os.path.join(shots, f"tablero-{ancho}-{'dia' if tema == 'light' else 'noche'}.png") if shots else None
            m = nav.abrir(ancho, tema, "base", base, META_BASE, captura=cap)
            k = f"{ancho} {'día' if tema == 'light' else 'noche'}"
            scroll.append({"donde": k, "ok": m["scrollW"] <= m["clientW"] and m["bodyScrollW"] <= m["clientW"] and m["nFuera"] == 0,
                           "scrollW": m["scrollW"], "clientW": m["clientW"], "fuera": m["fuera"]})
            noche.append({"donde": k, "ok": m["fondo"] == FONDO[tema], "fondo": m["fondo"]})
            estado.append({"donde": k, "ok": m["nMalas"] == 0 and m["sueltas"] == 0 and sorted(m["titulos"]) == sorted(esperadas_base),
                           "filas": m["nFilas"], "esperadas": len(esperadas_base), "malas": m["malas"], "sueltas": m["sueltas"]})
            origen.append({"donde": k, "ok": m["origen"] == "base" and TEXTO_BASE in m["textoOrigen"] and "prueba-base" in m["titulos"]
                           and ".." not in m["textoOrigen"],
                           "origen": m["origen"], "texto": m["textoOrigen"]})
            choque.append({"donde": k, "ok": m["choqueVisible"] and m["choqueTexto"].lower().startswith("choque"), "texto": m["choqueTexto"][:30]})
    for nombre, lista in (("sin_scroll_lateral", scroll), ("noche", noche), ("estado_en_texto", estado),
                          ("origen_base", origen), ("choque_sale", choque)):
        malos = [x for x in lista if not x["ok"]]
        r[nombre] = {"ok": not malos, "casos": len(lista), "fallan": malos[:3] or None, "ejemplo": lista[0]}

    sin = [f for f in base if f["tipo"] != "choque"]
    casos = []
    for tema in ("light", "dark"):
        m = nav.abrir(390, tema, "base", sin, META_BASE)
        casos.append({"tema": tema, "ok": m["origen"] == "base" and not m["choqueVisible"], "origen": m["origen"], "choqueVisible": m["choqueVisible"]})
    r["choque_no_sale"] = {"ok": all(c["ok"] for c in casos), "casos": casos}

    esperado = fecha_texto(datos["fecha"])
    casos = []
    for modo, motivo in (("nulo", "sin-base"), ("falla", "no-responde"), ("vacia", "vacia"), ("sin-claude", "sin-base"), ("calla", "no-responde")):
        m = nav.abrir(320, "dark", modo)
        ok = (m["origen"] == "copia" and m["motivo"] == motivo and m["textoOrigen"].startswith("Copia") and ".." not in m["textoOrigen"]
              and esperado in m["textoOrigen"] and sorted(m["titulos"]) == sorted(esperadas_copia) and m["choqueVisible"])
        casos.append({"modo": modo, "ok": ok, "origen": m["origen"], "motivo": m["motivo"], "texto": m["textoOrigen"],
                      "filas": m["nFilas"], "esperadas": len(esperadas_copia), "choque": m["choqueVisible"]})
    r["copia_si_falla"] = {"ok": all(c["ok"] for c in casos), "casos": casos}

    casos = []
    for tema, forzado in (("light", "dark"), ("dark", "light")):
        m = nav.abrir(360, tema, "base", base, META_BASE, data_theme=forzado)
        casos.append({"telefono": tema, "elegido": forzado, "ok": m["fondo"] == FONDO[forzado], "fondo": m["fondo"]})
    r["tema_manual"] = {"ok": all(c["ok"] for c in casos), "casos": casos}

    m = nav.abrir(390, "light", "base", copia_filas + FILAS_RARAS, META_BASE)
    r["datos_raros_no_se_ejecutan"] = {"ok": m["xss"] == 0 and m["imgs"] == 0 and m["hrefsJs"] == 0 and m["hayTextoRaro"],
                                       "xss": m["xss"], "imgs": m["imgs"], "hrefsJs": m["hrefsJs"], "se_ve_como_texto": m["hayTextoRaro"]}
    r["consola"] = {"ok": not nav.errores, "errores": nav.errores[:4]}
    return r


def correr(html, datos, shots=None):
    resultado = revisar_archivos(html, datos)
    with sync_playwright() as pw:
        nav = Navegador(pw, html)
        try:
            resultado.update(revisar_navegador(nav, datos, shots))
        finally:
            nav.cerrar()
    return resultado


# ---------- roturas a propósito ----------

def reemplazar(html, viejo, nuevo):
    if html.count(viejo) != 1:
        raise SystemExit(f"rotura: «{viejo[:40]}» aparece {html.count(viejo)} veces; tiene que ser una")
    return html.replace(viejo, nuevo)


def sin_bloque_noche(html):
    inicio = '@media (prefers-color-scheme:dark){'
    i = html.index(inicio)
    j = html.index("}}", i) + 2
    return reemplazar(html, html[i:j], "")


def copia_vieja(html):
    import armar  # noqa: E402  (vive al lado)
    datos = leer_copia(html)
    datos["filas"][0]["titulo"] += " (vieja)"
    return armar.armar(html, datos)


ROTURAS = {
    "ancho": ("un ancho fijo de 500 px", "sin_scroll_lateral",
              lambda h: reemplazar(h, ".hoja{max-width:760px;", ".hoja{width:500px;max-width:760px;")),
    "sin-aviso": ("el aviso de choque no sale nunca", "choque_sale",
                  lambda h: reemplazar(h, "$('choque').hidden=choques.length===0;", "$('choque').hidden=true;")),
    "aviso-siempre": ("el aviso de choque sale siempre", "choque_no_sale",
                      lambda h: reemplazar(h, "$('choque').hidden=choques.length===0;", "$('choque').hidden=false;")),
    "sin-copia": ("sin base, la página no muestra la copia", "copia_si_falla",
                  lambda h: reemplazar(h, "pintar(COPIA.filas,{tipo:'copia'", "pintar([],{tipo:'copia'")),
    "estado-solo-color": ("el estado solo con color, sin palabra", "estado_en_texto",
                          lambda h: reemplazar(h, "s.appendChild(document.createTextNode(f.estado));", "s.setAttribute('title',f.estado);")),
    "pesado": ("el HTML pasa de 60 KB", "peso", lambda h: h + "<!--" + "x" * LIMITE + "-->"),
    "sin-noche": ("sin los colores de noche", "noche", sin_bloque_noche),
    "copia-vieja": ("la copia de adentro no es la de filas.json", "copia_igual_a_filas", copia_vieja),
    "html-crudo": ("los textos de la base entran como HTML", "datos_raros_no_se_ejecutan",
                   lambda h: reemplazar(h, "if(texto!=null) n.textContent=texto;", "if(texto!=null) n.innerHTML=texto;")),
}


def main():
    sys.path.insert(0, str(AQUI))
    html = HTML.read_text(encoding="utf-8")
    datos = json.loads(FILAS.read_text(encoding="utf-8"))
    args = sys.argv[1:]

    if args and args[0] == "--romper":
        nombres = args[1:] or list(ROTURAS)
        informe, todo_bien = [], True
        for nombre in nombres:
            que, debe_fallar, romper = ROTURAS[nombre]
            r = correr(romper(html), datos)
            fallaron = [k for k, v in r.items() if not v["ok"]]
            bien = debe_fallar in fallaron
            todo_bien &= bien
            informe.append({"rotura": nombre, "que": que, "debe_fallar": debe_fallar, "fallo": bien,
                            "fallaron": fallaron, "detalle": r[debe_fallar]})
        print(json.dumps(informe, ensure_ascii=False, indent=1))
        print("TODAS LAS ROTURAS SE VIERON FALLAR" if todo_bien else "ALGUNA ROTURA NO SE DETECTÓ")
        sys.exit(0 if todo_bien else 1)

    r = correr(html, datos, os.environ.get("SHOTS"))
    if os.environ.get("SHOTS"):
        os.makedirs(os.environ["SHOTS"], exist_ok=True)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    fallan = [k for k, v in r.items() if not v["ok"]]
    print("TODO PASA" if not fallan else "FALLAN: " + ", ".join(fallan))
    sys.exit(0 if not fallan else 1)


if __name__ == "__main__":
    main()
