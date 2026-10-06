import json, re, os, html, sys

# ---------- datos del servidor ----------
# La página LEE estos dos archivos; no se copia su texto aquí. Ruta por defecto: ../servidor relativa a este archivo
# (cuando se corre desde pagina/ en el repo). Desde una carpeta de trabajo, FINERD_SERVIDOR=/ruta/a/servidor python build.py
HERE = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = os.environ.get("FINERD_SERVIDOR") or os.path.join(HERE, "..", "servidor")
ESC_JSON = os.path.join(SERVIDOR, "escenarios.json")
SINTESIS = os.path.join(SERVIDOR, "SINTESIS-servidor.md")
for _p in (ESC_JSON, SINTESIS):
    if not os.path.isfile(_p):
        sys.exit("No encuentro " + _p + ". Poné FINERD_SERVIDOR=/ruta/a/finerd/servidor (la carpeta con escenarios.json y SINTESIS-servidor.md).")
D = json.load(open(ESC_JSON, encoding="utf-8"))
MD = open(SINTESIS, encoding="utf-8").read()

IM = json.load(open("imgs.json"))

def e(s):
    return html.escape(str(s), quote=False)

def ea(s):
    return html.escape(str(s), quote=True)

def md_inline(s):
    """Markdown mínimo: **negrita** y `código`. Todo lo demás se escapa."""
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

# «En corto»: se lee de SINTESIS-servidor.md (los puntos numerados bajo «## En corto»), no se copia aquí.
def en_corto(md):
    lines = md.splitlines()
    ini = None
    for k, l in enumerate(lines):
        if l.strip().lower() == "## en corto":
            ini = k
            break
    if ini is None:
        sys.exit("No encuentro «## En corto» en " + SINTESIS)
    items = []
    for l in lines[ini + 1:]:
        if l.startswith("## "):
            break
        m = re.match(r"^\d+\.\s+(.*\S)\s*$", l)
        if m:
            items.append(m.group(1))
    if not items:
        sys.exit("«## En corto» no tiene puntos numerados en " + SINTESIS)
    return items

CORTO = en_corto(MD)

# ---------- figuras (sin cambios) ----------
def fig(name, cap, q=None, cls="", alt=None, small=False):
    d=IM[name]
    alt=alt or cap
    alt=alt.replace('"','&quot;')
    cl="fig"+(" "+cls if cls else "")+(" sm" if small else "")
    qh=f'<span class="q"><b>Pregunta</b> <i>{q}</i></span>' if q else ""
    return (f'<figure class="{cl}"><div class="stage"><button class="zoom" type="button" aria-label="Ver grande: {alt}">'
            f'<img src="{d["uri"]}" width="{d["w"]}" height="{d["h"]}" alt="{alt}"></button></div>'
            f'<figcaption><span class="cap">{cap}</span>{qh}</figcaption></figure>')

F=dict(
 tienda4=fig("finerd-tienda-4-applepay.jpg","finerd en la App Store: «Track every Apple Pay tap»","¿Me mandás capturas de tu automatización de finerd?",cls="ph"),
 a2=fig("a2-camino-portapapeles.png","Camino del portapapeles. Es un esquema de la opción a, sin servidor; no es una captura de una app. «Automático» quiere decir «si el banco manda el dato»; cuenta 2 toques sin el de confirmar. No comprobado en iPhone.","¿Hacés la prueba 2 de A-pagos-solos §6 (1 minuto, con captura)? Esa prueba («Abrir app» → ¿aparece Homecoming?) decide si un atajo sin servidor abre la app; el buzón lo decide la prueba 3 de arriba. En iOS 27 la automatización se arma dentro del atajo.",cls="ph",alt="Esquema del camino del portapapeles, cuatro pasos"),
 tabs=fig("van-tabs-1.jpg","Tabs, lista de deudas (captura de venta de la App Store)","¿Una barra y una fecha de fin por deuda, como Tabs y Desdeuda?",cls="ph"),
 par1=fig("e-par-hoy-390-dia-1.jpg","Hoy de día: v7.55 y E1","¿v7.55 o E1?"),
 par2=fig("e-par-hoy-390-dia-2.jpg","Hoy de día: E2 y E3","De las cuatro Hoy, ¿cuál abrirías todos los días?"),
 e1=fig("e1-hoy-390-dia.png","E1 · Un número. 9–13 h, estimadas por agentes. El cambio más chico; pierde la tarifa por hora y la línea de cuotas.","¿Te sirve que Hoy muestre solo el pago y un botón?",cls="ph"),
 e2=fig("e2-hoy-390-dia.png","E2 · Lista. 22–32 h, estimadas por agentes. Cabe en una pantalla; rompe más pruebas y pierde la tarifa por hora y la línea de cuotas.","¿Preferís todo en lista, sin dibujos?",cls="ph"),
 e3=fig("e3-hoy-390-noche.png","E3 · Arte adelante, de noche. 13–18 h, estimadas por agentes. Menos palabras; el carrusel esconde deudas y pierde la línea de cuotas.","¿Arte al frente, o solo con todo el mes pagado?",cls="ph"),
 e3d=fig("e3-deudas-390-dia.png","E3 · Deudas en carrusel","¿Deudas en tarjetas que se pasan de lado, una por vez, o en lista?",cls="ph"),
 e2d=fig("e2-deudas-390-dia.png","E2 · Deudas con barra","¿Una barra de avance por deuda en la pestaña, o primero en la hoja de cada deuda?",cls="ph"),
)
def cmp(name,cap,wide=False,alt=None):
    return fig(name,cap,cls=("wide" if wide else "ph"),small=True,alt=alt)
