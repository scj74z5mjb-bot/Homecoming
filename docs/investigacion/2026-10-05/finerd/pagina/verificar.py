"""Verifica finerd-y-homecoming.html contra el contrato del visor y contra escenarios.json.
Uso: [FINERD_SERVIDOR=/ruta/a/servidor] python verificar.py [archivo.html]
Imprime un JSON con cada medida y una lista «fallos»; sale con código 1 si hay algún fallo."""
import re, sys, os, json, html as _html
from html.parser import HTMLParser

p = sys.argv[1] if len(sys.argv) > 1 else "finerd-y-homecoming.html"
HERE = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = os.environ.get("FINERD_SERVIDOR") or os.path.join(HERE, "..", "servidor")
D = json.load(open(os.path.join(SERVIDOR, "escenarios.json"), encoding="utf-8"))
MD = open(os.path.join(SERVIDOR, "SINTESIS-servidor.md"), encoding="utf-8").read()
raw = open(p, encoding="utf-8").read()
size = os.path.getsize(p)
fallos = []
def exigir(cond, msg):
    if not cond:
        fallos.append(msg)

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.imgs = []; s.words_all = []; s.words_nocap = []; s.tags = set(); s.skip = 0; s.cap = 0; s.errs = []
        s.void = {"img", "br", "meta", "link", "hr", "input", "line", "circle", "rect", "path", "polyline", "polygon"}
        s.cls = []
    def handle_starttag(s, tag, attrs):
        s.tags.add(tag)
        a = dict(attrs)
        if tag == "img": s.imgs.append((a.get("src", ""), a.get("alt")))
        if tag in ("script", "style", "title"): s.skip += 1
        if tag == "figcaption": s.cap += 1
        if tag not in s.void: s.stack.append(tag)
    def handle_startendtag(s, tag, attrs):
        s.tags.add(tag)
    def handle_endtag(s, tag):
        if tag in ("script", "style", "title"): s.skip -= 1
        if tag == "figcaption": s.cap -= 1
        if tag in s.void: return
        if not s.stack or s.stack[-1] != tag: s.errs.append(("cierre", tag, s.stack[-3:]))
        else: s.stack.pop()
    def handle_data(s, d):
        if s.skip: return
        w = re.findall(r"\S+", d)
        s.words_all += w
        if not s.cap: s.words_nocap += w
P_ = P(); P_.feed(raw); P_.close()
texto = " ".join(P_.words_all)           # texto visible, con espacios normalizados y entidades resueltas
sin_datos = re.sub(r"data:image/[^\"']+", "", raw)
res = {}
res["tamano_MB"] = round(size / 1024 / 1024, 2)
exigir(size <= 16 * 1024 * 1024, "pesa más de 16 MB")

# ---- imágenes ----
res["imagenes"] = len(P_.imgs)
try:
    n_img = len(json.load(open("imgs.json")))
except Exception:
    n_img = 19
exigir(len(P_.imgs) == n_img, f"imágenes: {len(P_.imgs)} y imgs.json tiene {n_img}")
res["img_todas_data"] = all(s.startswith("data:image") for s, _ in P_.imgs)
res["img_con_alt"] = all(a for _, a in P_.imgs)
exigir(res["img_todas_data"] and res["img_con_alt"], "imagen sin data URI o sin alt")
res["figcaptions"] = len(re.findall(r"<figcaption", raw))
exigir(res["figcaptions"] == n_img + 1, f"figcaptions {res['figcaptions']} (esperaba {n_img} imágenes + 1 del diagrama)")
res["preguntas"] = len(re.findall(r'class="q"', raw))
res["palabras_sin_pies"] = len(P_.words_nocap)
res["palabras_total"] = len(P_.words_all)
res["etiquetas_sin_cerrar"] = P_.stack
res["errores_cierre"] = P_.errs
exigir(not P_.stack and not P_.errs, f"etiquetas sin cerrar o mal cerradas: {P_.stack} {P_.errs[:3]}")

# ---- contrato del visor ----
for bad in ["<!doctype", "<html", "<head", "<body"]:
    res["tiene_" + bad] = bool(re.search(re.escape(bad) + r"[\s>]", raw.lower()))
    exigir(not res["tiene_" + bad], "tiene " + bad)
