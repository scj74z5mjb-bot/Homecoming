"""Prueba la página en Chromium a 390, 360 y 320 px, en claro y oscuro: sin scroll horizontal, sin errores de consola,
nada fuera de pantalla, el filtro de escenarios, el diagrama (texto dentro de los nodos, sin encimes) y el visor de imágenes.
Uso: [FINERD_SERVIDOR=/ruta/a/servidor] [CHROME=/ruta/al/chrome] python prueba_visor.py [archivo.html]
Deja prueba-envuelta.html (la página dentro del esqueleto de publicación) y las capturas shot-*.png en la carpeta actual.
Sale con código 1 si algo falla."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
from PIL import Image

CH = os.environ.get("CHROME") or "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"
HTML = sys.argv[1] if len(sys.argv) > 1 else "finerd-y-homecoming.html"
HERE = os.path.dirname(os.path.abspath(__file__))
SERVIDOR = os.environ.get("FINERD_SERVIDOR") or os.path.join(HERE, "..", "servidor")
D = json.load(open(os.path.join(SERVIDOR, "escenarios.json"), encoding="utf-8"))
body = open(HTML, encoding="utf-8").read()
skel = '''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui;background:#fafafa}img{max-width:100%}[hidden]{display:none!important}</style></head><body>''' + body + '</body></html>'
open("prueba-envuelta.html", "w", encoding="utf-8").write(skel)

# Lo que debe mostrar cada botón del filtro, calculado aquí a partir del JSON (regla pedida: Android = «sistema» incluye Android o «Los dos»).
def sis(s):
    low = s.lower()
    return ("iphone" in low or "los dos" in low), ("android" in low or "los dos" in low)
ESPERADO = {
    "todos": sorted(e["n"] for e in D["escenarios"]),
    "rec": sorted(e["n"] for e in D["escenarios"] if e["recomendado"].strip().lower() != "no"),
    "iphone": sorted(e["n"] for e in D["escenarios"] if sis(e["sistema"])[0]),
    "android": sorted(e["n"] for e in D["escenarios"] if sis(e["sistema"])[1]),
}

JS_CHECK = """() => {
  const vw = document.documentElement.clientWidth;
  const out = [];
  document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width>0 && (r.right > vw + 0.5 || r.left < -0.5) && !e.closest('#visor')) out.push([e.tagName, (e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||'', Math.round(r.left), Math.round(r.right)]);
  });
  return {vw, sw: document.documentElement.scrollWidth, bsw: document.body.scrollWidth, fuera: out.slice(0,8), nfuera: out.length, h: document.documentElement.scrollHeight};
}"""

JS_VISIBLES = """() => Array.from(document.querySelectorAll('.esc')).filter(c => !c.hidden && getComputedStyle(c).display !== 'none' && c.getBoundingClientRect().height > 0).map(c => Number(c.id.replace('escenario-','')))"""

JS_DIAGRAMA = """() => {
  const svg = document.querySelector('figure.diag svg');
  const vb = svg.viewBox.baseVal, sr = svg.getBoundingClientRect();
  const k = sr.width / vb.width;
  const U = r => ({l:(r.left-sr.left)/k, r:(r.right-sr.left)/k, t:(r.top-sr.top)/k, b:(r.bottom-sr.top)/k});
  const probs = [];
  const textos = Array.from(svg.querySelectorAll('text')).filter(t => !t.classList.contains('d-bt'));
  const cajas = textos.map(t => ({el:t, txt:t.textContent, ...U(t.getBoundingClientRect())}));
  // 1) todo dentro del viewBox
  const todo = Array.from(svg.querySelectorAll('text, circle, g[class^="ic-"], rect, polyline, line'));
  todo.forEach(el => { const u = U(el.getBoundingClientRect()); if (u.l < -1 || u.t < -1 || u.r > vb.width + 1 || u.b > vb.height + 1) probs.push(['fuera del viewBox', el.tagName, (el.textContent||'').slice(0,20), Math.round(u.l), Math.round(u.r)]); });
  // 2) el texto de cada nodo cabe en su rectángulo, con 6 unidades de aire a la derecha
  svg.querySelectorAll('g.nodo').forEach(g => {
    const rc = U(g.querySelector('rect').getBoundingClientRect());
    g.querySelectorAll('text').forEach(t => { const u = U(t.getBoundingClientRect());
      if (u.r > rc.r - 6 || u.l < rc.l || u.t < rc.t || u.b > rc.b) probs.push(['texto no cabe en el nodo', t.textContent, Math.round(u.r), Math.round(rc.r)]); });
    // el ícono de candado del nodo no pisa el texto
    g.querySelectorAll('g[class^="ic-"]').forEach(ic => { const iu = U(ic.getBoundingClientRect());
      g.querySelectorAll('text').forEach(t => { const u = U(t.getBoundingClientRect()); if (u.l < iu.r && u.r > iu.l && u.t < iu.b && u.b > iu.t) probs.push(['ícono pisa texto', t.textContent]); }); });
  });
  // 3) rótulos, insignias e íconos sin encimarse
  const items = [];
  cajas.filter(c => !c.el.closest('g.nodo')).forEach(c => items.push({n:'texto «'+c.txt+'»', l:c.l, r:c.r, t:c.t, b:c.b}));
  svg.querySelectorAll('circle.d-bd').forEach((c,i) => { const u = U(c.getBoundingClientRect()); items.push({n:'insignia '+(i+1), ...u}); });
  svg.querySelectorAll('g[class^="ic-"]').forEach((c,i) => { if (!c.closest('g.nodo')) { const u = U(c.getBoundingClientRect()); items.push({n:'candado '+(i+1), ...u}); } });
  for (let i = 0; i < items.length; i++) for (let j = i+1; j < items.length; j++) {
    const a = items[i], b = items[j];
    const w = Math.min(a.r,b.r) - Math.max(a.l,b.l), h = Math.min(a.b,b.b) - Math.max(a.t,b.t);
    if (w > 0.5 && h > 0.5) probs.push(['se encima', a.n, b.n, Math.round(w*10)/10, Math.round(h*10)/10]);
  }
  // 4) ninguna flecha cruza un rótulo ni un texto de nodo
  const segs = [];
  svg.querySelectorAll('line').forEach(l => segs.push([+l.getAttribute('x1'), +l.getAttribute('y1'), +l.getAttribute('x2'), +l.getAttribute('y2')]));
  svg.querySelectorAll('polyline').forEach(p => { const pts = p.getAttribute('points').trim().split(/\\s+/).map(s => s.split(',').map(Number)); for (let i = 0; i < pts.length-1; i++) segs.push([pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1]]); });
  cajas.forEach(c => segs.forEach(s => {
    const x0 = Math.min(s[0],s[2]), x1 = Math.max(s[0],s[2]), y0 = Math.min(s[1],s[3]), y1 = Math.max(s[1],s[3]);
    if (x1 >= c.l && x0 <= c.r && y1 >= c.t && y0 <= c.b) probs.push(['flecha cruza texto', c.txt, s.map(Math.round).join(',')]);
  }));
  return {k: Math.round(k*100)/100, vb: [vb.width, vb.height], textos: cajas.length, nodos: svg.querySelectorAll('g.nodo').length, probs, tam_min_px: Math.min(...textos.map(t => parseFloat(getComputedStyle(t).fontSize) * k)).toFixed(1), figura_bsw: document.querySelector('figure.diag').scrollWidth, figura_cw: document.querySelector('figure.diag').clientWidth};
}"""

async def filtrar(pg, f):
    await pg.locator(f'.filtro button[data-filtro="{f}"]').click()
    await pg.wait_for_timeout(60)
    vis = sorted(await pg.evaluate(JS_VISIBLES))
    estado = await pg.locator("#filtro-estado").inner_text()
    pres = await pg.evaluate("()=>Array.from(document.querySelectorAll('.filtro button')).map(b=>[b.dataset.filtro,b.getAttribute('aria-pressed')])")
    grupos = await pg.evaluate("()=>Array.from(document.querySelectorAll('.grupo-fase')).map(g=>({fase:g.dataset.fase,oculto:g.hidden||getComputedStyle(g).display==='none',tarjetas:g.querySelectorAll('.esc:not([hidden])').length}))")
    return vis, estado, pres, grupos

async def main():
    fallos = []
    def exigir(c, m):
        if not c: fallos.append(m)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        res = {}
        for w, scheme in [(390, "light"), (390, "dark"), (360, "light"), (360, "dark"), (320, "light"), (320, "dark")]:
            ctx = await b.new_context(viewport={"width": w, "height": 844}, color_scheme=scheme, device_scale_factor=2, is_mobile=True, has_touch=True)
            pg = await ctx.new_page()
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto("file://" + os.path.abspath("prueba-envuelta.html"))
            await pg.wait_for_timeout(500)
            key = f"{w}-{scheme}"
            r = await pg.evaluate(JS_CHECK)
            r["errs"] = [e for e in errs if "fonts" not in e.lower() and "net::" not in e.lower()]
            r["figtree_cargada"] = await pg.evaluate("()=>document.fonts.check('12px Figtree')")
            exigir(r["sw"] == r["vw"] and r["bsw"] <= r["vw"], f"{key}: scroll horizontal (scrollWidth {r['sw']} / ancho {r['vw']})")
            exigir(r["nfuera"] == 0, f"{key}: {r['nfuera']} elementos fuera de pantalla {r['fuera'][:3]}")
            exigir(not r["errs"], f"{key}: errores de consola {r['errs']}")
            # contenido
            r["tarjetas"] = await pg.locator(".esc").count()
            exigir(r["tarjetas"] == len(D["escenarios"]), f"{key}: {r['tarjetas']} tarjetas")
            exigir(await pg.locator(".dec li").count() == len(D["decisiones"]), f"{key}: decisiones")
            # diagrama
            d = await pg.evaluate(JS_DIAGRAMA)
            r["diagrama"] = d
            exigir(not d["probs"], f"{key}: diagrama {d['probs'][:4]}")
            exigir(d["nodos"] == len(D["flujo"]), f"{key}: nodos {d['nodos']}")
            exigir(d["figura_bsw"] <= d["figura_cw"], f"{key}: el diagrama se desborda de su figura")
            exigir(float(d["tam_min_px"]) >= 8.5, f"{key}: texto del diagrama de {d['tam_min_px']} px")
            # filtro
            ok_filtro = {}
            for f in ["android", "iphone", "rec", "todos"]:
                vis, estado, pres, grupos = await filtrar(pg, f)
                ok = vis == ESPERADO[f]
                exigir(ok, f"{key}: filtro {f}: se ven {vis} y se esperaban {ESPERADO[f]}")
                exigir(estado == f"Mostrando {len(ESPERADO[f])} de {len(D['escenarios'])} escenarios.", f"{key}: estado del filtro «{estado}»")
                exigir([x for x in pres if x[1] == "true"] == [[f, "true"]], f"{key}: aria-pressed {pres}")
                exigir(all(g["oculto"] == (g["tarjetas"] == 0) for g in grupos), f"{key}: títulos de fase mal ocultos {grupos}")
                rr = await pg.evaluate(JS_CHECK)
                exigir(rr["sw"] == rr["vw"] and rr["nfuera"] == 0, f"{key}: con filtro {f} hay desborde")
                ok_filtro[f] = {"visibles": vis, "ok": ok}
            r["filtro"] = ok_filtro
            alto = await pg.evaluate("()=>Math.min(...Array.from(document.querySelectorAll('.filtro button')).map(b=>b.getBoundingClientRect().height))")
            exigir(alto >= 44, f"{key}: botón del filtro de {alto}px")
            # fuente ancha (peor caso si Google Fonts no carga): el texto del diagrama sigue dentro de los nodos
            if w == 390 and scheme == "light":
                await pg.add_style_tag(content=':root{--f-body:"DejaVu Sans",Verdana,sans-serif!important}')
                await pg.wait_for_timeout(200)
                dd = await pg.evaluate(JS_DIAGRAMA)
                r["diagrama_fuente_ancha"] = {"probs": dd["probs"]}
                exigir(not dd["probs"], f"{key}: con fuente ancha (DejaVu Sans) {dd['probs'][:4]}")
                await pg.reload(); await pg.wait_for_timeout(400)
            res[key] = r
            if (w, scheme) == (390, "light"):
                # visor de imágenes
                await pg.locator(".zoom").nth(2).scroll_into_view_if_needed()
                await pg.locator(".zoom").nth(2).click()
                await pg.wait_for_timeout(300)
                vis = await pg.evaluate("()=>({hidden:document.getElementById('visor').hidden,img:!!document.querySelector('#visor img'),src:(document.querySelector('#visor img')||{}).src&&document.querySelector('#visor img').src.slice(0,22)})")
                await pg.keyboard.press("Escape"); await pg.wait_for_timeout(200)
                cerrado1 = await pg.evaluate("()=>document.getElementById('visor').hidden")
                await pg.locator(".zoom").nth(0).click(); await pg.wait_for_timeout(200)
                await pg.locator("#visor").click(position={"x": 100, "y": 400}); await pg.wait_for_timeout(200)
                cerrado2 = await pg.evaluate("()=>document.getElementById('visor').hidden")
                idx = await pg.evaluate("()=>Array.from(document.querySelectorAll('.zoom img')).findIndex(i=>i.naturalWidth/i.naturalHeight>1.2)")
                await pg.locator(".zoom").nth(idx).scroll_into_view_if_needed(); await pg.locator(".zoom").nth(idx).click(); await pg.wait_for_timeout(200)
                land = await pg.evaluate("()=>({cls:document.querySelector('#visor img').className,bsw:document.documentElement.scrollWidth,vw:document.documentElement.clientWidth})")
                await pg.keyboard.press("Escape")
                exigir(vis["img"] and vis["hidden"] is False and cerrado1 and cerrado2, f"visor: {vis} {cerrado1} {cerrado2}")
                exigir(land["bsw"] == land["vw"], f"visor con imagen ancha: {land}")
                # índice: cada chip lleva a su sección
                tops = {}
                for href in ["#en-corto", "#buzon", "#escenarios", "#decisiones", "#pruebas-telefono", "#encontre", "#pido", "#como"]:
                    await pg.evaluate("window.scrollTo(0,0)")
                    await pg.locator(f'.indice a[href="{href}"]').click(); await pg.wait_for_timeout(900)
                    y = await pg.evaluate(f"()=>Math.round(document.getElementById('{href[1:]}').getBoundingClientRect().top)")
                    tops[href] = y
                    exigir(abs(y) <= 40, f"índice {href}: la sección quedó a {y}px del borde")
                res["visor"] = {"abre": vis, "cierra_escape": cerrado1, "cierra_toque": cerrado2, "ancha": land, "indice_top": tops}
            await ctx.close()
        # capturas de la sección nueva a 390, en trozos (la sección es muy alta para una sola imagen)
        for scheme in ("light", "dark"):
            ctx = await b.new_context(viewport={"width": 390, "height": 844}, color_scheme=scheme, device_scale_factor=2, is_mobile=True, has_touch=True)
            pg = await ctx.new_page()
            await pg.goto("file://" + os.path.abspath("prueba-envuelta.html")); await pg.wait_for_timeout(500)
            box = await pg.evaluate("()=>{const r=document.getElementById('servidor').getBoundingClientRect();return {y:Math.round(r.top+scrollY),h:Math.round(r.height)}}")
            trozos = []
            y = box["y"]; fin = box["y"] + box["h"]; i = 0
            while y < fin:
                alto = min(1500, fin - y)
                nombre = f"shot-390-{scheme}-servidor-{i:02d}.png"
                await pg.screenshot(path=nombre, full_page=True, clip={"x": 0, "y": y, "width": 390, "height": alto})
                trozos.append(nombre); y += alto; i += 1
            ims = [Image.open(n) for n in trozos]
            W = ims[0].width; H = sum(im.height for im in ims)
            lienzo = Image.new("RGB", (W, H)); yy = 0
            for im in ims:
                lienzo.paste(im.convert("RGB"), (0, yy)); yy += im.height
            lienzo.save(f"shot-390-{scheme}-servidor.png")
            res[f"captura-{scheme}"] = {"trozos": len(trozos), "alto_css_px": box["h"]}
            await ctx.close()
        await b.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print("FILTRO esperado:", json.dumps(ESPERADO))
    print("PRUEBA_VISOR:", "FALLA (%d)" % len(fallos) if fallos else "OK")
    for f in fallos: print(" -", f)
    sys.exit(1 if fallos else 0)
asyncio.run(main())