C=dict(
 hd=cmp("e-comparar-hoy-390-dia.jpg","Hoy a 390 px de día: v7.55, E1, E2 y E3 lado a lado (capturas de las maquetas).",True),
 hn=cmp("e-comparar-hoy-390-noche.jpg","Hoy a 390 px de noche: v7.55, E1, E2 y E3 lado a lado (capturas de las maquetas).",True),
 tabs=cmp("cap-cr-tabs-1.jpg","Tabs: «Deudas» en oscuro con número grande amarillo (Google Play, captura 3)."),
 des=cmp("cap-la-desdeuda-1.jpg","Desdeuda: «Pagado el 24%», «Tasa anual 63% (estimada)» y «Registrar pago» (Google Play, captura 3)."),
 bac=cmp("cap-cr-bac-1.jpg","BAC: inicio con saldos a la derecha (Google Play, captura 2)."),
 bcr=cmp("cap-cr-bcr-1.jpg","BCR: inicio con ₡636.676,33 (recorte de una captura vieja; App Store, captura 2)."),
 nu=cmp("cap-la-nu-1.jpg","Nu Colombia: «Tu dinero» chico sobre el saldo y 4 botones (App Store, captura 3)."),
 yape=cmp("cap-la-yape-1.jpg","Yape (Perú): buscador, 12 íconos y banners (App Store, captura 1)."),
 fin=cmp("finerd-tienda-1-presupuesto.jpg","finerd, presupuesto: «Find where money leaks», dona de 81 % y «Planned», «Spent», «Remaining» (tu captura de la tienda)."),
)

# ---------- diagrama del buzón sellado (SVG en línea, a mano) ----------
# Vertical: a 390 px un diagrama horizontal con seis nodos no se lee. Columna izquierda = nodos; carril derecho = flechas laterales.
def candado(x, y, estado):
    """Ícono 14x10 (cuerpo) con el arco encima. Cerrado: arco con las dos patas. Abierto: la pata derecha no llega."""
    cls = "ic-open" if estado == "open" else "ic-seal"
    pata = "" if estado == "open" else " v3"
    return (f'<g class="{cls}" aria-hidden="true"><rect x="{x}" y="{y}" width="14" height="10" rx="2"/>'
            f'<path d="M{x+3} {y} v-3 a4 4 0 0 1 8 0{pata}"/></g>')