res["7 oct"] = "7 oct" in sin_datos.lower()
exigir(not res["7 oct"], "aparece «7 oct»")
# nombres de modelos de IA (palabra completa). Se permiten dos usos que no son un modelo y que ya estaban en la página de hoy:
# «app de Claude» (la aplicación del visor, en el aviso) y la rama de git «claude/investigacion-finerd».
PERMITIDOS_CLAUDE = ("app de claude", "claude/investigacion-finerd")
t_modelos = texto.lower()
for pm in PERMITIDOS_CLAUDE:
    t_modelos = t_modelos.replace(pm, "")
modelos = [w for w in ["claude", "opus", "sonnet", "haiku", "gpt", "gemini", "fable", "llama", "mistral", "copilot"] if re.search(r"\b" + w + r"\b", t_modelos)]
res["nombres_de_modelo"] = modelos
res["claude_solo_como_app_o_rama"] = "claude" not in t_modelos
exigir(not modelos and res["claude_solo_como_app_o_rama"], f"nombres de modelo: {modelos}")
tuteo = [w for w in ["tú ", "puedes", "tienes", "quieres", "haces", "sabes", "necesitas", "debes", "eres ", "mira ", "dime", "dices", "piensas", "mírate", " tu mismo", "usted"] if w in texto.lower()]
res["tuteo"] = tuteo
exigir(not tuteo, f"tuteo: {tuteo}")
css = raw.split("<style>")[1].split("</style>")[0]
res["title"] = re.findall(r"<title>(.*?)</title>", raw)
res["title_dentro_8KB"] = raw.find("<title>") < 8192
exigir(res["title"] == ["finerd y Homecoming"] and res["title_dentro_8KB"], "title")
res["alert_confirm_prompt"] = bool(re.search(r"\b(alert|confirm|prompt)\(", raw)) or "window.print" in raw or "mailto:" in raw or "<iframe" in raw or "download=" in raw
exigir(not res["alert_confirm_prompt"], "alert/confirm/prompt, print, mailto, iframe o download")
res["recursos_externos"] = sorted(set(re.findall(r'(?:href|src)="(https?://[^"]+)"', sin_datos)))
permitidos = ("https://fonts.googleapis.com", "https://fonts.gstatic.com")
exigir(all(u.startswith(permitidos) for u in res["recursos_externos"]), f"recursos externos fuera de Google Fonts: {res['recursos_externos']}")
refs = re.findall(r'\b(?:src|href)="([^"]*)"', raw)
malos = [r[:50] for r in refs if not (r.startswith("#") or r.startswith("data:image") or r.startswith(permitidos))]
res["referencias_que_no_son_fonts_data_ni_ancla"] = malos
exigir(not malos, f"referencias que no son Google Fonts, data: ni #ancla: {malos}")

# ---- tokens, tres bloques, contraste ----
def tokens(bloque):
    return dict(re.findall(r"--([a-z-]+):\s*(#[0-9A-Fa-f]{6})\b", bloque))
b_root = re.search(r"(?m)^:root\{([^}]*)\}", css)
b_media = re.search(r'@media \(prefers-color-scheme: dark\)\{\s*:root:not\(\[data-theme="light"\]\)\{([^}]*)\}\s*\}', css)
b_attr = re.search(r':root\[data-theme="dark"\]\{([^}]*)\}', css)
res["bloque_root"] = bool(b_root); res["bloque_oscuro_media"] = bool(b_media); res["bloque_data_theme_dark"] = bool(b_attr)
exigir(b_root and b_media and b_attr, "faltan los bloques :root, @media dark o :root[data-theme=dark]")
L = tokens(b_root.group(1)); Dm = tokens(b_media.group(1)); Da = tokens(b_attr.group(1))
res["tokens_oscuros_iguales_en_los_dos_bloques"] = (Dm == Da)
exigir(Dm == Da, "los dos bloques oscuros no definen lo mismo")
res["color_dark_scheme"] = css.count("color-scheme:dark")
exigir(css.count("color-scheme:dark") == 2, "color-scheme:dark debe estar en los dos bloques oscuros")
usados = set(re.findall(r"var\(--([a-z-]+)\)", css))
sin_def = sorted(t for t in usados if t not in L and t not in ("f-display", "f-body", "f-mono") and f"--{t}:" not in b_root.group(1))
res["tokens_usados_sin_definir_en_root"] = sin_def
exigir(not sin_def, f"tokens usados sin definir en :root: {sin_def}")
NUEVOS = ["ok-bg", "ok-fg", "ok-line", "mid-bg", "mid-fg", "mid-line", "low-bg", "low-fg", "low-line", "open"]
for t in NUEVOS:
    exigir(t in L and t in Dm and t in Da, f"token nuevo --{t} no está en los tres bloques")