def tx(x, y, s, cls, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return f'<text class="{cls}" x="{x}" y="{y}"{a}>{e(s)}</text>'

def diagrama(flujo):
    if len(flujo) != 6:
        sys.exit("El diagrama está dibujado para 6 pasos de «flujo»; el JSON trae %d. Hay que rehacer diagrama() en build.py." % len(flujo))
    NX, NW, NH = 24, 206, 58
    R = NX + NW              # borde derecho de los nodos (230)
    LANE = R + 16            # carril derecho (246)
    CX = NX + 22             # eje de las flechas de la cadena (46)
    TXT = NX + 12
    # posiciones verticales
    zA = 2;  n1 = zA + 10; n2 = n1 + NH + 40; zA_f = n2 + NH + 10
    zB = zA_f + 40; n3 = zB + 10; n4 = n3 + NH + 40; zB_f = n4 + NH + 10
    zC = zB_f + 40; n5 = zC + 10; NH5 = 72; n6 = n5 + NH5 + 40; zC_f = n6 + NH + 10
    H = zC_f + 4
    out = []
    out.append(f'<svg viewBox="0 0 320 {H}" role="img" aria-label="Diagrama del buzón sellado: el aviso del banco sale del atajo del teléfono y llega abierto al servidor; el servidor lo cierra con el candado y guarda solo el sobre; la app lo baja cerrado, lo abre con la llave que nunca salió del teléfono y lo deja en Por confirmar.">')
    out.append('<defs>'
               '<marker id="d-ah-open" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path class="m-open" d="M0 1 L10 5 L0 9 z"/></marker>'
               '<marker id="d-ah-seal" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path class="m-seal" d="M0 0.5 L10 5 L0 9.5 z"/></marker>'
               '<marker id="d-ah-neu" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path class="m-neu" d="M0 1 L10 5 L0 9 z"/></marker>'
               '</defs>')
    # zonas
    def zona(y0, y1, rotulo):
        out.append(f'<rect class="d-zona" x="2" y="{y0}" width="316" height="{y1-y0}" rx="12"/>')
        cy = (y0 + y1) // 2
        out.append(f'<text class="d-z" transform="rotate(-90 14 {cy})" x="14" y="{cy+4}">{e(rotulo)}</text>')
    zona(zA, zA_f, "TU TELÉFONO")
    zona(zB, zB_f, "SERVIDOR")
    zona(zC, zC_f, "TU TELÉFONO")
    # nodos
    def nodo(y, h, titulo, lineas, borde="d-nodo", icono=None):
        g = [f'<g class="nodo">', f'<rect class="{borde}" x="{NX}" y="{y}" width="{NW}" height="{h}" rx="9"/>',
             tx(TXT, y + 21, titulo, "d-t")]
        for i, l in enumerate(lineas):
            g.append(tx(TXT, y + 38 + 14 * i, l, "d-s"))
        if icono:
            g.append(icono)
        g.append('</g>')
        out.append("".join(g))
    nodo(n1, NH, "Teléfono", ["crea un candado (se reparte)", "y una llave que no sale nunca"])
    nodo(n2, NH, "Atajo", ["lleva el código de depositar", "y manda el aviso al servidor"])
    nodo(n3, NH, "Servidor", ["lee el aviso un instante,", "filtra códigos y lo cierra"], borde="d-nodo-open")
    nodo(n4, NH, "Sobre", ["se guarda cerrado", "hasta 14 días"], borde="d-nodo-seal", icono=candado(R - 28, n4 + 14, "seal"))
    nodo(n5, NH5, "App", ["abre el sobre con tu llave", "y lee monto, fecha,", "comercio y referencia"])
    nodo(n6, NH, "«Por confirmar»", ["vos tocás Anotar o Descartar", "solo Anotar entra al plan"])
    # flechas: se acortan 5 px para que la punta toque el borde
    def vflecha(x, y0, y1, estilo):
        out.append(f'<line class="d-{estilo}" x1="{x}" y1="{y0}" x2="{x}" y2="{y1-5}" marker-end="url(#d-ah-{estilo})"/>')
    vflecha(CX, n1 + NH, n2, "neu")         # paso 2: pegás el código (local)
    vflecha(CX, n2 + NH, n3, "open")        # paso 2: el aviso viaja abierto
    vflecha(CX, n3 + NH, n4, "seal")        # paso 3: lo cierra
    vflecha(CX, n4 + NH, n5, "seal")        # paso 4: baja cerrado
    vflecha(CX, n5 + NH5, n6, "neu")        # paso 5: guarda lo leído (local)
    # carril derecho: candado y huellas (paso 1) hacia el servidor; «borra el sobre» (paso 5) hacia el sobre
    y1m = n1 + NH // 2; y3m = n3 + NH // 2
    out.append(f'<polyline class="d-open" fill="none" points="{R},{y1m} {LANE},{y1m} {LANE},{y3m} {R+5},{y3m}" marker-end="url(#d-ah-open)"/>')
    y5m = n5 + 36; y4m = n4 + NH // 2
    out.append(f'<polyline class="d-neu" fill="none" points="{R},{y5m} {LANE},{y5m} {LANE},{y4m} {R+5},{y4m}" marker-end="url(#d-ah-neu)"/>')
    # rótulos de flechas
    L = CX + 18
    out.append(tx(L, (n1 + NH + n2) // 2 + 4, "pegás el código al instalar", "d-l"))
    ya = n2 + NH
    out.append(candado(L, ya + 25 - 9, "open") + tx(L + 20, ya + 25, "viaja abierto", "d-lo"))
    out.append(tx(L, ya + 41, "el aviso entero del banco", "d-l"))
    ym = (n3 + NH + n4) // 2 + 4
    out.append(candado(L, ym - 9, "seal") + tx(L + 20, ym, "cerrado con el candado", "d-ls"))
    yb = n4 + NH
    out.append(candado(L, yb + 25 - 9, "seal") + tx(L + 20, yb + 25, "el sobre baja cerrado", "d-ls"))
    out.append(tx(L, yb + 41, "y la app lo abre con la llave", "d-l"))
    out.append(tx(L, (n5 + NH5 + n6) // 2 + 4, "guarda lo leído", "d-l"))
    # carril: textos
    out.append(candado(LANE + 8, y1m + 31, "open"))
    out.append(tx(LANE + 8, y1m + 59, "candado", "d-lo"))
    out.append(tx(LANE + 8, y1m + 72, "+ huellas", "d-lo"))
    yz = (zB_f + zC) // 2
    out.append(tx(LANE + 8, yz - 2, "borra", "d-l"))
    out.append(tx(LANE + 8, yz + 11, "el sobre", "d-l"))
    # insignias con el número del paso (encima de las líneas)
    def insignia(x, y, n):
        out.append(f'<circle class="d-bd" cx="{x}" cy="{y}" r="9"/><text class="d-bt" x="{x}" y="{y+4}">{n}</text>')
    insignia(CX, (n1 + NH + n2) // 2, 2)
    insignia(CX, n2 + NH + 25 - 4, 2)
    insignia(CX, (n3 + NH + n4) // 2, 3)
    insignia(CX, n4 + NH + 25 - 4, 4)
    insignia(CX, (n5 + NH5 + n6) // 2, 5)
    insignia(LANE, y1m + 12, 1)
    insignia(LANE, n5 + 14, 5)
    out.append('</svg>')
    return "".join(out)

def muestra(estilo):
    """Muestra de la leyenda: línea con punta y, si lleva, candado."""
    if estilo == "open":
        return ('<svg viewBox="0 0 54 22" aria-hidden="true"><line class="d-open" x1="2" y1="12" x2="26" y2="12"/>'
                '<polygon class="m-open" points="24,8 33,12 24,16"/>' + candado(38, 10, "open") + '</svg>')
    if estilo == "seal":
        return ('<svg viewBox="0 0 54 22" aria-hidden="true"><line class="d-seal" x1="2" y1="12" x2="25" y2="12"/>'
                '<polygon class="m-seal" points="23,7.5 33,12 23,16.5"/>' + candado(38, 10, "seal") + '</svg>')
    return ('<svg viewBox="0 0 54 22" aria-hidden="true"><line class="d-neu" x1="2" y1="12" x2="28" y2="12"/>'
            '<polygon class="m-neu" points="26,8 35,12 26,16"/></svg>')

def bloque_diagrama(flujo):
    return (
        '<figure class="diag">'
        + diagrama(flujo)
        + '<ul class="leyenda">'
        + '<li>' + muestra("open") + '<span><b>Abierto:</b> el servidor lo puede leer.</span></li>'
        + '<li>' + muestra("seal") + '<span><b>Cerrado:</b> solo se abre con la llave de tu teléfono.</span></li>'
        + '<li>' + muestra("neu") + '<span><b>Gris:</b> pasa dentro de tu teléfono o es una orden, sin el aviso.</span></li>'
        + '</ul>'
        + '<figcaption>El aviso viaja por https (nadie en la red lo lee) y llega abierto al servidor; de ahí en adelante va cerrado; la llave nunca sale del teléfono. Es el camino del atajo; con correo reenviado, también lo ven tu proveedor de correo y Cloudflare. Los números son los pasos de abajo; el 6, «Apagar», no se dibuja.</figcaption>'
        + '</figure>')

# ---------- escenarios ----------
def clase_fruto(f):
    f = f.strip().lower()
    return {"sí": "si", "si": "si", "medio": "medio", "bajo": "bajo"}.get(f)

def clase_rec(r):
    r = r.strip().lower()
    if r in ("sí", "si"):
        return "si"
    if r == "no":
        return "no"
    return "cond"

def sistema_flags(s):
    low = s.lower()
    dos = "los dos" in low
    return ("iphone" in low or dos), ("android" in low or dos)

def pasos_conf(ec):
    a, b = ec.get("pasos_min"), ec.get("pasos_max")
    if a is None or b is None:
        return ""
    rango = str(a) if a == b else f"{a}–{b}"
    unidad = "toque" if (a == b == 1) else "toques"
    return f'<span class="pasos-conf">Pasos: {rango} {unidad}</span>'

def tarjeta(ec):
    ip, an = sistema_flags(ec["sistema"])
    rc = clase_rec(ec["recomendado"])
    fc = clase_fruto(ec["fruto"])
    fchip = f'<span class="chip chip-fruto-{fc}">Fruto seguro: {e(ec["fruto"])}</span>' if fc else f'<span class="chip chip-sis">Fruto seguro: {e(ec["fruto"])}</span>'
    conf = e(ec["configuracion"])
    pc = pasos_conf(ec)
    if pc:
        conf += "<br>" + pc
    filas = [
        ("Qué captura", e(ec["captura"])),
        ("Configuración", conf),
        ("Toques por pago", e(ec["toques_por_pago"])),
        ("Fruto, por qué", e(ec["fruto_por_que"])),
        ("Qué ve el servidor", e(ec["ve_el_servidor"])),
        ("Con (c)", e(ec["con_c"])),
        ("Costo", e(ec["costo_mes"])),
        ("Falta probar", e(ec["falta_probar"])),
        ("Marca", e(ec["marca"])),
    ]
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in filas)
    return (f'<article class="esc rec-{rc}" id="escenario-{ec["n"]}" aria-label="Escenario {ec["n"]}" '
            f'data-rec="{rc}" data-iphone="{1 if ip else 0}" data-android="{1 if an else 0}">'
            f'<header><span class="num">{ec["n"]}</span><h5>{e(ec["titulo"])}</h5>'
            f'<div class="chips"><span class="chip chip-sis">{e(ec["sistema"])}</span>{fchip}'
            f'<span class="chip chip-rec-{rc}">Recomendado: {e(ec["recomendado"])}</span></div></header>'
            f'<dl>{dl}</dl></article>')

def grupos_escenarios():
    titulos = {f["n"]: f["titulo"] for f in D["fases"]}
    nums = sorted({ec["fase"] for ec in D["escenarios"]})
    out = []
    for n in nums:
        tit = f"Fase {n} · {titulos[n]}" if n in titulos else f"Fase {n}"
        cards = "\n".join(tarjeta(ec) for ec in D["escenarios"] if ec["fase"] == n)
        out.append(f'<div class="grupo-fase" data-fase="{n}"><h4>{e(tit)}</h4>\n{cards}\n</div>')
    return "\n".join(out)

# ---------- opciones a, b, c ----------
def opciones():
    d1 = D["decisiones"][0]
    m = re.search(r"\(([abc])\)", d1["recomendacion"])
    if not m:
        sys.exit("No encuentro la letra recomendada en decisiones[0].recomendacion: " + d1["recomendacion"])
    rec = m.group(1)
    lis = []
    for letra in sorted(D["opciones"]):
        es = letra == rec
        marca = ('<span class="tagfila"><span class="tag tag-rec">Recomendada</span><span class="nota">decisión 1</span></span>' if es else "")
        cl = ' class="rec"' if es else ""
        lis.append(f'<li{cl}><span class="letra">{e(letra)}</span><div>{marca}<span>{e(D["opciones"][letra])}</span></div></li>')
    return '<ul class="opts">' + "".join(lis) + '</ul>'

# ---------- fases ----------
def fases():
    out = []
    for f in D["fases"]:
        lis = "".join(f"<li>{e(x)}</li>" for x in f["que_entra"])
        out.append(f'<article class="fase" id="fase-{f["n"]}"><h4>Fase {f["n"]} · {e(f["titulo"])}</h4><ul>{lis}</ul>'
                   f'<p class="destraba"><b>La destraba:</b> {e(f["la_destraba"])}</p></article>')
    return '<div class="fases">' + "".join(out) + '</div>'

# ---------- costo ----------
ETIQ_COSTO = {"lo_nuevo": "Lo nuevo", "con_4_a_12_versiones": "Con 4 a 12 versiones al mes", "con_30_versiones": "Con 30 versiones al mes"}
def costo():
    c = D["costo"]
    filas = []
    for k, v in c.items():
        if k in ("nota", "frase"):
            continue
        filas.append(f'<div><dt>{e(ETIQ_COSTO.get(k, k.replace("_", " ").capitalize()))}</dt><dd>{e(v)}</dd></div>')
    nota = f'<p class="nota">{e(c["nota"])}</p>' if c.get("nota") else ""
    return '<dl class="costo">' + "".join(filas) + '</dl>' + nota

# ---------- decisiones y pruebas ----------
def decisiones():
    lis = []
    for d in D["decisiones"]:
        lis.append(f'<li id="decision-{d["n"]}"><p class="preg"><b>{e(d["pregunta"])}</b></p>'
                   f'<p><span class="et">Recomendación</span>{e(d["recomendacion"])}</p>'
                   f'<p><span class="et">Por qué</span>{e(d["por_que"])}</p></li>')
    return '<ol class="dec">' + "".join(lis) + '</ol>'

def pruebas():
    return '<ol class="pruebas">' + "".join(f"<li>{e(p)}</li>" for p in D["pruebas_telefono"]) + '</ol>'

def flujo_texto():
    lis = []
    for p in D["flujo"]:
        m = re.match(r"^(Paso \d+:)\s*(.*)$", p, flags=re.S)
        lis.append(f'<li><b>{e(m.group(1))}</b> {e(m.group(2))}</li>' if m else f"<li>{e(p)}</li>")
    return '<ol class="pasos">' + "".join(lis) + '</ol>'

PALABRAS = {2:"dos",3:"tres",4:"cuatro",5:"cinco",6:"seis",7:"siete",8:"ocho",9:"nueve",10:"diez",11:"once",12:"doce",13:"trece",14:"catorce",15:"quince"}
def palabra(n):
    return PALABRAS.get(n, str(n))
N_DEC = len(D["decisiones"])
N_PRU = len(D["pruebas_telefono"])
N_ESC = len(D["escenarios"])

CSS = open("estilo.css").read()
JS = open("visor.js").read()

CORTO_HTML = '<ol class="corto">' + "".join(f"<li>{md_inline(x)}</li>" for x in CORTO) + '</ol>'

HTML = f'''<title>finerd y Homecoming</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&amp;family=Young+Serif&amp;display=swap">
<style>
{CSS}
</style>

<div class="wrap" lang="es-CR">

<header class="cab">
<p class="eyebrow">Investigación · {e(D["fecha"])}</p>
<h1>finerd y Homecoming</h1>
<p class="lead">{e(D["premisa"])}</p>
<p class="aviso"><b>Nada se construyó. No comprobado en iPhone ni en Android; esta página tampoco está comprobada en el visor de la app de Claude ni en un iPhone. Toques: siempre contando el de confirmar. [NV] = no verificado.</b></p>
<p class="aviso">Te toca, en este orden: decisión <a href="#decision-1">1</a> (a, b o c), <a href="#decision-2">2</a> (el buzón solo si pasa tu prueba de 15 minutos) y <a href="#decision-12">12</a> (¿te sirven 26–31 toques de configuración?); después, la prueba <a href="#pruebas-telefono">3</a>. Diseñé con (b) porque te la recomiendo; decidís vos.</p>
<nav class="indice" aria-label="En esta página">
<div class="ind-g"><p class="eyebrow ind-t">Con servidor</p>
<a href="#en-corto">En corto</a>
<a href="#buzon">Buzón sellado</a>
<a href="#opciones">Opciones</a>
<a href="#escenarios">Escenarios</a>
<a href="#fases">Fases</a>
<a href="#costo">Costo</a>
<a href="#decisiones">Decisiones</a>
<a href="#pruebas-telefono">Pruebas</a>
</div>
<div class="ind-g"><p class="eyebrow ind-t">Antes del servidor</p>
<a href="#encontre">Lo que encontré</a>
<a href="#comparar">Para comparar</a>
</div>
<div class="ind-g"><p class="eyebrow ind-t">Al final</p>
<a href="#pido">Lo que te pido</a>
<a href="#largo">Dónde está lo largo</a>
<a href="#como">Cómo llegué aquí</a>
</div>
</nav>
<p class="nota">Tocá cualquier imagen para verla grande.</p>
</header>

<main>

<section id="servidor">
<p class="eyebrow">Para decidir</p>
<h2>Con servidor: qué construir y en qué orden</h2>
<p class="nota">Marcas: [V] leído en la fuente o probado · [R] resumen de un buscador · [I] inferencia mía · [NV] no verificado.</p>

<h3 id="en-corto">En corto</h3>
{CORTO_HTML}

<h3 id="buzon">Cómo funciona el buzón sellado</h3>
{bloque_diagrama(D["flujo"])}
{flujo_texto()}

<h3 id="opciones">Las {palabra(len(D["opciones"]))} opciones</h3>
<p class="sub">Qué puede ver el servidor con cada una.</p>
{opciones()}

<h3 id="escenarios">Los {palabra(N_ESC)} escenarios</h3>
<div class="regla"><span class="eyebrow et">Regla de toques</span>{e(D["regla_toques"])}</div>
<div class="filtro" role="group" aria-label="Filtrar escenarios">
<button type="button" data-filtro="todos" aria-pressed="true">Todos</button>
<button type="button" data-filtro="rec" aria-pressed="false">Recomendados</button>
<button type="button" data-filtro="iphone" aria-pressed="false">iPhone</button>
<button type="button" data-filtro="android" aria-pressed="false">Android</button>
</div>
<p class="filtro-estado" id="filtro-estado" role="status" aria-live="polite">Mostrando {N_ESC} de {N_ESC} escenarios.</p>
{grupos_escenarios()}

<h3 id="fases">Por fases</h3>
{fases()}

<h3 id="costo">Costo</h3>
{costo()}

<h3 id="decisiones">Lo que tenés que decidir</h3>
{decisiones()}

<h3 id="pruebas-telefono">Pruebas en tu teléfono</h3>
{pruebas()}
</section>

<section id="anterior" class="grupo">
<p class="eyebrow">Antes del servidor</p>
<h2>La investigación de finerd (antes del servidor)</h2>
<p class="grupo-aviso">Esta parte es de antes del servidor y contaba los toques con otra regla (copiar el mensaje contaba). Mandan los toques y los caminos de arriba.</p>
</section>

<section id="encontre">
<p class="eyebrow">Los cinco temas</p>
<h2>Lo que encontré</h2>

<h3>Pagos que se anotan solos</h3>
<p class="sub">¿Se puede copiar lo de anotar pagos solo? Sin servidor.</p>
<ul>
<li><b>finerd no lee el banco:</b> un atajo manda cada pago con Apple Pay (o, desde iOS 27, el aviso del banco) a su servidor y a OpenAI. Pro: USD 14,99 al mes.</li>
<li><b>iPhone, cero toques: no.</b> Sin servidor, lo único es un atajo que copia el dato y abre Homecoming: 3 toques, 4 si hay que elegir la deuda; depende de que «Abrir app» liste a Homecoming [NV]. Wallet (desde iOS 17) y «Mensaje» pueden correr sin preguntar si se activa (y quizá también cada acción); «Notificación» (iOS 27) puede pedir un toque por aviso.</li>
<li><b>Android: sí, sin app nativa:</b> copiar el SMS y pegarlo, 4 toques (5 con deuda). «Compartir a Homecoming» desde Mensajes de Google no está confirmado. Solo Chrome o Samsung Internet; antes, arreglar <code>sw.js</code>.</li>
<li><b>Hoy «Ya pagué» ya son 2 toques.</b> Nada de esto ahorra toques: trae el monto real, la fecha y los pagos que no son la cuota.</li>
<li><b>Cero toques</b> solo con app nativa (Apple US$99 al año; Google US$25 una vez, 12 probadores por 14 días, un Android físico; quizá cuenta de empresa [NV]) o con un servidor que vea tus montos (ver la decisión de arriba).</li>
<li><b>«Pegar» + «Por confirmar»:</b> días con pruebas (orden de magnitud mío).</li>
</ul>
<p class="lema">Para la gente: «la app prepara lo aburrido; vos lo confirmás con un toque».</p>
{F["tienda4"]}
{F["a2"]}

<h3>Qué más traer</h3>
<p class="sub">Sin servidor, sin cuenta. Numerado como en <code>B-funciones.md</code> §3.</p>
<ol>
<li>«Por confirmar»: lo pegado queda listo; un toque guarda, otro descarta.</li>
<li>Ya está: «Ya pagué» lleno en Hoy; si querés, «¿Ya pagaste? Sí / Otro monto» el día que vence.</li>
<li>Cuadrar con el estado de cuenta una vez al mes, sin culpa (toca el motor: spec y <code>mathcheck</code> antes).</li>
<li>Ocultar montos con un toque.</li>
<li>«Cómo se paga» en cada deuda: IBAN con «Copiar».</li>
<li>Recordar nombres («Automercado → comida»), local.</li>
<li>Pegar tu lista de deudas desde Excel, Notas o WhatsApp.</li>
<li>Atajos del ícono en Android («Ya pagué», «Pegar aviso»).</li>
</ol>
<p><b>No traer:</b> conectar bancos, IA, Siri y widgets (imposible en PWA), suscripciones, inversiones, crédito, varias monedas (propuesta aparte).</p>

<h3>Idiomas</h3>
<p>finerd pasó a 29 idiomas el 3 de octubre y no se sabe cómo. Homecoming puede ir a más en el mismo archivo (+16 KB por idioma), pero antes hay que limpiar unos 20 lugares que asumen solo español e inglés: semanas el tercero, días los siguientes (orden de magnitud, sin plan contra el código).</p>
<p>Ahora no se construye nada: solo convenciones para el código nuevo y una decisión, que un respaldo con otro idioma no se rechace entero.</p>

<h3>¿Está al nivel?</h3>
<ol>
<li>Ninguna de las 26 apps tiene arte tico, y las cinco cosas juntas (horas, plan de salida, voseo, sin cuenta, arte) no están en ninguna. De Tabs y Desdeuda solo hay capturas de venta.</li>
<li><b>A la par</b> en jerarquía, contraste, claro/oscuro y primer uso; <b>por encima</b> en acción visible, ✓ con palabra, arte y tono tico.</li>
<li><b>Por debajo</b> en lo medido: 2 a 6 veces más palabras por pantalla que finerd, pulido, y probablemente el texto grande del iPhone.</li>
<li>Tabs (tica; vosea en su ficha de Play y tutea dentro; colones; sin cuenta) y Desdeuda (bola de nieve y avalancha, sin cuenta) son la competencia cercana y muestran el avance por deuda; ninguna de las 26 lo hace: patrón para traer.</li>
</ol>
{F["tabs"]}

<h3>Tres direcciones de interfaz</h3>
<p class="sub">Maquetas en copia: nada va a tu enlace.</p>
{F["par1"]}
{F["par2"]}
{F["e1"]}
{F["e2"]}
{F["e3"]}
{F["e3d"]}
{F["e2d"]}
<p><b>Recomendación (criterio, no dato):</b> E1 como base, devolviéndole a Hoy lo que quita; E3 solo con todo el mes pagado; E2 como referencia. Las horas como la cifra grande de Hoy ya lo decidiste (6l D2-A). Probar con 5 personas.</p>
</section>

<section id="comparar">
<p class="eyebrow">Imágenes</p>
<h2>Para comparar</h2>
<p>Capturas de venta de las tiendas y de las maquetas, para mirar una al lado de otra.</p>
<h3>Nuestras maquetas</h3>
<div class="grid2">
{C["hd"]}
{C["hn"]}
</div>
<h3>Apps de deudas</h3>
<div class="grid2">
{C["tabs"]}
{C["des"]}
</div>
<h3>Bancos ticos</h3>
<div class="grid2">
{C["bac"]}
{C["bcr"]}
</div>
<h3>Latinoamérica</h3>
<div class="grid2">
{C["nu"]}
{C["yape"]}
</div>
<h3>finerd</h3>
<div class="grid2">
{C["fin"]}
</div>
</section>

<section id="pido">
<p class="eyebrow">Te toca a vos</p>
<h2>Lo que te pido</h2>
<ul class="pido-nuevo">
<li>Las {N_DEC} decisiones de arriba (empezá por la 1, la 2 y la 12)</li>
<li>Las {N_PRU} pruebas en tu teléfono de arriba (la 3 decide el buzón)</li>
<li>¿Tenés dominio propio? Solo el correo reenviado lo pide.</li>
</ul>
<ol class="pido">

<li>Prueba 2 de <code>A-pagos-solos</code> §6 (1 minuto: Atajos → «Abrir app» → ¿aparece Homecoming?): decide si un atajo sin servidor abre la app; «Pegar» a mano no depende de ella. La 1 y la 4 ya están en las 5 de arriba.</li>
<li>Capturas de tu automatización de finerd.</li>
<li>Las 8 preguntas de interfaz, una por imagen en «¿Está al nivel?» y «Tres direcciones».</li>

<li>Confirmar la nota de modelos: el grande dirige (decide, da los briefs, lee el diff, hace la revisión final) y el rápido ejecuta (escribe, edita, verifica). La revisión independiente la hace otro modelo que el autor.</li>
<li>Decidir si se borra <code>docs/respaldo-auto/8abb48eb/</code> (copias del hook de respaldo).</li>
<li>Opcional: cinco capturas o grabaciones de 10 s de apps que ya tenés (lista en <code>vanguardia/SINTESIS-vanguardia.md</code> §6).</li>
</ol>
</section>

<section id="largo">
<p class="eyebrow">Archivos</p>
<h2>Dónde está lo largo</h2>
<p>En el repo Homecoming, rama <code>claude/investigacion-finerd</code>, carpeta:</p>
<p class="ruta"><code>docs/investigacion/2026-10-05/finerd/</code></p>
<p><code>LEEME.md</code> dice qué hay: informes, escépticos, cinco pasadas del revisor y 128 imágenes (todas ≤ 400 KB y dentro de los informes). Lo largo está en <code>SINTESIS.md</code>.</p>
<p>Con servidor, la carpeta:</p>
<p class="ruta"><code>docs/investigacion/2026-10-05/finerd/servidor/</code></p>
<p>Ahí están <code>SINTESIS-servidor.md</code>, los informes S1 a S6 con sus escépticos y la revisión final (<code>escepticos/revisor-sintesis.md</code>). Esta página lee <code>escenarios.json</code>, que está en la misma carpeta.</p>
</section>

<section id="como">
<p class="eyebrow">Dudas y sesgos</p>
<h2>Cómo llegué aquí</h2>
<p>Con servidor, supuse que «una configuración única» se mide en toques y que el barbero no tiene computadora. La síntesis la revisó otro modelo (2 bloquean, 11 arreglar, 15 notas) y se aplicó todo antes de esta página.</p>
<p><b>Supuse</b> que te importa más A, que querías una recomendación con dudas y que 6j pesaba más para vos que los cero toques; era al revés. Ahora supongo tu criterio: fruto seguro y una sola configuración.</p>
<p><b>Pesé más</b> lo medido y la fuente primaria que el buscador; la ley tica y la guía de Apple (el POST existe) que las muestras de SMS, que no hay; y a escépticos y revisor.</p>
<p><b>Dudo</b> del camino de iPhone (una sola fuente, sin prueba), de qué entrega el disparador «Correo», de si corre sin preguntar con el POST, de qué bancos avisan por correo cada pago de deuda y de las horas de las maquetas. Hasta que abriste los hosts no vi pantallas de 22 de las 26 apps ni de Tabs; las capturas de venta que vi después cambian detalles, no el veredicto.</p>
<p><b>Sesgos:</b> fuentes en inglés y de EE. UU./Europa; gusto por «menos es más», que empuja a E1; ganas de quedar bien con el producto; cautela con la privacidad, que me hizo cerrar una puerta que era tuya; preferencia por lo verificable en documentos, que favorece el correo sobre el SMS, aunque el SMS pueda ser más común entre la gente a la que va la app.</p>
</section>

</main>
</div>

<div id="visor" hidden role="dialog" aria-modal="true" aria-label="Imagen ampliada">
<button id="visor-cerrar" type="button">Cerrar</button>
</div>

<script>
{JS}
</script>
'''
open("finerd-y-homecoming.html","w",encoding="utf-8").write(HTML)
print("bytes",len(HTML.encode()), "escenarios", N_ESC, "decisiones", N_DEC, "pruebas", N_PRU, "en_corto", len(CORTO))