rest = re.sub(r"(?m)^:root\{[^}]*\}", "", css)
rest = re.sub(r'@media \(prefers-color-scheme: dark\)\{\s*:root:not\(\[data-theme="light"\]\)\{[^}]*\}\s*\}', "", rest)
rest = re.sub(r':root\[data-theme="dark"\]\{[^}]*\}', "", rest)
res["colores_literales_fuera_de_tokens"] = re.findall(r"#[0-9A-Fa-f]{3,8}\b|rgba?\([^)]*\)", rest)
exigir(not res["colores_literales_fuera_de_tokens"], "colores literales fuera de los tokens")

def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
def ratio(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)
# (texto, fondo, mínimo, dónde se usa). Texto 4,5; trazos y bordes de diagrama 3.
PARES = [
    ("fg", "bg", 4.5, "cuerpo"), ("fg", "card", 4.5, "tarjetas"), ("fg", "hl", 4.5, "tarjeta recomendada"),
    ("fg", "warm-soft", 4.5, "aviso y preguntas"), ("muted", "bg", 4.5, "notas"), ("muted", "card", 4.5, "pies y etiquetas"),
    ("muted", "hl", 4.5, "etiquetas en tarjeta recomendada"), ("accent", "bg", 4.5, "enlaces"), ("accent", "card", 4.5, "enlaces y rótulos"),
    ("accent", "hl", 4.5, "chip «si pasa la prueba»"), ("on-accent", "accent", 4.5, "botón activo, chips, números"),
    ("ok-fg", "ok-bg", 4.5, "chip fruto sí"), ("mid-fg", "mid-bg", 4.5, "chip fruto medio"), ("low-fg", "low-bg", 4.5, "chip fruto bajo"),
    ("open", "bg", 4.5, "rótulos del diagrama"), ("open", "card", 4.5, "rótulos del diagrama"),
    ("open", "card", 3.0, "trazo y borde del diagrama"), ("accent", "card", 3.0, "trazo y borde del diagrama"), ("muted", "card", 3.0, "trazo y borde del diagrama"),
    ("open", "bg", 3.0, "trazo sobre la zona"), ("accent", "bg", 3.0, "trazo sobre la zona"), ("muted", "bg", 3.0, "trazo sobre la zona"),
]
contrastes = []
for modo, T in (("claro", L), ("oscuro", {**L, **Da})):
    for fg_, bg_, minimo, donde in PARES:
        r = ratio(T[fg_], T[bg_])
        contrastes.append({"modo": modo, "par": f"{fg_} sobre {bg_}", "ratio": round(r, 2), "min": minimo, "donde": donde, "ok": r >= minimo})
        exigir(r >= minimo, f"contraste {modo} {fg_} sobre {bg_} = {r:.2f} (< {minimo}) en {donde}")
res["contraste_pares"] = len(contrastes)
res["contraste_minimo_texto_nuevos"] = min(c["ratio"] for c in contrastes if c["min"] == 4.5 and any(n in c["par"] for n in ("ok-", "mid-", "low-", "open")))
res["contraste_pares_que_fallan"] = [c for c in contrastes if not c["ok"]]

# ---- contenido nuevo contra escenarios.json ----
escs = D["escenarios"]
res["tarjetas_escenario"] = len(re.findall(r'<article class="esc ', raw))
exigir(res["tarjetas_escenario"] == len(escs) == 11, f"tarjetas de escenario: {res['tarjetas_escenario']} (JSON: {len(escs)}; se esperaban 11)")
res["decisiones"] = len(re.findall(r'<li id="decision-\d+"', raw))
exigir(res["decisiones"] == len(D["decisiones"]) == 13, f"decisiones: {res['decisiones']} (JSON: {len(D['decisiones'])}; se esperaban 13)")
m = re.search(r'<ol class="pruebas">(.*?)</ol>', raw, re.S)
res["pruebas"] = len(re.findall(r"<li>", m.group(1))) if m else 0
exigir(res["pruebas"] == len(D["pruebas_telefono"]) == 5, f"pruebas: {res['pruebas']} (JSON: {len(D['pruebas_telefono'])}; se esperaban 5)")
res["fases"] = len(re.findall(r'<article class="fase"', raw))
exigir(res["fases"] == len(D["fases"]) == 4, f"fases: {res['fases']} (JSON: {len(D['fases'])}; se esperaban 4)")
res["opciones"] = len(re.findall(r'<li(?: class="rec")?><span class="letra">', raw))
exigir(res["opciones"] == len(D["opciones"]) == 3, f"opciones: {res['opciones']}")
res["pasos_del_flujo"] = len(re.findall(r"<li><b>Paso \d+:</b>", raw))
exigir(res["pasos_del_flujo"] == len(D["flujo"]) == 6, f"pasos del flujo en texto: {res['pasos_del_flujo']}")
svg = re.search(r'<svg viewBox="[^"]+" role="img" aria-label="[^"]+">.*?</svg>', raw, re.S)
res["svg_presente"] = bool(svg)
exigir(bool(svg), "falta el SVG del diagrama (con viewBox, role=img y aria-label)")
if svg:
    s = svg.group(0)
    res["svg_nodos"] = s.count('class="nodo"')
    exigir(res["svg_nodos"] == len(D["flujo"]), f"el diagrama tiene {res['svg_nodos']} nodos y el flujo {len(D['flujo'])} pasos")
    res["svg_candados"] = len(re.findall(r'class="ic-(?:open|seal)"', s))
    exigir(res["svg_candados"] >= 2, "el diagrama no muestra candados")
    exigir(not re.search(r"<(script|style|foreignObject|image)\b", s), "el SVG lleva script, style, foreignObject o image")
    exigir("Abierto" in raw and "Cerrado" in raw, "falta la leyenda abierto/cerrado")

# cada «titulo» del JSON aparece en el texto visible (escenarios y fases)
titulos = [x["titulo"] for x in escs] + [x["titulo"] for x in D["fases"]]
faltan_t = [t for t in titulos if " ".join(t.split()) not in texto]
res["titulos_en_json"] = len(titulos)
res["titulos_que_faltan"] = faltan_t
exigir(not faltan_t, f"títulos del JSON que no aparecen en la página: {faltan_t}")
# y todo texto largo del JSON (los datos se muestran tal cual); «fuente» y «frase» no se muestran
def cadenas(o, clave=""):
    if isinstance(o, str):
        if clave not in ("fuente", "frase"):
            yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from cadenas(v, k)
    elif isinstance(o, list):
        for v in o:
            yield from cadenas(v, clave)
todas = [c for c in cadenas(D) if len(c) >= 8]
faltan_c = [c[:70] for c in todas if " ".join(c.split()) not in texto]
res["textos_del_json_comprobados"] = len(todas)
res["textos_del_json_que_faltan"] = faltan_c
exigir(not faltan_c, f"textos del JSON que no aparecen tal cual: {faltan_c[:5]}")
# pasos de configuración con rango
for ec in escs:
    a, b = ec.get("pasos_min"), ec.get("pasos_max")
    if a is not None and b is not None:
        esperado = f"Pasos: {a if a == b else str(a) + '–' + str(b)} "
        exigir(esperado in texto, f"escenario {ec['n']}: falta «{esperado}toques» en la configuración")
# atributos del filtro y color del fruto por tarjeta (reglas escritas aquí de nuevo, aparte de build.py)
atr = {}
for cl, n, rec, ip, an in re.findall(r'<article class="esc ([^"]*)" id="escenario-(\d+)" aria-label="[^"]*" data-rec="(\w+)" data-iphone="(\d)" data-android="(\d)"', raw):
    atr[int(n)] = (rec, ip, an, cl)
exigir(len(atr) == len(escs), "no pude leer los atributos de filtro de todas las tarjetas")
for ec in escs:
    s_ = ec["sistema"].lower()
    ip = "1" if ("iphone" in s_ or "los dos" in s_) else "0"
    an = "1" if ("android" in s_ or "los dos" in s_) else "0"
    rec = {"sí": "si", "no": "no"}.get(ec["recomendado"].strip().lower(), "cond")
    got = atr.get(ec["n"])
    exigir(got is not None and got[:3] == (rec, ip, an), f"escenario {ec['n']}: filtro {got} y se esperaba {(rec, ip, an)}")
    chip = {"sí": "ok", "medio": "mid", "bajo": "low"}.get(ec["fruto"].strip().lower())
    exigir(chip is not None, f"escenario {ec['n']}: fruto «{ec['fruto']}» sin color definido")
cls_fruto = re.findall(r'chip chip-fruto-(\w+)', raw)
res["chips_fruto"] = {k: cls_fruto.count(k) for k in sorted(set(cls_fruto))}
esperado_f = {}
for ec in escs:
    k = {"sí": "si", "medio": "medio", "bajo": "bajo"}.get(ec["fruto"].strip().lower())
    esperado_f[k] = esperado_f.get(k, 0) + 1
exigir(res["chips_fruto"] == dict(sorted(esperado_f.items())), f"chips de fruto {res['chips_fruto']} y el JSON dice {esperado_f}")
exigir(not re.search(r"red|rojo|danger|error|crit", " ".join(re.findall(r'class="([^"]*chip[^"]*)"', raw)), re.I), "un chip usa rojo")
# «En corto»: se lee del .md (aquí con otro código que build.py)
sec = re.search(r"^## En corto\s*\n(.*?)^## ", MD, re.S | re.M)
puntos = re.findall(r"^\d+\.\s+(.*\S)\s*$", sec.group(1), re.M) if sec else []
res["en_corto_en_md"] = len(puntos)
m = re.search(r'<ol class="corto">(.*?)</ol>', raw, re.S)
res["en_corto_en_pagina"] = len(re.findall(r"<li>", m.group(1))) if m else 0
exigir(len(puntos) == 6 and res["en_corto_en_pagina"] == len(puntos), f"«En corto»: .md {len(puntos)} puntos, página {res['en_corto_en_pagina']} (se esperaban 6)")
for pt in puntos:
    plano = " ".join(re.sub(r"\*\*|`", "", pt).split())
    exigir(plano in texto, f"«En corto» no aparece tal cual: {plano[:60]}")
exigir("**" not in raw.replace("**/", ""), "quedó un ** de Markdown sin convertir")
# marcas explicadas, texto de grupo y viñetas pedidas
for marca, expl in (("[V]", "leído"), ("[R]", "resumen"), ("[I]", "inferencia"), ("[NV]", "no verificado")):
    exigir(re.search(re.escape(marca) + r" " + expl, texto) is not None, f"la leyenda no explica {marca}")
for frase in ["La investigación de finerd (antes del servidor)",
              "Esta parte es de antes del servidor y contaba los toques con otra regla (copiar el mensaje contaba). Mandan los toques y los caminos de arriba.",
              "Las 13 decisiones de arriba (empezá por la 1, la 2 y la 12)",
              "Las 5 pruebas en tu teléfono de arriba (la 3 decide el buzón)",
              "¿Tenés dominio propio? Solo el correo reenviado lo pide.",
              "Con servidor, supuse que «una configuración única» se mide en toques y que el barbero no tiene computadora. La síntesis la revisó otro modelo (2 bloquean, 11 arreglar, 15 notas) y se aplicó todo antes de esta página.",
              "SINTESIS-servidor.md", "Investigación · " + D["fecha"], D["premisa"]]:
    exigir(" ".join(frase.split()) in texto, f"falta el texto pedido: {frase[:60]}")
exigir("Qué te recomiendo mirar" not in texto and 'id="recomendacion"' not in raw, "la sección «Qué te recomiendo mirar» sigue en la página")
exigir("Los seis caminos" not in texto, "siguen «Los seis caminos» de A5")
# índice: cada enlace #x tiene su id; cada sección nueva está en el índice
ancs = re.findall(r'<a href="#([\w-]+)"', raw)
ids = set(re.findall(r'\bid="([\w-]+)"', raw))
res["indice_enlaces"] = len(ancs)
exigir(all(a in ids for a in ancs), f"enlaces del índice sin destino: {[a for a in ancs if a not in ids]}")
for a in ["en-corto", "buzon", "opciones", "escenarios", "fases", "costo", "decisiones", "pruebas-telefono", "encontre", "comparar", "pido", "largo", "como"]:
    exigir(a in ancs, f"el índice no enlaza #{a}")
exigir(len(ids) == len(re.findall(r'\bid="([\w-]+)"', raw)), "hay ids repetidos")
# filtro presente
exigir(all(f'data-filtro="{f}"' in raw for f in ("todos", "rec", "iphone", "android")), "faltan botones del filtro")
exigir('data-filtro="todos" aria-pressed="true"' in raw, "el filtro no arranca en «Todos»")

res["fallos"] = fallos
print(json.dumps(res, ensure_ascii=False, indent=1))
print("VERIFICAR:", "FALLA (%d)" % len(fallos) if fallos else "OK")
sys.exit(1 if fallos else 0)
